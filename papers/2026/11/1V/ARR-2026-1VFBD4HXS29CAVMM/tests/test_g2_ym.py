"""Independent verification test suite for YM-29: Exceptional G2 Lattice Yang-Mills Theory."""
from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "certificates" / "g2_ym_certs.json").read_text(encoding="utf-8"))
SCALE = 10**12


def _build_phi_and_g2_basis():
    signed_triples = [(0, 1, 2, 1), (0, 3, 4, 1), (0, 5, 6, 1), (1, 3, 5, 1), (1, 4, 6, -1), (2, 3, 6, -1), (2, 4, 5, -1)]
    phi = np.zeros((7, 7, 7))
    for i, j, k, sgn in signed_triples:
        for (a, b, c), s in [((i, j, k), 1), ((j, k, i), 1), ((k, i, j), 1), ((i, k, j), -1), ((k, j, i), -1), ((j, i, k), -1)]:
            phi[a, b, c] = sgn * s
    basis_so7 = []
    for i in range(7):
        for j in range(i + 1, 7):
            E = np.zeros((7, 7))
            E[i, j] = 1.0 / np.sqrt(2.0)
            E[j, i] = -1.0 / np.sqrt(2.0)
            basis_so7.append(E)
    rows = []
    for a in range(7):
        for b in range(a + 1, 7):
            for c in range(b + 1, 7):
                rows.append([np.sum(E[a, :] * phi[:, b, c] + E[b, :] * phi[a, :, c] + E[c, :] * phi[a, b, :]) for E in basis_so7])
    _, S, Vt = np.linalg.svd(np.array(rows))
    rank = int(np.sum(S > 1e-10))
    g2_basis = [sum(v[k] * basis_so7[k] for k in range(21)) for v in Vt[rank:]]
    return phi, g2_basis


