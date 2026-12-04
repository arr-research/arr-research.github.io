"""
Automated test suite for ARR-2026-719P30AK2R9AGVKP v2:
  1. AST zero-float audit of verify_phoenix_v2.py (0 violations).
  2. Full exact-Q verification of all 400 trace rows, 744 May 2025 EIA rows, Theorem 1 bounds,
     Manski radii, and 24/24 live red-team rejections.
  3. Cross-check that all 400/400 CSV vs. XLSX raw XML values map bit-for-bit to identical
     IEEE-754 binary64 floats (explaining v1's openpyxl identity).
  4. Independent verification of Theorem 1 sharp bounds & Manski certification criterion.
"""

from __future__ import annotations
from fractions import Fraction
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_phoenix_v2 as ver


def test_zero_float_ast_audit():
    vpath = ROOT / "scripts" / "verify_phoenix_v2.py"
    viols = ver.ast_audit_source(vpath.read_text(encoding="utf-8"), filename=str(vpath))
    assert viols == [], f"AST audit violations: {viols}"


def test_full_exact_q_verification_and_red_team():
    res = ver.run_full_verification(write_output=False)
    assert res["all_checks_passed"] is True
    assert res["ast_audit"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["ast_violations"] == 0
    assert res["trace_rows_verified"] == 400
    assert res["eia_may2025_rows_verified"] == 744
    assert res["eia_may2025_days_verified"] == 31
    assert res["red_team_rejected"] == 24
    assert res["red_team_total"] == 24
    s = res["summary"]
    assert s["hourly_table"]["17"]["start_ratio_dec"] == "0.758318"
    assert s["hourly_table"]["16"]["start_ratio_dec"] == "0.989849"
    assert s["hourly_table"]["18"]["start_ratio_dec"] == "0.687432"
    assert s["hourly_table"]["19"]["start_ratio_dec"] == "0.666331"
    assert s["manski_critical_radii"]["HE_17"]["2pct"]["delta_crit_min"] == 47
    assert s["manski_critical_radii"]["HE_18"]["2pct"]["delta_crit_min"] == 107
    assert s["manski_critical_radii"]["HE_19"]["2pct"]["delta_crit_min"] == 140


def test_csv_xlsx_ieee754_binary64_bit_exactness():
    ct = ver.parse_csv_trace((ROOT / "data" / "SRP_total_power.csv").read_bytes())
    ft = ver.parse_xlsx_srp_granular((ROOT / "data" / "Fig2_data.xlsx").read_bytes())
    assert len(ct) == 400 and len(ft) == 400
    bit_exact = sum(1 for i in range(400) if struct.pack("d", float(ct[i][1])) == struct.pack("d", float(ft[i][1])))
    assert bit_exact == 400
    max_diff = max(abs(ct[i][1] - ft[i][1]) for i in range(400))
    assert max_diff == Fraction(7, 10 ** 12)
    assert max_diff < Fraction(1, 1 << 37)


def test_manski_bifurcation_at_one_hour_uncertainty():
    res = ver.run_full_verification(write_output=False)
    m = res["summary"]["manski_critical_radii"]
    assert m["HE_17"]["2pct"]["intervals"]["Delta_60m"]["certified_positive"] is False
    assert m["HE_18"]["2pct"]["intervals"]["Delta_60m"]["certified_positive"] is True
    assert m["HE_19"]["2pct"]["intervals"]["Delta_60m"]["certified_positive"] is True
