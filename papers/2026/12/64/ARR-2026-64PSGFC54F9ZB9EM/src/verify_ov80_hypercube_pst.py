"""
Zero-float exact verification engine for OV-80 (ARR-2026-64PSGFC54F9ZB9EM):
"2-Adic Binomial Inversion, Universal Dimension Sieves, and Exponential
Quantum Speedup Separation for Perfect State Transfer on Distance-D Hypercube Graphs"

All arithmetic uses exact Python integers and `fractions.Fraction`.
Zero floating-point literals, zero `float()` calls, zero true-division (`/`).
"""

from __future__ import annotations

import ast
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
from typing import Any


def v2_int(x: int) -> int:
    """Exact 2-adic valuation v2(x) for nonzero integer x."""
    if x == 0:
        raise ValueError("v2(0) is infinite")
    y = -x if x < 0 else x
    return (y & -y).bit_length() - 1


def v2_comb(a: int, b: int) -> int:
    """Exact 2-adic valuation of C(a, b) via Legendre's popcount identity."""
    if b < 0 or b > a:
        raise ValueError("out of range")
    return b.bit_count() + (a - b).bit_count() - a.bit_count()


def krawtchouk(r: int, k: int, n: int) -> int:
    """Exact binary Krawtchouk polynomial K_r(k; n)."""
    lo = max(0, r + k - n)
    hi = min(r, k)
    total = 0
    for j in range(lo, hi + 1):
        term = math.comb(k, j) * math.comb(n - k, r - j)
        if j & 1:
            total -= term
        else:
            total += term
    return total


def delta_inversion_single(r: int, k: int, n: int) -> int:
    """Exact binomial-inversion expansion sum_{j=1}^{min(k,r)} (-1)^{j-1} 2^j C(k,j) C(n-j,r-j)."""
    total = 0
    for j in range(1, min(k, r) + 1):
        term = (1 << j) * math.comb(k, j) * math.comb(n - j, r - j)
        if (j - 1) & 1:
            total -= term
        else:
            total += term
    return total


def pst_single_direct_krawtchouk(n: int, r: int) -> tuple[bool, int, int]:
    """Direct eigenvalue check of antipodal PST on Q_n({r}):
    Returns (has_pst, t_or_minus1, spectral_gap_gcd)."""
    lam0 = math.comb(n, r)
    deltas = [lam0 - krawtchouk(r, k, n) for k in range(1, n + 1)]
    g = 0
    for d in deltas:
        g = math.gcd(g, d)
    odd_vals: set[int] = set()
    even_min = 10**9
    for idx, d in enumerate(deltas):
        k = idx + 1
        if d == 0:
            if k & 1:
                return (False, -1, g)
            continue
        val = v2_int(d)
        if k & 1:
            odd_vals.add(val)
        else:
            if val < even_min:
                even_min = val
    if len(odd_vals) == 1:
        t = next(iter(odd_vals))
        if even_min > t:
            return (True, t, g)
    return (False, -1, g)


def pst_single_log_criterion(n: int, r: int) -> tuple[bool, int]:
    """O(log n) Legendre-cancellation criterion of Theorem 3.1(a)."""
    lim = min(r - 1, (n - 1).bit_length() - 1)
    for k in range(1, lim + 1):
        if v2_comb(n - 1, k) - v2_comb(r - 1, k) >= k:
            return (False, -1)
    return (True, 1 + v2_comb(n - 1, r - 1))


def pst_multi_inversion(n: int, dist_set: list[int]) -> tuple[bool, int, int]:
    """Theorem 2.1 inversion criterion on Q_n(D). Returns (has_pst, t_or_minus1, min_j_val)."""
    r_max = max(dist_set)
    s1 = sum(math.comb(n - 1, r - 1) for r in dist_set)
    min_val = 10**9
    if s1 != 0:
        min_val = 1 + v2_int(s1)
    for j in range(2, r_max + 1):
        sj = sum(math.comb(n - j, r - j) for r in dist_set if r >= j)
        if sj != 0:
            val = j + v2_int(sj)
            if val < min_val:
                min_val = val
    if s1 == 0:
        return (False, -1, min_val)
    t1 = 1 + v2_int(s1)
    for j in range(2, r_max + 1):
        sj = sum(math.comb(n - j, r - j) for r in dist_set if r >= j)
        if sj != 0 and j + v2_int(sj) <= t1:
            return (False, -1, min_val)
    return (True, t1, min_val)


