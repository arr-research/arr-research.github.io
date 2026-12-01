#!/usr/bin/env python3
"""
verify_bilu_linial_all_degree.py — Zero-Float Exact Verification Suite for Frontier F41
(ARR-2026-70Q0CR79D69E28MD)

Pure Python stdlib (int, fractions.Fraction, math.isqrt).
ZERO float literals, ZERO floating-point arithmetic, ZERO external dependencies.
Performs exact quadratic-field Q(sqrt(d - 1)) Gauss-Jordan matrix inversion,
exact finite-height seed-graph audits, exact AM-HM parabolic-escape blow-up
certificates, switching-invariance audits, and exact quantitative spectral excess
eps_{d, m} > 0 certificates. Supports read-only `--no-write` mode.
"""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Exact Quadratic Field Q(sqrt(D)) Arithmetic (D = d - 1 >= 2)
# Represents a + b * sqrt(D) with a, b in Q (exact Fractions).
# ---------------------------------------------------------------------------

class QSqrt:
    __slots__ = ("a", "b", "D")

    def __init__(self, a: Fraction | int, b: Fraction | int, D: int):
        self.D = D
        r = math.isqrt(D)
        if r * r == D:
            # Collapse exact square D = r^2 into Q!
            self.a = Fraction(a) + Fraction(b) * r
            self.b = Fraction(0)
        else:
            self.a = Fraction(a)
            self.b = Fraction(b)

    def __add__(self, other: QSqrt) -> QSqrt:
        assert self.D == other.D
        return QSqrt(self.a + other.a, self.b + other.b, self.D)

    def __sub__(self, other: QSqrt) -> QSqrt:
        assert self.D == other.D
        return QSqrt(self.a - other.a, self.b - other.b, self.D)

    def __neg__(self) -> QSqrt:
        return QSqrt(-self.a, -self.b, self.D)

    def __mul__(self, other: QSqrt) -> QSqrt:
        assert self.D == other.D
        return QSqrt(
            self.a * other.a + self.b * other.b * self.D,
            self.a * other.b + self.b * other.a,
            self.D,
        )

    def inv(self) -> QSqrt:
        norm = self.a * self.a - self.b * self.b * self.D
        assert norm != 0, "Zero division in Q(sqrt(D))"
        return QSqrt(self.a / norm, -self.b / norm, self.D)

    def __truediv__(self, other: QSqrt) -> QSqrt:
        return self * other.inv()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QSqrt):
            return False
        return self.D == other.D and self.a == other.a and self.b == other.b

    def is_zero(self) -> bool:
        return self.a == 0 and self.b == 0

    def is_positive(self) -> bool:
        """Exact sign test a + b * sqrt(D) > 0 without any floating point!"""
        a, b, D = self.a, self.b, self.D
        if a == 0 and b == 0:
            return False
        if a >= 0 and b >= 0:
            return True
        if a <= 0 and b <= 0:
            return False
        if a > 0 and b < 0:
            return a * a > b * b * D
        # a < 0 and b > 0
        return b * b * D > a * a

    def is_nonnegative(self) -> bool:
        return self.is_zero() or self.is_positive()

    def gt(self, other: QSqrt) -> bool:
        return (self - other).is_positive()

    def ge(self, other: QSqrt) -> bool:
        return (self - other).is_nonnegative()

    def rational_approx_str(self, scale: int = 10**9) -> str:
        """Exact integer floor approximation of (a + b*sqrt(D)) * scale / scale via integer isqrt."""
        # Use exact integer square root of D * (scale^2 * den^2)
        den = self.a.denominator * self.b.denominator
        # value = (a_num * b_den + b_num * a_den * sqrt(D)) / den
        # Let's compute floor(val * scale) using integer isqrt:
        A = self.a * scale
        B = self.b * scale
        # floor(A) + floor(B*sqrt(D)) approximately (for reporting only; assertions use exact is_positive!)
        p = B.numerator
        q = B.denominator
        sgn = 1 if p >= 0 else -1
        # sgn * isqrt(p^2 * D) // q
        b_int = sgn * (math.isqrt(p * p * self.D) // q)
        a_int = A.numerator // A.denominator
        tot = a_int + b_int
        return f"{tot}/{scale}"

    def floor_rational(self, scale: int = 10**18) -> QSqrt:
        """Certified sound rational lower bound q <= a + b*sqrt(D) in Q (as QSqrt(q, 0, D)),
        computed with 100% exact integer isqrt and ZERO floating-point arithmetic."""
        A = self.a * scale
        a_fl = A.numerator // A.denominator
        B = self.b * scale
        p = B.numerator
        q = B.denominator
        if p == 0:
            b_fl = 0
        elif p > 0:
            b_fl = math.isqrt(p * p * self.D) // q
        else:
            s_ceil = (math.isqrt(p * p * self.D) + 1 + q - 1) // q
            b_fl = -s_ceil
        lb = QSqrt(Fraction(a_fl + b_fl, scale), 0, self.D)
        assert self.ge(lb), "Soundness check failed for floor_rational"
        return lb

    def ceil_rational(self, scale: int = 10**18) -> QSqrt:
        """Certified sound rational upper bound q >= a + b*sqrt(D) in Q (as QSqrt(q, 0, D)),
        computed via -((-self).floor_rational(scale)) with ZERO floating point."""
        ub = -((-self).floor_rational(scale))
        assert ub.ge(self), "Soundness check failed for ceil_rational"
        return ub


def invert_entry_00(M: List[List[QSqrt]], D: int) -> QSqrt:
    """Exact Gauss-Jordan solver for M * x = e_0 over Q(sqrt(D)), returning x[0] = (M^{-1})_{0,0}."""
    n = len(M)
    zero = QSqrt(0, 0, D)
    one = QSqrt(1, 0, D)
    aug = [row[:] + [one if i == 0 else zero] for i, row in enumerate(M)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if not aug[r][col].is_zero():
                piv = r
                break
        assert piv is not None, "Singular matrix in exact Q(sqrt(D)) solve"
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = aug[col][col].inv()
        for c in range(col, n + 1):
            aug[col][c] = aug[col][c] * inv_p
        for r in range(n):
            if r != col and not aug[r][col].is_zero():
                fac = aug[r][col]
                for c in range(col, n + 1):
                    aug[r][c] = aug[r][c] - fac * aug[col][c]
    return aug[0][n]


def build_reduced_seed_matrix(d: int, m: int, sgn_cycle: int, h: int | None, eps: Fraction = Fraction(0)) -> List[List[QSqrt]]:
    """Build exact reduced matrix M_pm(h; eps) over Q(sqrt(d-1)).
    If h is None, uses the infinite-tree limit (tree contribution -1/t).
    If h is an integer >= 0, uses exact finite height-h tree potential alpha(T_h^(d); eps).
    For d == 3, uses root o joined to v0 (size m+1). For d >= 4, uses root v0 directly (size m)."""
    D = d - 1
    t = QSqrt(0, 1, D)
    zero = QSqrt(0, 0, D)
    one = QSqrt(1, 0, D)
    lam = QSqrt(eps, 2, D)  # 2*sqrt(d-1) + eps

    if h is None:
        assert eps == 0
        tree_inv = one / t
    elif eps == 0:
        # Exact closed-form induction proved in Lemma 2.1: alpha(T_h^(d); 0) = ((h + 2) / (h + 1)) * t
        tree_inv = QSqrt(Fraction(h + 1, h + 2), 0, D) / t
    else:
        # Sound upper bound on alpha(T_h^(d); eps): rounding alpha upward at each step
        # keeps bit-lengths bounded and makes tree_inv = 1/alpha slightly smaller,
        # which strictly increases M_pm(h) (Loewner order) and yields a 100% sound lower
        # bound on R_+(h) + R_-(h)!
        alpha = lam.ceil_rational(10**18)
        dm1 = QSqrt(d - 1, 0, D)
        for _ in range(h):
            alpha = (lam - dm1 / alpha).ceil_rational(10**18)
            assert alpha.is_positive()
        tree_inv = one / alpha

    if d == 3:
        N = m + 1
        M = [[zero for _ in range(N)] for _ in range(N)]
        # vertex 0 = root o (1 tree + edge to v0), vertex 1 = v0 (0 trees + edge to o + 2 cycle edges),
        # vertices 2..m = v1..v_{m-1} (1 tree each + 2 cycle edges)
        M[0][0] = lam - tree_inv
        M[1][1] = lam
        for j in range(2, N):
            M[j][j] = lam - tree_inv
        M[0][1] = -one
        M[1][0] = -one
        edge_val = QSqrt(-sgn_cycle, 0, D)
        for j in range(m):
            u = 1 + j
            v = 1 + ((j + 1) % m)
            M[u][v] = edge_val
            M[v][u] = edge_val
        return M
    else:
        N = m
        M = [[zero for _ in range(N)] for _ in range(N)]
        M[0][0] = lam - QSqrt(d - 3, 0, D) * tree_inv
        for j in range(1, N):
            M[j][j] = lam - QSqrt(d - 2, 0, D) * tree_inv
        edge_val = QSqrt(-sgn_cycle, 0, D)
        for j in range(m):
            u = j
            v = (j + 1) % m
            M[u][v] = edge_val
            M[v][u] = edge_val
        return M


def exact_closed_form_surplus(d: int, m: int) -> QSqrt:
    """Exact closed-form infinite-tree surplus delta_inf(d, m) in Q(sqrt(d-1))."""
    D = d - 1
    t = QSqrt(0, 1, D)
    if d == 3:
        return t / QSqrt(2 ** (m + 2) - 1, 0, D)
    num = QSqrt(4 * (d - 3) * (d - 2), 0, D)
    den = t * QSqrt((d - 1) ** (m + 2) - (d - 3) ** 2, 0, D)
    return num / den


def run_parabolic_escape(d: int, S0: QSqrt, eps: Fraction = Fraction(0), max_steps: int = 20000) -> int:
    """Run sound AM-HM parabolic escape recurrence over Q(sqrt(d-1)):
       sum_alpha = 2*(2t + eps) - (d - 1) * S_j
       if sum_alpha <= 0: blow-up achieved at step j + 1!
       else S_{j+1} = floor_rational(4 / sum_alpha) <= 4 / sum_alpha.
    By monotonicity of x -> 4 / (2*lam - (d-1)*x), rounding S_j strictly downward
    at every step keeps exact bit-lengths bounded while remaining 100% sound:
    true S_j >= S_j_lb, so blow-up of S_j_lb certifies blow-up of true S_j!
    Returns exact finite certified blow-up depth K."""
    D = d - 1
    two_lam = QSqrt(2 * eps, 4, D)  # 4*sqrt(d-1) + 2*eps
    dm1 = QSqrt(d - 1, 0, D)
    four = QSqrt(4, 0, D)
    S = S0.floor_rational(10**18)
    for step in range(1, max_steps + 1):
        sum_alpha = two_lam - dm1 * S
        if not sum_alpha.is_positive():
            return step
        S_next_exact = four / sum_alpha
        S_next = S_next_exact.floor_rational(10**18)
        assert S_next.gt(S), f"Recurrence failed to amplify at step {step}"
        S = S_next
    raise AssertionError("Parabolic escape did not blow up within max_steps")


# ---------------------------------------------------------------------------
# Suite 1: Exact Q(sqrt(d-1)) Closed-Form Odd-Cycle Green Function Audit (25 cases)
# ---------------------------------------------------------------------------

def run_suite_1() -> Dict:
    cases = []
    # Cubic d = 3, odd m = 3, 5, 7, 9, 11 (5 cases)
    for m in (3, 5, 7, 9, 11):
        D = 2
        t = QSqrt(0, 1, D)
        Mp = build_reduced_seed_matrix(3, m, +1, None)
        Mm = build_reduced_seed_matrix(3, m, -1, None)
        Rp = invert_entry_00(Mp, D)
        Rm = invert_entry_00(Mm, D)
        delta = (Rp + Rm) - QSqrt(2, 0, D) / t
        expected = exact_closed_form_surplus(3, m)
        assert delta == expected, f"Mismatch at d=3, m={m}"
        assert delta.is_positive()
        cases.append({
            "d": 3, "m": m, "root": "o",
            "exact_match_Q_sqrt": True,
            "delta_inf_approx": delta.rational_approx_str(10**9),
        })
    # Higher degrees d = 4, 5, 6, 7, 10, odd m = 3, 5, 7, 9 (20 cases)
    for d in (4, 5, 6, 7, 10):
        D = d - 1
        t = QSqrt(0, 1, D)
        for m in (3, 5, 7, 9):
            Mp = build_reduced_seed_matrix(d, m, +1, None)
            Mm = build_reduced_seed_matrix(d, m, -1, None)
            Rp = invert_entry_00(Mp, D)
            Rm = invert_entry_00(Mm, D)
            delta = (Rp + Rm) - QSqrt(2, 0, D) / t
            expected = exact_closed_form_surplus(d, m)
            assert delta == expected, f"Mismatch at d={d}, m={m}"
            assert delta.is_positive()
            cases.append({
                "d": d, "m": m, "root": "v0",
                "exact_match_Q_sqrt": True,
                "delta_inf_approx": delta.rational_approx_str(10**12),
            })
    return {"exact_green_identities_verified": len(cases), "cases": cases, "passed": True}


# ---------------------------------------------------------------------------
# Suite 2: Exact Finite-Height Tree + Parabolic-Escape Blow-Up Certificates
# ---------------------------------------------------------------------------

def run_suite_2() -> Dict:
    targets = [
        (3, 3), (3, 5), (3, 7),
        (4, 3), (4, 5),
        (5, 3), (5, 5),
        (6, 3), (7, 3), (10, 3),
    ]
    certs = []
    for d, m in targets:
        D = d - 1
        t = QSqrt(0, 1, D)
        two_over_t = QSqrt(2, 0, D) / t
        delta_inf = exact_closed_form_surplus(d, m)
        # Binary search for exact minimal height h_min where S(h) > 2/t!
        def has_pos_surplus(h: int) -> Tuple[bool, QSqrt]:
            Rp = invert_entry_00(build_reduced_seed_matrix(d, m, +1, h), D)
            Rm = invert_entry_00(build_reduced_seed_matrix(d, m, -1, h), D)
            S = Rp + Rm
            return S.gt(two_over_t), S

        lo, hi = 1, 2
        while not has_pos_surplus(hi)[0]:
            lo = hi
            hi *= 2
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if has_pos_surplus(mid)[0]:
                hi = mid
            else:
                lo = mid
        h_min = hi
        ok_min, S_min = has_pos_surplus(h_min)
        assert ok_min
        # Also test h_2x = 2 * h_min (comfortable surplus) and run exact parabolic escape!
        h_test = 2 * h_min
        ok_2x, S_2x = has_pos_surplus(h_test)
        assert ok_2x
        K_2x = run_parabolic_escape(d, S_2x, eps=Fraction(0), max_steps=50000)
        # Also verify our analytic closed-form height bound h_bound achieves S(h_bound) >= 2/t + (1/2)*delta_inf!
        # Compute h_bound = ceil(4*(d-2)*t / ((t-1)^4 * delta_inf)) using exact QSqrt comparison:
        t_m_1 = t - QSqrt(1, 0, D)
        t_m_1_4 = (t_m_1 * t_m_1) * (t_m_1 * t_m_1)
        rhs = (QSqrt(4 * (d - 2), 0, D) * t) / (t_m_1_4 * delta_inf)
        # Upper integer bound via exact isqrt:
        # Find integer h_bound >= rhs cleanly by doubling + binary search on QSqrt(h_bound, 0, D) >= rhs
        h_lo, h_hi = 1, 2
        while not QSqrt(h_hi, 0, D).ge(rhs):
            h_lo = h_hi
            h_hi *= 2
        while h_lo + 1 < h_hi:
            mid = (h_lo + h_hi) // 2
            if QSqrt(mid, 0, D).ge(rhs):
                h_hi = mid
            else:
                h_lo = mid
        h_bound = h_hi
        Rp_b = invert_entry_00(build_reduced_seed_matrix(d, m, +1, h_bound), D)
        Rm_b = invert_entry_00(build_reduced_seed_matrix(d, m, -1, h_bound), D)
        S_b = Rp_b + Rm_b
        half_delta = delta_inf * QSqrt(Fraction(1, 2), 0, D)
        assert (S_b - two_over_t).ge(half_delta), f"Analytic bound failed at d={d}, m={m}"
        certs.append({
            "d": d, "m": m,
            "h_min_exact": h_min,
            "h_test_2x": h_test,
            "K_blowup_at_2x": K_2x,
            "h_analytic_bound": h_bound,
            "analytic_bound_certified": True,
        })
    return {"finite_height_escape_certs": len(certs), "certs": certs, "passed": True}


# ---------------------------------------------------------------------------
# Suite 3: Direct Full-Graph Signing-Invariance Audit over Q(sqrt(d-1))
# ---------------------------------------------------------------------------

def run_suite_3() -> Dict:
    """Explicitly build the FULL finite seed graph H_{d,m,h} (h=1) adjacency matrices
    and verify over exact Q(sqrt(d-1)) that EVERY edge signing of the cycle C_m
    (all 2^m sign patterns!) gives the IDENTICAL root sum R_+ + R_- matching the
    reduced-matrix Schur complement!"""
    audits = []
    for d, m, h in ((3, 3, 1), (3, 5, 1), (4, 3, 1), (5, 3, 1)):
        D = d - 1
        zero = QSqrt(0, 0, D)
        lam = QSqrt(0, 2, D)
        # Build explicit graph H_{d,m,h} with adjacency list
        # Vertices: if d == 3: 0=o, 1..m=cycle; else: 0..m-1=cycle
        edges_tree: List[Tuple[int, int]] = []
        edges_cycle: List[Tuple[int, int]] = []
        if d == 3:
            nxt = m + 1
            edges_tree.append((0, 1))
            for j in range(m):
                edges_cycle.append((1 + j, 1 + ((j + 1) % m)))
            attach_pts = [0] + [1 + j for j in range(1, m)]
            trees_per = [1] * len(attach_pts)
        else:
            nxt = m
            for j in range(m):
                edges_cycle.append((j, (j + 1) % m))
            attach_pts = list(range(m))
            trees_per = [d - 3] + [d - 2] * (m - 1)

        # Attach height-h (d-1)-ary trees (for h=1: root + d-1 leaves)
        for v, count in zip(attach_pts, trees_per):
            for _ in range(count):
                r = nxt
                nxt += 1
                edges_tree.append((v, r))
                for _c in range(d - 1):
                    lf = nxt
                    nxt += 1
                    edges_tree.append((r, lf))
        n_verts = nxt

        # Expected reduced sum R_+ + R_-
        Rp_red = invert_entry_00(build_reduced_seed_matrix(d, m, +1, h), D)
        Rm_red = invert_entry_00(build_reduced_seed_matrix(d, m, -1, h), D)
        S_expected = Rp_red + Rm_red

        # Exhaustively test ALL 2^m edge signings of the cycle C_m (with alternating tree signs)!
        checked_signings = 0
        for mask in range(1 << m):
            Mp = [[zero for _ in range(n_verts)] for _ in range(n_verts)]
            Mm = [[zero for _ in range(n_verts)] for _ in range(n_verts)]
            for i in range(n_verts):
                Mp[i][i] = lam
                Mm[i][i] = lam
            for idx, (u, v) in enumerate(edges_tree):
                s = 1 if (idx % 2 == 0) else -1
                sv = QSqrt(s, 0, D)
                Mp[u][v] = -sv
                Mp[v][u] = -sv
                Mm[u][v] = sv
                Mm[v][u] = sv
            for j, (u, v) in enumerate(edges_cycle):
                s = -1 if ((mask >> j) & 1) else 1
                sv = QSqrt(s, 0, D)
                Mp[u][v] = -sv
                Mp[v][u] = -sv
                Mm[u][v] = sv
                Mm[v][u] = sv
            S_full = invert_entry_00(Mp, D) + invert_entry_00(Mm, D)
            assert S_full == S_expected, f"Signing invariance failed at d={d}, m={m}, mask={mask}"
            checked_signings += 1
        audits.append({
            "d": d, "m": m, "h": h, "vertices": n_verts,
            "all_cycle_signings_checked": checked_signings,
            "exact_schur_and_switching_match": True,
        })
    return {"full_graph_audits": len(audits), "audits": audits, "passed": True}


# ---------------------------------------------------------------------------
# Suite 4: Quantitative Strict Spectral Excess eps_{d, m} > 0 Certificates
# ---------------------------------------------------------------------------

def run_suite_4() -> Dict:
    """Certify strictly positive rational spectral excess eps > 0 where the exact
    AM-HM parabolic escape STILL blows up at lambda = 2*sqrt(d-1) + eps."""
    specs = [
        (3, 3, 120, Fraction(1, 20000)),
        (4, 3, 250, Fraction(1, 100000)),
        (5, 3, 200, Fraction(1, 200000)),
        (4, 5, 2200, Fraction(1, 10000000)),
        (5, 5, 3200, Fraction(1, 50000000)),
    ]
    certs = []
    for d, m, h, eps in specs:
        D = d - 1
        Rp = invert_entry_00(build_reduced_seed_matrix(d, m, +1, h, eps=eps), D)
        Rm = invert_entry_00(build_reduced_seed_matrix(d, m, -1, h, eps=eps), D)
        S0 = Rp + Rm
        K = run_parabolic_escape(d, S0, eps=eps, max_steps=60000)
        certs.append({
            "d": d, "m": m, "h": h,
            "eps_exact_Q": f"{eps.numerator}/{eps.denominator}",
            "blowup_depth_K_at_2t_plus_eps": K,
            "certified_strict_excess": True,
        })
    return {"quantitative_excess_certs": len(certs), "certs": certs, "passed": True}


def main() -> int:
    ap = argparse.ArgumentParser(description="Zero-float exact verification suite for Frontier F41.")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()

    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()

    summary = {
        "paper_id": "ARR-2026-70Q0CR79D69E28MD",
        "zero_float": True,
        "suite1_exact_odd_cycle_green_identities": s1,
        "suite2_finite_height_and_parabolic_escape": s2,
        "suite3_full_graph_signing_invariance": s3,
        "suite4_quantitative_spectral_excess": s4,
        "all_passed": True,
    }
    if not args.no_write:
        out = Path(__file__).resolve().parents[2] / "data" / "verification_summary.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    mode = "--no-write" if args.no_write else "wrote data/verification_summary.json"
    print(
        f"[F41 VERIFY OK] All 4 zero-float Q(sqrt(d-1)) suites passed: "
        f"{s1['exact_green_identities_verified']} exact Green identities + "
        f"{s2['finite_height_escape_certs']} finite-height escape certs + "
        f"{s3['full_graph_audits']} full-graph signing-invariance audits + "
        f"{s4['quantitative_excess_certs']} strict spectral-excess certs "
        f"(0 failures, {mode})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
