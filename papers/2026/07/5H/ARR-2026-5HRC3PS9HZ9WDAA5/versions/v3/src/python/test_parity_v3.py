from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_parity_v3 as vp


def test_zero_float_ast_clean():
    src = (ROOT / "scripts" / "verify_parity_v3.py").read_text(encoding="utf-8")
    clean, viols = vp.ast_zero_float_audit(src)
    assert clean, f"AST violations: {viols}"


def test_24_red_team_rejections():
    rt = vp.run_24_red_team_attacks()
    assert rt["total_attacks"] == 24
    assert rt["rejected"] == 24


def test_deterministic_manifest_reproduction():
    saved = json.loads((ROOT / "results" / "parity_v3_verification.json").read_text(encoding="utf-8"))
    fresh = vp.run_all_verifications(write_json=False)
    assert fresh["master_sha256"] == saved["master_sha256"]
    assert fresh == saved


def test_lean_artifacts_present_and_clean():
    import re
    lean_src = (ROOT / "lean" / "ParityEntropyCodeV3.lean").read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", lean_src, flags=re.S)
    code_only = re.sub(r"--.*", "", code_only)
    for forbidden in ("sorry", "axiom ", "native_decide", "admit"):
        assert forbidden not in code_only, f"Forbidden token {forbidden!r} in Lean code"
    audit_src = (ROOT / "lean" / "AuditAxioms.lean").read_text(encoding="utf-8")
    assert audit_src.count("#print axioms") == 15