def pst_multi_direct_krawtchouk(n: int, dist_set: list[int]) -> tuple[bool, int, int]:
    """Direct Krawtchouk check on Q_n(D). Returns (has_pst, t_or_minus1, gap_gcd)."""
    lam0 = sum(math.comb(n, r) for r in dist_set)
    deltas = [lam0 - sum(krawtchouk(r, k, n) for r in dist_set) for k in range(1, n + 1)]
    g = 0
    for d in deltas:
        g = math.gcd(g, d)
    odd_vals: set[int] = set()
    even_min = 10**9
    for idx, d in enumerate(deltas):
        k = idx + 1
        if d == 0:
            if k & 1:
                return (False, -1, g)
            continue
        val = v2_int(d)
        if k & 1:
            odd_vals.add(val)
        else:
            if val < even_min:
                even_min = val
    if len(odd_vals) == 1:
        t = next(iter(odd_vals))
        if even_min > t:
            return (True, t, g)
    return (False, -1, g)


def format_fraction_decimal(frac: Fraction, digits: int) -> str:
    """Exact decimal expansion of non-negative Fraction truncated to `digits` decimal places (no floats!)."""
    scale = 10 ** digits
    scaled = (frac.numerator * scale) // frac.denominator
    int_part = scaled // scale
    frac_part = scaled % scale
    return f"{int_part}.{frac_part:0{digits}d}"


def ast_zero_float_audit(source_path: Path) -> tuple[int, int, int]:
    """Return (float_literals, float_calls, truediv_nodes) for the given Python file."""
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    truedivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truedivs += 1
    return (float_lits, float_calls, truedivs)


