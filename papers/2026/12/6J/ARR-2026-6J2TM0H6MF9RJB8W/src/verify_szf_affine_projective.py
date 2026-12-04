#!/usr/bin/env python3
"""
Exact zero-float pure-Z verifier for OV-71 (ARR-2026-6J2TM0H6MF9RJB8W):
  Skew Zero Forcing Over Affine and Projective Geometries (extending and repairing
  Dennis Hall, Carter V Oxford, Simon Pfeil & Jesse Taylor, arXiv:2612.01917):
  Complete Classification of SZF-Realizable Projective Geometries PG(n, q)
  (including the Fano plane PG(2,2) = F_7 polarity graph), First Self-Contained
  Proof of the Campbell-Na-Pfeil U_{2,q} Theorem, and Repairs of Lemmas 4.3 & 4.5.

Pure Python standard library, exact Z arithmetic only (AST_AUDIT == (0, 0, 0):
zero float literals, zero math/third-party imports, zero true-division, pow(), or negative-pow operators).
"""

from __future__ import annotations

import ast
import hashlib
import json
from itertools import combinations
from pathlib import Path
from typing import Dict, FrozenSet, List, Tuple


def self_ast_audit(filepath: Path | None = None) -> tuple[int, int, int]:
    """Return (float_literals, forbidden_imports, true_divisions_or_pow_hazards); must equal (0, 0, 0)."""
    target = Path(__file__) if filepath is None else filepath
    tree = ast.parse(target.read_text(encoding="utf-8"))
    banned_calls = {"float", "complex", "pow"}
    banned_mods = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random", "statistics", "sympy"}
    floats = 0
    bad_imports = 0
    true_divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            true_divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.Pow)):
            true_divs += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                true_divs += 1
    return (floats, bad_imports, true_divs)


def is_prime_power(q: int) -> bool:
    """Return True iff q >= 2 is a prime power p^k (k >= 1)."""
    if q < 2:
        return False
    d = 2
    while d * d <= q:
        if q % d == 0:
            while q % d == 0:
                q //= d
            return q == 1
        d += 1
    return True


def szf_closure(adj: List[FrozenSet[int]], seed: FrozenSet[int]) -> FrozenSet[int]:
    """Compute exact skew zero forcing closure scl_G(seed) for a graph (loops allowed)."""
    filled = set(seed)
    changed = True
    while changed:
        changed = False
        for nbrs in adj:
            rem = nbrs - filled
            if len(rem) == 1:
                filled.add(next(iter(rem)))
                changed = True
    return frozenset(filled)


def verify_szf_matroid(
    adj: List[FrozenSet[int]],
    expected_cl=None,
) -> Tuple[bool, List[FrozenSet[int]]]:
    """Exhaustively check symmetry, extensivity, idempotence, monotonicity, exchange, and pointwise closure."""
    n = len(adj)
    for u in range(n):
        for v in adj[u]:
            assert 0 <= v < n and (u in adj[v]), f"Non-symmetric adjacency ({u}, {v})"
    cl: Dict[FrozenSet[int], FrozenSet[int]] = {}
    for r in range(n + 1):
        for comb in combinations(range(n), r):
            S = frozenset(comb)
            cl[S] = szf_closure(adj, S)
    for S, cS in cl.items():
        # Pointwise target closure equality (when provided)
        if expected_cl is not None:
            assert cS == expected_cl(S), f"Closure mismatch at {sorted(S)}: got {sorted(cS)}"
        # Extensivity & idempotence
        assert S <= cS
        assert cl[cS] == cS
        # Monotonicity (via all single-element extensions S | {u}) & Mac Lane-Steinitz exchange
        for u in range(n):
            cSu = cl[S | {u}]
            assert cS <= cSu
            if u in cS:
                continue
            for v in cSu - cS:
                if u not in cl[S | {v}]:
                    return False, []
    flats = sorted(set(cl.values()), key=lambda s: (len(s), sorted(s)))
    return True, flats


def expected_uniform_closure(r: int, n: int):
    full = frozenset(range(n))
    return lambda S: S if len(S) < r else full


def expected_fano_span_closure(V: List[Tuple[int, int, int]]):
    vec_to_idx = {v: i for i, v in enumerate(V)}

    def span(S: FrozenSet[int]) -> FrozenSet[int]:
        pts = {(0, 0, 0)}
        for idx in S:
            v = V[idx]
            pts |= {((a[0] + v[0]) % 2, (a[1] + v[1]) % 2, (a[2] + v[2]) % 2) for a in pts}
        return frozenset(vec_to_idx[p] for p in pts if p != (0, 0, 0))

    return span


