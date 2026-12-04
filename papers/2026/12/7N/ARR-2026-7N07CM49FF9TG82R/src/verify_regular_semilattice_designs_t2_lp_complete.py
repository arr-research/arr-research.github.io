#!/usr/bin/env python3
"""
Exact zero-float pure-Q verifier for OV-64 (ARR-2026-7N07CM49FF9TG82R):
  Exact Closed-Form Solutions of the Non-Trivial t = 2 Combinatorial LP Bound
  in Regular Semilattices, Universal Rao- and Fisher-Beating Infinite Families,
  and Complete Delsarte Audits (extending Kiermaier & Klawuhn, arXiv:2612.00648).

Verifies 4 exact modules with AST_AUDIT == (0, 0, 0):
  M1. Complete pure-Q primal AND dual LP optimality audit of all 6 paper examples
      (4-(24,12,lambda) including Delsarte primal feasibility proving Comb == Delsarte,
      OA(N,7,2,4) comb + Delsarte, 6-(19,9,lambda) comb + Delsarte, OA(N,5,2,2)),
      checking a_0 = 1, a_i >= 0, exact binomial transform w, exact Eberlein/Krawtchouk
      dual vector ahat, and exact rational dual optimality certificates proving
      dual_obj == primal_obj on all 6 rows.
  M2. Unified q-analog adjacent-pair theorem across 25 schemes (9 Johnson,
      7 q-Johnson for q=2,3 comprising 3 short v >= 2m schemes collapsing to Cor. 5
      and 4 over-half-rank v < 2m schemes J_2(7,4), J_2(8,5), J_2(9,5), J_3(7,4)
      recovering exact k* = 2m - v and the orthogonal-complement short scheme bound
      theta'(0)/theta'(2) of J_q(v, v-m), plus universal strict Cor. 5 check on short
      q-Johnson schemes and 9 Hamming H(m,v) including ternary non-multiples H(5,3), H(8,3)),
      verifying f_k^(q)(s) >= 0, exact Corollary 5 threshold equivalence at k=0,
      tie-aware primal-dual LP optimality (all r=0..m constraints), and Rao/Fisher beats.
  M3. Universal two-parameter v-ary Hamming Rao-beating family H(v*j, v):
      exact closed form B* = (v-1)*m + v strictly beating Rao 1 + (v-1)*m by
      v - 1 for all v in 2..6, j in 2..6 (25 pairs), plus odd binary Hamming
      parity oscillation H(2j+1, 2): B* = 2j + 2 = Rao for j in 2..10, plus exact
      low-r (r=3,4) polynomial degree, strict positivity, and printed coefficient
      vector verification, plus exact pure-Q Remark 3.2 O(j^-1) coefficient check
      (1/2, 5/2, 8, 21 for r = 3, 4, 5, 6).
  M4. Universal balanced Johnson Fisher-beating family J(2m, m) for all
      m in 3..18 (both parities, including m = 3 boundary J(6,3)):
        m = 2p:   B* = (p+1)(4p-1)/p = 2m + 3 - 2/m > 2m,
        m = 2p+1: B* = (p+1)(4p+1)/p = 2m + 3 + 2/(m-1) > 2m,
      with exact closed-form 2-point primals satisfying all r = 0..m constraints
      and exact low-r (r=3..6) polynomial positivity for both parities.
"""

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def self_ast_audit(filepath: Path | None = None) -> tuple[int, int, int]:
    """Return (float_literals, forbidden_imports, true_divisions); must equal (0, 0, 0)."""
    target = Path(__file__) if filepath is None else filepath
    tree = ast.parse(target.read_text(encoding="utf-8"))
    banned_calls = {"float", "complex"}
    banned_mods = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random", "statistics"}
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
    return (floats, bad_imports, true_divs)


def finv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - i + 1
        den *= i
    return num // den


def qnum(n: int, q: int) -> int:
    return n if q == 1 else (q**n - 1) // (q - 1)


def qbin(n: int, k: int, q: int) -> int:
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(k):
        num *= qnum(n - i, q)
        den *= qnum(i + 1, q)
    assert num % den == 0
    return num // den


