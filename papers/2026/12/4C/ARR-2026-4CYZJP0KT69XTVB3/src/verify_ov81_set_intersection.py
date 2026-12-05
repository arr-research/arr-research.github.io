"""
Zero-float exact verification engine for OV-81 (ARR-2026-4CYZJP0KT69XTVB3):
"Unimodular Mobius Factorization, Exact Prime-Power vs. Composite F_q-Rank
Dichotomy, Lucas Parity Jumps, and Real-Corank Laws for Mod-m Boolean
Set-Intersection Matrices"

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


def v_p(x: int, p: int) -> int:
    """Exact p-adic valuation of nonzero integer x."""
    if x == 0:
        raise ValueError("v_p(0) is infinite")
    y = -x if x < 0 else x
    cnt = 0
    while y % p == 0:
        y //= p
        cnt += 1
    return cnt


def base_p_le(a: int, b: int, p: int) -> bool:
    """Return True iff every base-p digit of a is <= the corresponding digit of b."""
    x, y = a, b
    while x > 0 or y > 0:
        if (x % p) > (y % p):
            return False
        x //= p
        y //= p
    return True


def cj_mod(m: int, a: int, j: int) -> int:
    """Exact Mobius diagonal coefficient c_j(D_m^(a)) = sum_{r <= j, r = a (mod m)} (-1)^{j-r} C(j, r)."""
    a0 = a % m
    total = 0
    for r in range(a0, j + 1, m):
        term = math.comb(j, r)
        if (j - r) & 1:
            total -= term
        else:
            total += term
    return total


def cj_set(D: set[int], j: int) -> int:
    """Exact Mobius diagonal coefficient c_j(D) = sum_{r in D, r <= j} (-1)^{j-r} C(j, r)."""
    total = 0
    for r in range(0, j + 1):
        if r in D:
            term = math.comb(j, r)
            if (j - r) & 1:
                total -= term
            else:
                total += term
    return total


def gf_rank(mat: list[list[int]], p: int) -> int:
    """Exact Gaussian elimination rank over F_p (pure integer)."""
    rows = [row[:] for row in mat]
    n_rows = len(rows)
    n_cols = len(rows[0]) if n_rows else 0
    r = 0
    for c in range(n_cols):
        piv = -1
        for i in range(r, n_rows):
            if rows[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c] % p, p - 2, p)
        rows[r] = [(val * inv) % p for val in rows[r]]
        for i in range(n_rows):
            if i != r:
                factor = rows[i][c] % p
                if factor != 0:
                    rows[i] = [(rows[i][k] - factor * rows[r][k]) % p for k in range(n_cols)]
        r += 1
    return r


def format_fraction_decimal(frac: Fraction, digits: int) -> str:
    scale = 10 ** digits
    scaled = (frac.numerator * scale) // frac.denominator
    int_part = scaled // scale
    frac_part = scaled % scale
    return f"{int_part}.{frac_part:0{digits}d}"


def ast_zero_float_audit(source_path: Path) -> tuple[int, int, int]:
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
    # 1. Direct matrix factorization I_n(D) == Z^T diag(c_{|A|}) Z and direct F_q rank check for n <= 6
    direct_matrix_checks = 0
    for n in (4, 5):
        size = 1 << n
        for m in (2, 3, 4, 5, 6):
            for a in range(m):
                D = {r for r in range(n + 1) if r % m == a}
                c_vals = [cj_set(D, j) for j in range(n + 1)]
                # Build I_n(D) directly and check against Z^T diag(c) Z
                mat = [[1 if ((s & t).bit_count() in D) else 0 for t in range(size)] for s in range(size)]
                if n == 4:
                    for s in range(size):
                        for t in range(size):
                            inter_mask = s & t
                            rhs = 0
                            sub = inter_mask
                            while True:
                                rhs += c_vals[sub.bit_count()]
                                if sub == 0:
                                    break
                                sub = (sub - 1) & inter_mask
                            assert mat[s][t] == rhs
                # Cross-check exact F_q rank by direct Gaussian elimination vs sum_{q nmid c_j} C(n, j)!
                for q in (2, 3, 5):
                    pred_rk = sum(math.comb(n, j) for j in range(n + 1) if c_vals[j] % q != 0)
                    actual_rk = gf_rank(mat, q)
                    assert actual_rk == pred_rk
                    direct_matrix_checks += 1

    # 2. Exhaustive PSD rigidity check over all 2^{n+1} subsets D for 1 <= n <= 10
    psd_subsets_checked = 0
    for n in range(1, 11):
        psd_list: list[list[int]] = []
        for mask in range(1 << (n + 1)):
            psd_subsets_checked += 1
            D = {r for r in range(n + 1) if (mask >> r) & 1}
            if all(cj_set(D, j) >= 0 for j in range(n + 1)):
                psd_list.append(sorted(D))
        expected_psd = [[], [n], list(range(n + 1))]
        assert sorted(psd_list) == sorted(expected_psd)

    # 3. Exhaustive real-zero census for 2 <= m <= 20, 0 <= a < m, 0 <= j <= 80 (Theorem 3.1)
    real_zero_triples = 0
    sporadic_zeros: list[list[int]] = []
    for m in range(2, 21):
        for a in range(m):
            for j in range(0, 81):
                real_zero_triples += 1
                val = cj_mod(m, a, j)
                pred_zero = (j < a) or ((m & 1) == 1 and ((j - m - 2 * a) % (2 * m) == 0))
                if (val == 0) != pred_zero:
                    sporadic_zeros.append([m, a, j])
    assert sporadic_zeros == []

    # 4. Exact prime-power F_p rank collapse check (Theorem 4.1(a))
    prime_power_cases: list[dict[str, Any]] = []
    for p, e in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (7, 1)]:
        pe = p ** e
        for a in range(pe):
            for j in range(0, pe + 40):
                val = cj_mod(pe, a, j)
                if j >= pe:
                    assert val % p == 0
                else:
                    assert (val % p != 0) == base_p_le(a, j, p)
        # Record summary at a = 0 and a = 1
        for a in (0, 1):
            active_js = [j for j in range(pe) if base_p_le(a, j, p)]
            rk_n20 = sum(math.comb(20, j) for j in active_js if j <= 20)
            prime_power_cases.append({
                "m": pe,
                "p": p,
                "e": e,
                "a": a,
                "active_j_count": len(active_js),
                "rk_Fp_n20": rk_n20,
            })

    # 5. Composite / coprime F_q period & exact asymptotic rank density table (Theorem 4.1(b))
    composite_rows: list[dict[str, Any]] = []
    for m, q in [(3, 2), (4, 3), (5, 2), (5, 3), (6, 2), (6, 3), (6, 5), (10, 2), (10, 5), (12, 2), (12, 3), (15, 3), (15, 5)]:
        e = 0
        u = m
        while u % q == 0:
            u //= q
            e += 1
        qe = q ** e
        # Exact F_q polynomial step: state[r] = coeff of x^r in (x - 1)^j mod (x^m - 1)
        vec = [0] * m
        vec[0] = 1
        seq: list[int] = []
        for j in range(qe + 600):
            if j >= qe:
                seq.append(vec[0])
            nxt = [(vec[(r - 1) % m] - vec[r]) % q for r in range(m)]
            vec = nxt
        # Cross-check first 25 entries against direct cj_mod
        for off in range(25):
            assert seq[off] == cj_mod(m, 0, qe + off) % q
        T = next(t for t in range(1, 300) if all(seq[i] == seq[i + t] for i in range(300)))
        nz = sum(1 for x in seq[:T] if x != 0)
        frac = Fraction(nz, T)
        rk_n20 = sum(math.comb(20, j) for j in range(21) if cj_mod(m, 0, j) % q != 0)
        composite_rows.append({
            "m": m,
            "q": q,
            "q_pow_e": qe,
            "u": u,
            "period_T": T,
            "nonzero_in_period": nz,
            "density_num": frac.numerator,
            "density_den": frac.denominator,
            "density_dec6": format_fraction_decimal(frac, 6),
            "rk_Fq_n20": rk_n20,
        })

    # 6. Exact mod-2p^e Lucas parity-jump law verification (Theorem 5.1(a))
    mod2pe_checks = 0
    mod2pe_samples: list[dict[str, Any]] = []
    for p, e in [(3, 1), (3, 2), (5, 1), (7, 1), (11, 1)]:
        pe = p ** e
        for a in range(2 * pe):
            a0 = a % pe
            qa = a // pe
            for j in range(pe, 3 * pe + 8):
                lhs = cj_mod(2 * pe, a, j) % p
                j0 = j % pe
                sign = -1 if ((j - a0 + qa) & 1) else 1
                rhs = (sign * pow(2, j - j0 - 1, p) * math.comb(j0, a0)) % p
                assert lhs == rhs
                mod2pe_checks += 1
        # Sample rows for Table: a = 0, 1, pe - 1, pe
        for a in (0, 1, pe - 1, pe):
            a0 = a % pe
            # Exact asymptotic density = prod_{i=0}^{e-1} (p - d_i) / p
            tmp = a0
            dens = Fraction(1, 1)
            for _ in range(e):
                dens *= Fraction(p - (tmp % p), p)
                tmp //= p
            rk_n20_pe = sum(math.comb(20, j) for j in range(min(21, pe)) if base_p_le(a0, j, p))
            rk_n20_2pe = sum(
                math.comb(20, j)
                for j in range(21)
                if (j >= pe or a < pe) and base_p_le(a0, j % pe, p)
            )
            mod2pe_samples.append({
                "p": p,
                "e": e,
                "pe": pe,
                "m": 2 * pe,
                "a": a,
                "density_num": dens.numerator,
                "density_den": dens.denominator,
                "rk_Fp_pe_n20": rk_n20_pe,
                "rk_Fp_2pe_n20": rk_n20_2pe,
            })

    # 7. Exact p-adic SNF valuation law & sporadic extra drops for p = 2, 3, 5, 7 (Theorem 5.1(b))
    snf_deviations: dict[str, list[list[int]]] = {}
    for p in (2, 3, 5, 7):
        devs: list[list[int]] = []
        for j in range(1, 41):
            val = cj_mod(p, 0, j)
            if val == 0:
                continue
            vp = v_p(val, p)
            lb = (j - 1) // (p - 1)
            assert vp >= lb
            if vp > lb:
                devs.append([j, vp, lb])
        snf_deviations[str(p)] = devs
    assert snf_deviations["2"] == []
    assert snf_deviations["3"] == []

    return {
        "arr_id": "ARR-2026-4CYZJP0KT69XTVB3",
        "direct_matrix_gf_rank_checks_n4_n5": direct_matrix_checks,
        "psd_subsets_exhausted_n1_to_10": psd_subsets_checked,
        "real_zero_triples_m2_to_20_j0_to_80": real_zero_triples,
        "sporadic_real_zeros_count": len(sporadic_zeros),
        "prime_power_cases": prime_power_cases,
        "composite_rows": composite_rows,
        "mod2pe_lucas_checks": mod2pe_checks,
        "mod2pe_samples": mod2pe_samples,
        "snf_extra_valuation_j1_to_40": snf_deviations,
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
    out_path = data_dir.joinpath("ov81_verified_results.json")
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"AST_AUDIT={audit}")
    print(f"SHA256_16={sha256_full[:16]}")
    print(f"DIRECT_MATRIX_CHECKS={results['direct_matrix_gf_rank_checks_n4_n5']}")
    print(f"PSD_SUBSETS={results['psd_subsets_exhausted_n1_to_10']}")
    print(f"REAL_ZERO_TRIPLES={results['real_zero_triples_m2_to_20_j0_to_80']}")
    print(f"MOD2PE_CHECKS={results['mod2pe_lucas_checks']}")
    print(f"SNF_DEVS_5={results['snf_extra_valuation_j1_to_40']['5'][:6]}")
    print(f"SNF_DEVS_7={results['snf_extra_valuation_j1_to_40']['7'][:6]}")


if __name__ == "__main__":
    main()
