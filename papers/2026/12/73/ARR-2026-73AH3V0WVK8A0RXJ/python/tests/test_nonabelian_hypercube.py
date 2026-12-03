import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
for candidate in (ROOT / "scripts", ROOT):
    if (candidate / "verify_nonabelian_hypercube.py").exists():
        if str(candidate) not in sys.path:
            sys.path.insert(0, str(candidate))
        break

import verify_nonabelian_hypercube as v  # noqa: E402


def test_zero_float_ast_clean():
    assert v.check_zero_float_ast() == "ZERO_FLOAT_AST_CLEAN"


def test_theorem1_nonab_master_and_ym():
    v.verify_theorem1_nonab_master_and_ym()


def test_theorem2_sos_floor_and_cocycle():
    v.verify_theorem2_sos_floor_and_cocycle()


def test_theorem3_z2_uniqueness_and_u1_coboundary():
    v.verify_theorem3_z2_uniqueness_and_u1_coboundary()


def test_theorem4_clifford_separation_and_global_cube():
    v.verify_theorem4_clifford_separation_and_global_cube()
