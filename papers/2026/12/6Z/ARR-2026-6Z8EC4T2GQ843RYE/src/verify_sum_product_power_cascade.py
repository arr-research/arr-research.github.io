#!/usr/bin/env python3
"""OV-52 (ARR-2026-6Z8EC4T2GQ843RYE): Pure-Q exact verifier for power-exponent
iterated sum-product sets, Conjecture 1.5 resolution, and multi-phase freezing cascades.

Zero float literals, zero true divisions (/), zero float/math imports: AST = (0, 0, 0).
"""

from __future__ import annotations

import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


def q_inv(x: Fraction) -> Fraction:
    if x == 0:
        raise ValueError("Division by zero in q_inv")
    return Fraction(x.denominator, x.numerator)


def q_div(a: Fraction, b: Fraction) -> Fraction:
    return a * q_inv(b)


def kappa(tau: Fraction) -> Fraction:
    """kappa_tau = (1 + tau) / tau = 1 + 1 / tau for tau > 0."""
    assert tau > 0
    return Fraction(1, 1) + q_inv(tau)


def q_str(val: Fraction, digits: int = 6) -> str:
    """Format an exact rational as a truncated decimal string without floats."""
    scale = 10 ** digits
    neg = val < 0
    aval = -val if neg else val
    scaled = (aval.numerator * scale) // aval.denominator
    ip = scaled // scale
    fp = scaled % scale
    sign = "-" if neg and scaled > 0 else ""
    return f"{sign}{ip}.{fp:0{digits}d}"


def D_prefix_sequence(G_sorted: Sequence[int], M_base: int, kap: Fraction) -> List[Fraction]:
    """Exact 1-line recurrence:
       D^{(0)} = kap^{M_base},
       D^{(r0)} = kap * D^{(r0 - 1)} - kap^{sum_{q < r0} G_q} * (kap^{G_{r0}} - 1).
    """
    D = [kap ** M_base]
    s_rem = 0
    for Gr in G_sorted:
        D.append(kap * D[-1] - (kap ** s_rem) * (kap ** Gr - 1))
        s_rem += Gr
    return D


def D_closed_formula(G_sorted: Sequence[int], M_base: int, r0: int, kap: Fraction) -> Fraction:
    """Direct closed-form formula for D^{(r0)} to cross-check the recurrence."""
    D = kap ** (r0 + M_base)
    rem_G = sum(G_sorted[:r0])
    for j in range(1, r0 + 1):
        Gr = G_sorted[r0 - j]
        rem_G -= Gr
        D -= (kap ** (j - 1)) * (kap ** rem_G) * (kap ** Gr - 1)
    return D


