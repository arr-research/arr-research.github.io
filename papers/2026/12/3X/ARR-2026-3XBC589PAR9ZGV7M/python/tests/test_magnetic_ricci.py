import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PARENT = HERE.parent
# Works seamlessly in BOTH GitHub layout (tests/ + scripts/) AND AIRR layout (python/tests/ + python/)!
if (PARENT / "scripts" / "verify_magnetic_ricci.py").exists():
    VERIFIER_DIR = PARENT / "scripts"
elif (PARENT / "verify_magnetic_ricci.py").exists():
    VERIFIER_DIR = PARENT
else:
    raise RuntimeError(f"Could not locate verify_magnetic_ricci.py from {HERE}")

sys.path.insert(0, str(VERIFIER_DIR))
import verify_magnetic_ricci as v


def test_zero_float_ast_clean():
    assert v.check_ast_zero_float(VERIFIER_DIR / "verify_magnetic_ricci.py")


def test_theorem1_qms_lift():
    v.verify_theorem1_qms_lift()


def test_theorem2_k3_c4():
    v.verify_theorem2_k3_c4()


def test_theorem3_qd_plaquette_formula():
    v.verify_theorem3_qd_plaquette_formula()


def test_theorem4_z2_frustration_spectra():
    v.verify_theorem4_z2_frustration_spectra()
