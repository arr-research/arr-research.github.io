from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "verify_cartan_symmetric_sync.py"
if not SCRIPT.exists():
    SCRIPT = Path(__file__).resolve().parent.parent / "verify_cartan_symmetric_sync.py"


def test_zero_float_script_executes_and_matches_certificate() -> None:
    res = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "ZERO_FLOAT_AST_CLEAN" in res.stdout
    cert_path = ROOT / "data" / "verification_certificate.json"
    if not cert_path.exists():
        cert_path = ROOT.parent / "data" / "verification_certificate.json"
    cert = json.loads(cert_path.read_text(encoding="utf-8"))
    assert cert["ast_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_audit"]["violations"] == 0
    assert cert["theorem_2_beta_grassmannian_op2"]["completeness_beta_1_2_4"] == "EXACT_SYMBOLIC_ZERO"
    assert cert["theorem_2_beta_grassmannian_op2"]["OP2_F4_Spin9_symbolic"] == "8*s1**2*(s1**2 + 3)"
    assert cert["theorem_2_beta_grassmannian_op2"]["oriented_Gr_R_plucker"]["Gr~_R(3,6)_at_24_25"] == "-8/125"
    t56 = cert["theorems_5_6_traps_su6_and_obstructions"]
    assert t56["SU6_Sp3_universal_benignness"]["matrix_check_Pf_plus1"] == "1268/225"
    assert t56["central_scalar_circulants"]["N8_s2"]["density"] == "5/8"
    assert t56["central_scalar_circulants"]["N12_s3"]["density"] == "7/12"
    assert t56["SU_d_SO_d_conformal"]["SU(3)/SO(3)"]["at_24_25"] == "-26/1125"
