#!/usr/bin/env python3
"""
Layer 4 Exploratory Floating-Point Diagnostics & Figure Data Generator for Cycle #19.

STRICTLY SEPARATED FROM LAYER 2 (zero-float SymPy verifier).
Reproduces every plotted curve and numerical table in the manuscript:
  - Figure 1(a): K_2(p, 1-p) curvature drop: kappa_EM(K_2) vs 1/2 + sqrt(p(1-p)) vs kappa_CM^{cb}(K_2) = 1/2 + p.
  - Figure 1(b): Three-tier exact Bakry-Emery hierarchy & entropic pinch of L_{rep, sigma}
                 along Gibbs states sigma_k ~ exp(-beta * k) for d = 2, 3.
  - Figure 2(a): Non-tracial M_2 ancilla collapse convergence on L_{GAD, 0.2} (theta_log vs theta_{WYD, 1/2}).
  - Figure 2(b): Non-tracial M_2 ancilla collapse convergence on the 3-level Davies thermal generator on M_3(C).
"""

import numpy as np
from scipy.optimize import minimize_scalar


def theta_log(a, b):
    if abs(a - b) < 1e-13 * max(abs(a), abs(b), 1.0):
        return 0.5 * (a + b)
    return (a - b) / (np.log(a) - np.log(b))


def theta_wyd_half(a, b):
    # Wigner-Yanase-Dyson mean at alpha = 1/2: ((a^(1/2) + b^(1/2))/2)^2
    return 0.25 * (np.sqrt(a) + np.sqrt(b)) ** 2


def dtheta_log(a, b):
    if abs(a - b) < 1e-8 * max(a, b):
        return 0.5, 0.5
    t = theta_log(a, b)
    d1 = t * (1.0 - t / a) / (a - b)
    d2 = t * (t / b - 1.0) / (a - b)
    return d1, d2


def dtheta_wyd_half(a, b):
    sa, sb = np.sqrt(a), np.sqrt(b)
    s = 0.25 * (sa + sb)
    return s / sa, s / sb


def k2_erbar_maas_exact(p):
    # Exact 1D minimization of R(x) = 1/2 + (theta_log(1, x) / 2) * (p/x + 1 - p) over x > 0
    def R(u):
        x = np.exp(u)
        return 0.5 + 0.5 * theta_log(1.0, x) * (p / x + (1.0 - p))

    res = minimize_scalar(R, bounds=(-12.0, 12.0), method="bounded", options={"xatol": 1e-12})
    return float(res.fun), float(np.exp(res.x))


def spectral_kernel_action(eigvals, eigvecs, omega, eps, theta_fn, dtheta_fn, rho_dot_eig, X_eig):
    """
    Computes exact Carlen-Maas forms A_{sigma, theta}(rho, X) and dA_rho(rho, rho_dot, X)
    in the eigenbasis of rho (where rho = diag(eigvals)).
    Here M_theta(e^{omega/2} L_rho, e^{-omega/2} R_rho) acts entrywise by
    theta(e^{omega/2} lambda_a, e^{-omega/2} lambda_b).
    """
    n = len(eigvals)
    ep = np.exp(0.5 * omega)
    em = np.exp(-0.5 * omega)
    T = np.zeros((n, n), dtype=float)
    for a in range(n):
        for b in range(n):
            T[a, b] = theta_fn(ep * eigvals[a], em * eigvals[b])

    # A term: sum_{a,b} T_{a,b} |X_{a,b}|^2
    A_val = float(np.sum(T * (np.abs(X_eig) ** 2)))

    # First-order Fréchet derivative d/dt M_theta(e^{omega/2} L_{rho+t rho_dot}, e^{-omega/2} R_{rho+t rho_dot})(X)
    # Using Daleckii-Krein divided differences in the eigenbasis of rho!
    dA_rho = 0.0
    # Left derivative: sum_{a,c,b} [d1 theta(ep*la, ep*lc; em*lb)] * (ep * rho_dot_{ac}) * X_{cb} * conj(X_{ab})
    # Right derivative: sum_{a,c,b} [d2 theta(ep*la; em*lc, em*lb)] * (em * rho_dot_{cb}) * X_{ac} * conj(X_{ab})
    # Evaluate divided differences carefully:
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if abs(rho_dot_eig[a, c]) > 1e-16:
                    la, lc, lb = ep * eigvals[a], ep * eigvals[c], em * eigvals[b]
                    if abs(la - lc) < 1e-11 * max(la, lc, 1e-30):
                        dd1, _ = dtheta_fn(0.5 * (la + lc), lb)
                    else:
                        dd1 = (theta_fn(la, lb) - theta_fn(lc, lb)) / (la - lc)
                    dA_rho += np.real(dd1 * (ep * rho_dot_eig[a, c]) * X_eig[c, b] * np.conj(X_eig[a, b]))
                if abs(rho_dot_eig[c, b]) > 1e-16:
                    la, lc, lb = ep * eigvals[a], em * eigvals[c], em * eigvals[b]
                    if abs(lc - lb) < 1e-11 * max(lc, lb, 1e-30):
                        _, dd2 = dtheta_fn(la, 0.5 * (lc + lb))
                    else:
                        dd2 = (theta_fn(la, lc) - theta_fn(la, lb)) / (lc - lb)
                    dA_rho += np.real(dd2 * (em * rho_dot_eig[c, b]) * X_eig[a, c] * np.conj(X_eig[a, b]))
    return A_val, float(dA_rho)