def verify_comb_dual_cert(
    m: int, t: int, rhs_coeff: list[Fraction], a_vec: list[Fraction], y_dual: list[Fraction]
) -> None:
    """Verify exact rational dual optimality certificate for combinatorial LP."""
    assert len(y_dual) == m + 1 and y_dual[0] == 0
    assert all(y_dual[r] >= 0 for r in range(t + 1, m + 1))
    for i in range(1, m + 1):
        lhs = sum(y_dual[r] * (Fraction(comb(m - i, r)) - rhs_coeff[r]) for r in range(1, m + 1))
        assert lhs <= Fraction(1), f"Comb dual fail at i={i}: {lhs} > 1"
    dual_obj = Fraction(1) - sum(
        y_dual[r] * (Fraction(comb(m, r)) - rhs_coeff[r]) for r in range(1, m + 1)
    )
    assert dual_obj == sum(a_vec), f"Comb dual obj {dual_obj} != {sum(a_vec)}"


def verify_delsarte_dual_cert(
    m: int, t: int, Qmat: list[list[Fraction]], a_vec: list[Fraction], y_dual: list[Fraction]
) -> None:
    """Verify exact rational dual optimality certificate for Delsarte LP."""
    assert len(y_dual) == m + 1 and y_dual[0] == 0
    assert all(y_dual[k] >= 0 for k in range(t + 1, m + 1))
    for i in range(1, m + 1):
        lhs = sum(y_dual[k] * Qmat[k][i] for k in range(1, m + 1))
        assert lhs <= Fraction(1), f"Delsarte dual fail at i={i}: {lhs} > 1"
    dual_obj = Fraction(1) - sum(y_dual[k] * Qmat[k][0] for k in range(1, m + 1))
    assert dual_obj == sum(a_vec), f"Delsarte dual obj {dual_obj} != {sum(a_vec)}"


def audit_johnson(
    v: int,
    m: int,
    t: int,
    a_vec: list[Fraction],
    w_exp: list[Fraction],
    ahat_exp: list[Fraction],
    y_dual: list[Fraction],
    is_delsarte: bool,
    also_delsarte_primal_feasible: bool = False,
) -> None:
    assert len(a_vec) == m + 1
    assert a_vec[0] == Fraction(1)
    assert all(x >= 0 for x in a_vec)
    N_tot = sum(a_vec)
    w = [sum(comb(m - i, r) * a_vec[i] for i in range(m + 1)) for r in range(m + 1)]
    assert w == w_exp
    rhs_coeff = [Fraction(comb(m, r) * comb(v - r, m - r), comb(v, m)) for r in range(m + 1)]
    assert all(w[r] == rhs_coeff[r] * N_tot for r in range(t + 1))
    assert all(w[r] >= rhs_coeff[r] * N_tot for r in range(t + 1, m + 1))
    Qmat: list[list[Fraction]] = []
    ahat: list[Fraction] = []
    for k in range(m + 1):
        mu_k = 1 if k == 0 else comb(v, k) - comb(v, k - 1)
        row: list[Fraction] = []
        val = Fraction(0)
        for i in range(m + 1):
            vi = comb(m, i) * comb(v - m, i)
            E_ik = sum(
                ((-1) ** j) * comb(k, j) * comb(m - k, i - j) * comb(v - m - k, i - j)
                for j in range(i + 1)
            )
            qki = Fraction(mu_k * E_ik, vi)
            row.append(qki)
            val += qki * a_vec[i]
        Qmat.append(row)
        ahat.append(val)
    assert ahat == ahat_exp
    if is_delsarte:
        assert all(ahat[k] == 0 for k in range(1, t + 1))
        assert all(ahat[k] >= 0 for k in range(t + 1, m + 1))
        verify_delsarte_dual_cert(m, t, Qmat, a_vec, y_dual)
    else:
        if also_delsarte_primal_feasible:
            assert all(ahat[k] == 0 for k in range(1, t + 1))
            assert all(ahat[k] >= 0 for k in range(t + 1, m + 1))
        verify_comb_dual_cert(m, t, rhs_coeff, a_vec, y_dual)


def audit_hamming(
    m: int,
    q: int,
    t: int,
    a_vec: list[Fraction],
    w_exp: list[Fraction],
    ahat_exp: list[Fraction],
    y_dual: list[Fraction],
    is_delsarte: bool,
) -> None:
    assert len(a_vec) == m + 1
    assert a_vec[0] == Fraction(1)
    assert all(x >= 0 for x in a_vec)
    N_tot = sum(a_vec)
    w = [sum(comb(m - i, r) * a_vec[i] for i in range(m + 1)) for r in range(m + 1)]
    assert w == w_exp
    rhs_coeff = [Fraction(comb(m, r), q**r) for r in range(m + 1)]
    assert all(w[r] == rhs_coeff[r] * N_tot for r in range(t + 1))
    assert all(w[r] >= rhs_coeff[r] * N_tot for r in range(t + 1, m + 1))
    Qmat: list[list[Fraction]] = []
    ahat: list[Fraction] = []
    for k in range(m + 1):
        row: list[Fraction] = []
        val = Fraction(0)
        for i in range(m + 1):
            K_ki = Fraction(
                sum(((-1) ** j) * ((q - 1) ** (k - j)) * comb(i, j) * comb(m - i, k - j) for j in range(k + 1))
            )
            row.append(K_ki)
            val += K_ki * a_vec[i]
        Qmat.append(row)
        ahat.append(val)
    assert ahat == ahat_exp
    if is_delsarte:
        assert all(ahat[k] == 0 for k in range(1, t + 1))
        assert all(ahat[k] >= 0 for k in range(t + 1, m + 1))
        verify_delsarte_dual_cert(m, t, Qmat, a_vec, y_dual)
    else:
        verify_comb_dual_cert(m, t, rhs_coeff, a_vec, y_dual)


