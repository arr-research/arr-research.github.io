import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_nontracial_collapse as v


def test_zero_float_ast_clean():
    assert v.check_ast_zero_float(ROOT / "scripts" / "verify_nontracial_collapse.py")


def test_theorem1_nontracial_collapse():
    v.verify_theorem1_nontracial_collapse()


def test_theorem2_biased_complete_and_k2():
    v.verify_theorem2_biased_complete_and_k2()


def test_theorem3_quantum_replacer():
    v.verify_theorem3_quantum_replacer()


def test_theorem4_gad_complete_curvature():
    v.verify_theorem4_gad_complete_curvature()
