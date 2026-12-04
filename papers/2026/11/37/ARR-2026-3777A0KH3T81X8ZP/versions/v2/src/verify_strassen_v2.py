#!/usr/bin/env python3
"""Exact-Z/Q and Z[omega] verification suite for ARR-2026-3777A0KH3T81X8ZP v2.

Zero floating-point operations, zero math/numpy/scipy imports (AST 0/0/0).
Certifies:
  1. Exact-Q flattening ranks of benchmark tensors (<a,b,c>, W_3, CW_2, CW_3),
     Kronecker products, and direct sums, plus explicit superadditivity refutations
     for v1's counterexamples (<1,2,1>(+)<1,1,2> and W_3(+)<1,2,3>).
  2. Exact-Q cubic divergence family T_m = <m,1,1>(+)<1,m,1>(+)<1,1,m> (m=1..5):
     rk_j(T_m) = 2m + 1 while F_w(T_m) = 3 m^{2/3}, (2m+1)^3 - 27m^2 = (m-1)^2(8m+1).
  3. All-r S_3 wr S_r-invariant 5-tensor family a^(2r) = a_1^(2r) + a_2^(2r) in B
     for r = 1, 2, 3 (d = 2, 4, 6): exact Z[omega] group invariance, conciseness on
     all 5 single legs, and exact bipartition flattening ranks (1, 2r), (2r, 1), (2r+1, 2r+1).
  4. Exact 8-entry Z[eps] border-rank-2 witness for W_3, C_5^2 independent set of size 5,
     and 12-digit exact rational Chebyshev bracket for vartheta(C_7).
"""
from __future__ import annotations

import ast
import hashlib
import json
import pathlib
from fractions import Fraction


def ast_zero_float_audit(path: pathlib.Path) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    return {
        "file": path.name,
        "float_literals": float_lits,
        "float_calls": float_calls,
        "banned_imports": banned_imports,
        "clean": (float_lits == 0 and float_calls == 0 and banned_imports == 0),
    }


def exact_rank_q(rows: list[list[int]]) -> int:
    """Exact rank over Q via Fraction Gaussian elimination (handles sparse zero rows cleanly)."""
    nz_rows = [[Fraction(v, 1) for v in r] for r in rows if any(v != 0 for v in r)]
    if not nz_rows:
        return 0
    ncols = len(nz_rows[0])
    nrows = len(nz_rows)
    r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, nrows) if nz_rows[i][c] != 0), None)
        if piv is None:
            continue
        nz_rows[r], nz_rows[piv] = nz_rows[piv], nz_rows[r]
        inv = Fraction(1, 1) / nz_rows[r][c]
        row_r = nz_rows[r]
        for j in range(c, ncols):
            row_r[j] *= inv
        for i in range(r + 1, nrows):
            f = nz_rows[i][c]
            if f != 0:
                row_i = nz_rows[i]
                for j in range(c, ncols):
                    row_i[j] -= f * row_r[j]
        r += 1
    return r


def sparse_bipartition_rank_q(entries: dict[tuple[int, ...], int], left_legs: tuple[int, ...], right_legs: tuple[int, ...]) -> int:
    """Exact rank over Q of the bipartition flattening (left_legs | right_legs) of a sparse tensor."""
    left_keys = sorted({tuple(idx[l] for l in left_legs) for idx, val in entries.items() if val != 0})
    right_keys = sorted({tuple(idx[r] for r in right_legs) for idx, val in entries.items() if val != 0})
    if not left_keys or not right_keys:
        return 0
    li = {k: i for i, k in enumerate(left_keys)}
    ri = {k: j for j, k in enumerate(right_keys)}
    # Put smaller dimension as rows to keep elimination ultra-fast
    if len(left_keys) <= len(right_keys):
        mat = [[0] * len(right_keys) for _ in range(len(left_keys))]
        for idx, val in entries.items():
            if val != 0:
                mat[li[tuple(idx[l] for l in left_legs)]][ri[tuple(idx[r] for r in right_legs)]] += val
    else:
        mat = [[0] * len(left_keys) for _ in range(len(right_keys))]
        for idx, val in entries.items():
            if val != 0:
                mat[ri[tuple(idx[r] for r in right_legs)]][li[tuple(idx[l] for l in left_legs)]] += val
    return exact_rank_q(mat)