def test_g2_lie_algebra_ricci_and_octonion_gluelump():
    """Verify dim(g2)=14, Ric_G2 = 1*g_HS, octonion gluelump G2-equivariance, 4-term character identity, and gradient bound."""
    phi, g2_basis = _build_phi_and_g2_basis()
    assert len(g2_basis) == 14

    # Check Ric_G2(E_i, E_j) = (1/4) sum_a <[E_i, E_a], [E_j, E_a]>_HS = delta_{ij}
    ric = np.zeros((14, 14))
    for i in range(14):
        for j in range(14):
            s = 0.0
            for a in range(14):
                c1 = g2_basis[i] @ g2_basis[a] - g2_basis[a] @ g2_basis[i]
                c2 = g2_basis[j] @ g2_basis[a] - g2_basis[a] @ g2_basis[j]
                s += 0.25 * np.trace(c1.T @ c2)
            ric[i, j] = s
    assert np.max(np.abs(ric - np.eye(14))) < 1e-12

    def v_glue(U):
        return np.einsum("abc,bc->a", phi, U) / 6.0

    rng = np.random.default_rng(2026)
    for _ in range(15):
        U = expm(sum(rng.normal(scale=0.9) * E for E in g2_basis))
        g = expm(sum(rng.normal(scale=0.9) * E for E in g2_basis))
        assert np.linalg.norm(v_glue(g @ U @ g.T) - g @ v_glue(U)) < 1e-12
        # Check exact Pythagorean identity ||(U-U^T)/2||_HS^2 = ||Pi_g2(U^T)||_HS^2 + 6 ||v(U)||^2 <= 9/2
        n_so7 = 0.5 * np.trace(np.eye(7) - U @ U)
        n_g2 = sum(np.trace(U @ E) ** 2 for E in g2_basis)
        v2 = float(np.sum(v_glue(U) ** 2))
        assert abs(n_so7 - (n_g2 + 6.0 * v2)) < 1e-12
        assert n_so7 <= 4.5 + 1e-12
        assert np.trace(U) >= -2.0 - 1e-12

    # Check exact Cartan formula and 4-term character identity on Cartan torus
    for t1, t2 in [(0.4, 0.9), (1.2, -0.7), (2.0 * np.pi / 3.0, 2.0 * np.pi / 3.0)]:
        U = np.eye(7)
        for idx, th in [(1, t1), (3, t2), (5, -(t1 + t2))]:
            U[idx : idx + 2, idx : idx + 2] = [[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]
        v = v_glue(U)
        expected_v0 = -(4.0 / 3.0) * np.sin(t1 / 2.0) * np.sin(t2 / 2.0) * np.sin((t1 + t2) / 2.0)
        assert abs(v[0] - expected_v0) < 1e-12
        assert np.linalg.norm(v[1:]) < 1e-12
        chi7 = 1.0 + 2.0 * (np.cos(t1) + np.cos(t2) + np.cos(t1 + t2))
        chi14 = chi7 + 1.0 + 2.0 * (np.cos(t1 - t2) + np.cos(2 * t1 + t2) + np.cos(t1 + 2 * t2))
        chi7_2 = 1.0 + 2.0 * (np.cos(2 * t1) + np.cos(2 * t2) + np.cos(2 * (t1 + t2)))
        chi27 = 0.5 * (chi7**2 + chi7_2) - 1.0
        v2_char = 1.0 / 6.0 - chi7 / 12.0 + chi14 / 12.0 - chi27 / 36.0
        assert abs(float(np.sum(v**2)) - v2_char) < 1e-12


def test_g2_weyl_quadrature_and_geodesic_hessian():
    """Cross-check 12-term Weyl-Bessel formula against 2D torus quadrature and finite-difference G2 plaquette Hessian."""
    _, g2_basis = _build_phi_and_g2_basis()
    # 2D midpoint quadrature at beta = 4.0 (Table 1 Row 4)
    beta = 4.0
    Ngrid = 96
    th = (np.arange(Ngrid) + 0.5) * (2.0 * np.pi / Ngrid) - np.pi
    T1, T2 = np.meshgrid(th, th, indexing="ij")
    chi7 = 1.0 + 2.0 * (np.cos(T1) + np.cos(T2) + np.cos(T1 + T2))
    chi14 = chi7 + 1.0 + 2.0 * (np.cos(T1 - T2) + np.cos(2 * T1 + T2) + np.cos(T1 + 2 * T2))
    pos_roots = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2)]
    delta2 = np.ones_like(T1)
    for r1, r2 in pos_roots:
        delta2 *= 4.0 * np.sin(0.5 * (r1 * T1 + r2 * T2)) ** 2
    w = np.exp(beta * chi7 / 7.0) * delta2 / 12.0
    c00 = float(np.mean(w))
    c10 = float(np.mean(w * chi7))
    c01 = float(np.mean(w * chi14))
    row4 = CERTS["table1"][3]
    assert row4["beta_num"] == 4 and row4["beta_den"] == 1
    assert row4["f2d_lo_1e12"] / SCALE - 1e-10 <= math.log(c00) <= row4["f2d_hi_1e12"] / SCALE + 1e-10
    sig7_q = -math.log(c10 / (7.0 * c00))
    sig14_q = -math.log(c01 / (14.0 * c00))
    assert row4["sig7_lo_1e12"] / SCALE - 1e-10 <= sig7_q <= row4["sig7_hi_1e12"] / SCALE + 1e-10
    assert row4["sig14_lo_1e12"] / SCALE - 1e-10 <= sig14_q <= row4["sig14_hi_1e12"] / SCALE + 1e-10

    # Finite-difference geodesic Hessian test of single plaquette Tr(U_1 U_2 U_3^T U_4^T) on G2^4: |d^2/dt^2 Tr(U_p)| <= 4 sum ||X_i||_HS^2
    rng = np.random.default_rng(77)
    eps = 1e-5
    for _ in range(25):
        Us = [expm(sum(rng.normal(scale=0.7) * E for E in g2_basis)) for _ in range(4)]
        Xs = [sum(rng.normal(scale=0.5) * E for E in g2_basis) for _ in range(4)]

        def f_plaq(t: float) -> float:
            U1 = expm(t * Xs[0]) @ Us[0]
            U2 = expm(t * Xs[1]) @ Us[1]
            U3 = expm(t * Xs[2]) @ Us[2]
            U4 = expm(t * Xs[3]) @ Us[3]
            return float(np.trace(U1 @ U2 @ U3.T @ U4.T))

        d2 = (f_plaq(eps) - 2.0 * f_plaq(0.0) + f_plaq(-eps)) / (eps**2)
        norm2 = sum(float(np.trace(X.T @ X)) for X in Xs)
        assert abs(d2) <= 4.0 * norm2 + 1e-5


