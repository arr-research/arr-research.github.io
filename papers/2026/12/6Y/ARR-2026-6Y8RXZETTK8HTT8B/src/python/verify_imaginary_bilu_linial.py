#!/usr/bin/env python3
"""
verify_imaginary_bilu_linial.py
Frontier F59 (ARR-2026-6Y8RXZETTK8HTT8B) — AST-Audited Zero-Float Exact Z/Q/Z[i] Audit.

Enforces AST_FLOATS=0 and AST_DIVS=0 (zero float literals/calls, zero `/` true-division operators).
Supports `--no-write` for clean read-only verification.

Suites:
  Suite 1 (Godsil-Gutman Imaginary Matching Polynomial & Interlacing Certificate):
    - Exact integer average of det(x*I - i*S) over ALL 2^e orientations of K_3 (8), C_5 (32),
      K_4 - e (32), K_4 (64), and K_5 (1024), verifying EXACT equality with the matching polynomial
      mu_G(x) = sum_M (-1)^|M| x^{n - 2|M|} over Z[x].
    - Exact zero-float Sturm check certifying existence of a purely imaginary orientation i*S
      with rho(i*S) <= 2*sqrt(Delta - 1) on K_3, C_5, K_4-e, K_4, K_5, and an explicit witness
      on the non-bipartite 3-regular Petersen graph (10v, rho(i*S) <= 2*sqrt(2)).
  Suite 2 (Complete Four-Class Mod-4 Duality: {+-1} vs {+-i} on K_n):
    - Classes 0 and 3 mod 4 ({+-i} saturates universal floor):
      * Recursive skew-conference doubling S_{2^t} (t = 2, 3, 4, 5: orders 4, 8, 16, 32)
        with S_N^T = -S_N and S_N^2 = -(N - 1)*I_N, AND normalized vertex deletion S_{2^t - 1}
        (orders 3, 7, 15, 31) with S_{N-1}*1 = 0 and S_{N-1}^2 = J_{N-1} - (N - 1)*I_{N-1}.
      * Paley quadratic-residue skew-conference matrices for primes p in {3, 7, 11, 19, 23}
        (p == 3 mod 4) AND bordered (p + 1)-vertex skew-conference lifts (orders 4, 8, 12, 20, 24).
    - Classes 1 and 2 mod 4 ({+-1} saturates universal floor):
      * Paley quadratic-residue SYMMETRIC conference matrices for primes p in {5, 13, 17, 29}
        (p == 1 mod 4: M_p^T = M_p, M_p*1 = 0, M_p^2 = p*I_p - J_p) AND bordered (p + 1)-vertex
        symmetric conference lifts C_{p+1} (orders 6, 14, 18, 30: C^2 = p*I_{p+1}).
    - Exhaustive ZERO-TOLERANCE Faddeev-LeVerrier + exact rational Sturm audits of BOTH
      real signed {+-1} AND purely imaginary {+-i} switching classes on K_4 (8), K_5 (64), K_6 (1024):
      * K_4 (0 mod 4): rho_R^2 = 5 > 3 = rho_{+-i}^2  (strict R > {+-i})
      * K_5 (1 mod 4): rho_R^2 = 5 < 7 = rho_{+-i}^2  (strict {+-i} > R!)
      * K_6 (2 mod 4): rho_R^2 = 5 < 7 = rho_{+-i}^2  (strict {+-i} > R!)
"""
from __future__ import annotations

import ast
import itertools
import json
import pathlib
import sys
from fractions import Fraction


def audit_zero_float_ast(filepath: pathlib.Path) -> tuple[int, int]:
    src = filepath.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    float_hits = 0
    div_hits = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_hits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_hits += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_hits += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_hits += 1
    assert float_hits == 0, f"AST_FLOATS={float_hits} > 0!"
    assert div_hits == 0, f"AST_DIVS={div_hits} > 0!"
    return float_hits, div_hits