def eval_ancilla_collapse(jumps, c_list, omega_list, sigma, mu, psi, eps_list, theta_fn, dtheta_fn):
    d = sigma.shape[0]
    weights = [c * np.exp(-0.5 * om) for c, om in zip(c_list, omega_list)]

    def L_heis(X):
        out = np.zeros_like(X, dtype=complex)
        for V, w in zip(jumps, weights):
            Vd = V.conj().T
            VdV = Vd @ V
            out += w * (Vd @ X @ V - 0.5 * (VdV @ X + X @ VdV))
        return out

    def L_schrod(R):
        out = np.zeros_like(R, dtype=complex)
        for V, w in zip(jumps, weights):
            Vd = V.conj().T
            VdV = Vd @ V
            out += w * (V @ R @ Vd - 0.5 * (VdV @ R + R @ VdV))
        return out

    def Gamma(X, Y):
        return 0.5 * (L_heis(X.conj().T @ Y) - X.conj().T @ L_heis(Y) - L_heis(X).conj().T @ Y)

    def Gamma2(X):
        G = Gamma(X, X)
        LX = L_heis(X)
        return 0.5 * (L_heis(G) - Gamma(LX, X) - Gamma(X, LX))

    A_target = float(np.real(2.0 * np.trace(mu @ Gamma(psi, psi))))
    B_target = float(np.real(2.0 * np.trace(mu @ Gamma2(psi))))

    sx = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    P0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
    P1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)
    Psi = np.kron(psi, sx)
    LPsi = np.kron(L_heis(psi), sx)
    Ldag_mu = L_schrod(mu)

    rows = []
    for eps in eps_list:
        rho_eps = (np.kron(mu, P0) + eps * np.kron(sigma, P1)) / (1.0 + eps)
        rho_dot = np.kron(Ldag_mu, P0) / (1.0 + eps)  # since L^dag(sigma) = 0!
        eigvals, U = np.linalg.eigh(rho_eps)
        rho_dot_eig = U.conj().T @ rho_dot @ U

        A_tot = 0.0
        dA_rho_tot = 0.0
        dA_psi_tot = 0.0
        for V, c, om in zip(jumps, c_list, omega_list):
            Vm = np.kron(V, np.eye(2))
            comm = Vm @ Psi - Psi @ Vm
            comm_L = Vm @ LPsi - LPsi @ Vm
            comm_eig = U.conj().T @ comm @ U
            comm_L_eig = U.conj().T @ comm_L @ U

            A_j, dA_rho_j = spectral_kernel_action(
                eigvals, U, om, eps, theta_fn, dtheta_fn, rho_dot_eig, comm_eig
            )
            # dA_psi_j = 2 Re <comm_L, M_theta(...) comm>
            n = len(eigvals)
            ep, em = np.exp(0.5 * om), np.exp(-0.5 * om)
            T = np.array([[theta_fn(ep * eigvals[a], em * eigvals[b]) for b in range(n)] for a in range(n)])
            dA_psi_j = 2.0 * float(np.real(np.sum(T * np.conj(comm_L_eig) * comm_eig)))

            A_tot += 0.5 * c * A_j
            dA_rho_tot += 0.5 * c * dA_rho_j
            dA_psi_tot += 0.5 * c * dA_psi_j

        B_tot = 0.5 * (dA_rho_tot - dA_psi_tot)
        scale = theta_fn(1.0, eps)
        A_scaled = A_tot / scale
        B_scaled = B_tot / scale
        rows.append((eps, A_scaled, B_scaled, abs(A_scaled - A_target) / abs(A_target),
                     abs(B_scaled - B_target) / abs(B_target), B_tot / A_tot, B_target / A_target))
    return A_target, B_target, rows


