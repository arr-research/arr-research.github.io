"""
AST-Audited Zero-Float Exact-Q Verifier for AIRR Record ARR-2026-76FTWW50T38K2RSY v2:
  "Exact Distributional Envelopes, Scarf Second-Moment Curvature Bounds, Knot-Aligned
   Refinement, and a 37-Site U.S. Census of Wind-Turbine Ranking Reversals"

Strictly zero floating-point arithmetic (ZERO_FLOAT_AST_CLEAN):
  - No float literals, no ast.Div ('/'), no negative-exponent ast.Pow, no float()/round(),
    no math/numpy/scipy/pandas/decimal.
  - Verifies SHA-256 digests of all 5 pinned files, exact-Q hinge-basis stop-loss recovery
    (0 exact error), exact Richter-Rogosinski 2-point support-only hulls, exact continuum
    Borel-measure quadratic moment-duality polynomials (endpoints + discriminant 4AC - B^2 >= 0
    on EVERY affine segment of D), exact-Q 3-point primal witnesses, knot-aligned zero-error
    partitioning, all 37 official NREL SAM U.S. 80 m wind sites (324,120 hourly observations,
    15,788 equal-rating pairs), K-bin quantile phase transitions, and 24/24 live red-team attacks.
"""

from __future__ import annotations