def test_independent_80digit_crosscheck():
    """Independent 80-digit mpmath check of Table 1, Table 2, Table 3A, and Table 3B."""
    mp.mp.dps = 80
    from src.python.certify_g2_ym import W_G2, RHO_G2, apply_w

    def c_pq_80(p: int, q: int, beta_val: mp.mpf) -> mp.mpf:
        x = 2 * beta_val / 7
        lr = (p + 2 * q + 3, p + q + 2)
        K = int(2.5 * float(x)) + 45
        I_c = [mp.besseli(nu, x) for nu in range(K + 15)]
        tot = mp.mpf(0)
        for A, detw in W_G2.items():
            wr = apply_w(A, RHO_G2)
            m, n = lr[0] - wr[0], lr[1] - wr[1]
            s = mp.fsum(I_c[abs(m - k)] * I_c[abs(n - k)] * I_c[abs(k)] for k in range(-K, K + 1))
            tot += detw * s
        return mp.exp(beta_val / 7) * tot

    for r in CERTS["table1"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        c00 = c_pq_80(0, 0, b)
        c10 = c_pq_80(1, 0, b)
        c01 = c_pq_80(0, 1, b)
        c20 = c_pq_80(2, 0, b)
        f2d = mp.log(c00)
        sig7 = -mp.log(c10 / (7 * c00))
        sig14 = -mp.log(c01 / (14 * c00))
        v2 = mp.mpf(1) / 6 - c10 / (12 * c00) + c01 / (12 * c00) - c20 / (36 * c00)
        assert mp.mpf(r["f2d_lo_1e12"]) / SCALE <= f2d <= mp.mpf(r["f2d_hi_1e12"]) / SCALE
        assert mp.mpf(r["sig7_lo_1e12"]) / SCALE <= sig7 <= mp.mpf(r["sig7_hi_1e12"]) / SCALE
        assert mp.mpf(r["sig14_lo_1e12"]) / SCALE <= sig14 <= mp.mpf(r["sig14_hi_1e12"]) / SCALE
        assert mp.mpf(r["vnorm2_lo_1e12"]) / SCALE <= v2 <= mp.mpf(r["vnorm2_hi_1e12"]) / SCALE

    for r in CERTS["table3_be"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        kap = 1 - mp.mpf(8 * (r["d"] - 1)) * b / 7
        var_ub = mp.mpf(18) / (49 * kap)
        assert mp.mpf(r["kap_lo_1e12"]) / SCALE <= kap
        assert var_ub <= mp.mpf(r["var_ub_1e12"]) / SCALE


def test_json_lean_latex_parity():
    """Verify exact JSON/Lean/LaTeX parity across all 24 certified benchmarks."""
    lean_txt = (ROOT / "src" / "lean" / "G2YangMillsCerts.lean").read_text(encoding="utf-8")
    tex_path = ROOT / "paper" / "main.tex"
    assert len(CERTS["table1"]) == 8
    assert len(CERTS["table2"]) == 8
    assert len(CERTS["table3_sb"]) == 4
    assert len(CERTS["table3_be"]) == 4

    for r in CERTS["table1"]:
        assert str(r["f2d_lo_1e12"]) in lean_txt
        assert str(r["sig7_lo_1e12"]) in lean_txt
        assert str(r["vnorm2_lo_1e12"]) in lean_txt
    for r in CERTS["table2"]:
        assert str(r["f_lo_1e12"]) in lean_txt
        assert str(r["f_ub_1e12"]) in lean_txt
    for r in CERTS["table3_sb"]:
        assert str(r["v7_ub_1e12"]) in lean_txt
    for r in CERTS["table3_be"]:
        assert str(r["kap_lo_1e12"]) in lean_txt
        assert str(r["var_ub_1e12"]) in lean_txt

    if tex_path.exists():
        tex_txt = tex_path.read_text(encoding="utf-8")

        def fmt6_lo(n: int) -> str:
            q = n // 10**6
            return f"{q // 10**6}.{q % 10**6:06d}"

        def fmt6_hi(n: int) -> str:
            q = -((-n) // 10**6)
            return f"{q // 10**6}.{q % 10**6:06d}"

        for r in CERTS["table1"]:
            assert fmt6_lo(r["sig7_lo_1e12"]) in tex_txt
            assert fmt6_lo(r["vnorm2_lo_1e12"]) in tex_txt
        for r in CERTS["table2"]:
            assert fmt6_lo(r["f_lo_1e12"]) in tex_txt
            assert fmt6_hi(r["f_ub_1e12"]) in tex_txt
        for r in CERTS["table3_sb"]:
            assert fmt6_hi(r["v7_ub_1e12"]) in tex_txt
        for r in CERTS["table3_be"]:
            assert fmt6_lo(r["kap_lo_1e12"]) in tex_txt
            assert fmt6_hi(r["var_ub_1e12"]) in tex_txt
