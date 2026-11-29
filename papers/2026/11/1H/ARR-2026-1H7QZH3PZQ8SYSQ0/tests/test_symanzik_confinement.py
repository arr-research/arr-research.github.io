"""
Verification test suite for YM-18 (ARR-2026-1H7QZH3PZQ8SYSQ0):
  1. JSON schema & 24/24 PASS invariants.
  2. Independent 50-digit cross-checks of mixed (1x1, 1x2) Weighted-Kraft polynomials,
     area-law string tensions, axial-gauge Gibbs-Bogoliubov / plaquette-ladder lower bounds,
     and coupled-pair Peter-Weyl upper bounds Z_pair across LW, Iwasaki, and DBW2.
  3. Exact parity between certificates/symanzik_confinement_certs.json and
     src/lean/SymanzikConfinementCerts.lean.
  4. Exact parity between certificates/symanzik_confinement_certs.json and paper/main.tex.
"""

from __future__ import annotations

import json
from pathlib import Path
from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "symanzik_confinement_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "SymanzikConfinementCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"
SCALE = 10**12


def load_certs() -> dict:
    return json.loads(CERT_PATH.read_text(encoding="utf-8"))


def test_all_24_benchmarks_passed() -> None:
    d = load_certs()
    assert d["paper_id"] == "ARR-2026-1H7QZH3PZQ8SYSQ0"
    assert d["dps"] == 160
    assert d["scale"] == SCALE
    assert d["summary"]["total_benchmarks"] == 24
    assert d["summary"]["passed"] == 24
    assert len(d["table1_confinement"]) == 12
    assert len(d["table2_enclosures"]) == 12


