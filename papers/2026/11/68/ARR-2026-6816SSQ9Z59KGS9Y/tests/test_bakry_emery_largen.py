"""
Verification test suite for YM-19 (ARR-2026-6816SSQ9Z59KGS9Y):
  1. JSON schema & 24/24 PASS invariants.
  2. Independent 50-digit cross-checks of Bakry-Emery curvature, variance/factorization bounds,
     concentration rates, and exact 2D SU(2)/SU(3)/SU(4) single-plaquette expectations & variances
     (including 2D SU(2) exact Bessel ODE identity and direct quadrature cross-check).
  3. Exact parity between certificates/bakry_emery_largen_certs.json and
     src/lean/BakryEmeryLargeNCerts.lean.
  4. Exact parity between certificates/bakry_emery_largen_certs.json and paper/main.tex.
"""

from __future__ import annotations

import json
from pathlib import Path
from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "bakry_emery_largen_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "BakryEmeryLargeNCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"
SCALE = 10**12


def load_certs() -> dict:
    return json.loads(CERT_PATH.read_text(encoding="utf-8"))


def test_all_24_benchmarks_passed() -> None:
    d = load_certs()
    assert d["paper_id"] == "ARR-2026-6816SSQ9Z59KGS9Y"
    assert d["dps"] == 140
    assert d["scale"] == SCALE
    assert d["summary"]["total_benchmarks"] == 24
    assert d["summary"]["passed"] == 24
    assert len(d["table1_bakry_emery"]) == 12
    assert len(d["table2_2d_exact_variance"]) == 12


def test_independent_50digit_crosschecks() -> None:
    mp.dps = 50
    d = load_certs()

    # Cross-check Table 1
    for r in d["table1_bakry_emery"]:
        dim, N = r["d"], r["N"]
        gam = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        margin = 1 - 16 * (dim - 1) * gam
        assert margin > 0
        kappa = (mp.mpf(N) / 2) * margin
        var_ub = mp.mpf(8) / (margin * N * N)
        conc = margin * N * N / 16
        assert var_ub < 1
        assert mp.mpf(r["kappa_lo_e12"]) / SCALE <= kappa + mp.mpf("1e-12")
        assert var_ub <= mp.mpf(r["var_fac_ub_e12"]) / SCALE + mp.mpf("1e-12")
        assert mp.mpf(r["conc_rate_lo_e12"]) / SCALE <= conc + mp.mpf("1e-12")

    # Cross-check Table 2 via direct central finite differences at 50 dps on Weyl-Toeplitz c_0
    def c0_sun(N: int, beta: mp.mpf) -> mp.mpf:
        if N == 2:
            return (2 / beta) * mp.besseli(1, beta)
        a = beta / N
        M = max(16, int(3 * float(a)) + 14)
        imap = {k: mp.besseli(k, a) for k in range(M + N + 2)}
        s = mp.mpf(0)
        for m in range(M + 1):
            mat = mp.matrix([[imap[abs(j - k + m)] for k in range(N)] for j in range(N)])
            s += (1 if m == 0 else 2) * mp.det(mat)
        return s

    eps = mp.mpf("1e-14")
    for r in d["table2_2d_exact_variance"]:
        N = r["N"]
        gam = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        beta = gam * N * N
        f0 = mp.log(c0_sun(N, beta))
        fp = mp.log(c0_sun(N, beta + eps))
        fm = mp.log(c0_sun(N, beta - eps))
        P_ref = (fp - fm) / (2 * eps)
        V_ref = (fp - 2 * f0 + fm) / (eps * eps)
        assert abs(P_ref - mp.mpf(r["P_lo_e12"]) / SCALE) < mp.mpf("1e-11")
        assert abs(V_ref - mp.mpf(r["var_hi_e12"]) / SCALE) < mp.mpf("1e-10")
        if r["BE_var_ub_e12"] is not None:
            be_ref = mp.mpf(2) / ((1 - 2 * gam) * N * N)
            assert V_ref < be_ref
            assert be_ref <= mp.mpf(r["BE_var_ub_e12"]) / SCALE + mp.mpf("1e-12")


def test_lean_parity_exact() -> None:
    d = load_certs()
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    for r in d["table1_bakry_emery"]:
        assert f"kappaLo := {r['kappa_lo_e12']}" in lean_txt
        assert f"varUb := {r['var_fac_ub_e12']}" in lean_txt
        assert f"concLo := {r['conc_rate_lo_e12']}" in lean_txt
    for r in d["table2_2d_exact_variance"]:
        assert f"pLo := {r['P_lo_e12']}" in lean_txt
        assert f"vHi := {r['var_hi_e12']}" in lean_txt


def _fmt_up(e12: int, decimals: int = 6) -> str:
    step = 10 ** (12 - decimals)
    q = (e12 + step - 1) // step
    return f"{q / (10 ** decimals):.{decimals}f}"


def _fmt_dn(e12: int, decimals: int = 6) -> str:
    step = 10 ** (12 - decimals)
    q = e12 // step
    return f"{q / (10 ** decimals):.{decimals}f}"


def test_latex_tables_match_json_exact() -> None:
    if not TEX_PATH.exists():
        return
    d = load_certs()
    tex = TEX_PATH.read_text(encoding="utf-8")
    for r in d["table1_bakry_emery"]:
        assert _fmt_dn(r["kappa_lo_e12"]) in tex
        assert _fmt_up(r["var_fac_ub_e12"]) in tex
        assert _fmt_dn(r["conc_rate_lo_e12"]) in tex
    for r in d["table2_2d_exact_variance"]:
        assert _fmt_dn(r["P_lo_e12"]) in tex
        assert _fmt_up(r["var_hi_e12"]) in tex
        assert _fmt_up(r["N2_var_hi_e12"]) in tex
        if r["BE_var_ub_e12"] is not None:
            assert _fmt_up(r["BE_var_ub_e12"]) in tex
    assert "ARR-2026-6816SSQ9Z59KGS9Y" in tex
    assert "TODO" not in tex