def compute_all_results() -> dict[str, Any]:
    # 1. Exact Krawtchouk == Binomial Inversion verification for 2 <= n <= 20
    inversion_triples = 0
    for n in range(2, 21):
        for r in range(1, n + 1):
            lam0 = math.comb(n, r)
            for k in range(1, n + 1):
                lhs = lam0 - krawtchouk(r, k, n)
                rhs = delta_inversion_single(r, k, n)
                assert lhs == rhs
                inversion_triples += 1

    # 2. Single-distance census for 2 <= n <= 64 (direct Krawtchouk vs O(log n) criterion)
    single_pairs_total = 0
    single_pst_total = 0
    single_t_gt1_total = 0
    single_table_rows: list[dict[str, Any]] = []
    single_records: list[dict[str, int]] = []
    universal_dims_64: list[int] = []
    best_t_seen = 0

    for n in range(2, 65):
        pst_rs: list[int] = []
        max_t_n = 0
        arg_max_r = 0
        for r in range(1, n + 1):
            single_pairs_total += 1
            ok_log, t_log = pst_single_log_criterion(n, r)
            if n <= 36:
                ok_dir, t_dir, g_dir = pst_single_direct_krawtchouk(n, r)
                assert ok_dir == ok_log and t_dir == t_log
                # Pure-power-of-2 spectral gap GCD check (Theorem 2.1(b))
                assert g_dir > 0 and (g_dir & (g_dir - 1)) == 0
                if ok_dir:
                    assert g_dir == (1 << t_dir)
            if ok_log:
                single_pst_total += 1
                pst_rs.append(r)
                if t_log >= 2:
                    single_t_gt1_total += 1
                if t_log > max_t_n:
                    max_t_n = t_log
                    arg_max_r = r
                # Verify Theorem 3.1(c) universal ceiling t <= floor(log2(n-1)) for n >= 3
                if n >= 3:
                    assert t_log <= (n - 1).bit_length() - 1
        if len(pst_rs) == n:
            universal_dims_64.append(n)
        if max_t_n > best_t_seen:
            best_t_seen = max_t_n
            single_records.append({"t": max_t_n, "n": n, "r": arg_max_r})
        if n <= 24 or n in (26, 28, 30, 32, 34, 36, 38, 64):
            single_table_rows.append({
                "n": n,
                "pst_count": len(pst_rs),
                "is_universal": len(pst_rs) == n,
                "max_t": max_t_n,
                "first_arg_max_r": arg_max_r,
            })

    # 3. Single-distance sharp ceiling family L = 2..30 (Theorem 3.1(c))
    ceiling_family: list[dict[str, int]] = []
    for L in range(2, 31):
        a = (L + 1).bit_length()
        n_L = (1 << L) + (1 << a) - 2
        r_L = (1 << a) - 1
        assert (n_L - 1).bit_length() - 1 == L
        ok, t = pst_single_log_criterion(n_L, r_L)
        assert ok and t == L
        if L <= 12 or L in (16, 20, 30):
            ceiling_family.append({"L": L, "a": a, "n": n_L, "r": r_L, "t": t})

    # 4. Exact self-referential universal sieve U_half up to M = 1000 (n <= 2000) (Theorem 4.1)
    u_half: list[int] = []
    for M in range(1, 1001):
        ok_sieve = all((M - m) % (1 << (2 * m + v2_int(m))) != 0 for m in u_half)
        lim = min(M - 1, M.bit_length() + 1)
        ok_direct = all(v2_comb(M - 1, m) < 2 * m for m in range(1, lim + 1))
        assert ok_sieve == ok_direct
        if ok_sieve:
            u_half.append(M)
    # Check strict monotonicity of e_m = 2m + v2(m) on U_half
    u_exps = [2 * m + v2_int(m) for m in u_half]
    for idx in range(len(u_exps) - 1):
        assert u_exps[idx] < u_exps[idx + 1]
    assert [2 * m for m in u_half if 2 * m <= 64] == universal_dims_64

    # Exact rational bounds for delta_univ from m in U_half, m <= 20
    u_le_20 = [m for m in u_half if m <= 20]
    partial_sum = sum((Fraction(1, 1 << (2 * m + v2_int(m))) for m in u_le_20), Fraction(0, 1))
    delta_ub = (Fraction(1, 1) - partial_sum) * Fraction(1, 2)
    # Tail bound: sum_{m >= 21} 2^{-(2m + v2(m))} <= sum_{m >= 21} 2^{-2m} = (4/3)*2^{-42} = 1/(3 * 2^40)
    tail_ub = Fraction(1, 3 * (1 << 40))
    delta_lb = delta_ub - tail_ub * Fraction(1, 2)
    assert delta_lb < delta_ub

    # 5. Exhaustive multi-distance Q_n(D) census across ALL 2^n - 1 subsets for 2 <= n <= 14 (Theorem 5.1)
    multi_rows: list[dict[str, Any]] = []
    multi_total_graphs = 0
    for n in range(2, 15):
        comb_tbl = [
            [math.comb(n - j, r - j) if r >= j else 0 for r in range(n + 1)]
            for j in range(n + 1)
        ]
        pst_cnt = 0
        max_t_D = 0
        t_hist: dict[int, int] = {}
        maximizers: list[list[int]] = []
        for mask in range(1, 1 << n):
            multi_total_graphs += 1
            D = [r for r in range(1, n + 1) if (mask >> (r - 1)) & 1]
            s1 = sum(comb_tbl[1][r] for r in D)
            if s1 == 0:
                continue
            t1 = 1 + v2_int(s1)
            ok = True
            for j in range(2, D[-1] + 1):
                sj = sum(comb_tbl[j][r] for r in D if r >= j)
                if sj != 0 and j + v2_int(sj) <= t1:
                    ok = False
                    break
            if n <= 8:
                ok_d, t_d, g_d = pst_multi_direct_krawtchouk(n, D)
                assert ok == ok_d
                assert g_d > 0 and (g_d & (g_d - 1)) == 0
                if ok:
                    assert t1 == t_d and g_d == (1 << t1)
            if ok:
                pst_cnt += 1
                t_hist[t1] = t_hist.get(t1, 0) + 1
                if t1 > max_t_D:
                    max_t_D = t1
                    maximizers = [D]
                elif t1 == max_t_D:
                    maximizers.append(D)
        expected_max_t = 1 if n <= 4 else (n - 1) // 2
        assert max_t_D == expected_max_t
        if n >= 5:
            expected_max_cnt = 4 if (n & 1) else 8
            assert len(maximizers) == expected_max_cnt
        multi_rows.append({
            "n": n,
            "total_sets": (1 << n) - 1,
            "pst_sets": pst_cnt,
            "max_t": max_t_D,
            "maximizer_count": len(maximizers),
            "t_hist": [[k, t_hist[k]] for k in sorted(t_hist.keys())],
            "example_maximizer": maximizers[0],
        })

    # 6. Mod-4 exponential speedup family verification for ALL 3 <= n <= 80 (Theorem 5.1(b))
    mod4_verified_count = 0
    for n in range(3, 81):
        target_t = (n - 1) // 2
        if (n & 1) == 0:
            # All 4 singleton classes D_a and their 4 complements
            for a in range(4):
                D_a = [r for r in range(1, n + 1) if (r % 4) == a]
                D_comp = [r for r in range(1, n + 1) if (r % 4) != a]
                for D in (D_a, D_comp):
                    ok, t, mval = pst_multi_inversion(n, D)
                    assert ok and t == target_t and mval == target_t
                    mod4_verified_count += 1
        else:
            # All 4 adjacent-pair classes D_{a, a+1}
            for a in range(4):
                a2 = (a + 1) % 4
                D = [r for r in range(1, n + 1) if (r % 4) in (a, a2)]
                ok, t, mval = pst_multi_inversion(n, D)
                assert ok and t == target_t and mval == target_t
                mod4_verified_count += 1

    return {
        "arr_id": "ARR-2026-64PSGFC54F9ZB9EM",
        "inversion_triples_verified_n2_to_20": inversion_triples,
        "single_pairs_checked_n2_to_64": single_pairs_total,
        "single_pst_count_n2_to_64": single_pst_total,
        "single_t_ge2_count_n2_to_64": single_t_gt1_total,
        "universal_dims_le_64": universal_dims_64,
        "universal_dims_le_64_count": len(universal_dims_64),
        "single_records_le_64": single_records,
        "single_table_rows": single_table_rows,
        "ceiling_family_L2_to_30_count": 29,
        "ceiling_family_samples": ceiling_family,
        "u_half_le_1000_count": len(u_half),
        "u_half_first_25": u_half[:25],
        "u_half_first_16_exps": [[m, 2 * m + v2_int(m)] for m in u_half[:16]],
        "delta_univ_lb_num": delta_lb.numerator,
        "delta_univ_lb_den": delta_lb.denominator,
        "delta_univ_ub_num": delta_ub.numerator,
        "delta_univ_ub_den": delta_ub.denominator,
        "delta_univ_lb_dec15": format_fraction_decimal(delta_lb, 15),
        "delta_univ_ub_dec15": format_fraction_decimal(delta_ub, 15),
        "multi_total_graphs_n2_to_14": multi_total_graphs,
        "multi_rows_n2_to_14": multi_rows,
        "mod4_family_instances_verified_n3_to_80": mod4_verified_count,
    }


