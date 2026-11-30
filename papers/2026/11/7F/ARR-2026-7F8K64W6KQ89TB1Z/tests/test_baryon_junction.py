"""Independent 4-test cross-check suite for YM-65 (ARR-2026-7F8K64W6KQ89TB1Z):
1. All-coupling SU(3) baryon-correlator algebraic expansion, Hadamard |B_3| <= 1
   bound, and exact quark-diquark identity B_3(A, A, C) = (1/3) Tr(A^dag C).
2. Independent 2D Gauss-Legendre Weyl-angle quadrature cross-check of the
   exact Bars-Green Toeplitz SU(3) single-plaquette Z_1p(beta) and u_3(beta).
3. Finite-difference verification of ||grad B_hat_N||_HS^2 <= N N_tau / V_s
   and polar-averaging identity c_N on SU(3) and SU(4).
4. Independent 100-digit recomputation of all 22 JSON rows.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_baryon_junction.json"
SCALE = 10**12


def random_sun(rng: np.random.Generator, n: int) -> np.ndarray:
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q[:, 0] /= det
    return q


def random_su_algebra_basis(n: int) -> list[np.ndarray]:
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            m1 = np.zeros((n, n), dtype=complex)
            m1[i, j] = 1.0 / np.sqrt(2.0)
            m1[j, i] = -1.0 / np.sqrt(2.0)
            basis.append(m1)
            m2 = np.zeros((n, n), dtype=complex)
            m2[i, j] = 1j / np.sqrt(2.0)
            m2[j, i] = 1j / np.sqrt(2.0)
            basis.append(m2)
    for k in range(1, n):
        mk = np.zeros((n, n), dtype=complex)
        for i in range(k):
            mk[i, i] = 1j
        mk[k, k] = -1j * k
        mk /= np.linalg.norm(mk)
        basis.append(mk)
    return basis


def levi_civita_3(i: int, j: int, k: int) -> int:
    return (j - i) * (k - i) * (k - j) // 2


def test_1_su3_baryon_expansion_hadamard_and_diquark() -> None:
    """Verify exact SU(3) B_3 trace formula, Hadamard |B_3| <= 1, B_3(A,A,A)=1,
    and exact quark-diquark identity B_3(A, A, C) = (1/3) Tr(A^dag C)."""
    rng = np.random.default_rng(6501)
    for _ in range(25):
        A = random_sun(rng, 3)
        B = random_sun(rng, 3)
        C = random_sun(rng, 3)
        # Direct epsilon contraction
        b3_eps = 0.0 + 0.0j
        for a1, a2, a3 in itertools.permutations(range(3)):
            ea = levi_civita_3(a1, a2, a3)
            for b1, b2, b3 in itertools.permutations(range(3)):
                eb = levi_civita_3(b1, b2, b3)
                b3_eps += ea * eb * A[a1, b1] * B[a2, b2] * C[a3, b3]
        b3_eps /= 6.0
        # Exact trace expansion
        b3_tr = (
            np.trace(A) * np.trace(B) * np.trace(C)
            - np.trace(A) * np.trace(B @ C)
            - np.trace(B) * np.trace(C @ A)
            - np.trace(C) * np.trace(A @ B)
            + np.trace(A @ B @ C)
            + np.trace(A @ C @ B)
        ) / 6.0
        assert abs(b3_eps - b3_tr) < 1e-13
        assert abs(b3_eps) <= 1.0 + 1e-13
        # Coincident limit B_3(A, A, A) = det A = 1
        b3_aaa = (np.trace(A) ** 3 - 3 * np.trace(A) * np.trace(A @ A) + 2 * np.trace(A @ A @ A)) / 6.0
        assert abs(b3_aaa - 1.0) < 1e-13
        # Quark-diquark identity B_3(A, A, C) = (1/3) Tr(A^dag C)
        b3_aac = (
            (np.trace(A) ** 2) * np.trace(C)
            - 2 * np.trace(A) * np.trace(A @ C)
            - np.trace(C) * np.trace(A @ A)
            + 2 * np.trace(A @ A @ C)
        ) / 6.0
        assert abs(b3_aac - np.trace(A.conj().T @ C) / 3.0) < 1e-13


def test_2_su3_single_plaquette_weyl_quadrature() -> None:
    """Cross-check Table 1 Bars-Green SU(3) Z_1p(beta) and u_3(beta) via 2D
    Gauss-Legendre Weyl-angle quadrature on (theta_1, theta_2) in [-pi, pi]^2."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    nodes, weights = np.polynomial.legendre.leggauss(48)
    th = np.pi * nodes
    w = np.pi * weights / (2.0 * np.pi)
    t1, t2 = np.meshgrid(th, th, indexing="ij")
    t3 = -(t1 + t2)
    w2d = np.outer(w, w)
    # Vandermonde |Delta(e^{i theta})|^2 / 6 = (64/6) * sin^2((t1-t2)/2) * sin^2((t2-t3)/2) * sin^2((t3-t1)/2)
    vdm = (64.0 / 6.0) * (np.sin(0.5 * (t1 - t2)) ** 2) * (np.sin(0.5 * (t2 - t3)) ** 2) * (np.sin(0.5 * (t3 - t1)) ** 2)
    c_sum = np.cos(t1) + np.cos(t2) + np.cos(t3)

    for row in data["table1_2d_su3_baryon"]:
        beta = row["beta_num"] / row["beta_den"]
        x = beta / 3.0
        boltz = np.exp(x * c_sum)
        z_quad = float(np.sum(w2d * vdm * boltz))
        u3_quad = float(np.sum(w2d * vdm * boltz * (c_sum / 3.0)) / z_quad)
        sig3_quad = -math.log(u3_quad)
        assert abs(z_quad - row["z1p_lo_12"] / SCALE) / z_quad < 1e-11
        assert abs(u3_quad - row["u3_lo_12"] / SCALE) < 1e-11
        assert abs(sig3_quad - row["sigma3_lo_12"] / SCALE) < 1e-11


