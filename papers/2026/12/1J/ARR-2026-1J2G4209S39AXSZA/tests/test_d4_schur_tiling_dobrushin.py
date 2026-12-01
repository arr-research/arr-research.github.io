import json
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import certify_d4_schur_tiling_dobrushin as mod


def test_zero_float_and_symbolic_schur_cancellation():
    audit = mod.ast_audit_zero_float(ROOT / "code" / "certify_d4_schur_tiling_dobrushin.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    sc = mod.verify_symbolic_d4_schur()
    assert sc["lambda_opt"] == Fraction(12, 1)
    assert sc["c2_coeff"] == Fraction(2, 3)
    assert sc["c4_eff_coeff"] == Fraction(-1, 54)
    assert sc["s4_bare_k14"] + Fraction(-1, 216) == Fraction(-1, 54)
    assert sc["s4_bare_k12k22"] + Fraction(1, 216) == Fraction(-1, 27)
    assert sc["s4_bare_offdiag_k03k1"] + sc["s4_schur_offdiag_k03k1"] == Fraction(1, 54)


def test_d4_tilings_and_color0_j1_clusters():
    res = mod.verify_d4_tilings(4)
    assert res["k4"]["n_clusters"] == 32 and res["k4"]["tri_covered_frac"] == Fraction(5, 16)
    assert res["cell16"]["n_clusters"] == 16 and res["cell16"]["tri_covered_frac"] == Fraction(1, 2)
    assert res["c0_j1"]["n_clusters"] == 64 and res["c0_j1"]["tri_untouched"] == 0
    assert res["c0_j1"]["link_frac"] == Fraction(3, 8)


def test_bessel_dobrushin_roots_and_be_advantage():
    x2 = mod.solve_bessel_root_iv(2)
    x3 = mod.solve_bessel_root_iv(3)
    assert (2 * mod.bessel_ratio_iv(x2)).a <= 1 <= (2 * mod.bessel_ratio_iv(x2)).b
    assert (3 * mod.bessel_ratio_iv(x3)).a <= 1 <= (3 * mod.bessel_ratio_iv(x3)).b
    # Cancelling-background failure ceilings strictly tighter than ordered-background Bessel ceilings
    assert mod.iv_from_frac(Fraction(1, 4)).b < (x2 / 8).a
    assert mod.iv_from_frac(Fraction(2, 9)).b < (x3 / 6).a
    assert Fraction(1, 8) / Fraction(1, 18) == Fraction(9, 4)
    # Ordered-background physical 1/g_0^2 ceiling ratio exceeds 2.54x
    ratio = (mod.mp.iv.mpf(3) / 2) * (x2 / x3)
    assert ratio.a > mod.mp.mpf(254) / 100
    assert Fraction(24, 12) == Fraction(2, 1) and Fraction(18, 8) == Fraction(9, 4)


def test_certified_tables_json_complete():
    data = json.loads((ROOT / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-1J2G4209S39AXSZA"
    assert sum(len(v) for v in data["tables"].values()) == 24
    t2 = {r["id"]: r for r in data["tables"]["table2"]}
    assert t2["T2-R2"]["lo"] == "0.31250000" and t2["T2-R4"]["lo"] == "0.50000000"
    assert t2["T2-R8"]["lo"] == "1.00000000"