def flattening_ranks_3(entries: dict[tuple[int, int, int], int]) -> tuple[int, int, int]:
    return (
        sparse_bipartition_rank_q(entries, (0,), (1, 2)),
        sparse_bipartition_rank_q(entries, (1,), (0, 2)),
        sparse_bipartition_rank_q(entries, (2,), (0, 1)),
    )


def tensor_matmul(a: int, b: int, c: int) -> tuple[tuple[int, int, int], dict[tuple[int, int, int], int]]:
    entries: dict[tuple[int, int, int], int] = {}
    for i in range(a):
        for j in range(b):
            for k in range(c):
                entries[(i * b + j, j * c + k, k * a + i)] = 1
    return (a * b, b * c, c * a), entries


def tensor_w3() -> tuple[tuple[int, int, int], dict[tuple[int, int, int], int]]:
    return (2, 2, 2), {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1}


def tensor_cw(q: int) -> tuple[tuple[int, int, int], dict[tuple[int, int, int], int]]:
    entries: dict[tuple[int, int, int], int] = {}
    for i in range(1, q + 1):
        entries[(0, i, i)] = 1
        entries[(i, 0, i)] = 1
        entries[(i, i, 0)] = 1
    entries[(0, 0, q + 1)] = 1
    entries[(0, q + 1, 0)] = 1
    entries[(q + 1, 0, 0)] = 1
    return (q + 2, q + 2, q + 2), entries


def tensor_direct_sum_3(
    t1: tuple[tuple[int, int, int], dict[tuple[int, int, int], int]],
    t2: tuple[tuple[int, int, int], dict[tuple[int, int, int], int]],
) -> tuple[tuple[int, int, int], dict[tuple[int, int, int], int]]:
    (d1, d2, d3), e1 = t1
    (f1, f2, f3), e2 = t2
    out = dict(e1)
    for (i, j, k), v in e2.items():
        out[(i + d1, j + d2, k + d3)] = out.get((i + d1, j + d2, k + d3), 0) + v
    return (d1 + f1, d2 + f2, d3 + f3), out


def tensor_kron_3(
    t1: tuple[tuple[int, int, int], dict[tuple[int, int, int], int]],
    t2: tuple[tuple[int, int, int], dict[tuple[int, int, int], int]],
) -> tuple[tuple[int, int, int], dict[tuple[int, int, int], int]]:
    (d1, d2, d3), e1 = t1
    (f1, f2, f3), e2 = t2
    out: dict[tuple[int, int, int], int] = {}
    for (i1, j1, k1), v1 in e1.items():
        for (i2, j2, k2), v2 in e2.items():
            key = (i1 * f1 + i2, j1 * f2 + j2, k1 * f3 + k2)
            out[key] = out.get(key, 0) + v1 * v2
    return (d1 * f1, d2 * f2, d3 * f3), out


