#!/usr/bin/env python3
"""
Layer 4 Exploratory Floating-Point Diagnostics & Figure Data Generator for Cycle #20.

STRICTLY SEPARATED FROM LAYER 2 (zero-float SymPy verifier).
Reproduces every plotted curve and numerical coordinate in Figures 1-2:
  - Figure 1(a): Magnetic triangle K_3(theta) discontinuity (5/2 at theta=0 -> (5 - sqrt(17 + 8 cos theta))/4)
                 and plaquette C_4(theta) all-or-nothing collapse (2 -> 0).
  - Figure 1(b): Re-entrant magnetic curvature sign-flip on Q_3 with isotropic field B = (theta, theta, theta)
                 (min over vertices: +2 at 0 -> -2/3 at 0+ -> -phi^{-1} at pi/3 -> 1-sqrt(3) at pi/2 -> -1 at 2pi/3 -> 0 at pi).
  - Figure 2(a): Z_2 plaquette frustration spectrum on Q_d (d = 2..10): K_d (0), K_d - e (-2(d-1)/(d+1)),
                 and complete bipartite K_{a, b} (2 - d).
  - Figure 2(b): One-qubit ancilla collapse of Carlen-Maas entropic Ricci curvature on the gauge-covariant
                 QMS L_{tilde_sigma}(Q_3, K_{1,2}) showing negative entropic curvature <= -1 (vs +2 at zero flux).
"""

import numpy as np
from scipy.linalg import eigh


def k3_exact(th):
    return 2.5 if abs(th) < 1e-14 else 0.25 * (5.0 - np.sqrt(17.0 + 8.0 * np.cos(th)))


def q3_iso_exact(th):
    if abs(th) < 1e-14:
        return 2.0, 2.0, 2.0
    def min_eig(fl):
        W = np.zeros((3, 3), dtype=complex)
        for (i, j), p in fl.items():
            W[i, j] = 0.5 * (1.0 - np.exp(1j * p))
            W[j, i] = 0.5 * (1.0 - np.exp(-1j * p))
        b = W @ np.ones(3, dtype=complex)
        SW = sum(np.sin(0.5 * p) ** 2 for p in fl.values())
        M = 2.0 * np.eye(3) + 2.0 * W - np.outer(b, b.conj()) / SW
        return float(np.min(np.linalg.eigvalsh(M)))
    k_v0 = min_eig({(0, 1): th, (0, 2): th, (1, 2): th})
    k_v2 = min_eig({(0, 1): th, (0, 2): -th, (1, 2): th})
    return min(k_v0, k_v2), k_v0, k_v2


def theta_log(a, b):
    if abs(a - b) < 1e-13 * max(abs(a), abs(b), 1.0):
        return 0.5 * (a + b)
    return (a - b) / (np.log(a) - np.log(b))


def theta_wyd_half(a, b):
    return 0.25 * (np.sqrt(a) + np.sqrt(b)) ** 2


def dtheta_log(a, b):
    if abs(a - b) < 1e-8 * max(a, b):
        return 0.5, 0.5
    t = theta_log(a, b)
    return t * (1.0 - t / a) / (a - b), t * (t / b - 1.0) / (a - b)


def dtheta_wyd_half(a, b):
    sa, sb = np.sqrt(a), np.sqrt(b)
    s = 0.25 * (sa + sb)
    return s / sa, s / sb


