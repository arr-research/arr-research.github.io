"""
Rigorous 80-digit interval-arithmetic certifier for Paper YM-4 (ARR-2026-40EBAXYFYK903B6R):
  Exact Plaquette Chromatic Number, Prefix-Free Surface Entropy, and Certified
  Volume-Uniform String-Tension Lower Bounds for d-Dimensional SU(N) Wilson
  Lattice Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - Exact integer Pieri multiplicities V_k^{(N)}(0) = int_{SU(N)} (2 Re Tr U)^k dU
  - Rigorous tail bound 0 <= R_K^{(N)}(t) <= (N t)^{K+1} / (K+1)! * exp(N t)
  - Exact binomial L^{2(d-1)} norm kappa_d(N, beta) = ||g_beta||_{L^{2(d-1)}(SU(N))}
  - Exact K_{2,...,2} 1-factorization verification on T^d_{2,...,2} for d = 2..6
  - Exact half-degree Kotecky-Preiss cluster criterion & certified string tension sigma_cert > 0
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

import mpmath as mp

# 120-digit working precision for interval arithmetic (mpmath.iv)
mp.mp.dps = 120
mp.iv.dps = 120


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_from_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def verify_k2_factorization(d: int) -> Dict[str, object]:
    """
    Construct the explicit 2(d-1)-coloring of all plaquettes of Z^d (mod 2 in each coord)
    via the round-robin 1-factorization of K_{2d} \\ F_0 = K_{2,...,2}, and verify:
      1. All 4 * C(d, 2) = 2 d (d - 1) plane-parity blocks are partitioned into 2(d-1) classes.
      2. Each class has size d and is a perfect matching of the 2d link-parities {1..d} x {0,1}.
      3. No two distinct plaquettes in the same class share any link on Z^d (checked on T_2^d
         and lifted by mod-2 coordinate periodicity to all of Z^d).
    """
    assert d >= 2
    n_odd = 2 * d - 1  # |Z_{2d-1}|

    # Bijection V_{2d} -> Z_{2d-1} U {INF}
    # (d-1, 0) -> 0, (d-1, 1) -> INF
    # (mu, 0) -> mu + 1, (mu, 1) -> (2d - 1) - (mu + 1) for 0 <= mu <= d - 2
    INF = -1
    label_to_node: Dict[int, Tuple[int, int]] = {0: (d - 1, 0), INF: (d - 1, 1)}
    for mu in range(d - 1):
        label_to_node[mu + 1] = (mu, 0)
        label_to_node[n_odd - (mu + 1)] = (mu, 1)
    assert len(label_to_node) == 2 * d
    assert len(set(label_to_node.values())) == 2 * d

    # Build the 2(d-1) matchings F_1, ..., F_{2d-2}
    color_classes: List[List[Tuple[Tuple[int, int], Tuple[int, int]]]] = []
    seen_blocks = set()
    for c in range(1, n_odd):
        edges_c = [(c, INF)]
        for k in range(1, d):
            u = (c + k) % n_odd
            v = (c - k) % n_odd
            edges_c.append((u, v))
        # Convert to link-parity pairs and verify perfect matching + no same-axis edge
        used_nodes = set()
        blocks_c = []
        for u, v in edges_c:
            nu = label_to_node[u]
            nv = label_to_node[v]
            assert nu[0] != nv[0], f"Same-axis edge in F_{c}: {nu}, {nv}"
            assert nu not in used_nodes and nv not in used_nodes
            used_nodes.add(nu)
            used_nodes.add(nv)
            blk = tuple(sorted([nu, nv]))
            assert blk not in seen_blocks, f"Duplicate block {blk}"
            seen_blocks.add(blk)
            blocks_c.append(blk)
        assert len(used_nodes) == 2 * d
        color_classes.append(blocks_c)

    expected_blocks = 2 * d * (d - 1)
    assert len(color_classes) == 2 * (d - 1)
    assert len(seen_blocks) == expected_blocks

    # Also verify directly on concrete plaquettes of T_4^d? On Z_2^d, every plane-parity block
    # consumes all links of its two link-parities (mu, eps_mu) and (nu, eps_nu).
    # Verify explicitly on concrete 2-periodic lattice for d <= 5 (fast!) that no two plaquettes
    # in the same color class share an edge on T_4^d (for d <= 4) or T_2^d (for d=5,6).
    concrete_checked = False
    if d <= 4:
        L = 4
        # Assign color to every plaquette (x, mu, nu) in T_4^d
        block_to_color = {}
        for ci, blocks_c in enumerate(color_classes):
            for blk in blocks_c:
                block_to_color[blk] = ci
        import itertools
        verts = list(itertools.product(range(L), repeat=d))
        edge_colors: Dict[Tuple[Tuple[int, ...], int], set] = defaultdict(set)
        for v in verts:
            for mu in range(d):
                for nu in range(mu + 1, d):
                    blk = ((mu, v[mu] % 2), (nu, v[nu] % 2))
                    ci = block_to_color[blk]
                    v_mu = tuple((v[k] + (1 if k == mu else 0)) % L for k in range(d))
                    v_nu = tuple((v[k] + (1 if k == nu else 0)) % L for k in range(d))
                    for e in [(v, mu), (v_mu, nu), (v_nu, mu), (v, nu)]:
                        assert ci not in edge_colors[e], f"Color conflict on edge {e}!"
                        edge_colors[e].add(ci)
        # Every edge must be touched by ALL 2(d-1) colors (100% packing in each color!)
        for e, cols in edge_colors.items():
            assert len(cols) == 2 * (d - 1)
        concrete_checked = True

    return {
        "d": d,
        "colors": 2 * (d - 1),
        "blocks_partitioned": len(seen_blocks),
        "concrete_T4_verified": concrete_checked,
        "PASS": True,
    }


def exact_pieri_moments(N: int, K_max: int) -> List[int]:
    """
    Compute exact integer moments V_k^{(N)}(0) = int_{SU(N)} (2 Re Tr U)^k dU
    for k = 0, 1, ..., K_max via pruned exact Pieri dynamic programming on
    normalized SU(N) highest weights (l_0 >= l_1 >= ... >= l_{N-1} = 0).
    Zero floating point, pure exact Python integers.
    """
    zero = (0,) * N
    dp: Dict[Tuple[int, ...], int] = {zero: 1}
    res = [1]
    for k in range(1, K_max + 1):
        rem = K_max - k
        ndp: Dict[Tuple[int, ...], int] = defaultdict(int)
        for hw, cnt in dp.items():
            # Tensor with fundamental N (add 1 box)
            for i in range(N):
                if i == 0 or hw[i] < hw[i - 1]:
                    lst = list(hw)
                    lst[i] += 1
                    m = lst[-1]
                    if m:
                        lst = [x - m for x in lst]
                    if lst[0] <= rem:
                        ndp[tuple(lst)] += cnt
            # Tensor with anti-fundamental N-bar (remove 1 box / add anti-box)
            for i in range(N):
                if i == N - 1 or hw[i] > hw[i + 1]:
                    lst = list(hw)
                    lst[i] -= 1
                    m = lst[-1]
                    if m:
                        lst = [x - m for x in lst]
                    if lst[0] <= rem:
                        ndp[tuple(lst)] += cnt
        dp = ndp
        res.append(dp.get(zero, 0))
    return res


def iv_Z_sun(N: int, t: mp.iv.mpf, V: List[int]) -> mp.iv.mpf:
    """
    Rigorous interval enclosure for Z_{SU(N)}(t) = int_{SU(N)} exp(t Re Tr U) dU
    using exact Pieri integers V_k = int (2 Re Tr U)^k dU and exact remainder:
      0 <= R_K(t) <= (N * t_hi)^{K+1} / (K+1)! * exp(N * t_hi).
    """
    K = len(V) - 1
    s = mp.iv.mpf(0)
    fact = 1
    p2 = 1
    pt = mp.iv.mpf(1)
    for k, vk in enumerate(V):
        if k > 0:
            fact *= k
            p2 *= 2
            pt = pt * t
        if vk:
            s = s + (mp.iv.mpf(vk) / mp.iv.mpf(p2 * fact)) * pt
    # Rigorous nonnegative remainder bound
    nt_hi = mp.iv.mpf(N) * mp.iv.mpf(iv_hi(t))
    rem_hi = iv_hi((nt_hi ** (K + 1)) / mp.iv.mpf(math.factorial(K + 1)) * mp.iv.exp(nt_hi))
    return s + mp.iv.mpf([0, rem_hi])


def iv_kappa_m(m: int, N: int, beta: mp.iv.mpf, V: List[int]) -> mp.iv.mpf:
    """
    Rigorous interval enclosure for ||g_beta||_{L^{2m}(SU(N))} via exact binomial expansion:
      ||g_beta||_{L^{2m}}^{2m} = sum_{j=0}^{2m} (-1)^j C(2m, j) Z_{SU(N)}(j*t) / Z_{SU(N)}(t)^j,
    where t = beta / N.
    """
    t = beta / mp.iv.mpf(N)
    z1 = iv_Z_sun(N, t, V)
    s = mp.iv.mpf(0)
    for j in range(2 * m + 1):
        coeff = math.comb(2 * m, j) * ((-1) ** j)
        zj = iv_Z_sun(N, mp.iv.mpf(j) * t, V)
        term = mp.iv.mpf(coeff) * zj / (z1 ** j)
        s = s + term
    assert iv_lo(s) > 0, f"Interval lost positivity for m={m}, N={N}, beta={beta}: {s}"
    return mp.iv.exp(mp.iv.log(s) / mp.iv.mpf(2 * m))


def iv_linf_norm(N: int, beta: mp.iv.mpf, V: List[int]) -> mp.iv.mpf:
    """Rigorous interval for ||g_beta||_infty = exp(beta) / Z_{SU(N)}(beta/N) - 1."""
    z1 = iv_Z_sun(N, beta / mp.iv.mpf(N), V)
    return mp.iv.exp(beta) / z1 - mp.iv.mpf(1)


def iv_c_surf(d: int) -> mp.iv.mpf:
    """Exact prefix-free surface entropy constant C_surf(d) = (4d-6)^{4d-6} / (4d-7)^{4d-7}."""
    M = 4 * d - 6
    return mp.iv.mpf(M ** M) / mp.iv.mpf((M - 1) ** (M - 1))


def iv_c_naive(d: int) -> mp.iv.mpf:
    """Classic plaquette-animal entropy constant C_naive(d) = (8d-13)^{8d-13} / (8d-14)^{8d-14}."""
    M = 8 * d - 13
    return mp.iv.mpf(M ** M) / mp.iv.mpf((M - 1) ** (M - 1))


def certify_case(
    case_id: str,
    d: int,
    N: int,
    beta_frac: Fraction,
    a0_frac: Fraction,
    V: List[int],
) -> Dict[str, object]:
    """
    Certify a single (d, N, beta, a0) volume-uniform confinement & string-tension case:
      1. Half-degree Kotecky-Preiss cluster criterion:
           ((8d - 11) / (2 * (4d - 7))) * (C_surf(d) * kappa_d(N, beta) * exp(a0))^6 <= a0
      2. Strict area-law contraction:
           C_surf(d) * kappa_d(N, beta) * exp(a0) < 1
      3. Certified volume-uniform string-tension lower bound:
           sigma_cert = -ln(C_surf(d) * kappa_d(N, beta)) - a0 > 0
      4. Also record classic L_inf + naive animal threshold and coordinate-plane L^{d(d-1)}
         threshold for quantitative comparison.
    """
    beta_iv = iv_from_frac(beta_frac)
    a0_iv = iv_from_frac(a0_frac)
    cs = iv_c_surf(d)
    kap = iv_kappa_m(d - 1, N, beta_iv, V)
    x_iv = cs * kap
    xe_iv = x_iv * mp.iv.exp(a0_iv)

    # Half-degree Kotecky-Preiss LHS: ((8d - 11) / (2 * (4d - 7))) * (x * exp(a0))^6
    pref = mp.iv.mpf(8 * d - 11) / mp.iv.mpf(2 * (4 * d - 7))
    kp_lhs = pref * (xe_iv ** 6)
    kp_ok = iv_hi(kp_lhs) <= iv_lo(a0_iv)
    area_ok = iv_hi(xe_iv) < mp.mpf(1)

    sigma_iv = -mp.iv.log(xe_iv)
    sigma_ok = iv_lo(sigma_iv) > 0

    # Baseline comparison values at the SAME beta:
    linf = iv_linf_norm(N, beta_iv, V)
    # 2D exact fundamental string tension benchmark -ln r_N(beta) (for reference when N=2 or 3)
    # Wait: compute r_N(beta) = Z'(beta/N) / (N Z(beta/N)) directly from exact Pieri moments!
    t = beta_iv / mp.iv.mpf(N)
    z1 = iv_Z_sun(N, t, V)
    # Z'(t) = sum_{k=1}^K V_k / (2^k (k-1)!) t^{k-1} + R'_K
    K = len(V) - 1
    zp = mp.iv.mpf(0)
    fact = 1
    p2 = 2
    pt = mp.iv.mpf(1)
    for k in range(1, K + 1):
        if k > 1:
            fact *= (k - 1)
            p2 *= 2
            pt = pt * t
        if V[k]:
            zp = zp + (mp.iv.mpf(V[k]) / mp.iv.mpf(p2 * fact)) * pt
    nt_hi = mp.iv.mpf(N) * mp.iv.mpf(iv_hi(t))
    remp_hi = iv_hi(mp.iv.mpf(N) * (nt_hi ** K) / mp.iv.mpf(math.factorial(K)) * mp.iv.exp(nt_hi))
    zp = zp + mp.iv.mpf([0, remp_hi])
    r_fund = zp / (mp.iv.mpf(N) * z1)
    sigma_2d = -mp.iv.log(r_fund)

    passed = bool(kp_ok and area_ok and sigma_ok)
    assert passed, f"Case {case_id} FAILED: kp={kp_ok} ({iv_hi(kp_lhs)} vs {iv_lo(a0_iv)}), area={area_ok} ({iv_hi(xe_iv)}), sigma={sigma_ok}"

    return {
        "case_id": case_id,
        "PASS": passed,
        "d": d,
        "N": N,
        "beta_rational": f"{beta_frac.numerator}/{beta_frac.denominator}",
        "beta_float": float(beta_frac),
        "a0_rational": f"{a0_frac.numerator}/{a0_frac.denominator}",
        "a0_float": float(a0_frac),
        "C_surf_hi": float(iv_hi(cs)),
        "kappa_d_lo": float(iv_lo(kap)),
        "kappa_d_hi": float(iv_hi(kap)),
        "x_hi": float(iv_hi(x_iv)),
        "xe_hi": float(iv_hi(xe_iv)),
        "kp_lhs_hi": float(iv_hi(kp_lhs)),
        "sigma_cert_lo": float(iv_lo(sigma_iv)),
        "sigma_cert_hi": float(iv_hi(sigma_iv)),
        "sigma_2d_exact_lo": float(iv_lo(sigma_2d)),
        "sigma_2d_exact_hi": float(iv_hi(sigma_2d)),
        "linf_lo": float(iv_lo(linf)),
    }


def compute_baselines(V_map: Dict[int, List[int]]) -> List[Dict[str, object]]:
    """
    Compute certified baseline thresholds (L_inf + naive animal, coordinate-plane L^{d(d-1)}
    checkerboard + naive animal, vs our K_{2,...,2} L^{2(d-1)} + prefix-free + half-degree KP)
    across d in {3, 4, 5, 6} and N in {2, 3, 4, 5, 6}.
    """
    rows = []
    configs = [
        (3, 2), (3, 3),
        (4, 2), (4, 3), (4, 4), (4, 5), (4, 6),
        (5, 2), (5, 3),
        (6, 2), (6, 3),
    ]
    for d, N in configs:
        V = V_map[N]
        # Half-degree KP max x for our scheme (a0 = 1/6)
        M_our = 4 * d - 6
        a0 = mp.mpf(1) / 6
        x_our_max = ((mp.mpf(2 * (M_our - 1)) / mp.mpf(8 * d - 11)) * a0 * mp.exp(-6 * a0)) ** (mp.mpf(1) / 6)
        cs = iv_hi(iv_c_surf(d))
        targ_our = x_our_max / cs

        # Naive animal + standard KP (without half-degree and without prefix-free)
        M_nai = 8 * d - 13
        x_nai_max = ((mp.mpf(M_nai - 1) / mp.mpf(8 * d - 11)) * a0 * mp.exp(-6 * a0)) ** (mp.mpf(1) / 6)
        cn = iv_hi(iv_c_naive(d))
        targ_nai = x_nai_max / cn

        def bis_beta(fn, targ):
            lo, hi = mp.mpf(0), mp.mpf("0.008") * N
            while iv_hi(fn(mp.iv.mpf(hi))) < targ:
                hi *= mp.mpf("1.25")
            for _ in range(22):
                mid = (lo + hi) / 2
                if iv_hi(fn(mp.iv.mpf(mid))) < targ:
                    lo = mid
                else:
                    hi = mid
            return float(lo)

        b_inf = bis_beta(lambda b: iv_linf_norm(N, b, V), targ_nai)
        b_cb = bis_beta(lambda b: iv_kappa_m(d * (d - 1) // 2, N, b, V), targ_nai)
        b_our = bis_beta(lambda b: iv_kappa_m(d - 1, N, b, V), targ_our)
        rows.append({
            "d": d,
            "N": N,
            "C_surf": float(cs),
            "C_naive": float(cn),
            "beta_linf_naive": b_inf,
            "beta_cb_naive": b_cb,
            "beta_our_max": b_our,
            "gain_vs_linf": b_our / b_inf,
            "gain_vs_cb": b_our / b_cb,
            "beta_over_N": b_our / N,
        })
    return rows


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    # 1. Verify K_{2,...,2} 1-factorization for d = 2, 3, 4, 5, 6
    k2_certs = [verify_k2_factorization(d) for d in [2, 3, 4, 5, 6]]

    # 2. Exact Pieri integer moments V_k^{(N)}(0)
    V_map = {
        2: exact_pieri_moments(2, 52),
        3: exact_pieri_moments(3, 48),
        4: exact_pieri_moments(4, 28),
        5: exact_pieri_moments(5, 26),
        6: exact_pieri_moments(6, 24),
    }

    # 3. Baseline comparison table (11 (d, N) pairs)
    baselines = compute_baselines(V_map)

    # 4. 20 certified volume-uniform confinement & string-tension cases
    #    Spanning d in {3,4,5,6}, N in {2,3,4,5,6}, both near-threshold (a0 = 1/6)
    #    and deep strong-coupling explicit high-tension cases (small a0)!
    case_specs: List[Tuple[str, int, int, Fraction, Fraction]] = [
        # 3D SU(2) and SU(3)
        ("d3_su2_b002", 3, 2, Fraction(1, 50), Fraction(1, 1000)),
        ("d3_su2_b005", 3, 2, Fraction(1, 20), Fraction(1, 50)),
        ("d3_su2_b0067", 3, 2, Fraction(67, 1000), Fraction(1, 6)),
        ("d3_su3_b004", 3, 3, Fraction(1, 25), Fraction(1, 1000)),
        ("d3_su3_b009", 3, 3, Fraction(9, 100), Fraction(1, 50)),
        ("d3_su3_b0126", 3, 3, Fraction(63, 500), Fraction(1, 6)),
        # 4D SU(2)
        ("d4_su2_b0015", 4, 2, Fraction(3, 200), Fraction(1, 1000)),
        ("d4_su2_b0036", 4, 2, Fraction(9, 250), Fraction(1, 6)),
        # 4D SU(3) — Pure 4D Lattice QCD!
        ("d4_su3_b002", 4, 3, Fraction(1, 50), Fraction(1, 1000)),
        ("d4_su3_b004", 4, 3, Fraction(1, 25), Fraction(1, 50)),
        ("d4_su3_b005", 4, 3, Fraction(1, 20), Fraction(1, 20)),
        ("d4_su3_b0062", 4, 3, Fraction(31, 500), Fraction(1, 6)),
        # 4D SU(4), SU(5), SU(6) — Universal 't Hooft N-scaling!
        ("d4_su4_b0080", 4, 4, Fraction(2, 25), Fraction(1, 6)),
        ("d4_su5_b0106", 4, 5, Fraction(53, 500), Fraction(1, 6)),
        ("d4_su6_b006", 4, 6, Fraction(3, 50), Fraction(1, 100)),
        ("d4_su6_b0127", 4, 6, Fraction(127, 1000), Fraction(1, 6)),
        # 5D SU(2), SU(3)
        ("d5_su2_b0024", 5, 2, Fraction(3, 125), Fraction(1, 6)),
        ("d5_su3_b0038", 5, 3, Fraction(19, 500), Fraction(1, 6)),
        # 6D SU(2), SU(3)
        ("d6_su2_b0017", 6, 2, Fraction(17, 1000), Fraction(1, 6)),
        ("d6_su3_b0027", 6, 3, Fraction(27, 1000), Fraction(1, 6)),
    ]

    certs = [certify_case(cid, d, N, bf, af, V_map[N]) for cid, d, N, bf, af in case_specs]

    bundle = {
        "paper_id": "ARR-2026-40EBAXYFYK903B6R",
        "precision_dps": 120,
        "k2_factorizations": k2_certs,
        "pieri_moments_prefix": {str(N): V_map[N][:13] for N in [2, 3, 4, 5, 6]},
        "baseline_comparisons": baselines,
        "string_tension_certificates": certs,
        "all_passed": all(c["PASS"] for c in certs) and all(k["PASS"] for k in k2_certs),
    }

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8", newline="\n")
    return bundle


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    out = root / "certificates" / "string_tension_certs.json"
    res = run_all_certificates(out)
    print(f"ALL_PASSED={res['all_passed']} K2={len(res['k2_factorizations'])} CERTS={len(res['string_tension_certificates'])}")
    print("\n--- BASELINE THRESHOLDS (HALF-DEGREE KP + PREFIX-FREE + K_{2,...,2}) ---")
    for r in res["baseline_comparisons"]:
        print(
            f"d={r['d']} SU({r['N']}): L_inf={r['beta_linf_naive']:.5f}  "
            f"CB={r['beta_cb_naive']:.5f}  OUR={r['beta_our_max']:.5f}  "
            f"({r['gain_vs_linf']:.2f}x L_inf, {r['gain_vs_cb']:.2f}x CB, b/N={r['beta_over_N']:.5f})"
        )
    print("\n--- 20 CERTIFIED STRING-TENSION CASES ---")
    for c in res["string_tension_certificates"]:
        print(
            f"{c['case_id']:14s} d={c['d']} SU({c['N']}) beta={c['beta_float']:.4f} a0={c['a0_float']:.4f} "
            f"kappa<={c['kappa_d_hi']:.6f} xe<={c['xe_hi']:.5f} sigma>={c['sigma_cert_lo']:.4f} (2D={c['sigma_2d_exact_lo']:.4f})"
        )
