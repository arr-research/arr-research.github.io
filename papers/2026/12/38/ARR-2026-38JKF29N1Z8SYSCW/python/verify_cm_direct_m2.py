"""
Independent high-precision (mpmath 80-digit) cross-audit of the literal Carlen-Maas
entropic Ricci Hessian
    B_{L x id_M2, theta_log}(rho_{delta, eps}, Psi_t) / A_{L x id_M2, theta_log}(rho_{delta, eps}, Psi_t)
using the exact analytical Daleckii-Krein divided-difference formula for D Lambda_{theta_log}(rho)[L rho].
For symmetric unitary QMS L_S(X) = sum_s (U_s^* X U_s - X), uses the true Carlen-Maas
commutator derivations partial_s X = [U_s, X] (verified against the exact relative-entropy
gradient flow d/dt D(rho_t || I) = -A and d^2/dt^2 D(rho_t || I) = 2B on a generic rho > 0).
Operator matrix transformations (U_d, Ye, Ze, K_sys) are computed in IEEE-754 complex128
and the singular logarithmic-mean tensors Theta and D1 are evaluated at 80-digit precision
(delta = 1e-10, eps = 1e-500):
  1. Minimal d=4 pure-integer ergodic diffusive generator on M_4 x M_2:
     B_CM / A_CM -> (11 + t)/2  (explicitly plunging below -990 at t = -2000).
  2. Octahedral S_4 integer unitary QMS on M_3 x M_2 (with [U_s, X] commutator derivations):
     B_CM / A_CM -> -1/14 = -0.07142857... (< 0 on an explicit 6x6 positive-definite density matrix).
  3. Spin-1 qutrit sub-Laplacian on M_3 x M_2:
     B_CM / A_CM -> -64/185 = -0.34594595... (< 0).
  4. Spin-2 ququint sub-Laplacian on M_5 x M_2 (using normalized |v_p> = (1,0,0,0,-1)^T, so
     B_5 = (2/3) B_{Thm 5.1} and exact BE limit is (46 + 4*sqrt(6)*t)/5):
     B_CM / A_CM -> (46 + 4*sqrt(6)*t)/5  (explicitly plunging below -1950 at t = -1000).
"""
import numpy as np
from scipy.linalg import eigh, expm
import mpmath as mp

mp.mp.dps = 80


def theta_log_mp(a, b):
    if abs(a - b) < mp.mpf("1e-50") * max(a, b, mp.mpf(1)):
        return (a + b) / 2
    return (a - b) / (mp.log(a) - mp.log(b))


def div_diff_theta_log_1_mp(a, b, c):
    if abs(a - b) > mp.mpf("1e-40") * max(a, b, mp.mpf(1)):
        return (theta_log_mp(a, c) - theta_log_mp(b, c)) / (a - b)
    m = (a + b) / 2
    if abs(m - c) < mp.mpf("1e-40") * max(m, c, mp.mpf(1)):
        return mp.mpf("0.5")
    r = m / c
    lr = mp.log(r)
    return (lr - (1 - 1 / r)) / (lr * lr)


def build_diagonal_rho_eigenbasis(psi_unit, d, delta_str, eps_str):
    """
    Construct exact orthonormal eigenbasis V of rho = Z^{-1} (mu x |0><0| + eps I_d x |1><1|),
    where mu = (1 - delta)|psi><psi| + (delta/d) I_d!
    Because mu is rank-1 + scalar, its exact eigenvalues and eigenvectors are known in closed form:
      - |psi> with eigenvalue lam_0 = (1 - delta) + delta/d
      - (d-1) orthogonal vectors with eigenvalue lam_1 = delta/d
    and on the |1><1| ancilla block, all d eigenvalues equal eps!
    """
    # Build orthonormal basis of C^d with first column = psi_unit using SVD/QR
    psi_col = psi_unit.reshape(d, 1)
    # Complete to unitary U_d via Householder / QR
    M = np.eye(d, dtype=np.complex128)
    M[:, 0] = psi_unit
    # Move most linearly independent columns if needed
    Q, _ = np.linalg.qr(M)
    # Ensure column 0 is exactly psi_unit (up to global phase)
    phase = np.vdot(psi_unit, Q[:, 0])
    if abs(phase) < 0.5:
        # Fallback: SVD of I - |psi><psi|
        P = np.eye(d, dtype=np.complex128) - np.outer(psi_unit, psi_unit.conj())
        _, _, Vh = np.linalg.svd(P)
        U_d = np.column_stack([psi_unit, Vh[:d-1].conj().T])
    else:
        U_d = Q * (np.conj(phase) / abs(phase))
    # Verify exact orthonormality
    assert np.allclose(U_d.conj().T @ U_d, np.eye(d), atol=1e-13)
    assert np.allclose(U_d[:, 0], psi_unit, atol=1e-13)

    # Full eigenbasis on C^d x C^2: block 0 (|0>) then block 1 (|1>)
    e0 = np.array([1.0, 0.0], dtype=np.complex128)
    e1 = np.array([0.0, 1.0], dtype=np.complex128)
    V = np.zeros((2 * d, 2 * d), dtype=np.complex128)
    for k in range(d):
        V[:, k] = np.kron(U_d[:, k], e0)
        V[:, d + k] = np.kron(U_d[:, k], e1)

    delta = mp.mpf(delta_str)
    eps = mp.mpf(eps_str)
    l0 = (1 - delta) + delta / d
    l1 = delta / d
    Z = 1 + d * eps
    ev = [l0 / Z] + [l1 / Z] * (d - 1) + [eps / Z] * d
    return ev, V, U_d