def build_bgood_5tensor_family(r: int) -> dict:
    """Explicit S_3 wr S_r-invariant 5-tensor family a^(2r) = a_1^(2r) + a_2^(2r) on (C^{2r})^{otimes 5}.
    Basis of C^{2r}: e_j = 2*j, f_j = 2*j + 1 for j = 0..r-1.
    u^(2r) = sum_j (e_j otimes f_j + f_j otimes e_j)
    v^(2r) = sum_j (e_j^{otimes 3} + f_j^{otimes 3})
    a_1^(2r) = u_{12} otimes v_{345}, a_2^(2r) = v_{125} otimes u_{34}, a^(2r) = a_1^(2r) + a_2^(2r).
    """
    d = 2 * r
    u_pairs = []
    for j in range(r):
        u_pairs.append((2 * j, 2 * j + 1))
        u_pairs.append((2 * j + 1, 2 * j))
    v_triples = [(x, x, x) for x in range(d)]

    a1: dict[tuple[int, int, int, int, int], int] = {}
    for i1, i2 in u_pairs:
        for i3, i4, i5 in v_triples:
            a1[(i1, i2, i3, i4, i5)] = a1.get((i1, i2, i3, i4, i5), 0) + 1

    a2: dict[tuple[int, int, int, int, int], int] = {}
    for i1, i2, i5 in v_triples:
        for i3, i4 in u_pairs:
            a2[(i1, i2, i3, i4, i5)] = a2.get((i1, i2, i3, i4, i5), 0) + 1

    a_sum: dict[tuple[int, int, int, int, int], int] = dict(a1)
    for k, v in a2.items():
        a_sum[k] = a_sum.get(k, 0) + v

    # Verify exact Z[omega] invariance under all generators of S_3 wr S_r:
    # 1) Diagonal 3-cycle g_j: e_j -> omega*e_j, f_j -> omega^2*f_j (phase mod 3 on each basis vector)
    #    Tensor is invariant iff for every nonzero index tuple (i1..i5), sum of phases mod 3 == 0!
    phase_inv_ok = True
    for tensor in (a1, a2, a_sum):
        for j in range(r):
            for idx, val in tensor.items():
                if val == 0:
                    continue
                ph = 0
                for c in idx:
                    if c == 2 * j:
                        ph += 1
                    elif c == 2 * j + 1:
                        ph += 2
                if ph % 3 != 0:
                    phase_inv_ok = False

    # 2) Pair swap s_j: e_j <-> f_j
    swap_inv_ok = True
    for tensor in (a1, a2, a_sum):
        for j in range(r):
            for idx, val in tensor.items():
                mapped = tuple((c ^ 1) if (c // 2 == j) else c for c in idx)
                if tensor.get(mapped, 0) != val:
                    swap_inv_ok = False

    # 3) Pair permutation (0 <-> j) in S_r for j = 1..r-1
    perm_inv_ok = True
    for tensor in (a1, a2, a_sum):
        for j in range(1, r):
            def swap_pair(c: int, jj: int = j) -> int:
                p, b = c // 2, c % 2
                if p == 0:
                    return 2 * jj + b
                if p == jj:
                    return b
                return c
            for idx, val in tensor.items():
                mapped = tuple(swap_pair(c) for c in idx)
                if tensor.get(mapped, 0) != val:
                    perm_inv_ok = False

    # Exact bipartition flattening ranks: b1 = (0,1)|(2,3,4) and b2 = (2,3)|(0,1,4)
    rk_a1 = (
        sparse_bipartition_rank_q(a1, (0, 1), (2, 3, 4)),
        sparse_bipartition_rank_q(a1, (2, 3), (0, 1, 4)),
    )
    rk_a2 = (
        sparse_bipartition_rank_q(a2, (0, 1), (2, 3, 4)),
        sparse_bipartition_rank_q(a2, (2, 3), (0, 1, 4)),
    )
    rk_sum = (
        sparse_bipartition_rank_q(a_sum, (0, 1), (2, 3, 4)),
        sparse_bipartition_rank_q(a_sum, (2, 3), (0, 1, 4)),
    )
    # Conciseness on all 5 single legs for a_1, a_2, a_sum
    all_legs = (0, 1, 2, 3, 4)
    concise_a1 = [sparse_bipartition_rank_q(a1, (l,), tuple(x for x in all_legs if x != l)) for l in all_legs]
    concise_a2 = [sparse_bipartition_rank_q(a2, (l,), tuple(x for x in all_legs if x != l)) for l in all_legs]
    concise_sum = [sparse_bipartition_rank_q(a_sum, (l,), tuple(x for x in all_legs if x != l)) for l in all_legs]

    return {
        "r": r,
        "d": d,
        "group_invariance_Z_omega": (phase_inv_ok and swap_inv_ok and perm_inv_ok),
        "rk_b1_b2_a1": list(rk_a1),
        "rk_b1_b2_a2": list(rk_a2),
        "rk_b1_b2_a_sum": list(rk_sum),
        "concise_single_leg_ranks_a1": concise_a1,
        "concise_single_leg_ranks_a2": concise_a2,
        "concise_single_leg_ranks_sum": concise_sum,
        "all_concise": (concise_a1 == [d] * 5 and concise_a2 == [d] * 5 and concise_sum == [d] * 5),
        "exact_rank_formula_holds": (rk_a1 == (1, d) and rk_a2 == (d, 1) and rk_sum == (d + 1, d + 1)),
    }


def verify_c7_12digit_chebyshev_and_w3() -> dict:
    def p_eval(t: Fraction) -> Fraction:
        return 8 * t ** 3 - 4 * t ** 2 - 4 * t + 1

    L = Fraction(900968867902, 10 ** 12)
    U = Fraction(900968867903, 10 ** 12)
    assert p_eval(L) < 0 < p_eval(U)
    theta_L = (7 * L) / (1 + L)
    theta_U = (7 * U) / (1 + U)
    assert theta_L < theta_U
    width = theta_U - theta_L
    assert width < Fraction(2, 10 ** 12)

    # W_3 8-entry symbolic Z[eps] polynomial expansion of (e0 + eps*e1)^{otimes 3} - e0^{otimes 3}
    # Represent vector v(eps) = [(1, 0), (0, 1)] where entry 0 is 1 + 0*eps and entry 1 is 0 + 1*eps.
    def poly_mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
        out = [0] * (len(p) + len(q) - 1)
        for a, ca in enumerate(p):
            for b, cb in enumerate(q):
                out[a + b] += ca * cb
        return tuple(out)

    v = ((1, 0), (0, 1))
    e0 = ((1,), (0,))
    eps0_w3 = {}
    eps1_w3 = {}
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1):
                prod = poly_mul(poly_mul(v[i], v[j]), v[k])
                base = poly_mul(poly_mul(e0[i], e0[j]), e0[k])
                diff = tuple(prod[d] - (base[d] if d < len(base) else 0) for d in range(len(prod)))
                eps0_w3[(i, j, k)] = diff[0]
                eps1_w3[(i, j, k)] = diff[1]
    assert all(val == 0 for val in eps0_w3.values())
    assert eps1_w3 == {
        (0, 0, 0): 0, (1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1,
        (1, 1, 0): 0, (1, 0, 1): 0, (0, 1, 1): 0, (1, 1, 1): 0,
    }

    # C_5 strong square independent set of size 5
    indep_c5_sq = [(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)]
    for idx1 in range(len(indep_c5_sq)):
        for idx2 in range(idx1 + 1, len(indep_c5_sq)):
            a1, b1 = indep_c5_sq[idx1]
            a2, b2 = indep_c5_sq[idx2]
            da = min((a1 - a2) % 5, (a2 - a1) % 5)
            db = min((b1 - b2) % 5, (b2 - b1) % 5)
            assert not (da <= 1 and db <= 1)

    return {
        "c7_cos_L": f"{L.numerator}/{L.denominator}",
        "c7_cos_U": f"{U.numerator}/{U.denominator}",
        "c7_p_L_neg": (p_eval(L) < 0),
        "c7_p_U_pos": (p_eval(U) > 0),
        "c7_theta_L": f"{theta_L.numerator}/{theta_L.denominator}",
        "c7_theta_U": f"{theta_U.numerator}/{theta_U.denominator}",
        "c7_theta_width_lt_2e_minus12": (width < Fraction(2, 10 ** 12)),
        "w3_8entry_z_eps_ok": True,
        "c5_strong_square_indep_size_5_ok": True,
    }


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[1]
    ast_res = ast_zero_float_audit(pathlib.Path(__file__).resolve())
    assert ast_res["clean"], f"AST audit failed: {ast_res}"

    # 1. Exact flattening ranks on benchmarks + v1 counterexamples
    benchmarks = {}
    for name, tens in [
        ("mm_222", tensor_matmul(2, 2, 2)),
        ("mm_234", tensor_matmul(2, 3, 4)),
        ("mm_235", tensor_matmul(2, 3, 5)),
        ("W3", tensor_w3()),
        ("CW2", tensor_cw(2)),
        ("CW3", tensor_cw(3)),
        ("W3_kron_W3", tensor_kron_3(tensor_w3(), tensor_w3())),
        ("W3_dsum_mm123", tensor_direct_sum_3(tensor_w3(), tensor_matmul(1, 2, 3))),
        ("mm121_dsum_mm112", tensor_direct_sum_3(tensor_matmul(1, 2, 1), tensor_matmul(1, 1, 2))),
    ]:
        benchmarks[name] = list(flattening_ranks_3(tens[1]))

    assert benchmarks["mm_222"] == [4, 4, 4]
    assert benchmarks["mm_234"] == [6, 12, 8]
    assert benchmarks["mm_235"] == [6, 15, 10]
    assert benchmarks["W3"] == [2, 2, 2]
    assert benchmarks["CW2"] == [4, 4, 4]
    assert benchmarks["CW3"] == [5, 5, 5]
    assert benchmarks["W3_kron_W3"] == [4, 4, 4]
    assert benchmarks["W3_dsum_mm123"] == [4, 8, 5]
    assert benchmarks["mm121_dsum_mm112"] == [3, 4, 3]

    # 2. Exact cubic divergence family T_m = <m,1,1> (+) <1,m,1> (+) <1,1,m>
    cubic_family = []
    for m in (1, 2, 3, 4, 5):
        t1 = tensor_matmul(m, 1, 1)
        t2 = tensor_matmul(1, m, 1)
        t3 = tensor_matmul(1, 1, m)
        tm = tensor_direct_sum_3(tensor_direct_sum_3(t1, t2), t3)
        rks = list(flattening_ranks_3(tm[1]))
        assert rks == [2 * m + 1, 2 * m + 1, 2 * m + 1]
        gap = (2 * m + 1) ** 3 - 27 * (m ** 2)
        assert gap == ((m - 1) ** 2) * (8 * m + 1)
        cubic_family.append({"m": m, "flattening_ranks": rks, "cubed_gap": gap})

    # 3. All-r S_3 wr S_r-invariant B-goodness counterexample family (r=1,2,3 -> d=2,4,6)
    bgood_family = []
    for r in (1, 2, 3):
        rec = build_bgood_5tensor_family(r)
        assert rec["group_invariance_Z_omega"]
        assert rec["all_concise"]
        assert rec["exact_rank_formula_holds"]
        bgood_family.append(rec)

    # 4. C_7 12-digit rational bracket + W_3 + C_5
    c7_w3 = verify_c7_12digit_chebyshev_and_w3()

    lean_path = root / "lean" / "StrassenSpectrumObstruction.lean"
    audit_path = root / "data" / "lean_axioms_audit.txt"
    report = {
        "paper_id": "ARR-2026-3777A0KH3T81X8ZP",
        "version": "v2",
        "ast_audit": ast_res,
        "benchmark_flattening_ranks": benchmarks,
        "cubic_divergence_family_Tm": cubic_family,
        "bgood_5tensor_family_r1_to_r3": bgood_family,
        "c7_w3_c5_certificates": c7_w3,
        "lean_artifact_sha256": hashlib.sha256(lean_path.read_bytes()).hexdigest() if lean_path.exists() else None,
        "lean_axioms_audit_sha256": hashlib.sha256(audit_path.read_bytes()).hexdigest() if audit_path.exists() else None,
    }
    out_path = root / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"AST_AUDIT: {ast_res['float_literals']}/{ast_res['float_calls']}/{ast_res['banned_imports']} CLEAN={ast_res['clean']}")
    print("BENCHMARKS_OK:", benchmarks)
    print("CUBIC_FAMILY_TM_OK:", [(x["m"], x["flattening_ranks"][0], x["cubed_gap"]) for x in cubic_family])
    print("BGOOD_5TENSOR_OK:", [(x["r"], x["d"], x["rk_b1_b2_a_sum"], x["group_invariance_Z_omega"], x["all_concise"]) for x in bgood_family])
    print(f"C7_12DIGIT_OK: width<2e-12={c7_w3['c7_theta_width_lt_2e_minus12']}")
    print(f"REPORT_SAVED: {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
