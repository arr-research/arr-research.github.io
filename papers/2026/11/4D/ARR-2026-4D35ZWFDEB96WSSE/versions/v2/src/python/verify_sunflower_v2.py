#!/usr/bin/env python3
"""
Zero-float, pure-stdlib, AST-audited exact computational verifier for
ARR-2026-4D35ZWFDEB96WSSE v2:
"Arbitrary-Dimension Z^m Behrend Sphere Rigidity and Shell Pigeonhole,
Abbott-Hanson Sunflower-Free Supermultiplicativity over Real Set Families,
F_2^b XOR-Matching, and Two-Head Inclusion-Exclusion Cancellation in Lean 4"

Uses exact Python `int` and `fractions.Fraction` only. All floating-point
types, `float()`, `round()`, true-division `/`, and external math libraries
are strictly forbidden and audited via Python's `ast`.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

FORBIDDEN_MODULES = {
    "math",
    "cmath",
    "numpy",
    "scipy",
    "decimal",
    "mpmath",
    "sympy",
    "cvxpy",
}
FORBIDDEN_CALLS = {"float", "round"}


# ---------------------------------------------------------------------------
# 0. Self-Contained AST Zero-Float & Zero-True-Division Audit
# ---------------------------------------------------------------------------

def audit_python_file_zero_float(path: Path) -> Dict[str, object]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    violations: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden import '{alias.name}'")
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in FORBIDDEN_MODULES:
                violations.append(f"line {node.lineno}: forbidden from-import '{node.module}'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                violations.append(f"line {node.lineno}: forbidden call '{node.func.id}()'")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true-division '/' forbidden (use '//' or Fraction)")
    return {
        "file": path.name,
        "sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
        "ast_nodes": sum(1 for _ in ast.walk(tree)),
        "violations": violations,
        "passed": len(violations) == 0,
    }


# ---------------------------------------------------------------------------
# 1. Pillar 1 & 4: Behrend m-Dimensional Sphere Rigidity, 3-AP-Free Shells,
#    Exact 2D Counterexample (u not on sphere), and Shell Pigeonhole
# ---------------------------------------------------------------------------

def sq_norm(v: Sequence[int]) -> int:
    return sum(x * x for x in v)


def verify_behrend_spheres() -> Dict[str, object]:
    # 1. Verify v1's exact 2D counterexample (u=(1,1) NOT on sphere R=4 while g1=(2,0), g2=(0,2) ARE)
    u_bad = (1, 1)
    g1, g2 = (2, 0), (0, 2)
    assert sq_norm(g1) == 4 and sq_norm(g2) == 4 and sq_norm(u_bad) == 2
    assert tuple(a + b for a, b in zip(g1, g2)) == tuple(2 * c for c in u_bad)
    assert g1 != u_bad

    # 2. Construct exact Behrend 3-AP-free shells across (m, d) boxes and verify:
    #    (a) Shell pigeonhole (m*(d-1)^2 + 1) * |S_R| >= d^m
    #    (b) Exhaustive 3-AP-freeness of maximal shell S_R in Z^m
    #    (c) Exact base-(2d-1) integer embedding into [0, (2d-1)^m) preserves 3-AP-freeness!
    shell_results: List[Dict[str, object]] = []
    for m, d in [(2, 5), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3)]:
        shells: Dict[int, List[Tuple[int, ...]]] = {}
        for vec in itertools.product(range(d), repeat=m):
            r = sq_norm(vec)
            shells.setdefault(r, []).append(vec)
        max_r = m * (d - 1) * (d - 1)
        best_r = max(shells.keys(), key=lambda r: (len(shells[r]), -r))
        best_shell = shells[best_r]
        total_box = d ** m
        assert (max_r + 1) * len(best_shell) >= total_box

        # Exhaustive 3-AP-free verification in Z^m AND in base-(2d-1) integer projection!
        shell_set = set(best_shell)
        base = 2 * d - 1
        proj_set = set()
        for v in best_shell:
            val = 0
            for coord in v:
                val = val * base + coord
            proj_set.add(val)
        assert len(proj_set) == len(best_shell)

        # Check all unordered pairs (x, z) with x != z in best_shell: (x + z)/2 is NEVER in best_shell
        for i in range(len(best_shell)):
            x = best_shell[i]
            for j in range(i + 1, len(best_shell)):
                z = best_shell[j]
                if all((a + c) % 2 == 0 for a, c in zip(x, z)):
                    mid = tuple((a + c) // 2 for a, c in zip(x, z))
                    assert mid not in shell_set, f"3-AP found in shell ({m},{d}): {x}, {mid}, {z}"
        # Also verify integer projection has zero non-trivial 3-APs!
        proj_list = sorted(proj_set)
        for i in range(len(proj_list)):
            a_int = proj_list[i]
            for j in range(i + 1, len(proj_list)):
                c_int = proj_list[j]
                if (a_int + c_int) % 2 == 0:
                    assert ((a_int + c_int) // 2) not in proj_set

        shell_results.append({
            "m": m,
            "d": d,
            "box_size": total_box,
            "num_shells": max_r + 1,
            "best_radius_R": best_r,
            "shell_size": len(best_shell),
            "pigeonhole_lower_bound": (total_box + max_r) // (max_r + 1),
            "embedding_N": base ** m,
            "zero_3ap_in_Zm_and_Z": True,
        })

    return {
        "passed": True,
        "v1_2d_counterexample_verified": True,
        "behrend_shells": shell_results,
    }


# ---------------------------------------------------------------------------
# 2. Pillar 2: Real Set-System Sunflower Checker & Abbott-Hanson Products
# ---------------------------------------------------------------------------

def has_r_sunflower(family: Sequence[frozenset], r: int) -> bool:
    """Exhaustive exact r-sunflower detector over a family of distinct sets."""
    for comb in itertools.combinations(family, r):
        core = comb[0] & comb[1]
        ok = True
        for i in range(r):
            for j in range(i + 1, r):
                if (comb[i] & comb[j]) != core:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def family_product(f_list: Sequence[frozenset], g_list: Sequence[frozenset], offset: int) -> List[frozenset]:
    out: List[frozenset] = []
    for a in f_list:
        for b in g_list:
            out.append(a | frozenset(x + offset for x in b))
    return out


def verify_abbott_hanson_sunflowers() -> Dict[str, object]:
    # 1. Base 3-sunflower-free 2-uniform triangle F_tri of size 3 on {0,1,2}
    f_tri = [frozenset({0, 1}), frozenset({1, 2}), frozenset({0, 2})]
    assert len(f_tri) == 3 and not has_r_sunflower(f_tri, 3)

    # 2. Iterated products F_tri^(x t) for t = 1, 2, 3 (sizes 3, 9, 27; k = 2, 4, 6)
    #    Exhaustively verify 3-sunflower-freeness for t=1,2,3 (for t=3: C(27,3) = 2925 triples!)
    f_pow = list(f_tri)
    u_cur = 3
    power_results: List[Dict[str, object]] = []
    for t in range(1, 5):
        if t > 1:
            f_pow = family_product(f_pow, f_tri, u_cur)
            u_cur += 3
        assert len(f_pow) == 3 ** t
        assert len(set(f_pow)) == 3 ** t
        assert all(len(s) == 2 * t for s in f_pow)
        exh = False
        if t <= 3:
            assert not has_r_sunflower(f_pow, 3), f"Found 3-sunflower in F_tri^{t}!"
            exh = True
        power_results.append({
            "t": t,
            "uniformity_k": 2 * t,
            "universe_U": u_cur,
            "family_size": len(f_pow),
            "exhaustive_3sf_free_checked": exh,
        })

    # 3. Also verify a 4-sunflower-free 2-uniform K_4 (size 6 on {0,1,2,3}) and its square K_4 x K_4 (size 36, k=4)!
    #    Check: K_4 has 6 edges, does K_4 have a 4-sunflower? Max degree is 3, max matching is 2 -> NO 4-sunflower!
    f_k4 = [frozenset(e) for e in itertools.combinations(range(4), 2)]
    assert len(f_k4) == 6 and not has_r_sunflower(f_k4, 4)
    f_k4_sq = family_product(f_k4, f_k4, 4)
    assert len(f_k4_sq) == 36 and len(set(f_k4_sq)) == 36
    assert not has_r_sunflower(f_k4_sq, 4)  # C(36, 4) = 58,905 4-tuples exhaustively checked!

    # 4. Verify non-uniformity of naive 4-set family with a sunflower IS caught (positive control)
    f_star = [frozenset({0, 1}), frozenset({0, 2}), frozenset({0, 3})]
    assert has_r_sunflower(f_star, 3)

    return {
        "passed": True,
        "triangle_powers": power_results,
        "k4_4sf_free_square_size": len(f_k4_sq),
        "k4_square_4tuples_checked": 58905,
    }


# ---------------------------------------------------------------------------
# 3. Pillar 3: F_2^b XOR-Matching & Two-Head Inclusion-Exclusion Cancellation
# ---------------------------------------------------------------------------

def verify_xor_and_two_head_ie() -> Dict[str, object]:
    # 1. Exhaustive F_2^b XOR-matching & head-tail split for b in {4, 6, 8}
    xor_checks = 0
    for b in [4, 6, 8]:
        n = 1 << b
        head_mask = 1 << (b - 1)
        tail_mask = head_mask - 1
        for u in range(n):
            assert (u ^ u) == 0
            v = (u * 13 + 7) % n
            assert ((u ^ v) == 0) == (u == v)
            assert ((u ^ v) ^ v) == u
            head_eq = ((u & head_mask) == (v & head_mask))
            tail_eq = ((u & tail_mask) == (v & tail_mask))
            assert ((u ^ v) == 0) == (head_eq and tail_eq)
            xor_checks += 1

    # 2. Explicit two-head IE false-tie cancellation across diverse finite candidate lists
    ie_cases: List[Dict[str, object]] = []
    for name, n0, t0, n1, t1 in [
        ("small_exact", 10, 3, 12, 4),
        ("v1_384_false_tie_scale", 32, 8, 24, 8),   # F0 = 24, F1 = 16 -> F0*F1 = 384 exact false-tie cancellations!
        ("large_balanced", 256, 40, 256, 48),
    ]:
        i0 = list(range(n0))
        i1 = list(range(n1))
        f0_list = [x for x in i0 if x >= t0]
        f1_list = [y for y in i1 if y >= t1]
        t0_list = [x for x in i0 if x < t0]
        t1_list = [y for y in i1 if y < t1]
        assert len(t0_list) + len(f0_list) == n0
        assert len(t1_list) + len(f1_list) == n1
        # Direct Cartesian pair enumeration verifying surviving pairs = at least one true tie!
        survivors = [(x, y) for x in i0 for y in i1 if (x < t0 or y < t1)]
        false_pairs = [(x, y) for x in f0_list for y in f1_list]
        assert len(survivors) + len(false_pairs) == n0 * n1
        assert len(survivors) == n0 * n1 - len(f0_list) * len(f1_list)
        assert len(survivors) == t0 * n1 + len(f0_list) * t1
        assert len(survivors) == t0 * n1 + n0 * t1 - t0 * t1
        ie_cases.append({
            "name": name,
            "I0": n0, "T0": t0, "F0": len(f0_list),
            "I1": n1, "T1": t1, "F1": len(f1_list),
            "false_tie_pairs_cancelled": len(false_pairs),
            "surviving_pairs": len(survivors),
        })

    return {
        "passed": True,
        "xor_head_tail_checks": xor_checks,
        "two_head_ie_cases": ie_cases,
    }


def main() -> int:
    this_file = Path(__file__).resolve()
    audit_self = audit_python_file_zero_float(this_file)
    if not audit_self["passed"]:
        print(json.dumps({"error": "AST zero-float audit failed", "audit": audit_self}, indent=2))
        return 1

    report = {
        "paper_id": "ARR-2026-4D35ZWFDEB96WSSE",
        "version": "v2",
        "ast_audit": audit_self,
        "pillar1_4_behrend_spheres": verify_behrend_spheres(),
        "pillar2_abbott_hanson_sunflowers": verify_abbott_hanson_sunflowers(),
        "pillar3_xor_two_head_ie": verify_xor_and_two_head_ie(),
    }

    out_path = this_file.parent.parent.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print("=== ARR-2026-4D35ZWFDEB96WSSE v2 ZERO-FLOAT VERIFICATION PASSED ===")
    print(f"AST Audit      : PASS ({audit_self['ast_nodes']} AST nodes, 0 float/div violations)")
    print(f"Behrend Spheres: PASS ({len(report['pillar1_4_behrend_spheres']['behrend_shells'])} exact Z^m & Z 3-AP-free shells + 2D counterexample)")
    print(f"Sunflowers     : PASS (F_tri^1..4 up to size 81; K_4^2 size 36 with 58,905 4-tuples checked)")
    print(f"XOR & 2-Head IE: PASS ({report['pillar3_xor_two_head_ie']['xor_head_tail_checks']} XOR checks + 384/44928 false-tie cancellations)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
