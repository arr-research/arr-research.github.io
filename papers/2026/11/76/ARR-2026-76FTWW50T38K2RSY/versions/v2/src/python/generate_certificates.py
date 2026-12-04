"""Generate exact-Q continuum quadratic moment-duality certificates AND exact-Q 3-point primal
witnesses for ARR-2026-76FTWW50T38K2RSY v2 (FL 1500_70 vs. GE 1.5sle on ND & MN).

NOTE: This offline generator uses NumPy/SciPy HiGHS strictly to FIND candidate dual polynomials
and 3-point primal supports, then projects everything to exact Fractions and verifies exact
continuum dominance and exact moment feasibility before saving data/quadratic_moment_certificates.json.
Independent AST-clean zero-float verification is performed by scripts/verify_wind_v2.py!"""
from __future__ import annotations

import csv
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def frac_to_pair(f: Fraction) -> list[int]:
    return [f.numerator, f.denominator]


def load_pair_exact():
    rows = list(csv.reader((DATA / "Wind_Turbines.csv").read_text(encoding="utf-8-sig").splitlines()))
    out = {}
    for row in rows[3:]:
        if len(row) < 6 or not row[1]:
            continue
        name = row[0].strip()
        if name in ("Fuhrlander FL 1500_70", "GE 1.5sle"):
            xs = [Fraction(s.strip()) for s in row[4].split("|")]
            ys = [Fraction(s.strip()) for s in row[5].split("|")]
            out[name] = (xs, ys)
    return out["Fuhrlander FL 1500_70"], out["GE 1.5sle"]


def eval_pwl_q(xs, ys, v: Fraction) -> Fraction:
    if v < xs[0] or v > xs[-1]:
        return Fraction(0, 1)
    for i in range(len(xs) - 1):
        if xs[i] <= v <= xs[i + 1]:
            if v == xs[i]:
                return ys[i]
            if v == xs[i + 1]:
                return ys[i + 1]
            return ys[i] + (ys[i + 1] - ys[i]) * (v - xs[i]) / (xs[i + 1] - xs[i])
    return ys[-1]


def check_quad_dominates_segment(l0: Fraction, l1: Fraction, l2: Fraction, u0: Fraction, u1: Fraction, d0: Fraction, d1: Fraction, upper: bool) -> Fraction:
    slope = (d1 - d0) / (u1 - u0)
    c_line = d0 - slope * u0
    if upper:
        A, B, C = l2, l1 - slope, l0 - c_line
    else:
        A, B, C = -l2, slope - l1, c_line - l0
    f0 = A * u0 * u0 + B * u0 + C
    f1 = A * u1 * u1 + B * u1 + C
    mn = min(f0, f1)
    if A > 0:
        v_star = -B / (2 * A)
        if u0 < v_star < u1:
            fv = C - (B * B) / (4 * A)
            if fv < mn:
                mn = fv
    return mn


def solve_3pt_exact_weights(v1: Fraction, v2: Fraction, v3: Fraction, mu: Fraction, m2: Fraction) -> list[Fraction] | None:
    """Solve Vandermonde 3x3 exact rational system: p1+p2+p3=1, sum p_i v_i = mu, sum p_i v_i^2 = m2."""
    if not (v1 < v2 < v3):
        return None
    d12, d13, d23 = v2 - v1, v3 - v1, v3 - v2
    # Exact Lagrange formula for 3-point moment problem:
    p1 = (m2 - (v2 + v3) * mu + v2 * v3) / (d12 * d13)
    p2 = -(m2 - (v1 + v3) * mu + v1 * v3) / (d12 * d23)
    p3 = (m2 - (v1 + v2) * mu + v1 * v2) / (d13 * d23)
    if p1 >= 0 and p2 >= 0 and p3 >= 0:
        assert p1 + p2 + p3 == 1
        assert p1 * v1 + p2 * v2 + p3 * v3 == mu
        assert p1 * v1 * v1 + p2 * v2 * v2 + p3 * v3 * v3 == m2
        return [p1, p2, p3]
    return None


