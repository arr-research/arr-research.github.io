"""Independent verification test suite for YM-30: Heat-Kernel (Menotti-Onofri) & Manton Lattice YM."""
from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "certificates" / "heat_kernel_manton_certs.json").read_text(encoding="utf-8"))
SCALE = 10**12


def test_jacobi_poisson_and_manton_quadrature():
    """Verify exact Jacobi-Poisson duality, Manton numerical quadrature, and MVT ball lower bound."""
    mp.mp.dps = 50
    for t_val in [0.1, 0.5, 2.0, 6.0]:
        t = mp.mpf(t_val)
        k_char = mp.fsum(m * m * mp.exp(-t * (m * m - 1) / 4) for m in range(1, 100))
        pref = mp.exp(t / 4) * 2 * mp.sqrt(mp.pi) / (t ** mp.mpf("1.5"))
        k_pois = pref * (1 + 2 * mp.fsum((1 - 8 * mp.pi**2 * n * n / t) * mp.exp(-4 * mp.pi**2 * n * n / t) for n in range(1, 25)))
        assert abs(k_char - k_pois) / k_char < mp.mpf("1e-45")

    # Cross-check Manton integrals c0^M, c1^M against direct midpoint quadrature at beta = 4.0 (Row 5)
    beta = 4.0
    N = 2000
    th = (np.arange(N) + 0.5) * (np.pi / N)
    w = (2.0 / np.pi) * np.exp(-0.5 * beta * th**2) * (np.pi / N)
    c0_q = float(np.sum(w * np.sin(th) ** 2))
    c1_q = float(np.sum(w * np.sin(th) * np.sin(2.0 * th)))
    r5 = CERTS["table1"][4]
    assert r5["beta_num"] == 4 and r5["beta_den"] == 1
    assert r5["f_m0_lo_1e12"] / SCALE - 1e-10 <= math.log(c0_q) <= r5["f_m0_hi_1e12"] / SCALE + 1e-10
    sig_m_q = -math.log(c1_q / (2.0 * c0_q))
    assert abs(sig_m_q - r5["sig_m_lo_1e12"] / SCALE) < 1e-5

    # Verify MVT Poisson ball lower bound K_t(theta) >= pref * exp(-theta^2/t) * (1 - eta_t(delta))
    from src.python.certify_heat_kernel_manton import iv_eta_poisson_err, iv_rat
    for t_num, t_den, d_num, d_den in [(1, 10, 4, 5), (1, 20, 14, 25)]:
        t_iv = iv_rat(t_num, t_den)
        d_iv = iv_rat(d_num, d_den)
        eta = float(mp.mpf(iv_eta_poisson_err(t_iv, d_iv).b))
        t_f = t_num / t_den
        d_f = d_num / d_den
        pref_f = math.exp(t_f / 4.0) * 2.0 * math.sqrt(math.pi) / (t_f ** 1.5)
        for th_val in np.linspace(1e-5, d_f, 40):
            k_exact = sum(m * (math.sin(m * th_val) / math.sin(th_val)) * math.exp(-t_f * (m * m - 1) / 4.0) for m in range(1, 120))
            lb = pref_f * math.exp(-(th_val**2) / t_f) * (1.0 - eta)
            assert k_exact >= lb - 1e-12