def solve_t2_adjacent_pair(m: int, q: int, th: list[int]) -> tuple[int, Fraction, bool, list[int]]:
    """
    Evaluate all adjacent-pair dual certificates f_k^(q)(s) = ([s]_q - [k]_q)([s]_q - [k+1]_q)
    for k = 0..m-2, assert Corollary 5 threshold equivalence at k = 0, and verify exact
    primal-dual LP optimality (all r = 0..m constraints) across tied maximizers.
    Returns (first_feasible_k_star, B_star, is_nontrivial_over_lambda1, feasible_tied_ks).
    """
    best_B = Fraction(0)
    candidates: list[tuple[int, Fraction]] = []
    nu1m = qbin(m, 1, q)
    nu2m = qbin(m, 2, q)
    qm = qnum(m, q)
    triv_bound = Fraction(th[0], th[2])
    cor5_holds = Fraction(nu1m) <= Fraction(th[0] - th[2], th[1] - th[2])
    for k in range(m - 1):
        qk = qnum(k, q)
        qk1 = qnum(k + 1, q)
        for s in range(m + 1):
            qs = qnum(s, q)
            fk = (qs - qk) * (qs - qk1)
            assert fk >= 0
            assert (fk == 0) == (s == k or s == k + 1)
            assert fk == q * (q + 1) * qbin(s, 2, q) + (1 - qk - qk1) * qbin(s, 1, q) + qk * qk1
        cB = (
            q * (q + 1) * nu2m * Fraction(th[2], th[0])
            + (1 - qk - qk1) * nu1m * Fraction(th[1], th[0])
            + Fraction(qk * qk1)
        )
        c0 = Fraction((qm - qk) * (qm - qk1))
        if k == 0:
            B0 = c0 * finv(cB)
            assert B0 == triv_bound
            b1_0 = nu1m * (Fraction(th[1], th[0]) * B0 - Fraction(1))
            b0_0 = (B0 - Fraction(1)) - b1_0
            assert (b0_0 >= 0) == cor5_holds
        if cB > 0:
            B = c0 * finv(cB)
            candidates.append((k, B))
            if B > best_B:
                best_B = B

    feasible_ks: list[int] = []
    for k, B in candidates:
        if B != best_B:
            continue
        qk = qnum(k, q)
        qk1 = qnum(k + 1, q)
        rhs1 = nu1m * (Fraction(th[1], th[0]) * B - Fraction(1))
        bk1 = (rhs1 - qk * (B - Fraction(1))) * finv(Fraction(qk1 - qk))
        bk = (B - Fraction(1)) - bk1
        ok_all = bk >= 0 and bk1 >= 0
        if ok_all:
            for r in range(m + 1):
                lhs_r = qbin(k, r, q) * bk + qbin(k + 1, r, q) * bk1 + Fraction(qbin(m, r, q))
                rhs_r = qbin(m, r, q) * Fraction(th[r], th[0]) * B
                if r <= 2 and lhs_r != rhs_r:
                    ok_all = False
                if r > 2 and lhs_r < rhs_r:
                    ok_all = False
        if ok_all:
            feasible_ks.append(k)

    assert len(feasible_ks) >= 1, f"No feasible maximizer at best_B={best_B}"
    assert (best_B > triv_bound) == (not cor5_holds)
    return feasible_ks[0], best_B, (best_B > triv_bound), feasible_ks