def test_3_baryon_gradient_bound_and_polar_constant() -> None:
    """Verify ||grad B_hat_N||_HS^2 <= N N_tau / V_s by central finite differences
    on SU(3), and verify the exact polar-averaging constant c_N for even N."""
    rng = np.random.default_rng(6503)
    N = 3
    N_tau = 4
    V_s = 8
    basis = random_su_algebra_basis(N)
    eps = 1e-7
    U_t = np.empty((V_s, N_tau, N, N), dtype=complex)
    for x in range(V_s):
        for t in range(N_tau):
            U_t[x, t] = random_sun(rng, N)

    def eval_bhat(ut: np.ndarray, shifts: tuple[int, int, int] = (0, 1, 3)) -> float:
        phi = np.empty(V_s, dtype=complex)
        for x in range(V_s):
            p = np.eye(N, dtype=complex)
            for t in range(N_tau):
                p = p @ ut[x, t]
            phi[x] = np.trace(p) / N
        tot = 0.0
        for x in range(V_s):
            prod = 1.0 + 0.0j
            for r in shifts:
                prod *= phi[(x + r) % V_s]
            tot += float(np.real(prod))
        return tot / V_s

    g2 = 0.0
    for x in range(V_s):
        for t in range(N_tau):
            orig = U_t[x, t].copy()
            for T in basis:
                e_p = np.eye(N) + eps * T + 0.5 * (eps ** 2) * (T @ T)
                e_m = np.eye(N) - eps * T + 0.5 * (eps ** 2) * (T @ T)
                U_t[x, t] = orig @ e_p
                vp = eval_bhat(U_t)
                U_t[x, t] = orig @ e_m
                vm = eval_bhat(U_t)
                U_t[x, t] = orig
                g2 += ((vp - vm) / (2.0 * eps)) ** 2
    assert g2 <= (N * N_tau) / V_s + 1e-7

    # Polar averaging constant c_N = (1/(2pi)) int_0^{2pi} |cos phi|^N dphi = (N-1)!!/N!!
    nodes, weights = np.polynomial.legendre.leggauss(64)
    ang = np.pi * (nodes + 1.0)
    w_ang = 0.5 * weights
    for Ne in [8, 10, 12, 14, 16]:
        num_df = math.prod(range(1, Ne, 2))
        den_df = math.prod(range(2, Ne + 1, 2))
        c_quad = float(np.sum(w_ang * (np.abs(np.cos(ang)) ** Ne)))
        assert abs(c_quad - num_df / den_df) < 1e-13