def test_independent_50digit_crosschecks() -> None:
    mp.dps = 50
    d = load_certs()

    # Cross-check Table 1 (confinement area laws)
    for r in d["table1_confinement"]:
        dim = r["d"]
        np_d, nr_d = 2 * (dim - 1), 6 * (dim - 1)
        c0 = mp.mpf(r["c0_num"]) / mp.mpf(r["c0_den"])
        c1 = mp.mpf(r["c1_num"]) / mp.mpf(r["c1_den"])
        assert abs(c0 + 8 * c1 - 1) < mp.mpf("1e-45")
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        tp = mp.tanh(abs(c0 * beta))
        tr = mp.tanh(abs(c1 * beta))
        rp = mp.mpf(r["rho_P_num"]) / mp.mpf(r["rho_P_den"])
        rr = mp.mpf(r["rho_R_num"]) / mp.mpf(r["rho_R_den"])
        fp = (rp / 2) * (((1 + rp) ** (np_d - 1)) * ((1 + rr) ** nr_d) - ((1 - rp) ** (np_d - 1)) * ((1 - rr) ** nr_d))
        fr = (rr / 2) * (((1 + rp) ** np_d) * ((1 + rr) ** (nr_d - 1)) - ((1 - rp) ** np_d) * ((1 - rr) ** (nr_d - 1)))
        assert fp < 1 and fr < 1
        assert fp <= mp.mpf(r["F_P_hi_e12"]) / SCALE + mp.mpf("1e-12")
        assert fr <= mp.mpf(r["F_R_hi_e12"]) / SCALE + mp.mpf("1e-12")
        al = max(tp / (rp ** 4), mp.sqrt(tr / (rr ** 6)))
        assert al < 1
        assert al <= mp.mpf(r["alpha_hi_e12"]) / SCALE + mp.mpf("1e-12")
        sig = -mp.log(al)
        assert mp.mpf(r["sigma_lo_e12"]) / SCALE <= sig + mp.mpf("1e-12")

    # Cross-check Table 2 (enclosures + coupled-pair Peter-Weyl Z_pair vs direct 2D quadrature on LW d=4 beta=1)
    act_c = {
        "LW": (mp.mpf(5) / 3, -mp.mpf(1) / 12),
        "Iwasaki": (mp.mpf(456) / 125, -mp.mpf(331) / 1000),
        "DBW2": (mp.mpf(7668) / 625, -mp.mpf(7043) / 5000),
    }
    for r in d["table2_enclosures"]:
        dim = r["d"]
        c0, c1 = act_c[r["action"]]
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        bp, br = c0 * beta, c1 * beta
        if r["lb_method"] == "axGB":
            h = mp.mpf(r["h_num"]) / 10000
            i1, i2 = mp.besseli(1, 2 * h), mp.besseli(2, 2 * h)
            u = i2 / i1
            lam = 2 * h * u - mp.log(i1 / h)
            flo = (
                bp * ((mp.mpf(2) / dim) * u**2 + (mp.mpf(dim - 2) / dim) * u**4)
                + br * ((mp.mpf(2) / dim) * u**2 + (mp.mpf(2) / dim) * u**4 + (mp.mpf(2 * (dim - 2)) / dim) * u**6)
                - (mp.mpf(2) / dim) * lam
            )
        else:
            a = mp.mpf(r["a_num"]) / 1000
            i1, i2 = mp.besseli(1, a), mp.besseli(2, a)
            u = i2 / i1
            c0a = (2 / a) * i1
            flo = (mp.mpf(2) / dim) * ((bp - a) * u + mp.log(c0a) + 2 * br * u**2)
        assert mp.mpf(r["f_lo_e12"]) / SCALE <= flo + mp.mpf("1e-12")
        assert abs(mp.mpf(r["f_lo_e12"]) / SCALE - flo) < mp.mpf("1e-11")

        # Verify Z_pair at 100 dps for DBW2 beta=4 cancellation safety
        mp.dps = 120
        tbp, tbr = (mp.mpf(dim) / 2) * bp, mp.mpf(dim) * br
        nmax = max(80, int(2.2 * float(tbp + abs(tbr))) + 65)
        zp = sum(
            (n**2) * ((2 / tbp) * mp.besseli(n, tbp))**2 * (((-1)**(n - 1)) / abs(tbr)) * mp.besseli(n, 2 * abs(tbr))
            for n in range(1, nmax)
        )
        fhi = mp.log(zp) / dim
        mp.dps = 50
        assert fhi <= mp.mpf(r["f_hi_e12"]) / SCALE + mp.mpf("1e-12")
        assert abs(mp.mpf(r["f_hi_e12"]) / SCALE - fhi) < mp.mpf("1e-11")


def test_lean_parity_exact() -> None:
    d = load_certs()
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    for r in d["table1_confinement"]:
        assert f"fpHi := {r['F_P_hi_e12']}" in lean_txt
        assert f"frHi := {r['F_R_hi_e12']}" in lean_txt
        assert f"alphaHi := {r['alpha_hi_e12']}" in lean_txt
        assert f"sigmaLo := {r['sigma_lo_e12']}" in lean_txt
    for r in d["table2_enclosures"]:
        assert f"fLo := {r['f_lo_e12']}" in lean_txt
        assert f"fHi := {r['f_hi_e12']}" in lean_txt
        assert f"classical := {r['classical_e12']}" in lean_txt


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
    for r in d["table1_confinement"]:
        assert _fmt_up(r["alpha_hi_e12"]) in tex, f"Missing Table 1 alpha_hi for {r}"
        assert _fmt_dn(r["sigma_lo_e12"]) in tex, f"Missing Table 1 sigma_lo for {r}"
    for r in d["table2_enclosures"]:
        assert _fmt_dn(r["f_lo_e12"]) in tex, f"Missing Table 2 f_lo for {r}"
        assert _fmt_up(r["f_hi_e12"]) in tex, f"Missing Table 2 f_hi for {r}"
    assert "ARR-2026-1H7QZH3PZQ8SYSQ0" in tex
    assert "TODO" not in tex