def test_su2_heat_kernel_geodesic_hessian():
    """Verify exact single-plaquette Heat-Kernel Hessian bound -d^2/ds^2 ln K_t(U_p(s)) >= -4 A_2(t)/K_t^{lb}(t) sum ||X_j||_HS^2 on SU(2)^4."""
    paulis = [
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    su2_basis = [1j * s / np.sqrt(2.0) for s in paulis]  # orthonormal in <X,Y>_HS = Tr(X^dag Y)

    def K_su2_mat(U, t_f):
        tr = np.clip(0.5 * np.real(np.trace(U)), -1.0, 1.0)
        th = math.acos(tr)
        if th < 1e-7:
            return sum(m * m * math.exp(-t_f * (m * m - 1) / 4.0) for m in range(1, 30))
        return sum(m * (math.sin(m * th) / math.sin(th)) * math.exp(-t_f * (m * m - 1) / 4.0) for m in range(1, 30))

    t_f = 5.5
    klb = 1.0 - sum(m * m * math.exp(-t_f * (m * m - 1) / 4.0) for m in range(2, 30))
    a2 = sum((m * m * (m * m - 1) / 6.0) * math.exp(-t_f * (m * m - 1) / 4.0) for m in range(2, 30))
    bound_coeff = 4.0 * a2 / klb

    rng = np.random.default_rng(30)
    eps = 1e-5
    for _ in range(30):
        Us = [expm(sum(rng.normal(scale=0.9) * E for E in su2_basis)) for _ in range(4)]
        Xs = [sum(rng.normal(scale=0.5) * E for E in su2_basis) for _ in range(4)]

        def V_plaq(s: float) -> float:
            U1 = expm(s * Xs[0]) @ Us[0]
            U2 = expm(s * Xs[1]) @ Us[1]
            U3 = expm(s * Xs[2]) @ Us[2]
            U4 = expm(s * Xs[3]) @ Us[3]
            return -math.log(K_su2_mat(U1 @ U2 @ U3.conj().T @ U4.conj().T, t_f))

        d2 = (V_plaq(eps) - 2.0 * V_plaq(0.0) + V_plaq(-eps)) / (eps**2)
        norm2 = sum(float(np.real(np.trace(X.conj().T @ X))) for X in Xs)
        assert d2 >= -bound_coeff * norm2 - 1e-5


def test_independent_80digit_crosscheck():
    """Independent 80-digit mpmath check across Tables 1, 2, 3A, 3B."""
    mp.mp.dps = 80
    for r in CERTS["table1"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        t = 2 / b
        k0 = mp.fsum(m * m * mp.exp(-t * (m * m - 1) / 4) for m in range(1, 180))
        f_hk0 = -mp.log(k0)
        assert mp.mpf(r["f_hk0_lo_1e12"]) / SCALE <= f_hk0 <= mp.mpf(r["f_hk0_hi_1e12"]) / SCALE
        c0_w = mp.exp(-b) * (mp.besseli(0, b) - mp.besseli(2, b))
        assert mp.log(c0_w) <= mp.mpf(r["f_w0_hi_1e12"]) / SCALE + mp.mpf("1e-12")

    for r in CERTS["table2"]:
        t = mp.mpf(r["t_num"]) / mp.mpf(r["t_den"])
        pref = mp.exp(t / 2) * 2 * mp.sqrt(mp.pi) / ((2 * t) ** mp.mpf("1.5"))
        k2t = pref * (1 + 2 * mp.fsum((1 - 4 * mp.pi**2 * n * n / t) * mp.exp(-2 * mp.pi**2 * n * n / t) for n in range(1, 20)))
        f_ub = mp.log(k2t) if r["d"] == 3 else 3 * mp.log(k2t)
        assert f_ub <= mp.mpf(r["f_ub_1e12"]) / SCALE

    for r in CERTS["table3_be"]:
        t = mp.mpf(r["t_num"]) / mp.mpf(r["t_den"])
        klb = 1 - mp.fsum(m * m * mp.exp(-t * (m * m - 1) / 4) for m in range(2, 60))
        a2 = mp.fsum((m * m * (m * m - 1) / 6) * mp.exp(-t * (m * m - 1) / 4) for m in range(2, 60))
        kap = 1 - 8 * (r["d"] - 1) * a2 / klb
        assert mp.mpf(r["kap_lo_1e12"]) / SCALE <= kap


def test_json_lean_latex_parity():
    """Verify exact JSON/Lean/LaTeX parity across all 24 certified benchmarks."""
    lean_txt = (ROOT / "src" / "lean" / "HeatKernelMantonCerts.lean").read_text(encoding="utf-8")
    tex_path = ROOT / "paper" / "main.tex"
    assert len(CERTS["table1"]) == 8
    assert len(CERTS["table2"]) == 8
    assert len(CERTS["table3_conf"]) == 4
    assert len(CERTS["table3_be"]) == 4

    for r in CERTS["table1"]:
        assert str(r["f_m0_lo_1e12"]) in lean_txt
        assert str(r["f_hk0_lo_1e12"]) in lean_txt
    for r in CERTS["table2"]:
        assert str(r["f_lo_1e12"]) in lean_txt
        assert str(r["f_ub_1e12"]) in lean_txt
    for r in CERTS["table3_conf"]:
        assert str(r["sig_lo_1e12"]) in lean_txt
    for r in CERTS["table3_be"]:
        assert str(r["kap_lo_1e12"]) in lean_txt

    if tex_path.exists():
        tex_txt = tex_path.read_text(encoding="utf-8")

        def fmt6_lo(n: int) -> str:
            q = n // 10**6
            s = "-" if q < 0 else ""
            aq = abs(q)
            return f"{s}{aq // 10**6}.{aq % 10**6:06d}"

        def fmt6_hi(n: int) -> str:
            q = -((-n) // 10**6)
            s = "-" if q < 0 else ""
            aq = abs(q)
            return f"{s}{aq // 10**6}.{aq % 10**6:06d}"

        for r in CERTS["table1"]:
            assert fmt6_lo(r["f_m0_lo_1e12"]) in tex_txt
            assert fmt6_lo(r["sig_m_lo_1e12"]) in tex_txt
        for r in CERTS["table2"]:
            assert fmt6_lo(r["f_lo_1e12"]) in tex_txt
            assert fmt6_hi(r["f_ub_1e12"]) in tex_txt
        for r in CERTS["table3_conf"]:
            assert fmt6_lo(r["sig_lo_1e12"]) in tex_txt
        for r in CERTS["table3_be"]:
            assert fmt6_lo(r["kap_lo_1e12"]) in tex_txt