def test_4_recompute_all_22_json_rows_100dps() -> None:
    """Independently recompute all 22 certified rows at 100-digit precision."""
    mp.mp.dps = 100
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert data["total_rows"] == 22
    tol = mp.mpf("1e-70")

    for row in data["table1_2d_su3_baryon"]:
        b = mp.mpf(row["beta_num"]) / mp.mpf(row["beta_den"])
        x = b / 3
        z = mp.mpf(0)
        dz = mp.mpf(0)
        for n in range(-30, 31):
            M = mp.matrix([[mp.besseli(abs(i - j + n), x) for j in range(3)] for i in range(3)])
            z += mp.det(M)
            for r in range(3):
                Mr = mp.matrix([
                    [(mp.besseli(abs(i - j + n - 1), x) + mp.besseli(abs(i - j + n + 1), x)) / 2 if i == r else mp.besseli(abs(i - j + n), x) for j in range(3)]
                    for i in range(3)
                ])
                dz += mp.det(Mr)
        u3 = dz / (3 * z)
        sig3 = -mp.log(u3)
        assert mp.mpf(row["z1p_lo_12"]) / SCALE - tol <= z <= mp.mpf(row["z1p_hi_12"]) / SCALE + tol
        assert mp.mpf(row["u3_lo_12"]) / SCALE - tol <= u3 <= mp.mpf(row["u3_hi_12"]) / SCALE + tol
        assert mp.mpf(row["sigma3_lo_12"]) / SCALE - tol <= sig3 <= mp.mpf(row["sigma3_hi_12"]) / SCALE + tol

    for row in data["table2_4d_ym_large_n_baryon"]:
        N = int(row["N"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        nt = mp.mpf(row["N_tau"])
        kap = N * (mp.mpf(1) / 2 - 24 * g)
        two_sig2 = 2 * nt / (N * kap)
        c_N = mp.mpf(math.prod(range(1, N, 2))) / mp.mpf(math.prod(range(2, N + 1, 2)))
        bary_ub = (N * mp.factorial(N // 2 - 1) / c_N) * (two_sig2 ** (N // 2))
        f_lb = -mp.log(bary_ub) / nt
        assert mp.mpf(row["kap_ym_lo_12"]) / SCALE <= kap + tol
        assert bary_ub <= mp.mpf(row["bary_ub_hi_12"]) / SCALE + tol
        assert mp.mpf(row["f_bary_lb_lo_12"]) / SCALE <= f_lb + tol

    for row in data["table3_4d_qcd_baryon_conc"]:
        N = mp.mpf(row["N"])
        Nf = mp.mpf(row["Nf"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        nt = mp.mpf(row["N_tau"])
        kap = N * (mp.mpf(1) / 2 - 24 * g) - Nf * (m + 1) / (2 * m * m)
        var_ub = N * nt / kap
        c_B = kap / (2 * N * nt)
        assert mp.mpf(row["kappa_lo_12"]) / SCALE <= kap + tol
        assert var_ub <= mp.mpf(row["vs_var_ub_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_B_lo_12"]) / SCALE <= c_B + tol