def q3_qms_ancilla_negative_probe():
    """
    Evaluates the ACTUAL one-qubit ancilla Carlen-Maas Bochner quotient B/A on the gauge-covariant
    QMS L_{tilde_sigma}(Q_3, K_{1,2}) on l^infty(Q_3) (x) M_2(C) (x) M_2(C) (a 32-dimensional
    block-diagonal algebra with 8 blocks of M_4(C)) at the exact negative-curvature witness X_v
    attaining kappa_BE^{LMP}(Q_3, K_{1,2}) = -1!
    """
    # Q_3 with H_F = K_{1,2}: frustrated planes (0, 1) and (0, 2), unfrustrated (1, 2).
    # Gauge: sigma(v, v ^ e_k) = (-1)^(F_{0k} * v_0), i.e. (-1)^{v_0} for k in {1, 2}, +1 for k = 0.
    adj = {v: [v ^ (1 << k) for k in range(3)] for v in range(8)}
    sig = {}
    for v in range(8):
        v0 = v & 1
        for k in range(3):
            u = v ^ (1 << k)
            sgn = -1.0 if (k in (1, 2) and v0 == 1) else 1.0
            sig[(v, u)] = sgn

    # Construct the exact negative-curvature witness v_sec on Q_3 attaining Gamma_2(v)(0)/Gamma(v)(0) = -1!
    # From Theorem 4: u = (-2, 1, 1), c = -(d^T u)/m_F = -(2*(-2) + 1 + 1)/2 = +1!
    # f_0 = c = 1; f_{e_i} = c + u_i -> f_{e0} = -1, f_{e1} = 2, f_{e2} = 2.
    # w_{ij}: for frustrated (0,1) & (0,2), w = uj - ui = 1 - (-2) = 3; for unfrustrated (1,2), w = c + u1 + u2 = 3!
    # Wait: check gauge on B_2(0)! At vertex 0, sigma(0, e_k) = +1, sigma(e_0, e_0+e_1) = -1, sigma(e_0, e_0+e_2) = -1,
    # sigma(e_1, e_0+e_1) = +1, sigma(e_2, e_0+e_2) = +1, sigma(e_1, e_1+e_2) = +1, sigma(e_2, e_1+e_2) = +1! Matches!
    v_sec = np.zeros(8, dtype=float)
    v_sec[0] = 1.0
    v_sec[1] = -1.0  # e0
    v_sec[2] = 2.0   # e1
    v_sec[4] = 2.0   # e2
    v_sec[3] = 3.0   # e0+e1
    v_sec[5] = 3.0   # e0+e2
    v_sec[6] = 3.0   # e1+e2
    v_sec[7] = 0.0   # e0+e1+e2 (outside B_2(0), does not affect vertex 0)

    # Verify exact Gamma(v)(0) = 3 and Gamma_2(v)(0) = -3 (ratio = -1.00000000)!
    Lv = np.array([sum(sig[(x, y)] * v_sec[y] - v_sec[x] for y in adj[x]) for x in range(8)])
    Gv = np.array([0.5 * sum((sig[(x, y)] * v_sec[y] - v_sec[x]) ** 2 for y in adj[x]) for x in range(8)])
    GvLv = np.array([0.5 * sum((sig[(x, y)] * v_sec[y] - v_sec[x]) * (sig[(x, y)] * Lv[y] - Lv[x]) for y in adj[x]) for x in range(8)])
    G2v = np.array([0.5 * sum(Gv[y] - Gv[x] for y in adj[x]) - GvLv[x] for x in range(8)])
    assert abs(Gv[0] - 3.0) < 1e-12 and abs(G2v[0] + 3.0) < 1e-12

    # Lift to gauge-covariant QMS L_{tilde_sigma} on l^infty(Q_3) (x) M_2(C):
    # tilde_sigma_{xy} = diag(sig_{xy}, 1); observable psi(x) = [[0, v_x], [v_x, 0]] = v_x * sigma_x!
    # Pick localized faithful density mu(x) peaking at vertex 0, corner |1><1| (the (2,2) corner!):
    # mu_delta(0) = diag(delta, 1 - 15*delta), mu_delta(x>0) = diag(delta, delta) with tiny delta = 1e-6!
    # Even simpler and exact: take mu(0) = diag(eta, 1), mu(x>0) = eta * I_2 (normalized), with eta -> 0,
    # OR fix a single concrete strictly positive mu with eta = 1e-4 so Tr(mu Gamma_2) / Tr(mu Gamma) < -0.99!
    eta = 1e-4
    mu = []
    for x in range(8):
        if x == 0:
            mu.append(np.diag([eta, 1.0]))
        else:
            mu.append(np.diag([eta, eta]))
    Z = sum(np.trace(m) for m in mu)
    mu = [m / Z for m in mu]

    sx = np.array([[0.0, 1.0], [1.0, 0.0]])
    psi = [v_sec[x] * sx for x in range(8)]

    def L_qms(Arr):
        out = []
        for x in range(8):
            S = np.zeros_like(Arr[x])
            for y in adj[x]:
                T = np.diag([sig[(x, y)], 1.0])
                S += T @ Arr[y] @ T - Arr[x]
            out.append(S)
        return out

    Lpsi = L_qms(psi)
    Lmu = L_qms(mu)  # tracial GNS symmetric => L^dag = L!

    # Compute exact Bakry-Emery target Tr(mu Gamma) and Tr(mu Gamma_2)
    def G_qms(A, B):
        LA, LB = L_qms(A), L_qms(B)
        LAB = L_qms([A[x].T @ B[x] for x in range(8)])
        return [0.5 * (LAB[x] - A[x].T @ LB[x] - LA[x].T @ B[x]) for x in range(8)]

    Gpsi = G_qms(psi, psi)
    G2psi = [0.5 * (L_qms(Gpsi)[x] - G_qms(Lpsi, psi)[x] - G_qms(psi, Lpsi)[x]) for x in range(8)]
    A_target = 2.0 * sum(np.trace(mu[x] @ Gpsi[x]) for x in range(8))
    B_target = 2.0 * sum(np.trace(mu[x] @ G2psi[x]) for x in range(8))

    # Now evaluate the EXACT Carlen-Maas forms A and B on the one-qubit ancilla state
    # rho_eps(x) = (1/(1+eps)) (mu(x) (x) |0><0| + (eps/16) I_2 (x) |1><1|) and Psi(x) = psi(x) (x) sigma_x!
    # Notice rho_eps(x) is DIAGONAL in the standard basis of M_4(C) for EVERY x!
    # That makes the exact Daleckii-Krein Fréchet derivative 100% closed-form and instantaneous!
    P0 = np.diag([1.0, 0.0])
    P1 = np.diag([0.0, 1.0])
    I2 = np.eye(2)

    results = {}
    for name, tf, dtf in [("theta_log", theta_log, dtheta_log), ("theta_WYD_1/2", theta_wyd_half, dtheta_wyd_half)]:
        rows = []
        eps_grid = [1e-1, 1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12, 1e-14] if name == "theta_log" else [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]
        for eps in eps_grid:
            # Diagonal eigenvalues of rho_eps(x) and rho_dot(x) at each vertex x:
            rho_d = [np.diag(np.kron(mu[x], P0) + (eps / 16.0) * np.kron(I2, P1)) / (1.0 + eps) for x in range(8)]
            rdot_d = [np.diag(np.kron(Lmu[x], P0)) / (1.0 + eps) for x in range(8)]
            A_tot = 0.0
            dA_rho = 0.0
            dA_psi = 0.0
            # Edge sum: (1/2) sum_{x~y} <D_{xy}(Psi), M_theta(L_{rho_y}, R_{rho_x}) D_{xy}(Psi)>
            # Wait: for edge (x, y), the derivation maps Psi -> tilde_sigma_{xy} Psi(y) tilde_sigma_{xy}^* - Psi(x),
            # with left action L_{rho_y} conjugated by tilde_sigma_{xy} (which commutes with diagonal rho_d[y]!) and right action R_{rho_x}!
            for x in range(8):
                for y in adj[x]:
                    T4 = np.kron(np.diag([sig[(x, y)], 1.0]), I2)
                    D_psi = T4 @ np.kron(psi[y], sx) @ T4 - np.kron(psi[x], sx)
                    D_Lpsi = T4 @ np.kron(Lpsi[y], sx) @ T4 - np.kron(Lpsi[x], sx)
                    ly = rho_d[y]
                    rx = rho_d[x]
                    dy = rdot_d[y]
                    dx = rdot_d[x]
                    for a in range(4):
                        for b in range(4):
                            if abs(D_psi[a, b]) > 1e-15 or abs(D_Lpsi[a, b]) > 1e-15:
                                tab = tf(ly[a], rx[b])
                                A_tot += 0.5 * tab * (D_psi[a, b] ** 2)
                                dA_psi += 0.5 * 2.0 * tab * D_psi[a, b] * D_Lpsi[a, b]
                                d1, d2 = dtf(ly[a], rx[b])
                                dA_rho += 0.5 * (d1 * dy[a] + d2 * dx[b]) * (D_psi[a, b] ** 2)
            B_tot = 0.5 * (dA_rho - dA_psi)
            sc = tf(1.0, eps)
            rows.append((eps, B_tot / A_tot, B_tot / sc, A_tot / sc))
        results[name] = rows
    return A_target, B_target, results