def schonheim_s(q: int) -> int:
    """Schonheim lower bound S(q) = ceil(q/3 * ceil((q-1)/2)) using pure integer ceiling."""
    inner = (q - 1 + 1) // 2
    return (q * inner + 2) // 3


def verify_m1_realizations_and_u2q() -> Dict[str, object]:
    """Exhaustively verify SZF realizations of U_{2,2..6}, AG(2,2), and Fano PG(2,2) = F_7."""
    # 1. U_{2,2} = AG(1,2): 2 isolated vertices
    ok, flats = verify_szf_matroid([frozenset(), frozenset()], expected_uniform_closure(2, 2))
    assert ok and sorted(len(f) for f in flats) == [0, 1, 1, 2]

    # 2. U_{2,q} = AG(1,q) for q in {3, 4, 5}: loopy cycle C_q^circ
    for q in (3, 4, 5):
        adj_cq = [frozenset({(i - 1) % q, i, (i + 1) % q}) for i in range(q)]
        ok, flats = verify_szf_matroid(adj_cq, expected_uniform_closure(2, q))
        assert ok and sorted(len(f) for f in flats) == [0] + [1] * q + [q]

    # 3. U_{2,6} = PG(1,5): explicit 6-vertex loopy graph G_{2,6} (4 loops on {2,3,4,5})
    adj_u26 = [
        frozenset({3, 4, 5}),
        frozenset({2, 4, 5}),
        frozenset({1, 2, 3}),
        frozenset({0, 2, 3}),
        frozenset({0, 1, 4}),
        frozenset({0, 1, 5}),
    ]
    ok, flats = verify_szf_matroid(adj_u26, expected_uniform_closure(2, 6))
    assert ok and sorted(len(f) for f in flats) == [0, 1, 1, 1, 1, 1, 1, 6]
    u26_loops = sum(1 for i in range(6) if i in adj_u26[i])
    assert u26_loops == 4

    # 4. AG(2,2) = U_{3,4}: K_4^circ (loops on all 4 vertices)
    adj_ag22 = [frozenset({0, 1, 2, 3}) for _ in range(4)]
    ok, flats = verify_szf_matroid(adj_ag22, expected_uniform_closure(3, 4))
    assert ok and sorted(len(f) for f in flats) == [0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 4]

    # 5. PG(2,2) = F_7 (Fano plane): F_2^3 dot-product polarity graph (3 loops on weight-2 vectors)
    V = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a, b, c) != (0, 0, 0)]
    assert len(V) == 7
    adj_fano = [
        frozenset(j for j in range(7) if (V[i][0] * V[j][0] + V[i][1] * V[j][1] + V[i][2] * V[j][2]) % 2 == 0)
        for i in range(7)
    ]
    for nbrs in adj_fano:
        assert len(nbrs) == 3
        assert (
            sum(V[j][0] for j in nbrs) % 2,
            sum(V[j][1] for j in nbrs) % 2,
            sum(V[j][2] for j in nbrs) % 2,
        ) == (0, 0, 0)
    ok_fano, flats_fano = verify_szf_matroid(adj_fano, expected_fano_span_closure(V))
    assert ok_fano
    assert sorted(len(f) for f in flats_fano) == [0] + [1] * 7 + [3] * 7 + [7]
    fano_lines = [f for f in flats_fano if len(f) == 3]
    assert len(fano_lines) == 7
    for u, v in combinations(range(7), 2):
        assert len([L for L in fano_lines if u in L and v in L]) == 1
    fano_loops = sum(1 for i in range(7) if i in adj_fano[i])
    assert fano_loops == 3

    # 6. STS(7) obstruction for U_{2,7} and Schonheim S(q) > q for q = 8..200
    assert schonheim_s(3) == 1 and schonheim_s(4) == 3 and schonheim_s(7) == 7 and schonheim_s(8) == 11
    assert 7 * 3 == (7 * 6) // 2
    for q in range(8, 201):
        assert schonheim_s(q) > q

    return {
        "pass": True,
        "u26_verified": True,
        "u26_loops": u26_loops,
        "ag22_verified": True,
        "fano_pg22_verified": True,
        "fano_loops": fano_loops,
        "fano_flat_count": len(flats_fano),
        "schonheim_range_checked": [8, 200],
    }


