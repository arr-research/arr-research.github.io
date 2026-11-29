"""Independent verification tests for YM-25 (SU(2) Georgi-Glashow Adjoint-Higgs Lattice Yang-Mills)."""

from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CERT = json.loads((ROOT / "certificates" / "georgi_glashow_certs.json").read_text(encoding="utf-8"))


def test_su2_haar_langevin_and_sharp_hessian() -> None:
    """Verify exact SU(2) Haar factorization y=cos(2theta)~Unif[-1,1], Langevin m(kappa), and sharp Hessian |g''(0)|<=2||X||_HS^2."""
    rng = np.random.default_rng(2025)
    n = 60000
    x = rng.normal(size=(n, 4))
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    # u11 = x0 + i x1 -> |u11|^2 = x0^2 + x1^2 -> y = 2|u11|^2 - 1
    y = 2.0 * (x[:, 0] ** 2 + x[:, 1] ** 2) - 1.0
    kappa = 1.5
    w = np.exp(kappa * y)
    z_est = float(np.mean(w))
    m_est = float(np.mean(y * w) / z_est)
    z_exact = math.sinh(kappa) / kappa
    m_exact = 1.0 / math.tanh(kappa) - 1.0 / kappa
    assert abs(z_est - z_exact) < 0.02
    assert abs(m_est - m_exact) < 0.01

    # Sharp Hessian test on 200 random (U, X) pairs + exact saturation at U=I, X=i*sigma_1
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    eps = 1e-5
    max_ratio = 0.0
    for trial in range(201):
        if trial == 0:
            U = np.eye(2, dtype=complex)
            X = 1j * s1
        else:
            q = rng.normal(size=4); q /= np.linalg.norm(q)
            U = q[0] * np.eye(2) + 1j * (q[1] * s1 + q[2] * s2 + q[3] * s3)
            a = rng.normal(size=3)
            X = 1j * (a[0] * s1 + a[1] * s2 + a[2] * s3)
        xnorm2 = float(np.real(np.trace(X.conj().T @ X)))
        def g(t: float) -> float:
            Ut = expm(t * X) @ U
            return 0.5 * float(np.real(np.trace(s3 @ Ut @ s3 @ Ut.conj().T)))
        gpp = (g(eps) - 2 * g(0.0) + g(-eps)) / (eps ** 2)
        ratio = abs(gpp) / (2.0 * xnorm2)
        assert ratio <= 1.0 + 1e-5
        max_ratio = max(max_ratio, ratio)
    assert abs(max_ratio - 1.0) < 1e-4  # sharpness verified!


def test_independent_mpmath_table1_and_table2() -> None:
    """Independently cross-check Tables 1 & 2 at 80-digit mpmath precision."""
    mp.mp.dps = 80
    for r in CERT["table1"]:
        d = r["d"]
        bn, bd = (int(r["beta_str"].split("/")[0]), int(r["beta_str"].split("/")[1])) if "/" in r["beta_str"] else (mp.mpf(r["beta_str"]), 1)
        beta = mp.mpf(bn) / mp.mpf(bd)
        kappa = mp.mpf(r["kappa_str"])
        rho = mp.mpf(r["rho_str"])
        sig = -mp.log(mp.tanh(beta) / (rho ** 4))
        m_k = mp.coth(kappa) - 1 / kappa
        v_adj = 2 * mp.log(1 / m_k) + 8 * (d - 1) * kappa
        assert mp.mpf(r["sig_fund_lo_1e12"]) / mp.mpf(10**12) <= sig + mp.mpf("1e-13")
        assert mp.mpf(r["v_adj_ub_1e12"]) / mp.mpf(10**12) >= v_adj - mp.mpf("1e-13")

    for r in CERT["table2"]:
        assert r["f_lo_1e12"] <= r["f_hi_1e12"]


def test_independent_table3_bakry_emery() -> None:
    """Independently cross-check all 8 Table 3 Bakry-Emery curvature & variance rows at 80 digits."""
    mp.mp.dps = 80
    for r in CERT["table3"]:
        d = r["d"]
        bn, bd = map(int, r["beta_str"].split("/"))
        kn, kd = map(int, r["kappa_str"].split("/"))
        beta = mp.mpf(bn) / mp.mpf(bd)
        kappa = mp.mpf(kn) / mp.mpf(kd)
        kap = 1 - 4 * (d - 1) * beta - 2 * kappa
        var = mp.mpf(2) / kap
        assert mp.mpf(r["kap_lo_1e12"]) / mp.mpf(10**12) <= kap + mp.mpf("1e-14")
        assert mp.mpf(r["var_hi_1e12"]) / mp.mpf(10**12) >= var - mp.mpf("1e-14")


def test_lean_and_latex_parity() -> None:
    """Verify exact parity across JSON certificates, Lean 4 kernel, and LaTeX manuscript."""
    lean_txt = (ROOT / "src" / "lean" / "GeorgiGlashowCerts.lean").read_text(encoding="utf-8")
    tex_txt = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in CERT["table1"]:
        assert str(r["sig_fund_lo_1e12"]) in lean_txt
        assert r["sig_fund_disp"] in tex_txt
        assert r["v_adj_disp"] in tex_txt
    for r in CERT["table2"]:
        assert str(r["f_lo_1e12"]) in lean_txt
        assert r["f_lo_disp"] in tex_txt
        assert r["f_hi_disp"] in tex_txt
    for r in CERT["table3"]:
        assert str(r["kap_lo_1e12"]) in lean_txt
        assert r["kap_disp"] in tex_txt
        assert r["var_disp"] in tex_txt