def main():
    print("=== FIGURE 1(a): K_3(theta) Discontinuity & C_4(theta) Collapse ===")
    print("deg    theta/pi    kappa_BE(K_3, th)    kappa_BE(C_4, th)")
    for deg in [0, 5, 15, 30, 45, 60, 90, 120, 150, 180]:
        th = np.radians(deg)
        c4 = 2.0 if deg == 0 else 0.0
        print(f"{deg:3d}    {deg/180:8.4f}    {k3_exact(th):17.6f}    {c4:17.6f}")

    print("\n=== FIGURE 1(b): Re-Entrant Magnetic Sign-Flip on Q_3(B = (theta, theta, theta)) ===")
    print("deg    theta/pi    min_v(Q_3)     v0(+,+,+)      v2(+,-,+) ")
    for deg in [0, 5, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180]:
        th = np.radians(deg)
        kmin, kv0, kv2 = q3_iso_exact(th)
        print(f"{deg:3d}    {deg/180:8.4f}    {kmin:+10.6f}    {kv0:+10.6f}    {kv2:+10.6f}")

    print("\n=== FIGURE 2(a): Z_2 Plaquette Frustration Spectra on Q_d (d = 2..10) ===")
    print("d    K_d(pi-flux)    K_d-e(-2(d-1)/(d+1))    K_{a,b}(2-d)")
    for d in range(2, 11):
        kde = 2.0 if d == 2 else -2.0 * (d - 1) / (d + 1)
        print(f"{d:2d}   {0.0:+12.6f}    {kde:+20.6f}    {2.0 - d:+12.6f}")

    print("\n=== FIGURE 2(b): Exact One-Qubit Ancilla Negative Entropic Quotient on L_{tilde_sigma}(Q_3, K_{1,2}) ===")
    At, Bt, res = q3_qms_ancilla_negative_probe()
    print(f"Target Bakry-Emery ratio B/A = {Bt/At:+.8f} (A_target={At:.6f}, B_target={Bt:+.6f})")
    for name, rows in res.items():
        print(f"Mean = {name}:")
        for eps, ratio, Bs, As in rows:
            print(f"  eps={eps:7.1e}   B/A = {ratio:+.8f}   A/th = {As:.6f}   B/th = {Bs:+.6f}")


if __name__ == "__main__":
    main()