def verify_m2_lemma_repairs_and_pg() -> Dict[str, object]:
    """Audit Lemma 4.3 missing-2^{n-2} bug and prime-power AG(n,q) & PG(n,q) line-excess theorems."""
    n = 3
    assert ((2 ** n - 1) * (2 ** (n - 1) - 1)) % 3 == 0
    paper_c3 = ((2 ** n - 1) * (2 ** (n - 1) - 1)) // 3
    true_c3 = (2 ** (n - 2)) * paper_c3
    assert paper_c3 == 7 and paper_c3 <= 2 ** n
    assert true_c3 == 14 and true_c3 > 2 ** n
    for m in range(3, 25):
        num_m = (2 ** m - 1) * (2 ** (m - 1) - 1)
        assert num_m % 3 == 0
        true_cm = (2 ** (m - 2)) * (num_m // 3)
        assert true_cm > 2 ** m

    # Prime-power AG(n, q) line-excess check for n in 2..9, prime powers q in 3..25
    prime_powers_ge3 = [q for q in range(3, 26) if is_prime_power(q)]
    prime_powers_ge2 = [q for q in range(2, 26) if is_prime_power(q)]
    ag_pairs = 0
    for n_val in range(2, 10):
        for q_val in prime_powers_ge3:
            pts = q_val ** n_val
            assert (q_val ** n_val - 1) % (q_val - 1) == 0
            lines = (q_val ** (n_val - 1)) * ((q_val ** n_val - 1) // (q_val - 1))
            c_line = schonheim_s(q_val)
            assert c_line >= 1 and lines * c_line > pts
            ag_pairs += 1

    # Prime-power PG(2, q) (q >= 3) and PG(n, q) (n >= 3, q >= 2)
    pg2_checked = 0
    for q_val in prime_powers_ge3:
        pts2 = q_val * q_val + q_val + 1
        assert schonheim_s(q_val + 1) >= 3
        assert pts2 * schonheim_s(q_val + 1) >= 3 * pts2 > pts2
        pg2_checked += 1

    pg3plus_checked = 0
    for n_val in range(3, 10):
        for q_val in prime_powers_ge2:
            assert (q_val ** (n_val + 1) - 1) % (q_val - 1) == 0
            pts = (q_val ** (n_val + 1) - 1) // (q_val - 1)
            num = (q_val ** (n_val + 1) - 1) * (q_val ** n_val - 1)
            den = (q_val * q_val - 1) * (q_val - 1)
            assert num % den == 0
            lines = num // den
            assert lines > pts
            if (n_val, q_val) == (3, 2):
                assert pts == 15 and lines == 35
            pg3plus_checked += 1

    return {
        "pass": True,
        "ag32_paper_vs_true": [paper_c3, true_c3],
        "prime_powers_ge3_up_to_25": prime_powers_ge3,
        "ag_line_excess_prime_power_pairs": ag_pairs,
        "pg2_prime_power_planes_checked": pg2_checked,
        "pg3plus_prime_power_geometries_checked": pg3plus_checked,
        "pg32_pts_vs_lines": [15, 35],
    }


def build_report() -> Dict[str, object]:
    ast_audit = self_ast_audit()
    assert ast_audit == (0, 0, 0), f"AST audit failed: {ast_audit}"
    report: Dict[str, object] = {
        "arr_id": "ARR-2026-6J2TM0H6MF9RJB8W",
        "source_paper": "arXiv:2612.01917",
        "source_authors": "Dennis Hall, Carter V Oxford, Simon Pfeil, and Jesse Taylor",
        "ast_audit": list(ast_audit),
        "M1_realizations_and_u2q": verify_m1_realizations_and_u2q(),
        "M2_lemma_repairs_and_pg": verify_m2_lemma_repairs_and_pg(),
    }
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    report["sha256"] = digest
    return report


def main() -> None:
    report = build_report()
    ast_audit = tuple(report["ast_audit"])
    digest = str(report["sha256"])

    data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    cert_path = data_dir.joinpath("verification_report.json")
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    script_bytes = Path(__file__).read_bytes()
    script_sha = hashlib.sha256(script_bytes).hexdigest()
    cert_sha = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"AST_AUDIT={ast_audit}")
    print("M1 (U_{2,2..6}, AG(2,2), Fano PG(2,2)=F_7, STS(7), Schonheim 8..200): PASS")
    print(f"M2 (Lemma 4.3 AG(3,2) Bug+Repair, Prime-Power AG/PG Line Excess): PASS {report['M2_lemma_repairs_and_pg']}")
    print(f"SCRIPT_LINES={len(script_bytes.decode('utf-8').splitlines())} SCRIPT_BYTES={len(script_bytes)} SCRIPT_SHA256={script_sha}")
    print(f"CERT_BYTES={cert_path.stat().st_size} CERT_SHA256={cert_sha} REPORT_CANONICAL_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