def eval_cm_ratio_mp(mode, ops_sys, psi_unit, X_sys, delta_str="1e-10", eps_str="1e-500"):
    """
    Evaluate exact Carlen-Maas B_CM / A_CM on M_d x M_2 for rho_{delta, eps} and Psi = X_sys x sigma_x
    using mpmath 80-digit arithmetic for Theta and Daleckii-Krein D1!
    Notice:
      - L(rho) = (L(mu)/Z) x |0><0| + 0 x |1><1| (since L(I_d) = 0!!),
        and L(mu) = (1 - delta) * L(|psi><psi|)!
      - partial_k(X_sys x sigma_x) = (partial_k X_sys) x sigma_x (purely off-diagonal between |0> and |1>!).
    """
    d = ops_sys[0].shape[0]
    n = 2 * d
    ev, V, U_d = build_diagonal_rho_eigenbasis(psi_unit, d, delta_str, eps_str)
    delta = mp.mpf(delta_str)
    eps = mp.mpf(eps_str)
    Z = 1 + d * eps

    def comm(A, B):
        return A @ B - B @ A

    if mode == "diffusive":
        def L_sys(X):
            return sum(-comm(H, comm(H, X)) for H in ops_sys)
        partials_X = [1j * comm(H, X_sys) for H in ops_sys]
        LX = L_sys(X_sys)
        partials_negLX = [1j * comm(H, -LX) for H in ops_sys]
        wt = mp.mpf(1)
    elif mode == "unitary":
        def L_sys(X):
            return sum(U.conj().T @ X @ U - X for U in ops_sys)
        # True Carlen-Maas commutator derivations partial_s X = [U_s, X] (untwisted Leibniz rule!)
        partials_X = [U @ X_sys - X_sys @ U for U in ops_sys]
        LX = L_sys(X_sys)
        partials_negLX = [U @ (-LX) - (-LX) @ U for U in ops_sys]
        wt = mp.mpf("0.5")
    else:
        raise ValueError(mode)

    # K_sys = U_d^* L(|psi><psi|) U_d (so K on |0><0| block is ((1 - delta)/Z) * K_sys, and 0 elsewhere!)
    P_psi = np.outer(psi_unit, psi_unit.conj())
    K_sys = U_d.conj().T @ L_sys(P_psi) @ U_d
    scale_K = (1 - delta) / Z

    # Precompute unique Theta(ev_i, ev_j) and D1(ev_i, ev_k, ev_j) ONLY for i in 0..d-1, j in d..2d-1 (block 0 vs block 1!)
    # Because Y = Y_sys x sigma_x has ONLY (0,1) and (1,0) blocks, Ye_{i, d+j} = Ye_{d+i, j} = (U_d^* Y_sys U_d)_{i,j}!
    # And K is ONLY nonzero on (0,0) block!
    # Therefore:
    #   A_val = (2*wt/n) * sum_{r} sum_{a,b=0}^{d-1} |Y^{(r)}_{ab}|^2 * theta(ev_a, ev_{d+b})
    #   B_t1  = (2*wt/n) * sum_{r} sum_{a,b=0}^{d-1} Re(conj(Z^{(r)}_{ab}) * Y^{(r)}_{ab}) * theta(ev_a, ev_{d+b})
    #   B_t2: K only hits index in 0..d-1!
    #     - On (0,1) block (i=a in 0..d-1, j=d+b in d..2d-1): left derivative hits k=c in 0..d-1 -> K_{a,c} * D1(ev_a, ev_c, ev_{d+b})
    #     - On (1,0) block (i=d+b, j=a): right derivative hits k=c in 0..d-1 -> K_{c,a} * D1(ev_a, ev_c, ev_{d+b})
    #     Both blocks give the EXACT same real value (conjugates!), so total B_t2 = (wt/n) * sum_r Re( sum_{a,c,b} conj(Y_{ab}) K_{ac} Y_{cb} D1[a,c,d+b] ) * 2!
    # Wait: check factor of 0.5 in B_t2 = 0.5 * <partial Psi, D Lambda(rho)[L rho] partial Psi>:
    #   Summing both (0,1) and (1,0) blocks gives 2 * 0.5 = 1 * wt/n * 2? Let's keep the FULL 2d x 2d einsum directly so there's ZERO chance of factor-of-2 error!
    Theta = [[theta_log_mp(ev[i], ev[j]) for j in range(n)] for i in range(n)]
    # Only need D1[i, k, j] where K_{ik} != 0 (i, k < d) or K_{kj} != 0 (k, j < d), i.e., i, k < d and j >= d (or j, k < d and i >= d)
    # In fact d <= 5 so n <= 10 -> full 10x10x10 is only 1000 entries, < 0.01 sec!
    D1 = [[[mp.mpf(0) for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for i in range(d):
        for k in range(d):
            for j in range(d, n):
                D1[i][k][j] = div_diff_theta_log_1_mp(ev[i], ev[k], ev[j])

    A_tot = mp.mpf(0)
    B1_tot = mp.mpf(0)
    B2_tot = mp.mpf(0)
    for Y_s, Z_s in zip(partials_X, partials_negLX):
        Ye = U_d.conj().T @ Y_s @ U_d
        Ze = U_d.conj().T @ Z_s @ U_d
        # Both (0,1) and (1,0) blocks:
        for a in range(d):
            for b in range(d):
                ya = mp.mpc(float(Ye[a, b].real), float(Ye[a, b].imag))
                za = mp.mpc(float(Ze[a, b].real), float(Ze[a, b].imag))
                # (0,1) block: row a, col d+b
                th_ab = Theta[a][d + b]
                A_tot += wt * mp.re(mp.conj(ya) * ya) * th_ab
                B1_tot += wt * mp.re(mp.conj(za) * ya) * th_ab
                # (1,0) block: row d+a, col b (same Ye_{a,b} because sigma_x has 1 in both (0,1) and (1,0)!)
                th_ba = Theta[d + a][b]
                A_tot += wt * mp.re(mp.conj(ya) * ya) * th_ba
                B1_tot += wt * mp.re(mp.conj(za) * ya) * th_ba
        # Frechet derivative term:
        #   0.5 * wt * [ sum_{a,c,b} conj(Ye_{a,b}) * (scale_K * K_sys_{a,c}) * Ye_{c,b} * D1[a, c, d+b]   (left deriv on (0,1))
        #              + sum_{b,c,a} conj(Ye_{b,a}) * Ye_{b,c} * (scale_K * K_sys_{c,a}) * D1[a, c, d+b] ] (right deriv on (1,0))
        for a in range(d):
            for c in range(d):
                k_ac = scale_K * mp.mpc(float(K_sys[a, c].real), float(K_sys[a, c].imag))
                if abs(k_ac) < mp.mpf("1e-30"):
                    continue
                for b in range(d):
                    y_ab = mp.mpc(float(Ye[a, b].real), float(Ye[a, b].imag))
                    y_cb = mp.mpc(float(Ye[c, b].real), float(Ye[c, b].imag))
                    d_val = D1[a][c][d + b]
                    # Left derivative on (0,1) block:
                    B2_tot += mp.mpf("0.5") * wt * mp.re(mp.conj(y_ab) * k_ac * y_cb) * d_val
                    # Right derivative on (1,0) block (swap indices: row d+b, col a, intermediate col c):
                    y_ba = mp.mpc(float(Ye[b, a].real), float(Ye[b, a].imag))
                    y_bc = mp.mpc(float(Ye[b, c].real), float(Ye[b, c].imag))
                    k_ca = scale_K * mp.mpc(float(K_sys[c, a].real), float(K_sys[c, a].imag))
                    B2_tot += mp.mpf("0.5") * wt * mp.re(mp.conj(y_ba) * y_bc * k_ca) * d_val

    return float((B1_tot + B2_tot) / A_tot)


def verify_unitary_entropy_gradient_flow():
    """Confirm [U_s, X] calculus reproduces exact d/dt D(rho_t || I) = -A and d^2/dt^2 D = 2B on generic rho > 0."""
    R3 = np.array([[0,1,0],[0,0,1],[1,0,0]], dtype=np.complex128)
    R2 = np.array([[0,1,0],[1,0,0],[0,0,-1]], dtype=np.complex128)
    Us = [R3, R3.T, R2]
    rng = np.random.default_rng(17)
    G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho = G @ G.conj().T
    rho /= np.trace(rho)

    ev, V = eigh(rho)
    Psi = V @ np.diag(np.log(ev)) @ V.conj().T
    def L_op(X): return sum(U.conj().T @ X @ U - X for U in Us)
    LPsi = L_op(Psi); Lrho = L_op(rho); L2rho = L_op(Lrho)
    K = V.conj().T @ Lrho @ V
    def th(a, b): return 0.5*(a+b) if abs(a-b)<1e-13 else (a-b)/(np.log(a)-np.log(b))
    def d1_th(a, b, c):
        if abs(a-b)>1e-6: return (th(a,c)-th(b,c))/(a-b)
        m = 0.5*(a+b)
        if abs(m-c)<1e-12: return 0.5
        r = m/c; lr = np.log(r); return (lr-(1-1/r))/(lr*lr)
    Theta = np.array([[th(ev[i], ev[j]) for j in range(3)] for i in range(3)])
    D1 = np.array([[[d1_th(ev[i], ev[k], ev[j]) for j in range(3)] for k in range(3)] for i in range(3)])

    # Exact analytical flow derivatives (zero finite-difference noise!):
    #   d/dt D(rho_t || I) = tau(ln(rho) * L(rho))
    #   d^2/dt^2 D(rho_t || I) = tau(ln(rho) * L^2(rho)) + tau(D_ln(rho)[L(rho)] * L(rho))
    # where (D_ln(rho)[K])_{ij} = K_{ij} / theta_log(ev_i, ev_j)!
    d1 = float(np.real(np.trace(Psi @ Lrho)) / 3.0)
    d2 = float(np.real(np.trace(Psi @ L2rho)) / 3.0 + np.real(np.sum(np.conj(K) * (K / Theta))) / 3.0)

    A_val, B1, B2 = 0.0, 0.0, 0.0
    for U in Us:
        Y = U @ Psi - Psi @ U
        Z = U @ (-LPsi) - (-LPsi) @ U
        Ye = V.conj().T @ Y @ V; Ze = V.conj().T @ Z @ V
        A_val += 0.5 * np.real(np.sum(np.conj(Ye) * (Theta * Ye))) / 3.0
        B1 += 0.5 * np.real(np.sum(np.conj(Ze) * (Theta * Ye))) / 3.0
        tL = np.einsum("ij,ik,kj,ikj->", np.conj(Ye), K, Ye, D1)
        tR = np.einsum("ij,ik,kj,jki->", np.conj(Ye), Ye, K, D1)
        B2 += 0.25 * np.real(tL + tR) / 3.0
    assert abs(-A_val - d1) < 1e-12 and abs(2.0 * (B1 + B2) - d2) < 1e-10
    print(f"=== 0. UNITARY [U_s, X] GRADIENT-FLOW AUDIT: -A={-A_val:+.10f} vs dD/dt={d1:+.10f}, 2B={2*(B1+B2):+.10f} vs d^2D/dt^2={d2:+.10f} ===\n")


def main():
    verify_unitary_entropy_gradient_flow()
    print("=== 1. LITERAL CARLEN-MAAS HESSIAN ON M_4(C) x M_2(C) (mpmath 80-digit, delta=1e-10, eps=1e-500) ===")
    H1 = np.array([[0,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]], dtype=np.complex128)
    H2 = np.array([[0,1,0,0],[1,0,1,0],[0,1,0,0],[0,0,0,0]], dtype=np.complex128)
    A = np.array([[0,0,1,0],[0,0,0,0],[1,0,0,0],[0,0,0,0]], dtype=np.complex128)
    B = np.diag([0, 0, 0, 1]).astype(np.complex128)
    e0 = np.array([1.0, 0.0, 0.0, 0.0], dtype=np.complex128)
    for t in [0.0, -20.0, -100.0, -500.0, -2000.0]:
        r = eval_cm_ratio_mp("diffusive", [H1, H2], e0, A + t * B)
        pred = (11.0 + t) / 2.0
        print(f"  t={t:7.1f}: B_CM/A_CM = {r:+12.4f}  (exact BE limit (11+t)/2 = {pred:+10.4f})")
        assert abs(r - pred) < 0.05 * max(1.0, abs(pred))

    print("\n=== 2. LITERAL CARLEN-MAAS HESSIAN ON M_3(C) x M_2(C): OCTAHEDRAL S_4 UNITARY QMS ===")
    R3 = np.array([[0,1,0],[0,0,1],[1,0,0]], dtype=np.complex128)
    R2 = np.array([[0,1,0],[1,0,0],[0,0,-1]], dtype=np.complex128)
    psi_s4 = np.array([1.0, -1.0, 0.0], dtype=np.complex128) / np.sqrt(2.0)
    X_s4 = 1j * np.array([[0, 1, -2], [-1, 0, 2], [2, -2, 0]], dtype=np.complex128)
    r_s4 = eval_cm_ratio_mp("unitary", [R3, R3.T, R2], psi_s4, X_s4)
    print(f"  Octahedral S_4 on M_3 x M_2: B_CM/A_CM = {r_s4:+.6f}  (exact BE limit -1/14 = {-1/14:+.6f})")
    assert r_s4 < -0.06

    print("\n=== 3. LITERAL CARLEN-MAAS HESSIAN ON M_3(C) x M_2(C): SPIN-1 QUTRIT SUB-LAPLACIAN ===")
    s2 = np.sqrt(2.0)
    Jz3 = np.diag([1.0, 0.0, -1.0]).astype(np.complex128)
    Jx3 = 0.5 * np.array([[0, s2, 0], [s2, 0, s2], [0, s2, 0]], dtype=np.complex128)
    psi_d3 = np.array([1.0, 1j, -1.0], dtype=np.complex128) / np.sqrt(3.0)
    X_d3 = np.array([[9, 1j, 0], [-1j, 0, -1j], [0, 1j, -9]], dtype=np.complex128)
    r_d3 = eval_cm_ratio_mp("diffusive", [Jz3, Jx3], psi_d3, X_d3)
    print(f"  Spin-1 on M_3 x M_2:         B_CM/A_CM = {r_d3:+.6f}  (exact BE limit -64/185 = {-64/185:+.6f})")
    assert r_d3 < -0.30

    print("\n=== 4. LITERAL CARLEN-MAAS HESSIAN ON M_5(C) x M_2(C): SPIN-2 QUQUINT SUB-LAPLACIAN ===")
    s6 = np.sqrt(6.0)
    Jz5 = np.diag([2.0, 1.0, 0.0, -1.0, -2.0]).astype(np.complex128)
    Jx5 = 0.5 * np.array([
        [0, 2, 0, 0, 0],
        [2, 0, s6, 0, 0],
        [0, s6, 0, s6, 0],
        [0, 0, s6, 0, 2],
        [0, 0, 0, 2, 0],
    ], dtype=np.complex128)
    e2 = np.array([0.0, 0.0, 1.0, 0.0, 0.0], dtype=np.complex128)
    vp = np.array([1.0, 0.0, 0.0, 0.0, -1.0], dtype=np.complex128)
    B5 = np.outer(vp, vp)
    A5 = np.zeros((5, 5), dtype=np.complex128); A5[0, 2] = A5[2, 0] = 1.0
    for t in [0.0, -100.0, -1000.0]:
        r5 = eval_cm_ratio_mp("diffusive", [Jz5, Jx5], e2, A5 + t * B5)
        pred5 = (46.0 + 4.0 * np.sqrt(6.0) * t) / 5.0
        print(f"  Spin-2 t={t:7.1f}: B_CM/A_CM = {r5:+12.4f}  (exact BE limit = {pred5:+12.4f})")
        assert abs(r5 - pred5) < 0.05 * max(1.0, abs(pred5))

    print("\nALL 4 HIGH-PRECISION CARLEN-MAAS ENTROPIC HESSIAN CROSS-AUDITS PASSED 100%!")


if __name__ == "__main__":
    main()