def find_best_3pt_primal(xs_a, ys_a, xs_b, ys_b, lo: Fraction, hi: Fraction, mu: Fraction, m2: Fraction, maximize: bool):
    """Find exact-Q 3-point feasible measure matching (1, mu, m2) exactly on [lo, hi] optimizing E[D(V)]."""
    # Build exact rational candidate support: lo, hi, all knots in [lo, hi], plus 0.25 m/s grid
    cands = {lo, hi}
    for k in xs_a + xs_b:
        if lo <= k <= hi:
            cands.add(k)
    step = Fraction(1, 4)
    cur = Fraction(int(lo * 4) + 1, 4)
    while cur < hi:
        cands.add(cur)
        cur += step
    grid = sorted(cands)
    d_vals = [eval_pwl_q(xs_a, ys_a, x) for x in grid]
    d_vals = [d_vals[i] - eval_pwl_q(xs_b, ys_b, grid[i]) for i in range(len(grid))]

    # Solve primal LP on exact grid to get optimal 3-point basis!
    gf = np.array([float(x) for x in grid])
    df = np.array([float(y) for y in d_vals])
    A_eq = np.vstack([np.ones_like(gf), gf, gf ** 2])
    b_eq = np.array([1.0, float(mu), float(m2)])
    c = -df if maximize else df
    res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    assert res.success, f"Primal LP failed: {res.message}"
    supp_idx = [i for i, p in enumerate(res.x) if p > 1e-10]
    # Try exact Vandermonde on top-3 support points (or 2 points if degenerate)
    if len(supp_idx) == 2:
        # Pad with an arbitrary third point with weight 0
        for extra in range(len(grid)):
            if extra not in supp_idx:
                supp_idx.append(extra)
                break
    supp_idx = sorted(supp_idx, key=lambda i: -res.x[i])[:3]
    supp_idx.sort()
    v1, v2, v3 = grid[supp_idx[0]], grid[supp_idx[1]], grid[supp_idx[2]]
    ps = solve_3pt_exact_weights(v1, v2, v3, mu, m2)
    if ps is None:
        # Fallback: scan all triples around support
        best = None
        for i in range(len(grid)):
            if grid[i] > mu:
                break
            for k in range(len(grid) - 1, i + 1, -1):
                if grid[k] < mu:
                    break
                for j in range(i + 1, k):
                    w3 = solve_3pt_exact_weights(grid[i], grid[j], grid[k], mu, m2)
                    if w3 is not None:
                        val = w3[0] * d_vals[i] + w3[1] * d_vals[j] + w3[2] * d_vals[k]
                        if best is None or (maximize and val > best[0]) or (not maximize and val < best[0]):
                            best = (val, [grid[i], grid[j], grid[k]], w3)
        assert best is not None
        return best
    val = ps[0] * d_vals[supp_idx[0]] + ps[1] * d_vals[supp_idx[1]] + ps[2] * d_vals[supp_idx[2]]
    return val, [v1, v2, v3], ps


def solve_bin(xs_a, ys_a, xs_b, ys_b, speeds_q: list[Fraction]):
    lo, hi = min(speeds_q), max(speeds_q)
    n = len(speeds_q)
    mu = sum(speeds_q, Fraction(0, 1)) / n
    m2 = sum((v * v for v in speeds_q), Fraction(0, 1)) / n

    knots_set = {lo, hi}
    for k in xs_a + xs_b:
        if lo <= k <= hi:
            knots_set.add(k)
    knots = sorted(knots_set)
    d_knots = [eval_pwl_q(xs_a, ys_a, k) - eval_pwl_q(xs_b, ys_b, k) for k in knots]

    dense = np.unique(np.r_[[float(k) for k in knots], np.linspace(float(lo), float(hi), 1001)])
    d_dense = np.array([
        float(eval_pwl_q(xs_a, ys_a, Fraction(str(round(x, 6)))) - eval_pwl_q(xs_b, ys_b, Fraction(str(round(x, 6)))))
        for x in dense
    ])
    c_u = np.array([1.0, float(mu), float(m2)])
    A_ub = -np.column_stack([np.ones_like(dense), dense, dense ** 2])
    b_ub = -d_dense

    # Upper dual polynomial
    res_u = linprog(c_u, A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 3, method="highs")
    l0_u = Fraction(res_u.x[0]).limit_denominator(10000)
    l1_u = Fraction(res_u.x[1]).limit_denominator(10000)
    l2_u = Fraction(res_u.x[2]).limit_denominator(10000)
    ms_u = min(check_quad_dominates_segment(l0_u, l1_u, l2_u, knots[i], knots[i + 1], d_knots[i], d_knots[i + 1], True) for i in range(len(knots) - 1))
    if ms_u < 0:
        l0_u += Fraction(int((-ms_u) * 10000) + 1, 10000)
    ub_val = l0_u + l1_u * mu + l2_u * m2

    # Lower dual polynomial
    res_l = linprog(-c_u, A_ub=-A_ub, b_ub=d_dense, bounds=[(None, None)] * 3, method="highs")
    l0_l = Fraction(res_l.x[0]).limit_denominator(10000)
    l1_l = Fraction(res_l.x[1]).limit_denominator(10000)
    l2_l = Fraction(res_l.x[2]).limit_denominator(10000)
    ms_l = min(check_quad_dominates_segment(l0_l, l1_l, l2_l, knots[i], knots[i + 1], d_knots[i], d_knots[i + 1], False) for i in range(len(knots) - 1))
    if ms_l < 0:
        l0_l -= Fraction(int((-ms_l) * 10000) + 1, 10000)
    lb_val = l0_l + l1_l * mu + l2_l * m2

    # Exact-Q 3-point primal witnesses (upper & lower)
    p_hi_val, p_hi_v, p_hi_w = find_best_3pt_primal(xs_a, ys_a, xs_b, ys_b, lo, hi, mu, m2, maximize=True)
    p_lo_val, p_lo_v, p_lo_w = find_best_3pt_primal(xs_a, ys_a, xs_b, ys_b, lo, hi, mu, m2, maximize=False)
    assert lb_val <= p_lo_val <= p_hi_val <= ub_val

    return {
        "n": n,
        "lo": frac_to_pair(lo),
        "hi": frac_to_pair(hi),
        "mu": frac_to_pair(mu),
        "m2": frac_to_pair(m2),
        "upper_dual_poly": [frac_to_pair(l0_u), frac_to_pair(l1_u), frac_to_pair(l2_u)],
        "lower_dual_poly": [frac_to_pair(l0_l), frac_to_pair(l1_l), frac_to_pair(l2_l)],
        "upper_primal_3pt": {"v": [frac_to_pair(x) for x in p_hi_v], "p": [frac_to_pair(x) for x in p_hi_w]},
        "lower_primal_3pt": {"v": [frac_to_pair(x) for x in p_lo_v], "p": [frac_to_pair(x) for x in p_lo_w]},
        "dual_lb_dec": f"{float(lb_val):.6f}",
        "primal_lb_dec": f"{float(p_lo_val):.6f}",
        "primal_ub_dec": f"{float(p_hi_val):.6f}",
        "dual_ub_dec": f"{float(ub_val):.6f}",
    }