# ---------------------------------------------------------------------------
# Exact Rational Polynomials, Faddeev-LeVerrier, & Zero-Tolerance Sturm Audit
# ---------------------------------------------------------------------------

def poly_trim(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0)]
    return [p[i] * i for i in range(1, len(p))]


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(a)
    b = poly_trim(b)
    deg_a = len(a) - 1
    deg_b = len(b) - 1
    if deg_a < deg_b:
        return [Fraction(0)], a
    q = [Fraction(0)] * (deg_a - deg_b + 1)
    r = list(a)
    lc_b = b[-1]
    for i in range(deg_a - deg_b, -1, -1):
        coeff = Fraction(r[i + deg_b], lc_b)
        q[i] = coeff
        if coeff != 0:
            for j in range(deg_b + 1):
                r[i + j] -= coeff * b[j]
    return poly_trim(q), poly_trim(r)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lc = a[-1]
    return [Fraction(c, lc) for c in a]


def sturm_chain(sf: list[Fraction]) -> list[list[Fraction]]:
    chain = [poly_trim(sf), poly_trim(poly_deriv(sf))]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])
    return chain


def sign_changes(vals: list[Fraction]) -> int:
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def count_roots_in_interval(char_int: list[int], lo: Fraction, hi: Fraction) -> int:
    """Count distinct real roots in (lo, hi] via Sturm on the square-free part."""
    p = [Fraction(c) for c in char_int]
    g = poly_gcd(p, poly_deriv(p))
    sf, _ = poly_divmod(p, g)
    if len(sf) <= 1:
        return 0
    chain = sturm_chain(sf)
    v_lo = sign_changes([poly_eval(q, lo) for q in chain])
    v_hi = sign_changes([poly_eval(q, hi) for q in chain])
    return v_lo - v_hi


def has_root_ge(char_int: list[int], thresh: Fraction, c_bound: Fraction) -> tuple[bool, bool]:
    """
    EXACT ZERO-TOLERANCE predicate: returns (has_root_ge_thresh, max_root_eq_thresh).
    Uses exact polynomial evaluation at `thresh` plus Sturm root count in `(thresh, c_bound]`.
    Zero epsilon approximations!
    """
    p_frac = [Fraction(c) for c in char_int]
    root_at_thresh = (poly_eval(p_frac, thresh) == 0)
    roots_strictly_above = 0 if c_bound <= thresh else count_roots_in_interval(char_int, thresh, c_bound)
    has_ge = root_at_thresh or (roots_strictly_above >= 1)
    max_eq = root_at_thresh and (roots_strictly_above == 0)
    return has_ge, max_eq


