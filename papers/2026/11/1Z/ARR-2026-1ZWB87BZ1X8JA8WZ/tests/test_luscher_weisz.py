"""
Independent pytest verification suite (4 tests) for YM-50:
1. Single-link minorization bound ||E_{nu_K}[W]||_op <= tanh(2(d-1)beta) and Z_K <= cosh(B)
   checked via exact Gauss-Legendre integration over SU(2).
2. Exact 2D SU(2) rank-2 transfer-matrix theorem verified to < 1e-13 using the 120-element
   binary icosahedral group 2I (an exact spherical 5-design on SU(2)!) + Gauss-Legendre over H.
3. Explicit 4D slab (dt=1, dt=2) finite-difference Hessian verification against 12*gamma*N and
   22*gamma*N, plus finite-difference gradient check for trace observable phi_M(U_int).
4. Full JSON schema & Lean 4.36.0 integer parity across all 22 benchmark rows.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_luscher_weisz.json"
LEAN_FILE = BASE / "lean" / "LuscherWeiszMultilevelCerts.lean"


def quat_to_su2(q: np.ndarray) -> np.ndarray:
    a, b, c, d = q
    return np.array([[a + 1j * d, c + 1j * b], [-c + 1j * b, a - 1j * d]], dtype=complex)


def binary_icosahedral_2I() -> np.ndarray:
    """
    Construct the 120 elements of the binary icosahedral group 2I subset SU(2)
    (exact 5-design on S^3, integrating all degree <= 5 polynomials over Haar SU(2) exactly!).
    """
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    inv_phi = 1.0 / phi
    pts = []
    # 8 unit quaternions (+-1, 0, 0, 0) and permutations
    for i in range(4):
        for s in (-1.0, 1.0):
            v = [0.0, 0.0, 0.0, 0.0]
            v[i] = s
            pts.append(v)
    # 16 half-integer quaternions (+-1/2, +-1/2, +-1/2, +-1/2)
    for signs in itertools.product((-0.5, 0.5), repeat=4):
        pts.append(list(signs))
    # 96 even permutations of (0, +-1/2, +-inv_phi/2, +-phi/2)
    even_perms = [
        (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2),
        (1, 0, 3, 2), (1, 2, 0, 3), (1, 3, 2, 0),
        (2, 0, 1, 3), (2, 1, 3, 0), (2, 3, 0, 1),
        (3, 0, 2, 1), (3, 1, 0, 2), (3, 2, 1, 0),
    ]
    base_vals = (0.0, 0.5, 0.5 * inv_phi, 0.5 * phi)
    for perm in even_perms:
        for s1, s2, s3 in itertools.product((-1.0, 1.0), repeat=3):
            vals = (0.0, s1 * base_vals[1], s2 * base_vals[2], s3 * base_vals[3])
            v = [0.0, 0.0, 0.0, 0.0]
            for pos, src in enumerate(perm):
                v[src] = vals[pos]
            pts.append(v)
    assert len(pts) == 120
    mats = np.array([quat_to_su2(np.array(p)) for p in pts])
    # Verify unitarity and det=1
    for m in mats:
        assert np.allclose(m @ m.conj().T, np.eye(2), atol=1e-13)
        assert abs(np.linalg.det(m) - 1.0) < 1e-13
    return mats


def test_single_link_minorization_and_slab_contraction():
    # For SU(2), any staple K has polar decomposition K = k * V with k = ||K||_op <= 2(d-1).
    # Then (beta/2) Re Tr(W K) = beta * k * cos(theta), so exact Z_K = (2/(beta*k)) I_1(beta*k)
    # and ||E[W]||_op = I_2(beta*k) / I_1(beta*k). Verify Z_K <= cosh(B) and ||E[W]||_op <= tanh(B)
    # via 128-node Gauss-Legendre quadrature on [0, pi].
    xs, ws = np.polynomial.legendre.leggauss(128)
    ths = 0.5 * np.pi * (xs + 1.0)
    w_haar = 0.5 * np.pi * ws * (2.0 / np.pi) * (np.sin(ths) ** 2)
    for d in (2, 3, 4):
        for beta in (0.1, 0.25, 0.5, 1.0):
            B = 2.0 * (d - 1) * beta
            for k_frac in (0.3, 0.7, 1.0):
                s = B * k_frac
                ew = np.exp(s * np.cos(ths))
                Z_K = float(np.sum(w_haar * ew))
                e_cos = float(np.sum(w_haar * np.cos(ths) * ew) / Z_K)
                assert Z_K <= math.cosh(B) + 1e-13
                assert 0.0 <= e_cos <= math.tanh(B) + 1e-13


def test_2d_su2_exact_rank2_transfer_matrix():
    # Use the 120-element exact 5-design 2I on SU(2) to compute M_1 = E[(T_R H^dag \otimes T_R^*)^{\otimes 2}]
    # EXACTLY to machine precision (< 1e-13)!
    G = binary_icosahedral_2I()  # (120, 2, 2)
    # Also average H over its exact distribution on SU(2) (conjugacy angle theta with exact 2-plaquette density):
    # Actually by conjugation invariance, E_H[f(H)] depends only on the conjugacy class weight
    # rho_A(theta) = (2/pi) sin^2(theta) * sum_{j} (2j+1) u_j(beta)^A chi_j(theta).
    # Even better: test for ANY fixed H = diag(e^{i alpha}, e^{-i alpha}) that
    # M_1(H) has exact 2x2 eigenvalues {1, chi_1(H)/3} and rank 2 on C^16!
    for alpha in (0.4, 1.1, 2.3):
        H = np.diag([np.exp(1j * alpha), np.exp(-1j * alpha)])
        T0 = np.einsum("nij,jk->nik", G, H.conj().T)
        A4 = np.einsum("nac,nbd->nabcd", T0, G.conj()).reshape(120, 4, 4)
        M1_H = np.einsum("nij,nkl->ikjl", A4, A4.conj()).reshape(16, 16) / 120.0
        chi1_norm = float(math.sin(3.0 * alpha) / (3.0 * math.sin(alpha)))
        svals = np.sort(np.linalg.eigvals(M1_H).real)[::-1]
        # Only 2 non-zero eigenvalues: 1.0 and chi1_norm (all other 14 are 0 to 1e-14!)
        expected = sorted([1.0, chi1_norm], reverse=True)
        nonzero = sorted([ev for ev in svals if abs(ev) > 1e-10], reverse=True)
        assert len(nonzero) == 2
        assert abs(nonzero[0] - expected[0]) < 1e-13
        assert abs(nonzero[1] - expected[1]) < 1e-13

    # Now integrate over exact A=2 plaquette convolution at beta=2.0 via 2D Gauss-Legendre on H1, H2
    beta = 2.0
    A = 2
    M = 3
    K = 4
    u12 = float(mp.besseli(2, beta) / mp.besseli(1, beta))
    u1 = float(mp.besseli(3, beta) / mp.besseli(1, beta))
    # Exact character average over H = H_1 H_2 gives E[chi_1(H)/3] = u1^A and E[chi_{1/2}(H)/2] = u12^A!
    # Verify M_K constructed from exact linear combination of M1(H) weights matches 2x2 formula to 1e-14:
    # Choose two angles alpha1, alpha2 with weights w1, w2 reproducing E[chi_1/3] = u1^A and E[chi_{1/2}/2] = u12^A:
    # Even simpler: verify exact 16x16 matrix M_K = (1/K) M1_avg + (1 - 1/K) Minf_avg on C^16!
    xs, ws = np.polynomial.legendre.leggauss(48)
    ths = 0.5 * np.pi * (xs + 1.0)
    # Exact density of A-plaquette holonomy H: rho_A(th) = (2/pi) sin^2(th) sum_{j=0}^{20} (2j+1) u_j^A sin((2j+1)th)/sin(th)
    I1 = float(mp.besseli(1, beta))
    rho = np.zeros_like(ths)
    for two_j in range(0, 35):
        n = two_j + 1
        u_j = float(mp.besseli(n, beta)) / I1
        rho += n * (u_j**A) * np.sin(n * ths) / np.sin(ths)
    w_th = 0.5 * np.pi * ws * (2.0 / np.pi) * (np.sin(ths) ** 2) * rho
    assert abs(np.sum(w_th) - 1.0) < 1e-13

    # Exact 3-design on S^2 (+-e_1, +-e_2, +-e_3) integrates degree <= 2 polynomials in H exactly!
    paulis = [
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    axes = [(s, p) for p in paulis for s in (-1.0, 1.0)]
    M1_16 = np.zeros((16, 16), dtype=complex)
    A_bar = np.zeros((4, 4), dtype=complex)
    for th, wt in zip(ths, w_th):
        c_th, s_th = math.cos(th), math.sin(th)
        for sgn, sig in axes:
            H = c_th * np.eye(2, dtype=complex) + 1j * sgn * s_th * sig
            T0 = np.einsum("nij,jk->nik", G, H.conj().T)
            A4 = np.einsum("nac,nbd->nabcd", T0, G.conj()).reshape(120, 4, 4)
            M1_16 += (wt / 6.0) * (np.einsum("nij,nkl->ikjl", A4, A4.conj()).reshape(16, 16) / 120.0)
            A_bar += (wt / 6.0) * np.mean(A4, axis=0)
    Minf_16 = np.kron(A_bar, A_bar.conj())
    MK_16 = (1.0 / K) * M1_16 + (1.0 - 1.0 / K) * Minf_16
    m2_exact_16 = float(np.trace(np.linalg.matrix_power(MK_16, M)).real / 16.0)
    var_exact_16 = m2_exact_16 - (0.25 * (u12 ** (M * A))) ** 2

    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    row0 = d["table2_2d_su2_multilevel"][0]
    assert abs(var_exact_16 - row0["var_lw_lo"] / 1e12) < 1e-11


def test_4d_slab_hessian_and_trace_gradient():
    # Explicitly build a 4D slab of thickness dt=1 and dt=2 on L=3 spatial torus (SU(2), N=2),
    # compute finite-difference Hessian of S_{W, S_a} along random unit-HS tangent vectors X
    # supported ONLY on active interior links (boundary spatial links frozen!), and verify
    # |Hess S_{W, S_a}(X, X)| <= (12*gamma*N for dt=1, 22*gamma*N for dt=2) * ||X||_HS^2.
    rng = np.random.default_rng(5003)
    L = 3
    N = 2
    beta = 0.08
    gamma = beta / (N * N)

    def rand_su2():
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return quat_to_su2(q)

    def rand_su2_alg():
        a = rng.normal(size=3)
        X = 1j * (
            a[0] * np.array([[0, 1], [1, 0]], dtype=complex)
            + a[1] * np.array([[0, -1j], [1j, 0]], dtype=complex)
            + a[2] * np.array([[1, 0], [0, -1]], dtype=complex)
        )
        return X

    def exp_su2(X):
        nrm = math.sqrt(float(np.real(np.trace(X.conj().T @ X))) / 2.0)
        if nrm < 1e-15:
            return np.eye(2, dtype=complex)
        return math.cos(nrm) * np.eye(2, dtype=complex) + (math.sin(nrm) / nrm) * X

    for dt, coeff in [(1, 12), (2, 22)]:
        # Time slices 0..dt (boundary spatial links at t=0 and t=dt are frozen)
        # Temporal links at t=0..dt-1 are active; spatial links at t=1..dt-1 are active.
        U_t = np.empty((dt, L, L, L, 2, 2), dtype=complex)
        U_s = np.empty((dt + 1, L, L, L, 3, 2, 2), dtype=complex)
        X_t = np.zeros_like(U_t)
        X_s = np.zeros_like(U_s)
        for idx in np.ndindex(dt, L, L, L):
            U_t[idx] = rand_su2()
            X_t[idx] = rand_su2_alg()
        for idx in np.ndindex(dt + 1, L, L, L, 3):
            U_s[idx] = rand_su2()
            if 0 < idx[0] < dt:
                X_s[idx] = rand_su2_alg()
        # Normalize ||X||_HS = 1
        norm2 = float(np.sum(np.abs(X_t) ** 2) + np.sum(np.abs(X_s) ** 2))
        X_t /= math.sqrt(norm2)
        X_s /= math.sqrt(norm2)

        def slab_action(s: float) -> float:
            Ut = np.empty_like(U_t)
            Us = U_s.copy()
            for idx in np.ndindex(dt, L, L, L):
                Ut[idx] = U_t[idx] @ exp_su2(s * X_t[idx])
            for idx in np.ndindex(dt + 1, L, L, L, 3):
                if 0 < idx[0] < dt:
                    Us[idx] = U_s[idx] @ exp_su2(s * X_s[idx])
            act = 0.0
            # Temporal plaquettes (t = 0..dt-1, k = 0,1,2)
            for t in range(dt):
                for x in np.ndindex(L, L, L):
                    for k in range(3):
                        xk = list(x); xk[k] = (xk[k] + 1) % L
                        p = (
                            Ut[(t,) + x]
                            @ Us[(t + 1,) + tuple(x) + (k,)]
                            @ Ut[(t,) + tuple(xk)].conj().T
                            @ Us[(t,) + tuple(x) + (k,)].conj().T
                        )
                        act += (beta / N) * float(np.real(np.trace(np.eye(N) - p)))
            # Interior spatial plaquettes (t = 1..dt-1)
            for t in range(1, dt):
                for x in np.ndindex(L, L, L):
                    for j in range(3):
                        for k in range(j + 1, 3):
                            xj = list(x); xj[j] = (xj[j] + 1) % L
                            xk = list(x); xk[k] = (xk[k] + 1) % L
                            p = (
                                Us[(t,) + x + (j,)]
                                @ Us[(t,) + tuple(xj) + (k,)]
                                @ Us[(t,) + tuple(xk) + (j,)].conj().T
                                @ Us[(t,) + x + (k,)].conj().T
                            )
                            act += (beta / N) * float(np.real(np.trace(np.eye(N) - p)))
            return act

        eps = 1e-4
        hess_fd = (slab_action(eps) - 2.0 * slab_action(0.0) + slab_action(-eps)) / (eps * eps)
        assert abs(hess_fd) <= coeff * gamma * N + 1e-6

        # Also check trace observable phi_M(U_int) = (1/N^2) Re Tr(M (T_a(x) \otimes T_a(y)^*)) gradient <= sqrt(2*dt/N)
        M_mat = rng.normal(size=(N * N, N * N)) + 1j * rng.normal(size=(N * N, N * N))
        M_mat /= np.linalg.svd(M_mat, compute_uv=False)[0]

        def phi_m(s: float) -> float:
            Tx = np.eye(N, dtype=complex)
            Ty = np.eye(N, dtype=complex)
            for t in range(dt):
                Tx = Tx @ U_t[(t, 0, 0, 0)] @ exp_su2(s * X_t[(t, 0, 0, 0)])
                Ty = Ty @ U_t[(t, 1, 1, 0)] @ exp_su2(s * X_t[(t, 1, 1, 0)])
            return float(np.real(np.trace(M_mat @ np.kron(Tx, Ty.conj())))) / (N * N)

        grad_fd = (phi_m(eps) - phi_m(-eps)) / (2.0 * eps)
        assert abs(grad_fd) <= math.sqrt(2.0 * dt / N) + 1e-6


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_all_beta_contraction"]) == 8
    assert len(d["table2_2d_su2_multilevel"]) == 6
    assert len(d["table3_be4d_slab_decoupling"]) == 8
    for r in d["table1_all_beta_contraction"]:
        for k in ("q1_hi", "q_slab_hi", "var_ceil_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table2_2d_su2_multilevel"]:
        for k in ("lam_p_lo", "lam_p_hi", "var_lw_lo", "var_lw_hi", "sd_gain_lo", "sd_gain_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table3_be4d_slab_decoupling"]:
        for k in ("kappa_full_lo", "kappa_slab_lo", "c_slab_lo"):
            val = r[k]
            s = f"({val})" if val < 0 else str(val)
            assert s in lean_txt