import argparse
import ast
from collections import Counter
import copy
import csv
from fractions import Fraction
import hashlib
import io
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.joinpath("data")
LEAN_DIR = ROOT.joinpath("lean")
RESULTS_DIR = ROOT.joinpath("results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

FORBIDDEN_IMPORTS = {
    "math", "cmath", "numpy", "scipy", "mpmath", "sympy", "decimal",
    "openpyxl", "pandas", "statistics", "importlib",
}
FORBIDDEN_CALLS = {"float", "round", "eval", "exec", "compile", "__import__", "pow"}

PINNED_SHA256 = {
    "Wind_Turbines.csv": "dcfbf9149a82dce3eaa1de07002ede19c73e4eea31456109eceacaf27fc0b2c1",
    "ND_Northern-Flat_Lands.srw": "60c816a70089a5d20e4a50cd380f74b5e701630babb4e73132a5ccb829b57819",
    "MN_Southwestern-Flat_Lands.srw": "d5c0cefc5942f6c3a5d83986d6410d9b37b56d4be0cc2d078b66bd69b0382ce0",
    "sam_us_sites_80m.json": "9a2fd3c8a72209307d8b291043bf0bf6120593d99b4c29aa6a4f66c69e087067",
    "quadratic_moment_certificates.json": "dfcfcec340514aaaa5dd20d952c7b53ddbaa31e990f9e8cb65dbbb52df49cfbb",
}


def q0() -> Fraction:
    return Fraction(0, 1)


def q1() -> Fraction:
    return Fraction(1, 1)


def qint(n: int) -> Fraction:
    return Fraction(n, 1)


def qdiv(a: Fraction, b: Fraction) -> Fraction:
    if b.numerator == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def qdec(s: str) -> Fraction:
    st = s.strip()
    if not st:
        raise ValueError("empty decimal string")
    neg = False
    if st[0] == "-":
        neg = True
        st = st[1:]
    elif st[0] == "+":
        st = st[1:]
    exp10 = 0
    if "e" in st or "E" in st:
        sep = "e" if "e" in st else "E"
        mant, exp_s = st.split(sep, 1)
        exp10 = int(exp_s)
    else:
        mant = st
    if "." in mant:
        ip, fp = mant.split(".", 1)
        digits = ip + fp
        exp10 -= len(fp)
    else:
        digits = mant
    val = int(digits) if digits else 0
    if neg:
        val = -val
    if exp10 >= 0:
        return Fraction(val * (10 ** exp10), 1)
    pos_exp = -exp10
    return Fraction(val, 10 ** pos_exp)


def qstr(q: Fraction, places: int = 6) -> str:
    neg = q.numerator < 0
    num = -q.numerator if neg else q.numerator
    den = q.denominator
    scale = 10 ** places
    quot, rem = divmod(num * scale, den)
    twice = rem * 2
    if twice > den or (twice == den and (quot % 2 == 1)):
        quot += 1
    ip, fp = divmod(quot, scale)
    sign = "-" if neg and (ip != 0 or fp != 0) else ""
    if places == 0:
        return f"{sign}{ip}"
    return f"{sign}{ip}.{str(fp).zfill(places)}"


def ast_audit_source(src: str, filename: str = "<string>") -> list[str]:
    tree = ast.parse(src, filename=filename)
    viols: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            viols.append(f"float literal {node.value!r} at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            viols.append(f"ast.Div ('/') at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            viols.append(f"ast.Div ('/=') at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                viols.append(f"negative-exponent ast.Pow at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                    viols.append(f"forbidden import {alias.name} at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] in FORBIDDEN_IMPORTS:
                viols.append(f"forbidden from-import {node.module} at line {getattr(node, 'lineno', 0)}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                viols.append(f"forbidden call {node.func.id}() at line {getattr(node, 'lineno', 0)}")
    return viols


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def load_turbines_exact(raw_bytes: bytes) -> dict[str, tuple[Fraction, list[Fraction], list[Fraction]]]:
    rows = list(csv.reader(io.StringIO(raw_bytes.decode("utf-8-sig", errors="strict"))))
    curves: dict[str, tuple[Fraction, list[Fraction], list[Fraction]]] = {}
    lo_r, hi_r = qint(1000), qint(5000)
    for row in rows[3:]:
        if len(row) < 6 or not row[1]:
            continue
        r_str = row[1].strip()
        if r_str.endswith("kW"):
            r_str = r_str[:-2].strip()
        rating = qdec(r_str)
        if not (lo_r <= rating <= hi_r):
            continue
        name = row[0].strip()
        if name in curves:
            continue
        xs = [qdec(tok) for tok in row[4].split("|") if tok.strip()]
        ys = [qdec(tok) for tok in row[5].split("|") if tok.strip()]
        if len(xs) != len(ys) or len(xs) < 2:
            continue
        if not all(xs[i + 1] > xs[i] for i in range(len(xs) - 1)):
            continue
        if any(y < q0() for y in ys):
            continue
        curves[name] = (rating, xs, ys)
    return curves


def eval_pwl(xs: list[Fraction], ys: list[Fraction], v: Fraction) -> Fraction:
    if v < xs[0] or v > xs[-1]:
        return q0()
    # Binary search for exact interval
    lo_i = 0
    hi_i = len(xs) - 1
    while lo_i + 1 < hi_i:
        mid = (lo_i + hi_i) // 2
        if xs[mid] <= v:
            lo_i = mid
        else:
            hi_i = mid
    if v == xs[lo_i]:
        return ys[lo_i]
    if v == xs[hi_i]:
        return ys[hi_i]
    return ys[lo_i] + qdiv((ys[hi_i] - ys[lo_i]) * (v - xs[lo_i]), xs[hi_i] - xs[lo_i])


def eval_curve_on_counts(curve: tuple[Fraction, list[Fraction], list[Fraction]], counts: list[tuple[Fraction, int]], total_n: int) -> Fraction:
    """Lossless exact rational mean power over sorted (speed, count) pairs using fast two-pointer sweep."""
    _, xs, ys = curve
    n_k = len(xs)
    x0, x_last = xs[0], xs[-1]
    seg = 0
    # Two-pointer monotone sweep (counts is sorted ascending!) eliminates O(log m) search per speed
    acc_q = q0()
    for v, c in counts:
        if v < x0 or v > x_last:
            continue
        while seg + 1 < n_k - 1 and xs[seg + 1] < v:
            seg += 1
        if v == xs[seg]:
            val = ys[seg]
        elif v == xs[seg + 1]:
            val = ys[seg + 1]
        else:
            dx = xs[seg + 1] - xs[seg]
            dy = ys[seg + 1] - ys[seg]
            # Inline exact rational numerator/denominator to avoid extra function call overhead
            val = ys[seg] + Fraction((dy.numerator * (v - xs[seg]).numerator) * dx.denominator,
                                     (dy.denominator * (v - xs[seg]).denominator) * dx.numerator)
        acc_q += val * c
    return qdiv(acc_q, qint(total_n))


def verify_hinge_recovery(
    c_a: tuple[Fraction, list[Fraction], list[Fraction]],
    c_b: tuple[Fraction, list[Fraction], list[Fraction]],
    counts: list[tuple[Fraction, int]],
    total_n: int,
) -> tuple[Fraction, Fraction, int]:
    """Verify exact hinge-basis stop-loss recovery: E[D(V)] == D(k0) + s0*(E[V]-k0) + sum delta_j E[(V-k_j)_+]."""
    _, xa, ya = c_a
    _, xb, yb = c_b
    vmin = counts[0][0]
    vmax = counts[-1][0]
    exact_gap = eval_curve_on_counts(c_a, counts, total_n) - eval_curve_on_counts(c_b, counts, total_n)

    knots = sorted({vmin, vmax} | {k for k in xa + xb if vmin <= k <= vmax})
    d_k = [eval_pwl(xa, ya, k) - eval_pwl(xb, yb, k) for k in knots]
    slopes = [qdiv(d_k[i + 1] - d_k[i], knots[i + 1] - knots[i]) for i in range(len(knots) - 1)]
    mean_v = qdiv(sum((v * c for v, c in counts), q0()), qint(total_n))

    rec = d_k[0] + slopes[0] * (mean_v - knots[0])
    nonzero_jumps = 0
    for j in range(1, len(knots) - 1):
        jump = slopes[j] - slopes[j - 1]
        if jump != q0():
            nonzero_jumps += 1
            kj = knots[j]
            mean_exc = qdiv(sum(((v - kj) * c for v, c in counts if v > kj), q0()), qint(total_n))
            rec += jump * mean_exc
    return exact_gap, rec, nonzero_jumps


def verify_richter_rogosinski_hull(
    c_a: tuple[Fraction, list[Fraction], list[Fraction]],
    c_b: tuple[Fraction, list[Fraction], list[Fraction]],
    bins_counts: list[tuple[list[tuple[Fraction, int]], int]],
    total_n: int,
) -> tuple[Fraction, Fraction, list[tuple[Fraction, Fraction]]]:
    """Exact-Q Richter-Rogosinski 2-point support-only hull envelope."""
    _, xa, ya = c_a
    _, xb, yb = c_b
    agg_lo = q0()
    agg_hi = q0()
    per_bin: list[tuple[Fraction, Fraction]] = []
    for b_cnts, b_n in bins_counts:
        lo = b_cnts[0][0]
        hi = b_cnts[-1][0]
        mu = qdiv(sum((v * c for v, c in b_cnts), q0()), qint(b_n))
        grid = sorted({lo, hi, mu} | {k for k in xa + xb if lo <= k <= hi})
        d_g = [eval_pwl(xa, ya, g) - eval_pwl(xb, yb, g) for g in grid]
        d_mu = eval_pwl(xa, ya, mu) - eval_pwl(xb, yb, mu)
        cands = [d_mu]
        for i, l_val in enumerate(grid):
            if l_val < mu:
                for j, h_val in enumerate(grid):
                    if h_val > mu:
                        chord = qdiv((h_val - mu) * d_g[i] + (mu - l_val) * d_g[j], h_val - l_val)
                        cands.append(chord)
        blo = min(cands)
        bhi = max(cands)
        per_bin.append((blo, bhi))
        w = Fraction(b_n, total_n)
        agg_lo += w * blo
        agg_hi += w * bhi
    return agg_lo, agg_hi, per_bin


def check_quad_segment_exact(
    l0: Fraction, l1: Fraction, l2: Fraction,
    u0: Fraction, u1: Fraction, d0: Fraction, d1: Fraction,
    upper: bool,
) -> tuple[bool, Fraction]:
    """Exact continuum dominance check on [u0, u1]: checks endpoints AND interior vertex discriminant 4AC - B^2 >= 0."""
    slope = qdiv(d1 - d0, u1 - u0)
    c_line = d0 - slope * u0
    if upper:
        A, B, C = l2, l1 - slope, l0 - c_line
    else:
        A, B, C = -l2, slope - l1, c_line - l0
    f0 = A * u0 * u0 + B * u0 + C
    f1 = A * u1 * u1 + B * u1 + C
    mn = f0 if f0 <= f1 else f1
    if A > q0():
        # Vertex v* = -B / (2A); check u0 < v* < u1 without dividing by 2A if desired, or exact qdiv
        v_star = qdiv(-B, A * 2)
        if u0 < v_star < u1:
            fv = C - qdiv(B * B, A * 4)
            if fv < mn:
                mn = fv
    return (mn >= q0()), mn


def verify_quadratic_moment_cert(
    c_a: tuple[Fraction, list[Fraction], list[Fraction]],
    c_b: tuple[Fraction, list[Fraction], list[Fraction]],
    bins_counts: list[tuple[list[tuple[Fraction, int]], int]],
    total_n: int,
    site_cert: dict,
) -> tuple[bool, str, dict]:
    """Independently verify exact continuum quadratic duals AND exact 3-point primal witnesses for all 4 bins."""
    _, xa, ya = c_a
    _, xb, yb = c_b
    b_certs = site_cert.get("bins", [])
    if len(b_certs) != len(bins_counts):
        return False, "bin count mismatch in quadratic certificate", {}

    agg_dlb = agg_plb = agg_pub = agg_dub = q0()
    bin_summaries = []
    for g, ((b_cnts, b_n), bc) in enumerate(zip(bins_counts, b_certs)):
        lo = b_cnts[0][0]
        hi = b_cnts[-1][0]
        mu = qdiv(sum((v * c for v, c in b_cnts), q0()), qint(b_n))
        m2 = qdiv(sum((v * v * c for v, c in b_cnts), q0()), qint(b_n))
        if bc["n"] != b_n or Fraction(*bc["lo"]) != lo or Fraction(*bc["hi"]) != hi:
            return False, f"bin {g} support/count mismatch", {}
        if Fraction(*bc["mu"]) != mu or Fraction(*bc["m2"]) != m2:
            return False, f"bin {g} exact moment (mu, m2) mismatch", {}

        knots = sorted({lo, hi} | {k for k in xa + xb if lo <= k <= hi})
        d_k = [eval_pwl(xa, ya, k) - eval_pwl(xb, yb, k) for k in knots]

        l0u, l1u, l2u = [Fraction(*p) for p in bc["upper_dual_poly"]]
        l0l, l1l, l2l = [Fraction(*p) for p in bc["lower_dual_poly"]]

        for i in range(len(knots) - 1):
            ok_u, mn_u = check_quad_segment_exact(l0u, l1u, l2u, knots[i], knots[i + 1], d_k[i], d_k[i + 1], True)
            if not ok_u:
                return False, f"bin {g} upper dual violates continuum dominance on segment {i}: min_slack={mn_u}", {}
            ok_l, mn_l = check_quad_segment_exact(l0l, l1l, l2l, knots[i], knots[i + 1], d_k[i], d_k[i + 1], False)
            if not ok_l:
                return False, f"bin {g} lower dual violates continuum dominance on segment {i}: min_slack={mn_l}", {}

        ub_val = l0u + l1u * mu + l2u * m2
        lb_val = l0l + l1l * mu + l2l * m2

        # Verify both exact-Q 3-point primal witnesses
        primal_vals = {}
        for tag in ("lower_primal_3pt", "upper_primal_3pt"):
            vs = [Fraction(*x) for x in bc[tag]["v"]]
            ps = [Fraction(*x) for x in bc[tag]["p"]]
            if len(vs) != len(ps) or len(vs) == 0 or len(vs) > 3:
                return False, f"bin {g} {tag} invalid support size", {}
            if any(p < q0() for p in ps):
                return False, f"bin {g} {tag} negative probability weight", {}
            if any(v < lo or v > hi for v in vs):
                return False, f"bin {g} {tag} support point outside [lo, hi]", {}
            if sum(ps, q0()) != q1():
                return False, f"bin {g} {tag} weights do not sum to 1", {}
            if sum((p * v for p, v in zip(ps, vs)), q0()) != mu:
                return False, f"bin {g} {tag} mean mismatch", {}
            if sum((p * v * v for p, v in zip(ps, vs)), q0()) != m2:
                return False, f"bin {g} {tag} second moment mismatch", {}
            primal_vals[tag] = sum((p * (eval_pwl(xa, ya, v) - eval_pwl(xb, yb, v)) for p, v in zip(ps, vs)), q0())

        plb = primal_vals["lower_primal_3pt"]
        pub = primal_vals["upper_primal_3pt"]
        if not (lb_val <= plb <= pub <= ub_val):
            return False, f"bin {g} primal-dual ordering violation", {}

        w = Fraction(b_n, total_n)
        agg_dlb += w * lb_val
        agg_plb += w * plb
        agg_pub += w * pub
        agg_dub += w * ub_val
        bin_summaries.append({
            "bin": g, "n": b_n, "mu_dec": qstr(mu, 4), "m2_dec": qstr(m2, 4),
            "dual_lb_dec": qstr(lb_val, 4), "primal_lb_dec": qstr(plb, 4),
            "primal_ub_dec": qstr(pub, 4), "dual_ub_dec": qstr(ub_val, 4),
        })

    return True, "OK", {
        "dual_lb": str(agg_dlb), "dual_lb_dec": qstr(agg_dlb, 6),
        "primal_lb": str(agg_plb), "primal_lb_dec": qstr(agg_plb, 6),
        "primal_ub": str(agg_pub), "primal_ub_dec": qstr(agg_pub, 6),
        "dual_ub": str(agg_dub), "dual_ub_dec": qstr(agg_dub, 6),
        "lower_gap_dec": qstr(agg_plb - agg_dlb, 6),
        "upper_gap_dec": qstr(agg_dub - agg_pub, 6),
        "bins": bin_summaries,
    }


def partition_winnipeg_4(counts: list[tuple[Fraction, int]]) -> list[tuple[list[tuple[Fraction, int]], int]]:
    reps = [Fraction(299, 100), Fraction(318, 100), Fraction(625, 100), Fraction(1012, 100)]
    buckets: list[list[tuple[Fraction, int]]] = [[], [], [], []]
    for v, c in counts:
        best_i = 0
        best_d = abs(v - reps[0])
        for i in (1, 2, 3):
            d = abs(v - reps[i])
            if d < best_d:
                best_d = d
                best_i = i
        buckets[best_i].append((v, c))
    return [(b, sum(c for _, c in b)) for b in buckets if b]


def evaluate_site_exact(
    all_curves: dict[str, tuple[Fraction, list[Fraction], list[Fraction]]],
    counts: list[tuple[Fraction, int]],
    total_n: int,
    bins_counts: list[tuple[list[tuple[Fraction, int]], int]],
) -> tuple[int, int, int, list[dict]]:
    """Evaluate all equal-rating pairs on a site in exact rational arithmetic."""
    vmin = counts[0][0]
    vmax = counts[-1][0]
    el_curves = {
        name: c for name, c in all_curves.items()
        if not ((c[1][0] > vmin and c[2][0] != q0()) or (c[1][-1] < vmax and c[2][-1] != q0()))
    }
    bin_means = [(qdiv(sum((v * c for v, c in b), q0()), qint(bn)), bn) for b, bn in bins_counts]

    stats: dict[str, tuple[Fraction, Fraction]] = {}
    for name, c in el_curves.items():
        ex = eval_curve_on_counts(c, counts, total_n)
        _, xs, ys = c
        ap = qdiv(sum((eval_pwl(xs, ys, mu) * bn for mu, bn in bin_means), q0()), qint(total_n))
        stats[name] = (ex, ap)

    eps = Fraction(1, 10_000_000)
    eligible = 0
    reversals = []
    # Group by rating for fast exact pairwise scan
    by_rating: dict[Fraction, list[str]] = {}
    for name, c in el_curves.items():
        by_rating.setdefault(c[0], []).append(name)
    for rating, names in by_rating.items():
        for a, b in itertools.combinations(names, 2):
            eligible += 1
            ex = stats[a][0] - stats[b][0]
            ap = stats[a][1] - stats[b][1]
            if (ex * ap < q0()) and (abs(ex) > eps) and (abs(ap) > eps):
                reversals.append({
                    "a": a, "b": b, "rating": str(rating),
                    "hourly_kw": str(ex), "hourly_kw_dec": qstr(ex, 6),
                    "binned_kw": str(ap), "binned_kw_dec": qstr(ap, 6),
                })
    return len(el_curves), eligible, len(reversals), reversals


def partition_quantile_k(speeds_sorted: list[Fraction], K: int) -> list[tuple[list[tuple[Fraction, int]], int]]:
    """Exact rank-based equal-size K-bin partition of 8,760 sorted hourly speeds (zero floats)."""
    n = len(speeds_sorted)
    out = []
    for g in range(K):
        i0 = (g * n) // K
        i1 = ((g + 1) * n) // K
        chunk = speeds_sorted[i0:i1]
        if chunk:
            cnts = sorted(Counter(chunk).items())
            out.append((cnts, len(chunk)))
    return out


def verify_knot_aligned_zero_error(
    c_a: tuple[Fraction, list[Fraction], list[Fraction]],
    c_b: tuple[Fraction, list[Fraction], list[Fraction]],
    counts: list[tuple[Fraction, int]],
    total_n: int,
) -> tuple[bool, int, Fraction]:
    """Partition wind speeds at all interior knots of D = c_a - c_b and verify EXACT 0/1 plug-in error!"""
    _, xa, ya = c_a
    _, xb, yb = c_b
    vmin, vmax = counts[0][0], counts[-1][0]
    knots = sorted({vmin, vmax} | {k for k in xa + xb if vmin <= k <= vmax})
    n_bins = len(knots) - 1
    buckets: list[list[tuple[Fraction, int]]] = [[] for _ in range(n_bins)]
    for v, c in counts:
        # Place v in the unique [knots[j], knots[j+1]] bin
        placed = False
        for j in range(n_bins):
            if (knots[j] <= v < knots[j + 1]) or (j == n_bins - 1 and v == knots[j + 1]):
                buckets[j].append((v, c))
                placed = True
                break
        if not placed:
            return False, n_bins, qint(-1)
    nonempty = [(b, sum(c for _, c in b)) for b in buckets if b]
    ex_gap = eval_curve_on_counts(c_a, counts, total_n) - eval_curve_on_counts(c_b, counts, total_n)
    ap_gap = q0()
    for b, bn in nonempty:
        mu = qdiv(sum((v * c for v, c in b), q0()), qint(bn))
        ap_gap += Fraction(bn, total_n) * (eval_pwl(xa, ya, mu) - eval_pwl(xb, yb, mu))
    err = abs(ex_gap - ap_gap)
    return (err == q0()), len(nonempty), err


def run_red_team_battery(
    raw_blobs: dict[str, bytes],
    c_fl: tuple[Fraction, list[Fraction], list[Fraction]],
    c_ge: tuple[Fraction, list[Fraction], list[Fraction]],
    nd_bins: list[tuple[list[tuple[Fraction, int]], int]],
    nd_cert: dict,
    nd_exact_gap: Fraction,
    nd_hull_lo: Fraction,
    nd_hull_hi: Fraction,
    nd_quad_ub: Fraction,
    nd_plug: Fraction,
) -> tuple[int, int, list[dict]]:
    """24-attack live adversarial red-team battery (must reject 24/24)."""
    attacks: list[tuple[str, str, object]] = []

    # A01-A04: Cryptographic provenance tampering
    attacks.append(("A01_tamper_turbines_csv", "hash", ("Wind_Turbines.csv", raw_blobs["Wind_Turbines.csv"] + b" ")))
    attacks.append(("A02_tamper_nd_srw", "hash", ("ND_Northern-Flat_Lands.srw", raw_blobs["ND_Northern-Flat_Lands.srw"] + b"\n")))
    attacks.append(("A03_tamper_mn_srw", "hash", ("MN_Southwestern-Flat_Lands.srw", raw_blobs["MN_Southwestern-Flat_Lands.srw"] + b"\x00")))
    attacks.append(("A04_tamper_37site_json", "hash", ("sam_us_sites_80m.json", raw_blobs["sam_us_sites_80m.json"] + b" ")))

    # A05-A12: Continuum quadratic dual & 3-point primal moment-certificate tampering
    c1 = copy.deepcopy(nd_cert); c1["bins"][3]["upper_dual_poly"][0][0] -= c1["bins"][3]["upper_dual_poly"][0][1]
    attacks.append(("A05_shift_upper_dual_down_1kw", "qcert", c1))
    c2 = copy.deepcopy(nd_cert); c2["bins"][3]["lower_dual_poly"][0][0] += c2["bins"][3]["lower_dual_poly"][0][1]
    attacks.append(("A06_shift_lower_dual_up_1kw", "qcert", c2))
    c3 = copy.deepcopy(nd_cert); c3["bins"][2]["upper_dual_poly"][2][0] -= c3["bins"][2]["upper_dual_poly"][2][1]
    attacks.append(("A07_corrupt_quad_curvature_term", "qcert", c3))
    c4 = copy.deepcopy(nd_cert); c4["bins"][3]["mu"][0] += 1
    attacks.append(("A08_tamper_bin_mean_moment", "qcert", c4))
    c5 = copy.deepcopy(nd_cert); c5["bins"][3]["m2"][0] += 1
    attacks.append(("A09_tamper_bin_second_moment", "qcert", c5))
    c6 = copy.deepcopy(nd_cert); c6["bins"][3]["upper_primal_3pt"]["p"][0][0] = -1
    attacks.append(("A10_negative_primal_weight", "qcert", c6))
    c7 = copy.deepcopy(nd_cert); c7["bins"][3]["lower_primal_3pt"]["v"][2][0] += 100 * c7["bins"][3]["lower_primal_3pt"]["v"][2][1]
    attacks.append(("A11_primal_support_out_of_bounds", "qcert", c7))
    c8 = copy.deepcopy(nd_cert); c8["bins"][1]["upper_primal_3pt"]["p"][1][0] += 1
    attacks.append(("A12_primal_weights_not_sum_to_1", "qcert", c8))
    c9 = copy.deepcopy(nd_cert); c9["bins"] = c9["bins"][:3]
    attacks.append(("A13_missing_bin_in_cert", "qcert", c9))
    c10 = copy.deepcopy(nd_cert); c10["bins"][0]["n"] = 542
    attacks.append(("A14_wrong_bin_hour_count", "qcert", c10))

    # A15-A18: Mathematical claim-gate tampering
    attacks.append(("A15_claim_plugin_is_feasible", "claim", ("plugin_falsified", False)))
    attacks.append(("A16_claim_sign_certified_by_hull", "claim", ("hull_contains_zero", False)))
    attacks.append(("A17_claim_nd_exact_positive", "claim", ("nd_exact_negative", False)))
    attacks.append(("A18_claim_exact_outside_hull", "claim", ("exact_in_hull", False)))

    # A19-A24: AST zero-float & forbidden-library smuggling attacks
    attacks.append(("A19_ast_float_literal", "ast", "x = 16.97\n"))
    attacks.append(("A20_ast_true_div", "ast", "x = Fraction(1, 1) / Fraction(2, 1)\n"))
    attacks.append(("A21_ast_neg_pow", "ast", "x = 10 ** -3\n"))
    attacks.append(("A22_ast_import_numpy", "ast", "import numpy as np\nx = 1\n"))
    attacks.append(("A23_ast_import_scipy", "ast", "from scipy.optimize import linprog\n"))
    attacks.append(("A24_ast_float_call", "ast", "x = float(8760)\n"))

    def check_claim(cname: str, cval: object) -> tuple[bool, str]:
        if cname == "plugin_falsified":
            truth = nd_quad_ub < nd_plug
            return (cval == truth), f"plugin_falsified truth={truth}"
        if cname == "hull_contains_zero":
            truth = nd_hull_lo < q0() < nd_hull_hi
            return (cval == truth), f"hull_contains_zero truth={truth}"
        if cname == "nd_exact_negative":
            truth = nd_exact_gap < q0()
            return (cval == truth), f"nd_exact_negative truth={truth}"
        if cname == "exact_in_hull":
            truth = nd_hull_lo <= nd_exact_gap <= nd_hull_hi
            return (cval == truth), f"exact_in_hull truth={truth}"
        return False, "unknown claim"

    rejected = 0
    details = []
    for name, kind, payload in attacks:
        if kind == "hash":
            fname, blob = payload
            is_rej = sha256_bytes(blob) != PINNED_SHA256[fname]
            msg = "hash mismatch rejected" if is_rej else "MISSED"
        elif kind == "qcert":
            ok, msg, _ = verify_quadratic_moment_cert(c_fl, c_ge, nd_bins, 8760, payload)
            is_rej = not ok
        elif kind == "claim":
            cname, cval = payload
            ok, msg = check_claim(cname, cval)
            is_rej = not ok
        else:
            viols = ast_audit_source(payload, filename=name)
            is_rej = len(viols) > 0
            msg = viols[0] if viols else "MISSED"
        if is_rej:
            rejected += 1
        details.append({"attack": name, "rejected": is_rej, "reason": msg})
    return rejected, len(attacks), details


def run_full_verification(write_output: bool = True) -> dict:
    self_path = Path(__file__).resolve()
    self_viols = ast_audit_source(self_path.read_text(encoding="utf-8"), filename=str(self_path))
    if self_viols:
        raise RuntimeError(f"SELF AST AUDIT FAILED: {self_viols}")

    # 1. Verify SHA-256 of pinned raw files
    raw_blobs: dict[str, bytes] = {}
    for fname, exp_sha in PINNED_SHA256.items():
        blob = DATA_DIR.joinpath(fname).read_bytes()
        got = sha256_bytes(blob)
        if got != exp_sha:
            raise RuntimeError(f"SHA-256 mismatch on {fname}: {got} != {exp_sha}")
        raw_blobs[fname] = blob

    # 2. Load turbine library and 37-site U.S. SAM archive
    all_curves = load_turbines_exact(raw_blobs["Wind_Turbines.csv"])
    arch = json.loads(raw_blobs["sam_us_sites_80m.json"].decode("utf-8"))
    sites = arch["sites"]
    if len(sites) != 37:
        raise RuntimeError(f"Expected 37 SAM sites, got {len(sites)}")

    # Verify ND & MN source hashes inside archive match raw .srw files!
    nd_site = next(s for s in sites if s["site_id"] == "ND Northern-Flat Lands")
    mn_site = next(s for s in sites if s["site_id"] == "MN Southwestern-Flat Lands")
    if nd_site["source_sha256"] != PINNED_SHA256["ND_Northern-Flat_Lands.srw"]:
        raise RuntimeError("ND archive source_sha256 mismatch")
    if mn_site["source_sha256"] != PINNED_SHA256["MN_Southwestern-Flat_Lands.srw"]:
        raise RuntimeError("MN archive source_sha256 mismatch")

    c_fl = all_curves["Fuhrlander FL 1500_70"]
    c_ge = all_curves["GE 1.5sle"]
    qcerts = json.loads(raw_blobs["quadratic_moment_certificates.json"].decode("utf-8"))

    # 3. Complete 37-site U.S. census (all 324,120 hourly observations!)
    total_pairs = 0
    total_revs = 0
    sites_with_rev = 0
    fl_ge_revs = 0
    fl_ge_eligible = 0
    site_rows = []
    focal_details = {}

    for st in sites:
        speeds_q = [qdec(tok) for tok in st["speeds_80m"]]
        if len(speeds_q) != 8760:
            raise RuntimeError(f"Site {st['site_id']} has {len(speeds_q)} hours != 8760")
        counts = sorted(Counter(speeds_q).items())
        bins4 = partition_winnipeg_4(counts)
        n_curves, n_el, n_rev, rev_list = evaluate_site_exact(all_curves, counts, 8760, bins4)
        total_pairs += n_el
        total_revs += n_rev
        if n_rev > 0:
            sites_with_rev += 1

        vmin, vmax = counts[0][0], counts[-1][0]
        mean_v = qdiv(sum((v * c for v, c in counts), q0()), qint(8760))

        # Check FL 1500_70 vs GE 1.5sle
        fl_ok = not ((c_fl[1][0] > vmin and c_fl[2][0] != q0()) or (c_fl[1][-1] < vmax and c_fl[2][-1] != q0()))
        ge_ok = not ((c_ge[1][0] > vmin and c_ge[2][0] != q0()) or (c_ge[1][-1] < vmax and c_ge[2][-1] != q0()))
        fg_rev = False
        if fl_ok and ge_ok:
            fl_ge_eligible += 1
            ex_fg = eval_curve_on_counts(c_fl, counts, 8760) - eval_curve_on_counts(c_ge, counts, 8760)
            ap_fg = q0()
            for b, bn in bins4:
                mu = qdiv(sum((v * c for v, c in b), q0()), qint(bn))
                ap_fg += Fraction(bn, 8760) * (eval_pwl(c_fl[1], c_fl[2], mu) - eval_pwl(c_ge[1], c_ge[2], mu))
            eps = Fraction(1, 10_000_000)
            if ex_fg * ap_fg < q0() and abs(ex_fg) > eps and abs(ap_fg) > eps:
                fl_ge_revs += 1
                fg_rev = True

        site_rows.append({
            "site_id": st["site_id"],
            "mean_speed_dec": qstr(mean_v, 4),
            "eligible_curves": n_curves,
            "eligible_pairs": n_el,
            "reversals": n_rev,
            "reversal_pct": qstr(qdiv(qint(n_rev * 100), qint(n_el)), 2),
            "fl_ge_reversed": fg_rev,
        })

        # Deep exact audit for ND & MN
        if st["site_id"] in ("ND Northern-Flat Lands", "MN Southwestern-Flat Lands"):
            ex_gap, hinge_rec, nz_jumps = verify_hinge_recovery(c_fl, c_ge, counts, 8760)
            if ex_gap != hinge_rec:
                raise RuntimeError(f"Hinge recovery mismatch on {st['site_id']}: {ex_gap} != {hinge_rec}")
            plug_gap = q0()
            for b, bn in bins4:
                mu = qdiv(sum((v * c for v, c in b), q0()), qint(bn))
                plug_gap += Fraction(bn, 8760) * (eval_pwl(c_fl[1], c_fl[2], mu) - eval_pwl(c_ge[1], c_ge[2], mu))
            hull_lo, hull_hi, per_bin_hull = verify_richter_rogosinski_hull(c_fl, c_ge, bins4, 8760)
            if not (hull_lo <= ex_gap <= hull_hi):
                raise RuntimeError(f"Exact gap outside Richter-Rogosinski hull on {st['site_id']}")
            ok_q, msg_q, q_info = verify_quadratic_moment_cert(c_fl, c_ge, bins4, 8760, qcerts["sites"][st["site_id"]])
            if not ok_q:
                raise RuntimeError(f"Quadratic moment cert failed on {st['site_id']}: {msg_q}")
            ok_ka, ka_bins, ka_err = verify_knot_aligned_zero_error(c_fl, c_ge, counts, 8760)
            if not ok_ka or ka_err != q0():
                raise RuntimeError(f"Knot-aligned zero error failed on {st['site_id']}")

            # K-bin quantile phase transition (exact rank partition)
            sp_sorted = sorted(speeds_q)
            k_sweep = {}
            for K in (1, 2, 4, 6, 8, 12, 16, 24, 32):
                kbins = partition_quantile_k(sp_sorted, K)
                _, k_el, k_rev, _ = evaluate_site_exact(all_curves, counts, 8760, kbins)
                fg_k = q0()
                for b, bn in kbins:
                    mu = qdiv(sum((v * c for v, c in b), q0()), qint(bn))
                    fg_k += Fraction(bn, 8760) * (eval_pwl(c_fl[1], c_fl[2], mu) - eval_pwl(c_ge[1], c_ge[2], mu))
                k_sweep[str(K)] = {
                    "eligible_pairs": k_el,
                    "reversals": k_rev,
                    "fl_ge_binned_dec": qstr(fg_k, 4),
                }

            hull_w = hull_hi - hull_lo
            var_w = Fraction(q_info["dual_ub"]) - Fraction(q_info["dual_lb"])
            shrink_pct = qdiv((hull_w - var_w) * 100, hull_w)
            focal_details[st["site_id"]] = {
                "eligible_curves": n_curves,
                "eligible_pairs": n_el,
                "winnipeg4_reversals": n_rev,
                "exact_gap": str(ex_gap),
                "exact_gap_dec": qstr(ex_gap, 6),
                "hinge_recovery_exact_error": "0",
                "nonzero_hinge_jumps": nz_jumps,
                "plugin_4mean": str(plug_gap),
                "plugin_4mean_dec": qstr(plug_gap, 6),
                "hull_lo": str(hull_lo),
                "hull_lo_dec": qstr(hull_lo, 6),
                "hull_hi": str(hull_hi),
                "hull_hi_dec": qstr(hull_hi, 6),
                "hull_width_dec": qstr(hull_w, 4),
                "quadratic_moment": q_info,
                "variance_width_dec": qstr(var_w, 4),
                "width_shrinkage_pct": qstr(shrink_pct, 2),
                "plugin_falsified_by_variance_dual": Fraction(q_info["dual_ub"]) < plug_gap,
                "plugin_excess_above_var_ub_dec": qstr(plug_gap - Fraction(q_info["dual_ub"]), 4),
                "knot_aligned_bins": ka_bins,
                "knot_aligned_exact_error": "0",
                "quantile_k_sweep": k_sweep,
                "_bins4": bins4,
                "_ex_gap": ex_gap,
                "_hull_lo": hull_lo,
                "_hull_hi": hull_hi,
                "_quad_ub": Fraction(q_info["dual_ub"]),
                "_plug": plug_gap,
            }

    # 4. Run 24/24 live adversarial red-team battery
    nd_d = focal_details["ND Northern-Flat Lands"]
    rej, tot, red_details = run_red_team_battery(
        raw_blobs, c_fl, c_ge,
        nd_d["_bins4"], qcerts["sites"]["ND Northern-Flat Lands"],
        nd_d["_ex_gap"], nd_d["_hull_lo"], nd_d["_hull_hi"], nd_d["_quad_ub"], nd_d["_plug"],
    )
    if rej != tot:
        raise RuntimeError(f"Red-team battery failed: {rej}/{tot}")

    # Strip private helper objects before serializing
    for sid in list(focal_details.keys()):
        for k in list(focal_details[sid].keys()):
            if k.startswith("_"):
                del focal_details[sid][k]

    # 5. Cryptographic manifest binding
    manifest_files = [
        ("lean/WindTurbineReversalV2.lean", LEAN_DIR.joinpath("WindTurbineReversalV2.lean")),
        ("lean/AuditAxioms.lean", LEAN_DIR.joinpath("AuditAxioms.lean")),
        ("scripts/verify_wind_v2.py", self_path),
        ("data/Wind_Turbines.csv", DATA_DIR.joinpath("Wind_Turbines.csv")),
        ("data/ND_Northern-Flat_Lands.srw", DATA_DIR.joinpath("ND_Northern-Flat_Lands.srw")),
        ("data/MN_Southwestern-Flat_Lands.srw", DATA_DIR.joinpath("MN_Southwestern-Flat_Lands.srw")),
        ("data/sam_us_sites_80m.json", DATA_DIR.joinpath("sam_us_sites_80m.json")),
        ("data/quadratic_moment_certificates.json", DATA_DIR.joinpath("quadratic_moment_certificates.json")),
    ]
    manifest = {}
    for rel, path in manifest_files:
        if path.exists():
            manifest[rel] = sha256_file(path)

    summary = {
        "us_37site_census": {
            "sites_total": len(sites),
            "hourly_observations_total": len(sites) * 8760,
            "sites_with_reversals": sites_with_rev,
            "total_equal_rating_pairs": total_pairs,
            "total_reversals": total_revs,
            "overall_reversal_pct": qstr(qdiv(qint(total_revs * 100), qint(total_pairs)), 2),
            "fl_vs_ge_eligible_sites": fl_ge_eligible,
            "fl_vs_ge_reversed_sites": fl_ge_revs,
            "fl_vs_ge_reversed_pct": qstr(qdiv(qint(fl_ge_revs * 100), qint(fl_ge_eligible)), 2),
            "sites": site_rows,
        },
        "focal_sites": focal_details,
    }
    master_sha256 = sha256_bytes(json.dumps({"manifest": manifest, "summary": summary}, sort_keys=True).encode("utf-8"))

    res = {
        "record_id": "ARR-2026-76FTWW50T38K2RSY",
        "version": "v2",
        "ast_audit": "ZERO_FLOAT_AST_CLEAN",
        "ast_violations": 0,
        "red_team_rejected": rej,
        "red_team_total": tot,
        "red_team_details": red_details,
        "summary": summary,
        "artifact_sha256": manifest,
        "master_sha256": master_sha256,
        "all_checks_passed": True,
    }
    if write_output:
        RESULTS_DIR.joinpath("verification_certificate.json").write_text(
            json.dumps(res, indent=2) + "\n", encoding="utf-8"
        )
    return res


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AST-audited zero-float exact-Q verifier for ARR-2026-76FTWW50T38K2RSY v2.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on any verification failure.")
    parser.add_argument("--no-write", action="store_true", help="Do not write results/verification_certificate.json.")
    args = parser.parse_args()
    out = run_full_verification(write_output=not args.no_write)
    if args.strict and not out["all_checks_passed"]:
        raise SystemExit(1)
    c = out["summary"]["us_37site_census"]
    nd = out["summary"]["focal_sites"]["ND Northern-Flat Lands"]
    mn = out["summary"]["focal_sites"]["MN Southwestern-Flat Lands"]
    print(f"AST_AUDIT={out['ast_audit']} VIOLATIONS={out['ast_violations']}")
    print(f"CENSUS_37_SITES: {c['sites_with_reversals']}/{c['sites_total']} sites reversed | {c['total_reversals']}/{c['total_equal_rating_pairs']} ({c['overall_reversal_pct']}%) | FL_vs_GE={c['fl_vs_ge_reversed_sites']}/{c['fl_vs_ge_eligible_sites']} ({c['fl_vs_ge_reversed_pct']}%)")
    print(f"ND: exact={nd['exact_gap_dec']} plug={nd['plugin_4mean_dec']} hull=[{nd['hull_lo_dec']},{nd['hull_hi_dec']}] var_dual=[{nd['quadratic_moment']['dual_lb_dec']},{nd['quadratic_moment']['dual_ub_dec']}] shrink={nd['width_shrinkage_pct']}% falsified={nd['plugin_falsified_by_variance_dual']}")
    print(f"MN: exact={mn['exact_gap_dec']} plug={mn['plugin_4mean_dec']} hull=[{mn['hull_lo_dec']},{mn['hull_hi_dec']}] var_dual=[{mn['quadratic_moment']['dual_lb_dec']},{mn['quadratic_moment']['dual_ub_dec']}] shrink={mn['width_shrinkage_pct']}% falsified={mn['plugin_falsified_by_variance_dual']}")
    print(f"RED_TEAM={out['red_team_rejected']}/{out['red_team_total']} REJECTED")
    print(f"MASTER_SHA256={out['master_sha256']}")
    print(f"ALL_CHECKS_PASSED={out['all_checks_passed']}")