def check_m1_paper_examples() -> dict:
    # 1. 4-(24,12,lambda) combinatorial LP (also Delsarte optimal!)
    audit_johnson(
        24, 12, 4,
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(560, 67), Fraction(11648, 67),
         Fraction(0), Fraction(7360, 67), Fraction(2905, 67), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(22540, 67), Fraction(135240, 67), Fraction(355740, 67), Fraction(539000, 67), Fraction(519750, 67),
         Fraction(336392, 67), Fraction(159124, 67), Fraction(69192, 67), Fraction(33725, 67), Fraction(220),
         Fraction(66), Fraction(12), Fraction(1)],
        [Fraction(22540, 67), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1456084, 33),
         Fraction(8824088, 67), Fraction(178296), Fraction(20349342, 67), Fraction(6760390, 11),
         Fraction(50992656, 67), Fraction(1545232, 3), Fraction(10400600, 67)],
        [Fraction(0), Fraction(12397, 67), Fraction(-11753, 134), Fraction(4347, 134), Fraction(-483, 67),
         Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        is_delsarte=False,
        also_delsarte_primal_feasible=True,
    )
    # 2. OA(N,7,2,4) combinatorial LP
    audit_hamming(
        7, 2, 4,
        [Fraction(1), Fraction(0), Fraction(21, 4), Fraction(35, 2), Fraction(0), Fraction(21, 2), Fraction(7, 4), Fraction(0)],
        [Fraction(36), Fraction(126), Fraction(189), Fraction(315, 2), Fraction(315, 4), Fraction(105, 4), Fraction(7), Fraction(1)],
        [Fraction(36), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(84), Fraction(28), Fraction(-20)],
        [Fraction(0), Fraction(8), Fraction(-8), Fraction(36, 5), Fraction(-24, 5), Fraction(0), Fraction(0), Fraction(0)],
        is_delsarte=False,
    )
    # 3. OA(N,7,2,4) Delsarte LP
    audit_hamming(
        7, 2, 4,
        [Fraction(1), Fraction(0), Fraction(9), Fraction(40, 3), Fraction(25, 3), Fraction(8), Fraction(3), Fraction(0)],
        [Fraction(128, 3), Fraction(448, 3), Fraction(224), Fraction(560, 3), Fraction(280, 3), Fraction(30), Fraction(7), Fraction(1)],
        [Fraction(128, 3), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(64), Fraction(64, 3), Fraction(0)],
        [Fraction(0), Fraction(-2, 3), Fraction(-2, 3), Fraction(-1, 3), Fraction(-1, 3), Fraction(0), Fraction(0), Fraction(1, 3)],
        is_delsarte=True,
    )
    # 4. 6-(19,9,lambda) combinatorial LP
    audit_johnson(
        19, 9, 6,
        [Fraction(1), Fraction(0), Fraction(0), Fraction(210), Fraction(315, 2), Fraction(567), Fraction(105), Fraction(90), Fraction(0), Fraction(0)],
        [Fraction(2261, 2), Fraction(9639, 2), Fraction(8568), Fraction(8232), Fraction(9261, 2), Fraction(3087, 2), Fraction(294), Fraction(36), Fraction(9), Fraction(1)],
        [Fraction(2261, 2), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(63954), Fraction(138567, 2), Fraction(-41990)],
        [Fraction(0), Fraction(969), Fraction(-1615, 2), Fraction(646), Fraction(-969, 2), Fraction(323), Fraction(-323, 2), Fraction(0), Fraction(0), Fraction(0)],
        is_delsarte=False,
    )
    # 5. 6-(19,9,lambda) Delsarte LP
    audit_johnson(
        19, 9, 6,
        [Fraction(1), Fraction(0), Fraction(60), Fraction(420), Fraction(945), Fraction(1302), Fraction(630), Fraction(180), Fraction(15), Fraction(0)],
        [Fraction(3553), Fraction(15147), Fraction(26928), Fraction(25872), Fraction(14553), Fraction(4851), Fraction(924), Fraction(96), Fraction(9), Fraction(1)],
        [Fraction(3553), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(42636), Fraction(46189), Fraction(0)],
        [Fraction(0), Fraction(-33, 52), Fraction(-33, 52), Fraction(-9, 26), Fraction(-9, 26), Fraction(-7, 52), Fraction(-7, 52), Fraction(0), Fraction(0), Fraction(3, 52)],
        is_delsarte=True,
    )
    # 6. OA(N,5,2,2) combinatorial LP
    audit_hamming(
        5, 2, 2,
        [Fraction(1), Fraction(0), Fraction(0), Fraction(5), Fraction(0), Fraction(0)],
        [Fraction(6), Fraction(15), Fraction(15), Fraction(10), Fraction(5), Fraction(1)],
        [Fraction(6), Fraction(0), Fraction(0), Fraction(20), Fraction(10), Fraction(-4)],
        [Fraction(0), Fraction(4), Fraction(-2), Fraction(0), Fraction(0), Fraction(0)],
        is_delsarte=False,
    )
    return {"pass": True, "examples_verified": 6, "dual_optimality_certified": 6}