def gu_jiang_dkm(k: int, m: int) -> int:
    """Gu & Jiang Conjecture 1.5 formula d_{k,m} (eq. (1.6) of arXiv:2611.41355)."""
    tot_exp = k * m + (k * (k - 1) // 2) * (m - 1)
    val = 1 << tot_exp
    for i in range(1, k):
        e1 = ((k - i) * (k - i - 1) // 2) * (m - 1) + i - 1
        e2 = (k - i) * (m - 1)
        val -= (1 << e1) * ((1 << e2) - 1)
    return val


def gen_valid_orderings(counts: Dict[Tuple[str, int], int], placed_L: frozenset) -> List[Tuple[Tuple[str, int], ...]]:
    out: List[Tuple[Tuple[str, int], ...]] = []
    if sum(counts.values()) == 0:
        return [()]
    for tok in sorted(counts.keys()):
        if counts[tok] == 0:
            continue
        if tok[0] == "P" and tok[1] not in placed_L:
            continue
        counts[tok] -= 1
        new_L = placed_L | ({tok[1]} if tok[0] == "L" else set())
        for rest in gen_valid_orderings(counts, new_L):
            out.append((tok,) + rest)
        counts[tok] += 1
    return out


def solve_lp_all_vertices(seq: Sequence[Tuple[str, int]], kap: Fraction, k: int) -> Fraction:
    """Exact extreme-point LP maximum over all vertices sigma in {0, 1}^k for a fixed ordering."""
    best = Fraction(0, 1)
    km1 = kap - 1
    for bits in itertools.product((0, 1), repeat=k):
        S = Fraction(1, 1)
        A: Dict[int, Fraction] = {}
        for tok, r in seq:
            if tok == "L":
                ar = S if bits[r - 1] == 1 else Fraction(0, 1)
                A[r] = ar
                S = S + km1 * ar
            elif tok == "Z":
                S = kap * S
            else:
                S = kap * S - km1 * A[r]
        if S > best:
            best = S
    return best


# ---------------------------------------------------------------------------
# Module M1: Exhaustive Power-Exponent Dyadic Shell Min-Cut LP Certification
# ---------------------------------------------------------------------------
def verify_m1_exhaustive_power_lp() -> Dict[str, object]:
    cases = [
        ("T_2_2", 2, [0, 1], 3, {("L", 1): 1, ("L", 2): 1, ("Z", 0): 2, ("P", 2): 1},
         [Fraction(1, 2), Fraction(1, 1), Fraction(5, 1), Fraction(20, 1)]),
        ("T_2_3", 2, [0, 2], 6, {("L", 1): 1, ("L", 2): 1, ("Z", 0): 4, ("P", 2): 2},
         [Fraction(1, 2), Fraction(1, 1), Fraction(3, 1), Fraction(10, 1), Fraction(20, 1)]),
        ("T_3_2", 3, [0, 1, 2], 6, {("L", 1): 1, ("L", 2): 1, ("L", 3): 1, ("Z", 0): 3, ("P", 2): 1, ("P", 3): 2},
         [Fraction(1, 2), Fraction(1, 1), Fraction(5, 1), Fraction(10, 1), Fraction(20, 1)]),
    ]
    results = []
    for name, k, G_sorted, M_base, counts, taus in cases:
        orderings = gen_valid_orderings(dict(counts), frozenset())
        tau_rows = []
        for tau in taus:
            kap = kappa(tau)
            D_seq = D_prefix_sequence(G_sorted, M_base, kap)
            for r0 in range(k + 1):
                assert D_seq[r0] == D_closed_formula(G_sorted, M_base, r0, kap)
            can_max = max(D_seq)
            best_r0 = D_seq.index(can_max)
            lp_max = Fraction(0, 1)
            for seq in orderings:
                val = solve_lp_all_vertices(seq, kap, k)
                if val > lp_max:
                    lp_max = val
            assert lp_max == can_max, f"LP mismatch for {name} at tau={tau}: {lp_max} vs {can_max}"
            if tau == Fraction(1, 1):
                m_val = 2 if name in ("T_2_2", "T_3_2") else 3
                assert can_max == Fraction(gu_jiang_dkm(k, m_val), 1)
            tau_rows.append({
                "tau": str(tau),
                "D_max_dec": q_str(can_max, 6),
                "optimal_r0": best_r0,
                "exact_match": True,
            })
        results.append({
            "family": name,
            "valid_orderings": len(orderings),
            "checks": tau_rows,
        })
    return {"families": results}


# ---------------------------------------------------------------------------
# Module M2: Discrete Unimodality & Multi-Phase Freezing Cascade Thresholds
# ---------------------------------------------------------------------------
def bisect_monotone_root(fn, lo: Fraction, hi: Fraction, steps: int = 45) -> Tuple[Fraction, Fraction]:
    flo = fn(lo)
    fhi = fn(hi)
    dec = flo > 0 and fhi < 0
    inc = flo < 0 and fhi > 0
    assert dec or inc, f"Root not bracketed: flo={flo}, fhi={fhi}"
    a, b = lo, hi
    for _ in range(steps):
        mid = (a + b) * Fraction(1, 2)
        fm = fn(mid)
        if fm == 0:
            return (mid, mid)
        if dec:
            if fm > 0:
                a = mid
            else:
                b = mid
        else:
            if fm < 0:
                a = mid
            else:
                b = mid
    return (a, b)


def verify_m2_unimodality_and_cascades() -> Dict[str, object]:
    # 1. Verify discrete unimodality across all (k, m, tau) in grid
    unimodality_checks = 0
    for k in range(2, 6):
        for m in range(2, 5):
            G = [(r - 1) * (m - 1) for r in range(1, k + 1)]
            M_base = (k * (k + 1) // 2) * (m - 1)
            for tau in [Fraction(1, 2), Fraction(1, 1), Fraction(3, 1), Fraction(8, 1), Fraction(15, 1), Fraction(35, 1)]:
                Ds = D_prefix_sequence(G, M_base, kappa(tau))
                # Once Ds[r] <= Ds[r-1], must strictly decrease thereafter
                dropped = False
                for r in range(1, k + 1):
                    if dropped:
                        assert Ds[r] < Ds[r - 1]
                    elif Ds[r] <= Ds[r - 1]:
                        dropped = True
                # Verify G_r <= 1 never freezes: for m=2, Ds[2] > Ds[1] > Ds[0] always
                assert Ds[1] > Ds[0]
                if m == 2:
                    assert Ds[2] > Ds[1]
                unimodality_checks += 1

    # 2. Certify exact freezing cascade brackets for representative Taylor families
    cascade_specs = [
        (2, 3),
        (3, 2),
        (3, 3),
        (4, 2),
        (4, 3),
    ]
    cascades = []
    for k, m in cascade_specs:
        G = [(r - 1) * (m - 1) for r in range(1, k + 1)]
        M_base = (k * (k + 1) // 2) * (m - 1)
        thresholds = []
        for r0 in range(k, 1, -1):
            if G[r0 - 1] <= 1:
                continue
            def diff_fn(tau_val: Fraction, _r0: int = r0, _G: List[int] = G, _M: int = M_base) -> Fraction:
                Ds = D_prefix_sequence(_G, _M, kappa(tau_val))
                return Ds[_r0] - Ds[_r0 - 1]
            lo, hi = bisect_monotone_root(diff_fn, Fraction(1, 1), Fraction(60, 1), steps=45)
            # Confirm strict sign flip at endpoints
            assert diff_fn(lo) > 0 and diff_fn(hi) < 0
            thresholds.append({
                "transition": f"{r0}->{r0 - 1}",
                "tau_lo_dec": q_str(lo, 6),
                "tau_hi_dec": q_str(hi, 6),
                "lo_val": lo,
                "hi_val": hi,
            })
        # Certify strictly increasing threshold cascade: tau_k* < tau_{k-1}* < ...
        for idx in range(len(thresholds) - 1):
            assert thresholds[idx]["hi_val"] < thresholds[idx + 1]["lo_val"]
        for t in thresholds:
            del t["lo_val"]
            del t["hi_val"]
        cascades.append({"k": k, "m": m, "G": G, "M_base": M_base, "thresholds": thresholds})

    return {
        "unimodality_grid_checks": unimodality_checks,
        "cascades": cascades,
    }


# ---------------------------------------------------------------------------
# Module M3: Mixed-Exponent Remark 2.10 & Uniform (F_{m,tau})^s Golden Ratio
# ---------------------------------------------------------------------------
def verify_m3_mixed_and_golden_ratio() -> Dict[str, object]:
    # 1. Verify (p, q) = (2, 2) strict D_1 - D_0 > 0 across rational grid
    p2q2_checks = 0
    taus = [Fraction(1, 3), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(5, 1), Fraction(10, 1), Fraction(50, 1)]
    for t1 in taus:
        for t2 in taus:
            if t1 > t2:
                continue  # so kappa(t1) >= kappa(t2)
            k1 = kappa(t1)
            k2 = kappa(t2)
            D0 = k1 * k2
            D1 = Fraction(1, 1) + (k1 * k1 - 1) * k2
            margin = D1 - D0
            lb = min(Fraction(1, 1), (k1 - 1) * (k1 - 1) * (k1 + 1))
            assert margin >= lb > 0
            p2q2_checks += 1

    # 2. Verify (p, q) = (2, 3), (tau, sigma) = (7, 10): D_0 > max(D_1, D_2)
    k7 = kappa(Fraction(7, 1))
    k10 = kappa(Fraction(10, 1))
    D0_23 = k7 * (k10 ** 2)
    D1_23 = Fraction(1, 1) + (k7 ** 2 - 1) * (k10 ** 2)
    D2_23 = Fraction(1, 1) + (k10 ** 3 - 1) * k7
    assert D0_23 > D1_23 and D0_23 > D2_23

    # 3. Uniform (F_{m,tau})^s asymptotic threshold tau_inf(m) solving tau = (1 + 1/tau)^{m-1}
    asymp_limits = []
    for m in [2, 3, 4]:
        def f_lim(t: Fraction, _m: int = m) -> Fraction:
            return t - (kappa(t) ** (_m - 1))
        lo, hi = bisect_monotone_root(f_lim, Fraction(1, 1), Fraction(4, 1), steps=45)
        asymp_limits.append({"m": m, "tau_inf_dec": [q_str(lo, 6), q_str(hi, 6)]})
        if m == 2:
            # Verify golden ratio phi^2 - phi - 1 = 0 inside [lo, hi]
            assert lo * lo - lo - 1 < 0 < hi * hi - hi - 1

    # 4. Exact s-thresholds tau_s^*(2) for (F_{2,tau})^s, s = 3, 4, 5, 6, 8, 10
    s_thresholds = []
    for s in [3, 4, 5, 6, 8, 10]:
        def f_s(t: Fraction, _s: int = s) -> Fraction:
            # D_0 - D_i = k^{s-1} * (1 + k - k^2) - 1, where 1 + k - k^2 = (t^2 - t - 1) / t^2.
            k_t = kappa(t)
            return (k_t ** _s) - (Fraction(1, 1) + (k_t * k_t - 1) * (k_t ** (_s - 1)))
        lo, hi = bisect_monotone_root(f_s, Fraction(16, 10), Fraction(4, 1), steps=45)
        if s == 3:
            assert Fraction(307959, 100000) < lo and hi < Fraction(307960, 100000)
        s_thresholds.append({"s": s, "tau_s_dec": [q_str(lo, 6), q_str(hi, 6)]})

    return {
        "p2q2_grid_checks": p2q2_checks,
        "p2q3_witness_7_10": {
            "D0": str(D0_23),
            "D1": str(D1_23),
            "D2": str(D2_23),
        },
        "tau_inf_limits": asymp_limits,
        "uniform_m2_thresholds": s_thresholds,
    }


# ---------------------------------------------------------------------------
# Module M4: Remark 3.8 Recurrence, Gap Bounds, CB Rank & Lemma 4.6 Exhaustive
# ---------------------------------------------------------------------------
def can_represent_in_Fk(target: Fraction, k: int, min_den: int = 1) -> bool:
    """Exact exhaustive branch-and-bound in Q checking if target in F_k with all denominators >= min_den."""
    if target < 0:
        return False
    if target == 0:
        return True
    if k == 0:
        return False
    if k == 1:
        # target = 1/a for integer a >= min_den
        return target.numerator == 1 and target.denominator >= min_den
    # Since 1/a <= target <= k/a, we have ceil(1/target) <= a <= floor(k/target)
    a_lo = max(min_den, -((-target.denominator) // target.numerator))
    a_hi = (k * target.denominator) // target.numerator
    for a in range(a_lo, a_hi + 1):
        if can_represent_in_Fk(target - Fraction(1, a), k - 1, a):
            return True
    return False


def can_represent_in_F2F3(target: Fraction) -> bool:
    """Exact exhaustive check in Q whether target = (u1 + u2) * (v1 + v2 + v3) in F_2 * F_3
    for any target > 5/2 (so u_min = (2/5)*target > 1)."""
    if target == 0:
        return True
    # Step A: Every v in F_3 satisfies either v = 3 or v <= 5/2
    # (since 1+1+1 = 3 and any denominator >= 2 gives at most 1 + 1 + 1/2 = 5/2).
    # Step B: If v = 3, then u = target / 3 must lie in F_2.
    if can_represent_in_Fk(q_div(target, Fraction(3, 1)), 2):
        return True
    # Step C: Otherwise v <= 5/2, so u = u1 + u2 = target / v >= (2/5) * target.
    u_min = q_div(target * 2, Fraction(5, 1))
    # For u = 1/a1 + 1/a2 >= u_min (a1 <= a2, or u2 = 0): a1 <= floor(2 / u_min).
    a1_hi = (2 * u_min.denominator) // u_min.numerator
    for a1 in range(1, a1_hi + 1):
        u0 = Fraction(1, a1)
        if u0 >= u_min and can_represent_in_Fk(q_div(target, u0), 3):
            return True
        if u0 >= u_min:
            raise ValueError("Unexpected u0 >= u_min for target > 5/2")
        need = u_min - u0
        a2_hi = need.denominator // need.numerator
        for a2 in range(a1, a2_hi + 1):
            u_val = Fraction(1, a1) + Fraction(1, a2)
            if u_val >= u_min and can_represent_in_Fk(q_div(target, u_val), 3):
                return True
    return False


def verify_m4_recurrence_gaps_and_lemma46() -> Dict[str, object]:
    # 1. Verify Remark 3.8 recurrence & two-sided relative gap bounds for all 2 <= k <= 6, 2 <= m <= 6
    gap_checks = 0
    for k in range(2, 7):
        for m in range(2, 7):
            dkm = gu_jiang_dkm(k, m)
            M_tot = k * m + (k * (k - 1) // 2) * (m - 1)
            G = [(r - 1) * (m - 1) for r in range(1, k + 1)]
            M_base = (k * (k + 1) // 2) * (m - 1)
            assert M_tot == k + M_base
            Ds = D_prefix_sequence(G, M_base, Fraction(2, 1))
            assert Ds[k] == Fraction(dkm, 1)
            # Exact Remark 3.8 recurrence:
            d_prev = gu_jiang_dkm(k - 1, m)
            M_prev = (k - 1) * m + ((k - 1) * (k - 2) // 2) * (m - 1)
            s_prev = ((k - 1) * (k - 2) // 2) * (m - 1)
            rhs_rec = (2 * d_prev + (1 << M_tot) - (1 << (M_prev + 1))
                       - (1 << s_prev) * ((1 << ((k - 1) * (m - 1))) - 1))
            assert dkm == rhs_rec
            # Two-sided relative gap bounds:
            #   2^{-km} * (1 - 2^{-(k-1)(m-1)}) <= 1 - d_{k,m}/2^{M_tot} < 2^{-km + 1}
            rel_gap = Fraction((1 << M_tot) - dkm, 1 << M_tot)
            lb = Fraction(1, 1 << (k * m)) * (Fraction(1, 1) - Fraction(1, 1 << ((k - 1) * (m - 1))))
            ub = Fraction(1, 1 << (k * m - 1))
            assert lb <= rel_gap < ub
            gap_checks += 1

    # 2. Exact exhaustive arithmetic certificate for Gu & Jiang Lemma 4.6 witness 23/8
    w = Fraction(23, 8)
    assert w == Fraction(1, 1) + (Fraction(1, 1) + Fraction(1, 2)) * (Fraction(1, 1) + Fraction(1, 4))
    assert not can_represent_in_Fk(w, 4)
    assert not can_represent_in_F2F3(w)

    return {
        "recurrence_and_gap_grid_checks": gap_checks,
        "sample_dkm": {
            "d_2_2": gu_jiang_dkm(2, 2),
            "d_2_3": gu_jiang_dkm(2, 3),
            "d_3_2": gu_jiang_dkm(3, 2),
            "d_3_3": gu_jiang_dkm(3, 3),
            "d_4_2": gu_jiang_dkm(4, 2),
            "d_4_3": gu_jiang_dkm(4, 3),
        },
        "lemma46_witness": {
            "value": "23/8",
            "in_F_plus_F2F2": True,
            "in_F4": False,
            "in_F2F3": False,
        },
    }


def ast_zero_float_audit(path: Path) -> Tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    truedivs = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truedivs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "cmath", "numpy", "scipy", "mpmath"}:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"math", "cmath", "numpy", "scipy", "mpmath"}:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return (floats, truedivs, bad_imports)


def run_all_verifications() -> Dict[str, object]:
    self_path = Path(__file__).resolve()
    ast_tuple = ast_zero_float_audit(self_path)
    assert ast_tuple == (0, 0, 0), f"AST audit failed: {ast_tuple}"
    report = {
        "paper_id": "ARR-2026-6Z8EC4T2GQ843RYE",
        "ast_audit": list(ast_tuple),
        "M1_exhaustive_power_lp": verify_m1_exhaustive_power_lp(),
        "M2_unimodality_and_cascades": verify_m2_unimodality_and_cascades(),
        "M3_mixed_and_golden_ratio": verify_m3_mixed_and_golden_ratio(),
        "M4_recurrence_gaps_and_lemma46": verify_m4_recurrence_gaps_and_lemma46(),
    }
    payload = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    file_bytes = self_path.read_bytes()
    file_sha256 = hashlib.sha256(file_bytes).hexdigest()
    report["cert_sha256"] = cert_sha256
    report["script_sha256"] = file_sha256
    report["script_bytes"] = len(file_bytes)
    return report


def main() -> None:
    report = run_all_verifications()
    out_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    print(f"AST={tuple(report['ast_audit'])}")
    print(f"CERT_SHA256={report['cert_sha256']}")
    print(f"SCRIPT_SHA256={report['script_sha256']}")
    print(f"SCRIPT_BYTES={report['script_bytes']}")
    print(f"WROTE={out_path}")


if __name__ == "__main__":
    main()