def main() -> None:
    this_file = Path(__file__).resolve()
    work_dir = this_file.parent.parent
    data_dir = work_dir.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    audit = ast_zero_float_audit(this_file)
    assert audit == (0, 0, 0), f"Zero-float AST audit failed: {audit}"

    results = compute_all_results()
    canonical_bytes = json.dumps(results, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256_full = hashlib.sha256(canonical_bytes).hexdigest()
    payload = {
        "ast_audit": list(audit),
        "results_sha256": sha256_full,
        "results": results,
    }
    out_path = data_dir.joinpath("ov80_verified_results.json")
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"AST_AUDIT={audit}")
    print(f"SHA256_16={sha256_full[:16]}")
    print(f"INVERSION_TRIPLES={results['inversion_triples_verified_n2_to_20']}")
    print(f"SINGLE_PST={results['single_pst_count_n2_to_64']}/{results['single_pairs_checked_n2_to_64']}")
    print(f"SINGLE_T_GE2={results['single_t_ge2_count_n2_to_64']}")
    print(f"UNIV_LE64={results['universal_dims_le_64_count']}")
    print(f"U_HALF_LE1000={results['u_half_le_1000_count']}")
    print(f"DELTA_ENCLOSURE=[{results['delta_univ_lb_dec15']}, {results['delta_univ_ub_dec15']}]")
    print(f"MULTI_GRAPHS={results['multi_total_graphs_n2_to_14']}")
    print(f"MOD4_VERIFIED={results['mod4_family_instances_verified_n3_to_80']}")


if __name__ == "__main__":
    main()