def check_m2_unified_schemes() -> dict:
    johnson_expected = (
        (7, 3, 0, Fraction(7)),
        (8, 4, 1, Fraction(21, 2)),
        (9, 4, 1, Fraction(27, 2)),
        (10, 4, 1, Fraction(15)),
        (10, 5, 2, Fraction(27, 2)),
        (12, 5, 1, Fraction(264, 19)),
        (12, 6, 2, Fraction(44, 3)),
        (14, 7, 3, Fraction(52, 3)),
        (16, 6, 1, Fraction(16)),
    )
    for v, m, k_exp, B_exp in johnson_expected:
        th = [comb(v - r, m - r) for r in range(m + 1)]
        ks, Bs, _, tied_ks = solve_t2_adjacent_pair(m, 1, th)
        assert Bs == B_exp and k_exp in tied_ks and ks == k_exp

    qjohnson_records = {}
    qjohnson_cases = (
        (6, 3, 2, 0, Fraction(93)),
        (7, 3, 2, 0, Fraction(381)),
        (8, 4, 2, 0, Fraction(2159, 7)),
        (7, 4, 2, 1, Fraction(381)),
        (8, 5, 2, 2, Fraction(10795, 7)),
        (9, 5, 2, 1, Fraction(1241)),
        (7, 4, 3, 1, Fraction(7651)),
    )
    over_half_rank_qj = 0
    for v, m, q, k_exp, B_exp in qjohnson_cases:
        th = [qbin(v - r, m - r, q) for r in range(m + 1)]
        ks, Bs, is_nt, _ = solve_t2_adjacent_pair(m, q, th)
        triv = Fraction(th[0], th[2])
        assert (ks, Bs) == (k_exp, B_exp)
        is_short = v >= 2 * m
        if is_short:
            assert ks == 0 and not is_nt and Bs == triv
            dual_triv = triv
        else:
            # Algebraic LP duality (Prop. 2.3(b), valid for every integer q >= 2):
            # J_q(v, m) with m + 2 <= v < 2m attains k* = 2m - v and recovers the exact trivial
            # lambda' >= 1 bound of the complementary short scheme J_q(v, v - m).
            assert ks == 2 * m - v and ks >= 1 and is_nt and Bs > triv
            m_dual = v - m
            d_shift = 2 * m - v
            dual_triv = Fraction(qbin(v, m_dual, q), qbin(v - 2, m_dual - 2, q))
            assert Bs == dual_triv
            # Explicitly check the q-Vandermonde polynomial RHS transfer identity P(q) = Q(q) for all 0 <= r <= m
            for r in range(m + 1):
                p_q = sum(
                    (q ** ((d_shift - r + j) * j))
                    * qbin(d_shift, r - j, q)
                    * qbin(m_dual, j, q)
                    * qbin(v - j, m_dual - j, q)
                    for j in range(max(0, r - d_shift), min(r, m_dual) + 1)
                )
                q_q = qbin(m, r, q) * qbin(v - r, m - r, q)
                assert p_q == q_q
            over_half_rank_qj += 1
        qjohnson_records[f"J_{q}({v},{m})"] = {
            "short": is_short,
            "k_star": ks,
            "B_star": str(Bs),
            "trivial_th0_over_th2": str(triv),
            "dual_short_trivial": str(dual_triv),
            "exceeds_raw_th0_over_th2": is_nt,
        }

    # Universal short q-Johnson Corollary 5 strictness audit across q in 2..5, m in 2..6, v in 2m..2m+3
    short_qj_grid_checked = 0
    for q in range(2, 6):
        for m in range(2, 7):
            for v in range(2 * m, 2 * m + 4):
                qm = qnum(m, q)
                qv = qnum(v, q)
                qm1 = qnum(m - 1, q)
                qv1 = qnum(v - 1, q)
                assert qm * qm < qv
                assert qm * qm * (qv1 - qm1) < qv * qv1 - qm * qm1
                short_qj_grid_checked += 1

    hamming_expected = (
        (4, 2, 1, Fraction(6)),
        (5, 2, 1, Fraction(6)),
        (6, 2, 2, Fraction(8)),
        (7, 2, 2, Fraction(8)),
        (8, 2, 3, Fraction(10)),
        (5, 3, 1, Fraction(27, 2)),
        (6, 3, 1, Fraction(15)),
        (8, 3, 2, Fraction(135, 7)),
        (9, 3, 2, Fraction(21)),
    )
    for m, v, k_exp, B_exp in hamming_expected:
        th = [v ** (m - r) for r in range(m + 1)]
        ks, Bs, _, tied_ks = solve_t2_adjacent_pair(m, 1, th)
        assert Bs == B_exp and k_exp in tied_ks and ks == k_exp
        # On odd binary Hamming H(2j+1, 2), both k = j-1 and k = j tie at B* = 2j+2
        if v == 2 and m % 2 == 1:
            j = (m - 1) // 2
            assert tied_ks == [j - 1, j]
    return {
        "pass": True,
        "schemes_verified": len(johnson_expected) + len(qjohnson_cases) + len(hamming_expected),
        "over_half_rank_qjohnson_count": over_half_rank_qj,
        "short_qjohnson_grid_checked": short_qj_grid_checked,
        "qjohnson_records": qjohnson_records,
    }


