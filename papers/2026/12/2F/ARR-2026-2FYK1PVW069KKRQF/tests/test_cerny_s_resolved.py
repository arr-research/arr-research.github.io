from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_cerny_s_resolved as mod  # noqa: E402


def test_ast_audit_strict_zero_float() -> None:
    assert mod.ast_audit(Path(mod.__file__).resolve()) == (0, 0, 0)


def test_s5_perfect_square_sos_and_double_peak() -> None:
    for den in range(5, 41):
        for num in range(0, den // 5 + 1):
            b = Fraction(num, den)
            lhs = Fraction(1, 50) - mod.psi_s(5, b)
            rhs = (1 - 5 * b) * ((1 - 10 * b) ** 2) / 50
            assert lhs == rhs
            assert lhs >= 0
    assert mod.psi_s(5, Fraction(1, 10)) == Fraction(1, 50)
    assert mod.psi_s(5, Fraction(1, 5)) == Fraction(1, 50)
    assert mod.psi_s(5, Fraction(1, 6)) == Fraction(1, 54)


def test_universal_s_ge_6_overtaking_and_non_square_discriminant() -> None:
    for s in range(6, 200):
        D = (s - 1) * (s - 4)
        assert (s - 3) ** 2 < D < (s - 2) ** 2
        assert mod.psi_s(s, Fraction(1, 3 * (s - 1))) > Fraction(1, 2 * s * s)


def test_full_verification_report_and_automata() -> None:
    report = mod.run_all_checks()
    assert report["overall"] == "ALL_PASS"
    rep_path = Path(__file__).resolve().parents[1] / "data" / "verification_report.json"
    saved = json.loads(rep_path.read_text(encoding="utf-8"))
    assert saved["automaton_audits"]["A_rad"]["reset_threshold"] == 2
    assert saved["automaton_audits"]["A_fp"]["local_group_order"] == 4
    assert saved["automaton_audits"]["A_bal"]["monolith"] == [[0, 1, 2, 3], [4, 5, 6, 7]]
