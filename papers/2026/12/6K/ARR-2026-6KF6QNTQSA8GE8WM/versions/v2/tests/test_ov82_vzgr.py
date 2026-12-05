import ast
import hashlib
import json
from pathlib import Path
import re
import sys

WORK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "src"))

import verify_ov82_vzgr as vzgr


def test_zero_float_ast_audit() -> None:
    src_path = WORK / "src" / "verify_ov82_vzgr.py"
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_lits = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    float_calls = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
    ]
    true_divs = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    ]
    bad_imports = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        and any(
            (alias.name if isinstance(node, ast.Import) else (node.module or "")).startswith(m)
            for m in ("math", "numpy", "scipy", "sympy", "mpmath")
            for alias in (node.names if isinstance(node, ast.Import) else [ast.alias(name="")])
        )
    ]
    assert (len(float_lits), len(float_calls), len(true_divs), len(bad_imports)) == (0, 0, 0, 0)


def test_live_matches_pinned_json_and_sha() -> None:
    pinned_path = WORK / "data" / "verification_report.json"
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live = vzgr.run_all()
    assert live == pinned
    payload = json.dumps(live, indent=2, sort_keys=True)
    sha16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    assert sha16 == "7c8089ebaedddc66"


def test_core_theorems_and_censuses() -> None:
    data = json.loads((WORK / "data" / "verification_report.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6KF6QNTQSA8GE8WM"
    assert data["version"] == 2
    assert data["parity_decoupling_and_restriction_n2_to_10_ok"] is True
    assert data["binomial_congruence_rows"]["pow2_mod2_rows_a1_to_7_ok"] is True
    assert data["binomial_congruence_rows"]["odd_prime_power_modp_rows_up_to_49_ok"] is True
    assert data["self_dual_even_deficit_3_to_19_ok"] is True
    assert data["self_dual_attains_zero_deficit"] is True
    assert data["odd_primes_zero_palindromic_ge3"] is True
    assert data["all_modp_mod2_obstructions_ok"] is True
    assert data["palindromic_odd_zero_ge5_up_to_39"] is True
    assert data["palindromic_even_zero_ge2_2_to_38"] is True
    assert data["palindromic_even_zero_ge4_6_to_38"] is True
    assert data["s3_d2_hits_up_to_400"] == []
    assert data["s4_pal_d3_exact_4r2_minus_1_match"] is True
    assert len(data["s4_pal_d3_up_to_1001"]["adjacent"]) == 14
    assert data["s4_pal_d3_up_to_1001"]["non_adjacent"] == []
    assert data["s5_pal_d4_hits_6_to_1000"] == []
    assert data["composite_mod3_3weight_family_odd_m_3_to_99_ok"] is True
    assert data["n24_witness_deficit"] == 1
    even_gammas = [(e["n"], e["gamma"]) for e in data["even_gamma_2_to_24"]]
    assert even_gammas == [
        (2, 0), (4, 0), (6, 0), (8, 1), (10, 0), (12, 0),
        (14, 2), (16, 0), (18, 0), (20, 1), (22, 0), (24, 1),
    ]
    odd_gammas = [(e["n"], e["gamma"]) for e in data["odd_gamma_3_to_23"]]
    assert odd_gammas == [
        (3, 1), (5, 1), (7, 1), (9, 1), (11, 1), (13, 1),
        (15, 3), (17, 1), (19, 1), (21, 1), (23, 1),
    ]
    pal_odd_hits = [
        (e["n"], e["palindromic_ge3_count"], e["min_support_size"])
        for e in data["palindromic_odd_3_to_39"]
        if e["palindromic_ge3_count"] > 0
    ]
    assert pal_odd_hits == [(15, 2, 4), (35, 2, 4)]


def test_palindromic_zero_deficit_on_even_n() -> None:
    """Confirm Theorem 2.2(b): on even n, non-constant palindromic functions can attain
    even deficit Delta = 0 (when M_0 != 0), e.g., S = {0, 4} on n = 4."""
    row4 = vzgr.pascal_row(4)
    mask = (1 << 0) | (1 << 4)
    assert vzgr.exact_deficit_from_mask(4, mask, row4) == 0


def test_restriction_inheritance_n15_to_n14() -> None:
    """Confirm Corollary 2.4 on the r=2 witness S = {5, 6, 9, 10} on n = 15."""
    row15 = vzgr.pascal_row(15)
    row14 = vzgr.pascal_row(14)
    s15 = [5, 6, 9, 10]
    m15 = sum(1 << k for k in s15)
    assert vzgr.exact_deficit_from_mask(15, m15, row15) == 3
    m14_0 = m15 & ((1 << 15) - 1)
    m14_1 = m15 >> 1
    assert vzgr.exact_deficit_from_mask(14, m14_0, row14) == 2
    assert vzgr.exact_deficit_from_mask(14, m14_1, row14) == 2


def test_lean_axioms_audit_complete_and_clean() -> None:
    lean_text = (WORK / "lean" / "OV82_VonZurGathenRoche.lean").read_text(encoding="utf-8")
    assert "sorry" not in re.sub(r"/-!.*?-/", "", lean_text, flags=re.S)
    assert re.search(r"^\s*axiom\s+", lean_text, flags=re.M) is None

    public_theorems = re.findall(r"^theorem\s+([A-Za-z0-9_']+)", lean_text, flags=re.M)
    assert len(public_theorems) == 39

    audit_path = WORK / "data" / "lean_axioms_audit.txt"
    audit_bytes = audit_path.read_bytes()
    assert b"\r\n" not in audit_bytes, "lean_axioms_audit.txt must use LF line endings"
    text = audit_bytes.decode("utf-8")
    assert "sorryAx" not in text
    assert "error" not in text.lower()

    allowed_axioms = {"propext", "Quot.sound", "Classical.choice"}
    audited_names = []
    for line in text.splitlines():
        m = re.fullmatch(r"'OV82\.([A-Za-z0-9_']+)' depends on axioms: \[([^\]]*)\]", line)
        assert m is not None, f"Unexpected audit line: {line!r}"
        name = m.group(1)
        axioms = {tok.strip() for tok in m.group(2).split(",") if tok.strip()}
        assert axioms <= allowed_axioms, f"Disallowed axioms for {name}: {axioms}"
        audited_names.append(name)

    assert audited_names == public_theorems


def test_lean_toolchain_pinned() -> None:
    tc = (WORK / "lean-toolchain").read_text(encoding="utf-8").strip()
    assert tc == "leanprover/lean4:v4.36.0"