def poly_coeffs_in_t(vals: list[Fraction]) -> list[Fraction]:
    """Exact rational monomial coefficients of degree <= d polynomial given values at t = 0..d."""
    d = len(vals) - 1
    M = [[Fraction(t**k) for k in range(d + 1)] + [vals[t]] for t in range(d + 1)]
    for col in range(d + 1):
        piv = next(r for r in range(col, d + 1) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        inv_pv = finv(pv)
        M[col] = [x * inv_pv for x in M[col]]
        for r in range(d + 1):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(d + 2)]
    return [M[k][d + 1] for k in range(d + 1)]


def check_m3_hamming_infinite_families() -> dict:
    # Two-parameter family H(v*j, v) for v = 2..6, j = 2..6 (25 pairs, exact primal-dual check)
    checked_pairs = 0
    for v in range(2, 7):
        for j in range(2, 7):
            m = v * j
            th = [v ** (m - r) for r in range(m + 1)]
            ks, Bs, is_nt, _ = solve_t2_adjacent_pair(m, 1, th)
            B_formula = Fraction((v - 1) * m + v)
            rao = Fraction(1 + (v - 1) * m)
            assert ks == j - 1 and Bs == B_formula and is_nt
            assert Bs - rao == Fraction(v - 1)
            b_jm1 = (v - 1) * j
            b_j = (v - 1) * ((v - 1) * j + 1)
            for r in range(m + 1):
                lhs = Fraction(comb(j - 1, r) * b_jm1 + comb(j, r) * b_j + comb(m, r))
                rhs = Fraction(comb(m, r), v**r) * B_formula
                if r <= 2:
                    assert lhs == rhs
                else:
                    assert lhs >= rhs
            checked_pairs += 1

    # Odd binary Hamming parity oscillation H(2j+1, 2): B* = 2j + 2 = Rao for j = 2..10
    for j in range(2, 11):
        m = 2 * j + 1
        th = [2 ** (m - r) for r in range(m + 1)]
        _, Bs, is_nt, tied_ks = solve_t2_adjacent_pair(m, 1, th)
        assert Bs == Fraction(2 * j + 2) == Fraction(m + 1) and is_nt
        assert tied_ks == [j - 1, j]
        for r in range(m + 1):
            lhs = Fraction(comb(j, r) * (2 * j + 1) + comb(m, r))
            rhs = Fraction(comb(m, r) * (2 * j + 2), 2**r)
            if r <= 2:
                assert lhs == rhs
            else:
                assert lhs >= rhs

    # Exact low-r (r=3,4) polynomial degree, strict positivity, and printed coefficient check
    # in t = j - r >= 0 for H(2j,2) and H(2j+1,2) (sampling r + 4 points so top 2 coeffs must vanish).
    expected_even_polys = {
        3: [Fraction(32), Fraction(104, 3), Fraction(12), Fraction(4, 3)],
        4: [Fraction(500), Fraction(1775, 3), Fraction(770, 3), Fraction(145, 3), Fraction(10, 3)],
    }
    expected_odd_polys = {
        3: [Fraction(56), Fraction(146, 3), Fraction(14), Fraction(4, 3)],
        4: [Fraction(900), Fraction(905), Fraction(1010, 3), Fraction(55), Fraction(10, 3)],
    }
    for r in (3, 4):
        vals_even = [
            Fraction(
                (2**r) * (comb(r + t - 1, r) * (r + t) + comb(r + t, r) * (r + t + 1) + comb(2 * (r + t), r))
                - (2 * (r + t) + 2) * comb(2 * (r + t), r)
            )
            for t in range(r + 4)
        ]
        ce = poly_coeffs_in_t(vals_even)
        assert ce[-1] == 0 and ce[-2] == 0 and ce[-3] == 0
        assert ce[: r + 1] == expected_even_polys[r]
        assert ce[0] > 0 and all(c > 0 for c in ce[: r + 1])

        vals_odd = [
            Fraction(
                (2**r) * (comb(r + t, r) * (2 * (r + t) + 1) + comb(2 * (r + t) + 1, r))
                - (2 * (r + t) + 2) * comb(2 * (r + t) + 1, r)
            )
            for t in range(r + 4)
        ]
        co = poly_coeffs_in_t(vals_odd)
        assert co[-1] == 0 and co[-2] == 0 and co[-3] == 0
        assert co[: r + 1] == expected_odd_polys[r]
        assert co[0] > 0 and all(c > 0 for c in co[: r + 1])

    # Remark 3.2 exact pure-Q O(j^-1) asymptotic coefficient check for R_r(j) on H(2j, 2), r = 3..6:
    # Numerator of R_r(j) - 1 is P_r(j) = 2^r*(C(j-1,r)*j + C(j,r)*(j+1) + C(2j,r)) - (2j+2)*C(2j,r) (deg r),
    # Denominator is Q_r(j) = (2j+2)*C(2j,r) (deg r+1), so lim_{j->inf} j*(R_r(j) - 1) = lc(P_r)/lc(Q_r)
    # = 2^{r-1} * (1 - (r^2 + r + 2)/2^{r+1}) in {1/2, 5/2, 8, 21} for r = 3, 4, 5, 6.
    remark32_expected = {3: Fraction(1, 2), 4: Fraction(5, 2), 5: Fraction(8), 6: Fraction(21)}
    remark32_verified = {}
    for r, exp_coeff in remark32_expected.items():
        p_vals = [
            Fraction(
                (2**r) * (comb(j - 1, r) * j + comb(j, r) * (j + 1) + comb(2 * j, r))
                - (2 * j + 2) * comb(2 * j, r)
            )
            for j in range(r, 2 * r + 4)
        ]
        q_vals = [Fraction((2 * j + 2) * comb(2 * j, r)) for j in range(r, 2 * r + 4)]
        pc = poly_coeffs_in_t(p_vals)
        qc = poly_coeffs_in_t(q_vals)
        # P_r has degree r (coefficients above r vanish); Q_r has degree r + 1
        assert all(c == 0 for c in pc[r + 1 :]) and pc[r] != 0
        assert all(c == 0 for c in qc[r + 2 :]) and qc[r + 1] != 0
        exact_j_inv_coeff = pc[r] * finv(qc[r + 1])
        formula_coeff = Fraction(2 ** (r - 1)) * (Fraction(1) - Fraction(r * r + r + 2, 2 ** (r + 1)))
        assert exact_j_inv_coeff == formula_coeff == exp_coeff
        remark32_verified[str(r)] = str(exact_j_inv_coeff)

    return {
        "pass": True,
        "v_ary_pairs_verified": checked_pairs,
        "odd_binary_j_range": "2..10",
        "low_r_polys_certified": True,
        "remark_3_2_j_inv_coeffs": remark32_verified,
    }