def faddeev_leverrier_int(A: list[list[int]]) -> list[int]:
    n = len(A)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        AM = [[sum(A[i][r] * M[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(AM[i][i] for i in range(n))
        assert tr % k == 0
        ck = -(tr // k)
        coeffs[n - k] = ck
        M = [[AM[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def charpoly_iS_exact(n: int, S: list[list[int]]) -> list[int]:
    """Exact integer characteristic polynomial det(x*I_n - i*S) over Z[i]."""
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    M_re = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    M_im = [[0] * n for _ in range(n)]
    for k in range(1, n + 1):
        AM_re = [[sum(-S[i][r] * M_im[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        AM_im = [[sum(S[i][r] * M_re[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        tr_re = sum(AM_re[i][i] for i in range(n))
        tr_im = sum(AM_im[i][i] for i in range(n))
        assert tr_im == 0
        assert tr_re % k == 0
        ck = -(tr_re // k)
        coeffs[n - k] = ck
        M_re = [[AM_re[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
        M_im = AM_im
    for idx in range(n + 1):
        if (n - idx) % 2 == 1:
            assert coeffs[idx] == 0
    return coeffs


def matching_polynomial_int(n: int, edges: list[tuple[int, int]]) -> list[int]:
    mu = [0] * (n + 1)
    m = len(edges)
    for r in range(m + 1):
        if 2 * r > n:
            break
        cnt = 0
        for sub in itertools.combinations(edges, r):
            used = set()
            ok = True
            for u, v in sub:
                if u in used or v in used:
                    ok = False
                    break
                used.add(u)
                used.add(v)
            if ok:
                cnt += 1
        mu[n - 2 * r] = ((-1) ** r) * cnt
    return mu


def suite1_godsil_gutman_imaginary_and_bilu_linial() -> dict:
    test_graphs = [
        ("K3", 3, [(0, 1), (1, 2), (2, 0)], 2),
        ("C5", 5, [(i, (i + 1) % 5) for i in range(5)], 2),
        ("K4_minus_e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 3),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], 3),
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)], 4),
    ]
    gg_results = {}
    for name, n, edges, delta in test_graphs:
        m = len(edges)
        tot_poly = [0] * (n + 1)
        ram_sq = 4 * (delta - 1)
        good_orientations = 0
        for bits in itertools.product((-1, 1), repeat=m):
            S = [[0] * n for _ in range(n)]
            for (u, v), s in zip(edges, bits):
                S[u][v] = s
                S[v][u] = -s
            p = charpoly_iS_exact(n, S)
            for idx in range(n + 1):
                tot_poly[idx] += p[idx]
            neg_S2 = [[sum(-S[i][r] * S[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
            p_sq = faddeev_leverrier_int(neg_S2)
            c_bound = Fraction(1) + max(abs(Fraction(c)) for c in p_sq[:-1])
            if c_bound <= Fraction(ram_sq) or count_roots_in_interval(p_sq, Fraction(ram_sq), c_bound) == 0:
                good_orientations += 1
        mu = matching_polynomial_int(n, edges)
        num_orient = 1 << m
        assert [c * num_orient for c in mu] == tot_poly, f"Godsil-Gutman mismatch on {name}"
        assert good_orientations >= 1, f"No Ramanujan imaginary orientation found on {name}"
        gg_results[name] = {
            "n": n,
            "e": m,
            "orientations_checked": num_orient,
            "exact_E_char_eq_mu": True,
            "ramanujan_sq_threshold": ram_sq,
            "ramanujan_orientations_count": good_orientations,
        }

    # Explicit purely imaginary Ramanujan witness on non-bipartite 3-regular Petersen graph (n=10, d=3, 4(d-1)=8)
    S_pet = [[0] * 10 for _ in range(10)]
    spokes_signs = [1, -1, 1, -1, 1]
    for i in range(5):
        u, v = i, (i + 1) % 5
        S_pet[u][v] = 1
        S_pet[v][u] = -1
        u2, v2 = 5 + i, 5 + (i + 2) % 5
        S_pet[u2][v2] = -1
        S_pet[v2][u2] = 1
        s = spokes_signs[i]
        S_pet[i][5 + i] = s
        S_pet[5 + i][i] = -s
    neg_S2_pet = [[sum(-S_pet[i][r] * S_pet[r][j] for r in range(10)) for j in range(10)] for i in range(10)]
    p_sq_pet = faddeev_leverrier_int(neg_S2_pet)
    c_pet = Fraction(1) + max(abs(Fraction(c)) for c in p_sq_pet[:-1])
    assert count_roots_in_interval(p_sq_pet, Fraction(8), c_pet) == 0

    return {
        "godsil_gutman_imaginary": gg_results,
        "petersen_imaginary_ramanujan_witness": {
            "n": 10,
            "d": 3,
            "ramanujan_sq_bound": 8,
            "roots_above_8": 0,
            "certified_rho_le_2sqrt2": True,
        },
    }


def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][r] * B[r][j] for r in range(n)) for j in range(n)] for i in range(n)]


def legendre_symbol(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def suite2_four_class_mod4_duality_and_exhaustive_audits() -> dict:
    # 2a) Classes 0 & 3 mod 4: Recursive skew-conference doubling S_{2^t} & deletion S_{2^t - 1} (t = 2..5)
    S = [[0, 1], [-1, 0]]
    doubling_res = []
    for t in range(2, 6):
        m = len(S)
        N = 2 * m
        S_new = [[0] * N for _ in range(N)]
        for i in range(m):
            for j in range(m):
                v = S[i][j]
                diag = 1 if i == j else 0
                S_new[i][j] = v
                S_new[i][m + j] = v + diag
                S_new[m + i][j] = v - diag
                S_new[m + i][m + j] = -v
        S = S_new
        for i in range(N):
            assert S[i][i] == 0
            for j in range(N):
                assert S[i][j] == -S[j][i]
                if i != j:
                    assert S[i][j] in (-1, 1)
        S2 = mat_mul_int(S, S)
        for i in range(N):
            for j in range(N):
                assert S2[i][j] == (-(N - 1) if i == j else 0)
        d_vec = [1] + [S[0][j] for j in range(1, N)]
        St = [[d_vec[i] * S[i][j] * d_vec[j] for j in range(1, N)] for i in range(1, N)]
        for i in range(N - 1):
            assert sum(St[i]) == 0
            for j in range(N - 1):
                assert St[i][j] == -St[j][i]
        St2 = mat_mul_int(St, St)
        for i in range(N - 1):
            for j in range(N - 1):
                assert St2[i][j] == (-(N - 2) if i == j else 1)
        doubling_res.append({"t": t, "even_order": N, "odd_order": N - 1, "verified": True})

    # 2b) Classes 0 & 3 mod 4: Paley skew-conference matrices (p == 3 mod 4) & bordered lifts (p + 1)
    paley_skew_res = []
    for p in (3, 7, 11, 19, 23):
        Sp = [[legendre_symbol(j - i, p) for j in range(p)] for i in range(p)]
        for i in range(p):
            assert Sp[i][i] == 0 and sum(Sp[i]) == 0
            for j in range(p):
                assert Sp[i][j] == -Sp[j][i]
        Sp2 = mat_mul_int(Sp, Sp)
        for i in range(p):
            for j in range(p):
                assert Sp2[i][j] == (-(p - 1) if i == j else 1)
        N = p + 1
        S_lift = [[0] * N for _ in range(N)]
        for j in range(1, N):
            S_lift[0][j] = 1
            S_lift[j][0] = -1
        for i in range(p):
            for j in range(p):
                S_lift[1 + i][1 + j] = Sp[i][j]
        Sl2 = mat_mul_int(S_lift, S_lift)
        for i in range(N):
            for j in range(N):
                assert Sl2[i][j] == (-(N - 1) if i == j else 0)
        paley_skew_res.append({"p": p, "lift_order": N, "verified": True})

    # 2c) Classes 1 & 2 mod 4: Paley SYMMETRIC conference matrices (p == 1 mod 4) & bordered lifts (p + 1)
    paley_sym_res = []
    for p in (5, 13, 17, 29):
        Mp = [[legendre_symbol(j - i, p) for j in range(p)] for i in range(p)]
        for i in range(p):
            assert Mp[i][i] == 0 and sum(Mp[i]) == 0
            for j in range(p):
                assert Mp[i][j] == Mp[j][i]
        Mp2 = mat_mul_int(Mp, Mp)
        for i in range(p):
            for j in range(p):
                # M_p^2 = p*I_p - J_p => diag = p - 1, off-diag = -1
                assert Mp2[i][j] == ((p - 1) if i == j else -1)
        N = p + 1
        C_lift = [[0] * N for _ in range(N)]
        for j in range(1, N):
            C_lift[0][j] = 1
            C_lift[j][0] = 1
        for i in range(p):
            for j in range(p):
                C_lift[1 + i][1 + j] = Mp[i][j]
        Cl2 = mat_mul_int(C_lift, C_lift)
        for i in range(N):
            for j in range(N):
                assert Cl2[i][j] == ((N - 1) if i == j else 0)
        paley_sym_res.append({"p": p, "lift_order": N, "verified": True})

    # 2d) Exhaustive ZERO-TOLERANCE audits of BOTH real {+-1} and purely imaginary {+-i} on K_4, K_5, K_6
    def audit_min_rho_sq_exact(n: int, mode: str, expected_min_sq: int) -> dict:
        pairs = [(i, j) for i in range(1, n) for j in range(i + 1, n)]
        m_bits = len(pairs)
        exact_min_count = 0
        thresh = Fraction(expected_min_sq)
        for mask in range(1 << m_bits):
            M = [[0] * n for _ in range(n)]
            for j in range(1, n):
                M[0][j] = 1
                M[j][0] = 1 if mode == "real" else -1
            for bit, (u, v) in enumerate(pairs):
                s = -1 if ((mask >> bit) & 1) else 1
                M[u][v] = s
                M[v][u] = s if mode == "real" else -s
            if mode == "real":
                Sq = mat_mul_int(M, M)
            else:
                # (i*S)^2 = -S^2
                S2 = mat_mul_int(M, M)
                Sq = [[-S2[i][j] for j in range(n)] for i in range(n)]
            p_sq = faddeev_leverrier_int(Sq)
            c_bound = Fraction(1) + max(abs(Fraction(c)) for c in p_sq[:-1])
            has_ge, max_eq = has_root_ge(p_sq, thresh, c_bound)
            assert has_ge, f"Found {mode} K_{n} matrix with rho^2 < {expected_min_sq}!"
            if max_eq:
                exact_min_count += 1
        assert exact_min_count >= 1
        return {
            "n": n,
            "mode": mode,
            "switching_classes": 1 << m_bits,
            "certified_exact_min_rho_sq": expected_min_sq,
            "minimizer_classes": exact_min_count,
        }

    k4_real = audit_min_rho_sq_exact(4, "real", 5)
    k4_imag = audit_min_rho_sq_exact(4, "imag", 3)
    k5_real = audit_min_rho_sq_exact(5, "real", 5)
    k5_imag = audit_min_rho_sq_exact(5, "imag", 7)
    k6_real = audit_min_rho_sq_exact(6, "real", 5)
    k6_imag = audit_min_rho_sq_exact(6, "imag", 7)

    return {
        "recursive_doubling_and_deletion": doubling_res,
        "paley_skew_conference_and_lifts": paley_skew_res,
        "paley_symmetric_conference_and_lifts": paley_sym_res,
        "exhaustive_exact_zero_tol_audits": {
            "K4_real": k4_real,
            "K4_imag": k4_imag,
            "K5_real": k5_real,
            "K5_imag": k5_imag,
            "K6_real": k6_real,
            "K6_imag": k6_imag,
        },
    }


def main() -> int:
    no_write = "--no-write" in sys.argv
    this_file = pathlib.Path(__file__).resolve()
    f_hits, d_hits = audit_zero_float_ast(this_file)

    s1 = suite1_godsil_gutman_imaginary_and_bilu_linial()
    s2 = suite2_four_class_mod4_duality_and_exhaustive_audits()

    out = {
        "paper_id": "ARR-2026-6Y8RXZETTK8HTT8B",
        "ast_floats": f_hits,
        "ast_divs": d_hits,
        "suite1_godsil_gutman_and_bilu_linial": s1,
        "suite2_four_class_mod4_duality": s2,
        "all_passed": True,
    }
    if not no_write:
        data_dir = this_file.parent.parent.parent.joinpath("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        data_dir.joinpath("imaginary_bilu_linial_verification.json").write_text(
            json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n"
        )

    print(
        f"AST_FLOATS={f_hits} | AST_DIVS={d_hits} | "
        f"GG_IMAG=5/5 | PETERSEN_WITNESS=True | DOUBLING_T2_5=4/4 | "
        f"PALEY_SKEW=5/5 | PALEY_SYM=4/4 | "
        f"K4(R=5,I=3) | K5(R=5,I=7) | K6(R=5,I=7) | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