def main():
    (xs_a, ys_a), (xs_b, ys_b) = load_pair_exact()
    arch = json.loads((DATA / "sam_us_sites_80m.json").read_text(encoding="utf-8"))
    reps = [Fraction(299, 100), Fraction(318, 100), Fraction(625, 100), Fraction(1012, 100)]

    certs = {"pair": ["Fuhrlander FL 1500_70", "GE 1.5sle"], "sites": {}}
    for sid in ["ND Northern-Flat Lands", "MN Southwestern-Flat Lands"]:
        st = next(x for x in arch["sites"] if x["site_id"] == sid)
        vs = [Fraction(s) for s in st["speeds_80m"]]
        bins = [[], [], [], []]
        for v in vs:
            bi = min(range(4), key=lambda i: abs(v - reps[i]))
            bins[bi].append(v)
        bin_certs = []
        agg_dlb = agg_plb = agg_pub = agg_dub = Fraction(0, 1)
        for g, b in enumerate(bins):
            bc = solve_bin(xs_a, ys_a, xs_b, ys_b, b)
            bin_certs.append(bc)
            w = Fraction(len(b), len(vs))
            mu = Fraction(*bc["mu"]); m2 = Fraction(*bc["m2"])
            l0u, l1u, l2u = [Fraction(*p) for p in bc["upper_dual_poly"]]
            l0l, l1l, l2l = [Fraction(*p) for p in bc["lower_dual_poly"]]
            agg_dub += w * (l0u + l1u * mu + l2u * m2)
            agg_dlb += w * (l0l + l1l * mu + l2l * m2)
            p_hi = sum(Fraction(*p) * (eval_pwl_q(xs_a, ys_a, Fraction(*v)) - eval_pwl_q(xs_b, ys_b, Fraction(*v)))
                       for v, p in zip(bc["upper_primal_3pt"]["v"], bc["upper_primal_3pt"]["p"]))
            p_lo = sum(Fraction(*p) * (eval_pwl_q(xs_a, ys_a, Fraction(*v)) - eval_pwl_q(xs_b, ys_b, Fraction(*v)))
                       for v, p in zip(bc["lower_primal_3pt"]["v"], bc["lower_primal_3pt"]["p"]))
            agg_pub += w * p_hi
            agg_plb += w * p_lo
        certs["sites"][sid] = {"bins": bin_certs}
        print(f"CERT_OK {sid}:")
        print(f"  LOWER: dual={float(agg_dlb):+.6f} <= primal={float(agg_plb):+.6f} (duality gap = {float(agg_plb - agg_dlb):.6f} kW!)")
        print(f"  UPPER: primal={float(agg_pub):+.6f} <= dual={float(agg_dub):+.6f} (duality gap = {float(agg_dub - agg_pub):.6f} kW!)")

    out_path = DATA / "quadratic_moment_certificates.json"
    out_path.write_text(json.dumps(certs, indent=2) + "\n", encoding="utf-8")
    print(f"SAVED {out_path}")


if __name__ == "__main__":
    main()