def check_m4_balanced_johnson_family() -> dict:
    # Verify exact closed form for BOTH parities of J(2m, m), m = 3..18 (including m=3 boundary J(6,3))
    rows = {}
    for m in range(3, 19):
        v = 2 * m
        th = [comb(v - r, m - r) for r in range(m + 1)]
        ks, Bs, is_nt, _ = solve_t2_adjacent_pair(m, 1, th)
        assert is_nt and Bs > Fraction(v)
        if m % 2 == 0:
            p_half = m // 2
            B_exp = Fraction((p_half + 1) * (4 * p_half - 1), p_half)
            assert ks == p_half - 1 and Bs == B_exp
            assert Bs - Fraction(v) == Fraction(3 * p_half - 1, p_half)
            b_k = Fraction(p_half)
            b_k1 = Fraction((3 * p_half - 1) * (p_half + 1), p_half)
        else:
            p_half = (m - 1) // 2
            B_exp = Fraction((p_half + 1) * (4 * p_half + 1), p_half)
            assert ks == p_half and Bs == B_exp
            assert Bs - Fraction(v) == Fraction(3 * p_half + 1, p_half)
            b_k = Fraction((2 * p_half + 1) * (3 * p_half + 1), 2 * p_half)
            b_k1 = Fraction((2 * p_half + 1) * (p_half + 1), 2 * p_half)
        for r in range(m + 1):
            lhs = comb(ks, r) * b_k + comb(ks + 1, r) * b_k1 + Fraction(comb(m, r))
            rhs = Fraction(comb(m, r) * comb(v - r, m - r), comb(v, m)) * B_exp
            if r <= 2:
                assert lhs == rhs
            else:
                assert lhs >= rhs
        if m <= 10:
            rows[f"J({v},{m})"] = {"k_star": ks, "B_star": str(B_exp), "fisher": v, "excess": str(B_exp - Fraction(v))}

    # Exact low-r (r=3..6) polynomial degree (2*r + 1) and strict positivity in t >= 0 for J(2m,m) both parities.
    # Both cleared differences have a priori degree <= 2*r + 2 and exact degree 2*r + 1 after leading-term
    # cancellation; sampling 2*r + 4 points uniquely recovers all monomial coefficients, confirming the top two
    # vanish, coeffs[2*r + 1] > 0, and every coefficient through t^(2*r + 1) is strictly positive.
    for r in (3, 4, 5, 6):
        deg = 2 * r + 2
        vals_even = []
        for t in range(deg + 2):
            p = r + t
            m = 2 * p
            lhs = (comb(p - 1, r) * p * p + comb(p, r) * (p + 1) * (3 * p - 1) + comb(m, r) * p) * comb(2 * m, r)
            rhs = comb(m, r) * comb(m, r) * (p + 1) * (4 * p - 1)
            vals_even.append(Fraction(lhs - rhs))
        coeffs_even = poly_coeffs_in_t(vals_even)
        assert coeffs_even[-1] == 0 and coeffs_even[-2] == 0
        assert coeffs_even[2 * r + 1] > 0 and all(c > 0 for c in coeffs_even[: 2 * r + 2])

        p0 = max(2, r - 1)
        vals_odd = []
        for t in range(deg + 2):
            p = p0 + t
            m = 2 * p + 1
            lhs = (
                comb(p, r) * (2 * p + 1) * (3 * p + 1)
                + comb(p + 1, r) * (p + 1) * (2 * p + 1)
                + comb(m, r) * 2 * p
            ) * comb(2 * m, r)
            rhs = 2 * comb(m, r) * comb(m, r) * (p + 1) * (4 * p + 1)
            vals_odd.append(Fraction(lhs - rhs))
        coeffs_odd = poly_coeffs_in_t(vals_odd)
        assert coeffs_odd[-1] == 0 and coeffs_odd[-2] == 0
        assert coeffs_odd[2 * r + 1] > 0 and all(c > 0 for c in coeffs_odd[: 2 * r + 2])

    return {"pass": True, "m_range": "3..18", "low_r_polys_certified": True, "sample_rows": rows}