def main():
    print("=== FIGURE 1(a): K_2(p, 1-p) Curvature-Drop Dichotomy ===")
    print("p       k_CM_cb(=0.5+p)   0.5+sqrt(p(1-p))   k_EM(K_2)      x_opt      drop(EM-CM_cb)")
    for p in [0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]:
        k_em, x_opt = k2_erbar_maas_exact(p)
        k_cb = 0.5 + p
        k_gm = 0.5 + np.sqrt(p * (1.0 - p))
        print(f"{p:5.2f}   {k_cb:14.6f}   {k_gm:16.6f}   {k_em:11.6f}   {x_opt:8.4f}   {k_em - k_cb:12.6f}")

    print("\n=== FIGURE 1(b): Three-Tier Hierarchy of L_{rep, sigma} along Gibbs State sigma_k ~ e^{-beta k} ===")
    for d in (2, 3):
        print(f"-- Dimension d = {d} --")
        print("beta    k_BE_cb(=0.5+1/T)   k_BE_c(=0.5+s/(1+s))   k_BE_sa(=0.5+s)   gap_cb_c    gap_c_sa")
        for beta in [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0]:
            w = np.exp(-beta * np.arange(d, dtype=float))
            sig = w / np.sum(w)
            s_min = float(np.min(sig))
            T_inv = float(np.sum(1.0 / sig))
            k_cb = 0.5 + 1.0 / T_inv
            k_c = 0.5 + s_min / (1.0 + s_min)
            k_sa = 0.5 + s_min
            print(f"{beta:4.2f}    {k_cb:17.6f}   {k_c:20.6f}   {k_sa:15.6f}   {k_c - k_cb:9.6f}   {k_sa - k_c:9.6f}")

    eps_list = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]

    print("\n=== FIGURE 2(a): Non-Tracial M_2 Ancilla Collapse on L_{GAD, 0.2} ===")
    p_g, q_g = 0.2, 0.8
    sigma2 = np.diag([q_g, p_g])
    jumps_gad = [np.array([[0, 1], [0, 0]], dtype=complex), np.array([[0, 0], [1, 0]], dtype=complex)]
    c_gad = [np.sqrt(p_g * q_g), np.sqrt(p_g * q_g)]
    omega_gad = [-np.log(q_g / p_g), np.log(q_g / p_g)]  # sigma V_+ sigma^-1 = (q/p) V_+ = e^{-omega_+} V_+
    mu2 = np.array([[0.6, 0.2 * (1 + 1j)], [0.2 * (1 - 1j), 0.4]], dtype=complex)
    psi2 = np.array([[2.0, 0.5 + 1j], [0.5 - 1j, -1.0]], dtype=complex)
    for name, tf, dtf in [("theta_log", theta_log, dtheta_log), ("theta_WYD_1/2", theta_wyd_half, dtheta_wyd_half)]:
        At, Bt, rows = eval_ancilla_collapse(jumps_gad, c_gad, omega_gad, sigma2, mu2, psi2, eps_list, tf, dtf)
        print(f"Mean={name}: A_target={At:.8f}, B_target={Bt:.8f}, ratio={Bt/At:.8f}")
        for eps, As, Bs, eA, eB, r, rt in rows:
            print(f"  eps={eps:7.1e}  A/th={As:11.7f} (err={eA:.2e})  B/th={Bs:11.7f} (err={eB:.2e})  B/A={r:.7f}")

    print("\n=== FIGURE 2(b): Non-Tracial M_2 Ancilla Collapse on 3-Level Davies M_3(C) ===")
    sigma3 = np.diag([36.0 / 49.0, 9.0 / 49.0, 4.0 / 49.0])
    def E3(i, j):
        M = np.zeros((3, 3), dtype=complex)
        M[i, j] = 1.0
        return M
    jumps_d3 = [E3(0, 1), E3(1, 0), E3(1, 2), E3(2, 1), E3(0, 2), E3(2, 0), np.diag([1.0, -1.0, 0.0]).astype(complex)]
    c_d3 = [0.5, 0.5, 2.0 / 3.0, 2.0 / 3.0, 0.2, 0.2, 3.0 / 7.0]
    mod_half_d3 = [2.0, 0.5, 1.5, 2.0 / 3.0, 3.0, 1.0 / 3.0, 1.0]
    omega_d3 = [-2.0 * np.log(m) for m in mod_half_d3]
    mu3 = np.array([
        [0.5, (1 + 1j) / 6.0, 0.1j],
        [(1 - 1j) / 6.0, 0.3, 1.0 / 12.0],
        [-0.1j, 1.0 / 12.0, 0.2],
    ], dtype=complex)
    psi3 = np.array([
        [1.0, 1.0 + 2j, -0.5],
        [1.0 - 2j, -2.0, 1j / 3.0],
        [-0.5, -1j / 3.0, 1.5],
    ], dtype=complex)
    for name, tf, dtf in [("theta_log", theta_log, dtheta_log), ("theta_WYD_1/2", theta_wyd_half, dtheta_wyd_half)]:
        At, Bt, rows = eval_ancilla_collapse(jumps_d3, c_d3, omega_d3, sigma3, mu3, psi3, eps_list, tf, dtf)
        print(f"Mean={name}: A_target={At:.8f}, B_target={Bt:.8f}, ratio={Bt/At:.8f}")
        for eps, As, Bs, eA, eB, r, rt in rows:
            print(f"  eps={eps:7.1e}  A/th={As:11.7f} (err={eA:.2e})  B/th={Bs:11.7f} (err={eB:.2e})  B/A={r:.7f}")


if __name__ == "__main__":
    main()