def build_report() -> dict:
    ast_audit = self_ast_audit()
    assert ast_audit == (0, 0, 0), f"AST audit failed: {ast_audit}"
    report = {
        "arr_id": "ARR-2026-7N07CM49FF9TG82R",
        "source_paper": "arXiv:2612.00648",
        "source_authors": "Michael Kiermaier and Lukas Klawuhn",
        "ast_audit": list(ast_audit),
        "M1_paper_examples": check_m1_paper_examples(),
        "M2_unified_schemes": check_m2_unified_schemes(),
        "M3_hamming_infinite_families": check_m3_hamming_infinite_families(),
        "M4_balanced_johnson_family": check_m4_balanced_johnson_family(),
    }
    assert all(
        report[k]["pass"]
        for k in ("M1_paper_examples", "M2_unified_schemes", "M3_hamming_infinite_families", "M4_balanced_johnson_family")
    )
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    report["sha256"] = digest
    return report


def main() -> None:
    report = build_report()
    ast_audit = tuple(report["ast_audit"])
    digest = report["sha256"]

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
    print("M1 (6/6 Paper Examples Primal+Dual Optimality + Delsarte Equality Certified): PASS")
    print(f"M2 ({report['M2_unified_schemes']['schemes_verified']} Schemes + {report['M2_unified_schemes']['over_half_rank_qjohnson_count']} Over-Half-Rank Dual q-Johnson + {report['M2_unified_schemes']['short_qjohnson_grid_checked']} Short q-Johnson Grid): PASS")
    print(f"M3 ({report['M3_hamming_infinite_families']['v_ary_pairs_verified']} H(vj,v) + Odd H(2j+1,2) + Low-r Polys + Remark 3.2): PASS")
    print("M4 (Balanced Johnson J(2m,m) m=3..18 Both Parities + Low-r Polys): PASS")
    print(f"SCRIPT_BYTES={len(script_bytes)} SCRIPT_SHA256={script_sha}")
    print(f"CERT_SHA256={cert_sha} REPORT_CANONICAL_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
