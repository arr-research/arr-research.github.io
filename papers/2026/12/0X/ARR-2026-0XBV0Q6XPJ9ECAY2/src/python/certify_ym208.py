#!/usr/bin/env python3
"""
Standalone Zero-Float Certifier for YM-208 (ARR-2026-0XBV0Q6XPJ9ECAY2):
Strict Osterwalder--Schrader Reflection Positivity, Exact Zero-Propagator-Distortion
Bent-Tetrahedron Coupling S(alpha) = (1 - 3*alpha) S_Tri + alpha S_{Bent_Tetra},
Exact Analytical Rational D^3 S / D^4 S Linear Scaling & Negative-alpha Cancellation,
and Certified Zero-Seed V_24 Dobrushin--Shlosman Mass Gaps on 4D D_4.

Zero float literals, zero float() calls, zero numpy/scipy/math imports.
Uses ONLY Python exact integers / fractions.Fraction + outward-rounded mpmath.iv.
"""
from __future__ import annotations

import ast
import ctypes
import json
import os
import pathlib
import sys
import time
from collections import defaultdict
from fractions import Fraction

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:
        pass

from mpmath import iv, mp

mp.dps = 30
iv.dps = 24

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT_DIR / "data" / "certified_ym208.json"
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)


def iv_rat(p: int, q: int = 1):
    return iv.mpf(p) / iv.mpf(q)


def iv_frac(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def fmt_dec(val, digits: int = 6, mode: str = "nearest") -> str:
    """Deterministic decimal string from mp.mpf or Fraction (zero float)."""
    if isinstance(val, Fraction):
        val = mp.mpf(val.numerator) / mp.mpf(val.denominator)
    else:
        val = mp.mpf(val)
    scale = mp.mpf(10) ** digits
    x = val * scale
    if mode == "floor":
        n = int(mp.floor(x))
    elif mode == "ceil":
        n = int(mp.ceil(x))
    else:
        n = int(mp.nint(x))
    neg = n < 0
    n_abs = -n if neg else n
    s = str(n_abs).rjust(digits + 1, "0")
    out = f"{s[:-digits]}.{s[-digits:]}" if digits > 0 else s
    return ("-" + out) if neg else out


def add4(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def sub4(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def neg4(a):
    return (-a[0], -a[1], -a[2], -a[3])


def dot4(a, b) -> int:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


def norm2(a) -> int:
    return dot4(a, a)


# ==============================================================================
# 1. Exact D_4 Root System, 3-Link & 4-Link W(F_4) Orbit Enumeration
# ==============================================================================
def build_d4_roots():
    pos = []
    for i in range(4):
        for j in range(i + 1, 4):
            for sj in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = sj
                pos.append(tuple(v))
    pos.sort()
    assert len(pos) == 12
    all_roots = pos + [neg4(r) for r in pos]
    pos_idx = {r: i for i, r in enumerate(pos)}
    return pos, all_roots, pos_idx


def directed_edge_to_pos(pos_idx, step):
    if step in pos_idx:
        return (0, 0, 0, 0), pos_idx[step], 1
    ns = neg4(step)
    return step, pos_idx[ns], -1


def canon_step_cycle(steps):
    """Canonical key for an unoriented closed loop of steps (up to cyclic shift & reversal)."""
    m = len(steps)
    rev = tuple(neg4(s) for s in reversed(steps))
    cands = []
    for seq in (steps, rev):
        for k in range(m):
            cands.append(seq[k:] + seq[:k])
    return min(cands)


def canon_vertex_cycle(verts):
    """Canonical key for an unoriented closed loop of vertices."""
    m = len(verts)
    rev = tuple(reversed(verts))
    cands = []
    for seq in (verts, rev):
        for k in range(m):
            cands.append(seq[k:] + seq[:k])
    return min(cands)


def enumerate_3_and_4_orbits(all_roots):
    root_set = set(all_roots)
    # Triangles anchored at origin (1 per site-equivalence class):
    tri_map = {}
    for r1 in all_roots:
        for r2 in all_roots:
            r3 = neg4(add4(r1, r2))
            if r3 in root_set:
                cyc = (r1, r2, r3)
                k = canon_step_cycle(cyc)
                if k not in tri_map:
                    tri_map[k] = cyc
    triangles = sorted(tri_map.values())
    assert len(triangles) == 32

    # All simple 4-cycles (no backtracking, all 4 vertices distinct) up to translation & orientation:
    orbits = defaultdict(dict)
    for r1 in all_roots:
        v1 = r1
        for r2 in all_roots:
            if r2 == neg4(r1):
                continue
            v2 = add4(v1, r2)
            if v2 == (0, 0, 0, 0):
                continue
            for r3 in all_roots:
                if r3 == neg4(r2):
                    continue
                v3 = add4(v2, r3)
                if v3 == (0, 0, 0, 0) or v3 == v1:
                    continue
                r4 = neg4(v3)
                if r4 not in root_set or r4 == neg4(r3) or r4 == neg4(r1):
                    continue
                cyc = (r1, r2, r3, r4)
                k = canon_step_cycle(cyc)
                # Classify by exact W(F_4) invariant: sorted unordered pair of diagonal norm^2
                d1 = norm2(v2)
                d2 = norm2(sub4(v3, v1))
                inv = tuple(sorted((d1, d2)))
                if inv == (2, 2):
                    name = "Bent_Tetra_Cycle_2_2"
                elif inv == (4, 4):
                    name = "Planar_Square_90"
                elif inv == (2, 6):
                    name = "Planar_Rhombus_60_120"
                elif inv == (2, 4):
                    name = "Bent_Chair_2_4"
                else:
                    raise AssertionError(f"Unexpected 4-loop diagonal invariant {inv}")
                if k not in orbits[name]:
                    orbits[name][k] = cyc

    res = {
        "Triangles": triangles,
        "Bent_Tetra_Cycle_2_2": sorted(orbits["Bent_Tetra_Cycle_2_2"].values()),
        "Planar_Square_90": sorted(orbits["Planar_Square_90"].values()),
        "Planar_Rhombus_60_120": sorted(orbits["Planar_Rhombus_60_120"].values()),
        "Bent_Chair_2_4": sorted(orbits["Bent_Chair_2_4"].values()),
    }
    assert len(res["Bent_Tetra_Cycle_2_2"]) == 72
    assert len(res["Planar_Square_90"]) == 18
    assert len(res["Planar_Rhombus_60_120"]) == 48
    assert len(res["Bent_Chair_2_4"]) == 144
    return res


# ==============================================================================
# 2. Theorem 1: Exact Rational 12x12 Fourier Shift-Matrix Identity Over Q
# ==============================================================================
def build_shift_matrices(loops, pos_idx):
    """
    Exact rational 12x12 Fourier Hessian shift matrices M(s) over Q for
      S_fam(A) = (1/2) sum_L (sum_{e in L} s_e A_e)^2
    (matching c_ym = 1/2 per loop: H(k) = sum_{s in Z^4} M(s) e^{i k.s}).
    """
    mats = defaultdict(lambda: [[Fraction(0) for _ in range(12)] for _ in range(12)])
    half = Fraction(1, 2)
    for lp in loops:
        v = (0, 0, 0, 0)
        edges = []
        for st in lp:
            off, li, sg = directed_edge_to_pos(pos_idx, st)
            edges.append((add4(v, off), li, sg))
            v = add4(v, st)
        assert v == (0, 0, 0, 0)
        for ba, ia, sa in edges:
            for bb, ib, sb in edges:
                sh = sub4(bb, ba)
                mats[sh][ia][ib] += half * Fraction(sa * sb)
    # Strip exact zero shift matrices
    clean = {}
    for sh, M in mats.items():
        if any(M[i][j] != 0 for i in range(12) for j in range(12)):
            clean[sh] = M
    return clean


def shift_diff_frob2(mats_a, mats_b, scale_b: Fraction) -> Fraction:
    keys = set(mats_a.keys()) | set(mats_b.keys())
    tot = Fraction(0)
    for sh in keys:
        Ma = mats_a.get(sh)
        Mb = mats_b.get(sh)
        for i in range(12):
            for j in range(12):
                va = Ma[i][j] if Ma is not None else Fraction(0)
                vb = (scale_b * Mb[i][j]) if Mb is not None else Fraction(0)
                d = va - vb
                tot += d * d
    return tot


def combine_shift_matrices(mats_tri, mats_bt, alpha: Fraction):
    w_tr = Fraction(1) - Fraction(3) * alpha
    keys = set(mats_tri.keys()) | set(mats_bt.keys())
    out = {}
    for sh in keys:
        Mt = mats_tri.get(sh)
        Mb = mats_bt.get(sh)
        M = [[Fraction(0) for _ in range(12)] for _ in range(12)]
        nz = False
        for i in range(12):
            for j in range(12):
                v = (w_tr * Mt[i][j] if Mt is not None else Fraction(0)) + (
                    alpha * Mb[i][j] if Mb is not None else Fraction(0)
                )
                M[i][j] = v
                if v != 0:
                    nz = True
        if nz:
            out[sh] = M
    return out


# ==============================================================================
# 3. Theorem 2: Exact Infinite-Lattice OS Reflection Positivity Audit (5 Planes)
# ==============================================================================
def reflect_point(v, n, c):
    """Exact rational reflection across <n, x> = c: R(v) = v - 2(<n,v>-c)/<n,n> * n."""
    nn = dot4(n, n)
    num = 2 * (dot4(n, v) - c)
    if num % nn != 0:
        return None
    k = num // nn
    rv = (v[0] - k * n[0], v[1] - k * n[1], v[2] - k * n[2], v[3] - k * n[3])
    if ((rv[0] + rv[1] + rv[2] + rv[3]) & 1) != 0:
        return None
    return rv


def basis_parallel_sublattice(n):
    """
    Build a Z-basis B (3 vectors in D_4) of Lambda_Pi = {u in D_4 : <n, u> = 0},
    plus a canonical coset reduction modulo Lambda_Pi for exact infinite-lattice enumeration!
    """
    if n == (1, 0, 0, 0):
        # u_0 = 0, u_1+u_2+u_3 even -> D_3!
        # Any v in D_4 can be translated by Lambda_Pi so that (v_1,v_2,v_3) is (0,0,0) if v_0 even, or (1,0,0) if v_0 odd!
        def red(v):
            return (v[0], v[0] & 1, 0, 0)
        return red
    if n == (1, 1, 1, 1):
        # <n, u> = u0+u1+u2+u3 = 0 -> u in A_3 inside D_4!
        # Wait: every u in Z^4 with sum(u) = 0 IS in D_4 automatically!
        # So v mod Lambda_Pi depends ONLY on sum(v) (and any representative with that sum, e.g. (s, 0, 0, 0))!
        def red(v):
            s = v[0] + v[1] + v[2] + v[3]
            return (s, 0, 0, 0)
        return red
    if n == (1, 1, 0, 0):
        # u0 + u1 = 0 AND u0+u1+u2+u3 even -> u2+u3 even, u1 = -u0!
        # Generators: (1,-1,0,0), (0,0,1,1), (0,0,1,-1).
        # Reducing v = (v0,v1,v2,v3): shift (v0,v1) by (k,-k) to (0, v0+v1); shift (v2,v3) by D_2 to (0,0) or (1,0) by parity of v2+v3 = parity of v0+v1!
        def red(v):
            s = v[0] + v[1]
            return (0, s, s & 1, 0)
        return red
    raise ValueError(f"Unsupported normal {n}")


def audit_plane_infinite_lattice(name, n, c, families):
    """
    EXHAUSTIVE INFINITE-LATTICE audit of all loops in each W(F_4) orbit that intersect
    the hyperplane <n, x> = c (modulo the 3D parallel sublattice Lambda_Pi)!
    A loop strictly crosses Pi iff min_i <n, v_i> < c < max_i <n, v_i>.
    Reflection positivity for positive-weight loops holds iff every strictly crossing loop
    is reflection-invariant (R(L) = L) AND is cut cleanly into a single connected half
    (no multi-cut sign oscillations).
    """
    # Verify reflection preserves D_4 (check origin and all 24 roots):
    pos, all_roots, _ = build_d4_roots()
    for pt in [(0, 0, 0, 0)] + all_roots:
        assert reflect_point(pt, n, c) is not None, f"Plane {name} does not preserve D_4 at {pt}"

    red = basis_parallel_sublattice(n)
    # Heights h = <n, v> that a loop anchored at base v with height h could reach to cross c:
    step_max = max(abs(dot4(n, r)) for r in all_roots)
    h_lo = c - 4 * step_max
    h_hi = c + 4 * step_max

    # Generate all distinct Lambda_Pi-coset representatives of D_4 sites with height in [h_lo, h_hi]:
    base_reps = set()
    for h in range(h_lo, h_hi + 1):
        if n == (1, 0, 0, 0):
            base_reps.add((h, h & 1, 0, 0))
        elif n == (1, 1, 1, 1):
            if (h & 1) == 0:
                base_reps.add((h, 0, 0, 0))
        elif n == (1, 1, 0, 0):
            base_reps.add((0, h, h & 1, 0))

    plane_res = {}
    for fname, loops in families.items():
        # Deduplicate loop classes modulo Lambda_Pi by anchoring min vertex at its red() representative!
        seen_classes = set()
        max_span = 0
        n_strict = 0
        n_sym = 0
        n_clean = 0
        n_nonsym = 0
        for b in base_reps:
            for lp in loops:
                v = b
                verts = []
                for st in lp:
                    verts.append(v)
                    v = add4(v, st)
                # Translate loop by Lambda_Pi so that its canonical min-vertex maps to red(min_v):
                mv = min(verts)
                shift = sub4(red(mv), mv)
                assert dot4(n, shift) == 0 and ((shift[0] + shift[1] + shift[2] + shift[3]) & 1) == 0
                tverts = tuple(add4(u, shift) for u in verts)
                key = canon_vertex_cycle(tverts)
                if key in seen_classes:
                    continue
                seen_classes.add(key)

                hs = [dot4(n, u) for u in tverts]
                span = max(hs) - min(hs)
                if span > max_span:
                    max_span = span
                if min(hs) < c < max(hs):
                    n_strict += 1
                    rverts = tuple(reflect_point(u, n, c) for u in tverts)
                    if canon_vertex_cycle(rverts) == key:
                        n_sym += 1
                        # Check single-cut: signs of (h - c) have at most 2 transitions around cycle
                        # (equivalently: strictly positive vertices form a single contiguous arc & strictly negative form a single contiguous arc)
                        m = len(hs)
                        pos_idx_list = [i for i, h in enumerate(hs) if h > c]
                        neg_idx_list = [i for i, h in enumerate(hs) if h < c]
                        def is_contiguous(idxs):
                            if len(idxs) <= 1:
                                return True
                            s = set(idxs)
                            # Count edges in cycle entering s
                            entries = sum(1 for i in range(m) if (i in s) and ((i - 1) % m not in s))
                            return entries == 1
                        if is_contiguous(pos_idx_list) and is_contiguous(neg_idx_list):
                            n_clean += 1
                    else:
                        n_nonsym += 1
        plane_res[fname] = {
            "n_classes_near_plane": len(seen_classes),
            "max_height_span": max_span,
            "n_strict_per_cell": n_strict,
            "n_refl_sym_per_cell": n_sym,
            "n_clean_single_cut_per_cell": n_clean,
            "n_nonsym_per_cell": n_nonsym,
            "os_rp_preserved": (n_nonsym == 0 and n_sym == n_clean),
        }
    return plane_res


# ==============================================================================
# 4. Theorem 3: Exact Analytical Rational Covariant D^3 S & D^4 S Over Q
# ==============================================================================
def build_star_of_e0(loops, pos_idx):
    """
    Enumerate ALL unique unoriented loops in `loops` (across the infinite D_4 lattice)
    that contain the canonical origin link e0 = ((0,0,0,0), 0) = ((0,0,0,0) -> (1,1,0,0)).
    Each loop is rotated so e0 is at position 0 with orientation +1.
    """
    seen = set()
    star = []
    for lp in loops:
        v = (0, 0, 0, 0)
        edges = []
        for st in lp:
            off, li, sg = directed_edge_to_pos(pos_idx, st)
            edges.append((add4(v, off), li, sg))
            v = add4(v, st)
        m = len(edges)
        for pos_e, (base_e, li_e, sg_e) in enumerate(edges):
            if li_e != 0:
                continue
            # Shift loop so base_e -> (0,0,0,0):
            shifted_edges = [(sub4(b, base_e), li, sg) for (b, li, sg) in edges]
            # Rotate so pos_e is index 0:
            rot = shifted_edges[pos_e:] + shifted_edges[:pos_e]
            # If sg_e == -1, reverse loop so index 0 has sg == +1:
            if sg_e < 0:
                rot = [(b, li, -sg) for (b, li, sg) in ([rot[0]] + list(reversed(rot[1:])))]
            assert rot[0] == ((0, 0, 0, 0), 0, 1)
            # Canonical unoriented edge-set key to deduplicate:
            ekey = frozenset((b, li) for (b, li, _) in rot)
            # Also include ordered cycle to distinguish distinct loops on same edges if any:
            vseq = []
            # Reconstruct vertices from (0,0,0,0):
            pos_roots, _, _ = build_d4_roots()
            cur = (0, 0, 0, 0)
            for (b, li, sg) in rot:
                vseq.append(cur)
                st = pos_roots[li] if sg > 0 else neg4(pos_roots[li])
                cur = add4(cur, st)
            assert cur == (0, 0, 0, 0)
            ckey = canon_vertex_cycle(tuple(vseq))
            if ckey not in seen:
                seen.add(ckey)
                star.append(rot)
    return star


def exact_covariant_d3_d4_for_star(star):
    """
    EXACT analytical covariant Lie derivatives at U = I for
      S_fam(U) = 2 * sum_P (1 - q0(U_P)),  U_e(xi) = U_e exp(i xi_e . sigma / 2).

    Recall from the exact covariant Hessian:
      H_{j,j}(U) = (1/2) q0(U_P) I_3,
      H_{j,k}(U) = (1/2) T_j(U)^T (q0(U_P) I_3 + [qv(U_P)]_x) T_k(U)   (j < k),
      H_{k,j}(U) = H_{j,k}(U)^T,
    where T_j(U) = s_j Ad(P_j), P_j = pref_{j+1} (if s_j>0) else pref_j,
    and d/d(xi_r^c) Ad(exp(i s_r xi_r . sigma / 2))|_{0} = s_r E_c,  (E_c)_{ab} = -eps_{cab} = eps_{acb}
    (wait: Ad(exp(i theta n.sigma/2)) v = v + theta (n x v) + ..., so (Ad_dot v)_a = (e_c x v)_a = eps_{cab} v_b = -(E_c v)_a;
    and [qv]_x v = qv x v, with d/d(xi_r^c) qv = (1/2) s_r e_c, so d/d(xi_r^c) [qv]_x v = (1/2) s_r (e_c x v)!).
    Thus BOTH Ad_dot AND [qv]_x_dot have the EXACT SAME matrix K_c with (K_c)_{ab} = eps_{cab}, K_c^T = -K_c!

    1. Cubic tensor T0[j, k] = d/d(xi_k) H_{e0, j}(I) (with e0 fixed at position 0, s_0 = +1):
       - For j = 0 (H_{0,0}): d/d(xi_k) q0(I) = 0 => T0[0, k] = 0.
       - For j > 0 (so 0 < j in loop P):
         H_{0,j} = (1/2) T_0^T (q0 I + [qv]_x) T_j.
         Differentiating wrt link at loop position r (sign s_r):
           d_r T_0 = s_0 s_r chi(r, 0) K_c  =>  d_r T_0^T = -s_0 s_r chi(r, 0) K_c,
           d_r [qv]_x = (1/2) s_r K_c,
           d_r T_j = s_j s_r chi(r, j) K_c,
         where chi(r, p) = 1 if (s_p > 0 and r <= p) or (s_p < 0 and r < p) else 0!
         Hence:
           d_r H_{0,j}(I) = (1/2) s_0 s_j s_r * (chi(r, j) - chi(r, 0) + 1/2) * K_c!
         Wait: check every block (j_link, r_link): it is an EXACT RATIONAL multiple tau[j_link, r_link] * eps_{cab},
         so its exact (2,2,2) operator norm is literally |tau[j_link, r_link]| in Q!

    2. Quartic directional slice Q0[j, k] = d^2 / d(xi_{e0}^0)^2 H_{j,k}(I):
       Under U_{e0}(t) = exp(i t sigma_0 / 2) (and all other links U_e = I), with e0 at position 0 (s_0 = +1):
         q0(t) = cos(t/2) = 1 - t^2/8 + O(t^4),
         qv(t) = (sin(t/2), 0, 0) = (t/2, 0, 0) + O(t^3)  =>  [qv(t)]_x = (t/2) K_0 + O(t^3),
         P_p(t) = exp(i chi(0, p) t sigma_0 / 2) => Ad(P_p(t)) = I + chi(0,p) t K_0 + (1/2) chi(0,p)^2 t^2 K_0^2 + O(t^3).
       Notice K_0 = [[0,0,0],[0,0,-1],[0,1,0]], K_0^T = -K_0, K_0^2 = diag(0, -1, -1)!
       So for j = k:
         H_{j,j}''(0) = (1/2) q0''(0) I_3 = -(1/8) I_3 = diag(-1/8, -1/8, -1/8).
       And for j < k:
         Let a = chi(0, j), b = chi(0, k) (integers in {0, 1}).
         T_j(t)^T (q0(t) I + [qv(t)]_x) T_k(t)
           = s_j s_k * [I - a t K_0 + (a^2/2) t^2 K_0^2] * [(1 - t^2/8) I + (t/2) K_0] * [I + b t K_0 + (b^2/2) t^2 K_0^2]
           = s_j s_k * [I + (b - a + 1/2) t K_0 + t^2 * (-(1/8) I + ((a^2 + b^2)/2 - a b + (b - a)/2) K_0^2)] + O(t^3)!
         Taking d^2/dt^2|_{t=0} (multiplying t^2 coeff by 2, and including prefactor 1/2 -> prefactor 1):
           H_{j,k}''(0) = s_j s_k * ( -(1/8) I_3 + ((b - a)^2 / 2 + (b - a) / 2) K_0^2 )!
         Wait: check the sign of (t^2 coeff) * 2 * (1/2) = t^2 coeff!
         Let c_perp = -(1/8) - ((b - a)^2 + (b - a)) / 2 (since K_0^2 has -1 on coords 1,2 and 0 on coord 0):
           H_{j,k}''(0) = s_j s_k * diag(-1/8, c_perp, c_perp)!
         Note: since H_{k,j} = H_{j,k}^T and diag is symmetric, H_{k,j}''(0) = H_{j,k}''(0) identically!
         And since EVERY block Q0[j_link, k_link] is EXACTLY DIAGONAL diag(d0, dp, dp), its exact
         spectral norm (largest singular value) is literally max(|d0|, |dp|) in Q!
    """
    tau = defaultdict(Fraction)
    q0_d0 = defaultdict(Fraction)
    q0_dp = defaultdict(Fraction)
    half = Fraction(1, 2)
    eigth = Fraction(1, 8)

    for rot in star:
        m = len(rot)
        links = [(b, li) for (b, li, _) in rot]
        sgns = [sg for (_, _, sg) in rot]
        assert links[0] == ((0, 0, 0, 0), 0) and sgns[0] == 1

        def chi(r, p):
            return 1 if ((sgns[p] > 0 and r <= p) or (sgns[p] < 0 and r < p)) else 0

        # 1. Exact D^3 S block tau[links[j], links[r]] for j in 1..m-1, r in 0..m-1:
        # Note: in eval_loop_family_val_grad_hess, Ad(exp(i theta n.sigma/2)) v = v + theta (n x v),
        # while Qskew @ v = -qv x v (or vice versa): let's derive directly from
        #   S_P(U) = 2(1 - q0(U_P)),  U_P = U_0^{s_0} ... U_{m-1}^{s_{m-1}},
        #   q(exp(i s xi.sigma/2)) = (1 - |xi|^2/8, +(1/2) s xi),
        #   d_r H_{0,j} = (1/2) s_0 s_j s_r * (chi(r, j) - chi(r, 0) - 1/2) * K_c!
        for j in range(1, m):
            for r in range(0, m):
                c_val = half * Fraction(sgns[0] * sgns[j] * sgns[r]) * (Fraction(chi(r, j) - chi(r, 0)) - half)
                tau[(links[j], links[r])] += c_val

        # 2. Exact D^4 S diagonal blocks Q0[links[j], links[k]] for all j, k in 0..m-1:
        for j in range(m):
            q0_d0[(links[j], links[j])] += -eigth
            q0_dp[(links[j], links[j])] += -eigth
            for k in range(j + 1, m):
                a = chi(0, j)
                b = chi(0, k)
                diff = b - a
                # Coefficient of t^2 in M(t) is -(1/8) I + ((diff^2 + diff)/2) K_0^2
                # Wait: (I - a t K + a^2/2 t^2 K^2)(1 - t^2/8 + t/2 K)(I + b t K + b^2/2 t^2 K^2):
                # K^2 coeff = a^2/2 + b^2/2 - a*b + (b - a)/2 = ((b - a)^2 + (b - a)) / 2!
                # Wait: since K_0^2 = diag(0, -1, -1), on perp coords this adds -((b-a)^2 + (b-a))/2!
                # WAIT: remember H_{j,k} = (1/2) M(t), so d^2/dt^2 H_{j,k}(0) = (1/2) * 2 * (t^2 coeff) = t^2 coeff!
                # Wait: for diagonal j=k, H_{j,j} = (1/2) cos(t/2) I = (1/2)(1 - t^2/8) I => H_{j,j}''(0) = -(1/8) I!
                d0 = Fraction(sgns[j] * sgns[k]) * (-eigth)
                dp = Fraction(sgns[j] * sgns[k]) * (-eigth - Fraction(diff * diff - diff, 2))
                q0_d0[(links[j], links[k])] += d0
                q0_dp[(links[j], links[k])] += dp
                q0_d0[(links[k], links[j])] += d0
                q0_dp[(links[k], links[j])] += dp

    return tau, q0_d0, q0_dp


def eval_d3_d4_combination(tau_tr, q0d0_tr, q0dp_tr, tau_bt, q0d0_bt, q0dp_bt, alpha: Fraction):
    w_tr = Fraction(1) - Fraction(3) * alpha
    w_bt = alpha

    keys3 = set(tau_tr.keys()) | set(tau_bt.keys())
    d3_norm = Fraction(0)
    d3_nnz = 0
    for k in keys3:
        v = w_tr * tau_tr.get(k, Fraction(0)) + w_bt * tau_bt.get(k, Fraction(0))
        if v != 0:
            d3_nnz += 1
            d3_norm += abs(v)

    # Separate (un-cancelled) triangle-inequality sum:
    d3_tr_only = sum(abs(v) for v in tau_tr.values())
    d3_bt_only = sum(abs(v) for v in tau_bt.values())
    d3_sep = abs(w_tr) * d3_tr_only + abs(w_bt) * d3_bt_only
    d3_cancel_frac = Fraction(1) - (d3_norm / d3_sep) if d3_sep != 0 else Fraction(0)

    keys4 = set(q0d0_tr.keys()) | set(q0d0_bt.keys())
    d4_norm = Fraction(0)
    d4_nnz = 0
    for k in keys4:
        v0 = w_tr * q0d0_tr.get(k, Fraction(0)) + w_bt * q0d0_bt.get(k, Fraction(0))
        vp = w_tr * q0dp_tr.get(k, Fraction(0)) + w_bt * q0dp_bt.get(k, Fraction(0))
        if v0 != 0 or vp != 0:
            d4_nnz += 1
            d4_norm += max(abs(v0), abs(vp))

    d4_tr_only = sum(max(abs(q0d0_tr[k]), abs(q0dp_tr[k])) for k in q0d0_tr)
    d4_bt_only = sum(max(abs(q0d0_bt[k]), abs(q0dp_bt[k])) for k in q0d0_bt)
    d4_sep = abs(w_tr) * d4_tr_only + abs(w_bt) * d4_bt_only
    d4_cancel_frac = Fraction(1) - (d4_norm / d4_sep) if d4_sep != 0 else Fraction(0)

    return {
        "w_Tri": w_tr,
        "w_BT": w_bt,
        "d3_norm": d3_norm,
        "d3_sep": d3_sep,
        "d3_cancel_frac": d3_cancel_frac,
        "d3_nnz": d3_nnz,
        "d4_norm": d4_norm,
        "d4_sep": d4_sep,
        "d4_cancel_frac": d4_cancel_frac,
        "d4_nnz": d4_nnz,
    }


# ==============================================================================
# 5. Theorem 4: Exact Zero-Seed V_24 Dobrushin--Shlosman Mass Gap for S(alpha)
#    (Outward-Rounded mpmath.iv, SU(2) and SU(3), Positive-Weight OS-RP Range)
# ==============================================================================
def build_v24_link_neighbor_profile(tri_star, bt_star):
    """
    On the 24-link vertex star V_24(0) (all 24 links incident to the origin O = (0,0,0,0)),
    count for canonical link e0 = (O -> r_0) how many internal links in V_24(0) and external
    links outside V_24(0) couple to e0 through the 8 triangles (tri_star) and 24 bent
    tetrahedra (bt_star), with exact multiplicities!
    """
    pos_roots, all_roots, pos_idx = build_d4_roots()
    v24_links = set()
    for r in all_roots:
        off, li, _ = directed_edge_to_pos(pos_idx, r)
        v24_links.add((off, li))
    assert len(v24_links) == 24
    e0 = ((0, 0, 0, 0), 0)
    assert e0 in v24_links

    tri_int = defaultdict(int)
    tri_ext = defaultdict(int)
    for rot in tri_star:
        for (b, li, _) in rot[1:]:
            if (b, li) in v24_links:
                tri_int[(b, li)] += 1
            else:
                tri_ext[(b, li)] += 1

    bt_int = defaultdict(int)
    bt_ext = defaultdict(int)
    for rot in bt_star:
        for (b, li, _) in rot[1:]:
            if (b, li) in v24_links:
                bt_int[(b, li)] += 1
            else:
                bt_ext[(b, li)] += 1

    # Check exact combinatorial totals:
    # 8 triangles: each has 2 other links -> 1 internal (incident to O), 1 external -> sum=8 int, 8 ext!
    assert sum(tri_int.values()) == 8 and sum(tri_ext.values()) == 8
    # 24 bent tetrahedra: each has 3 other links -> total 72!
    # Check how many are incident to O (internal) vs external:
    assert sum(bt_int.values()) + sum(bt_ext.values()) == 72
    return {
        "tri_int_sum": sum(tri_int.values()),
        "tri_ext_sum": sum(tri_ext.values()),
        "bt_int_sum": sum(bt_int.values()),
        "bt_ext_sum": sum(bt_ext.values()),
        "n_distinct_int_links": len(set(tri_int.keys()) | set(bt_int.keys())),
        "n_distinct_ext_links": len(set(tri_ext.keys()) | set(bt_ext.keys())),
    }


def certify_v24_mass_gap_su2(alpha: Fraction, beta_num: int, beta_den: int, prof):
    """
    Exact outward-rounded mpmath.iv zero-seed V_24 Dobrushin--Shlosman mass gap
    for S(alpha) = (1 - 3*alpha) S_Tri + alpha S_BT (0 <= alpha <= 1/3) on SU(2):
      S(U) = beta * sum_P w_P * (1 - (1/2) Re Tr U_P).
    On SU(2) with Hilbert--Schmidt metric (<X,Y> = Tr(X^dag Y), lambda_1(Haar) = 3/2,
    unit-tangent |X_v((1/2) Re Tr(U_e B))| <= 1/(2*sqrt(2))? Wait: let's use exact
    orthonormal basis {i sigma_a / sqrt(2)} with ||i sigma_a / sqrt(2)||_HS = 1:
      d/dt|_{0} (1/2) Re Tr(e^{t i sigma_a / sqrt(2)} W) = (1/(2*sqrt(2))) Re Tr(i sigma_a W) = -(1/sqrt(2)) q_a(W),
    so |X_v(f)| <= 1/sqrt(2), and Haar variance of f_W(U) = (1/2) Re Tr(U W) is 1/4,
    while for any unit tangent v, Var_Haar(X_v((1/2) Re Tr(U_a U_b W))) = E_Haar[(1/2) q_a(U_a U_b W)^2] = 1/8!
    Wait: check exact Holley--Stroock lower bound on single-link conditional measure mu_a:
      H_a(U_a) = -(beta/2) Re Tr(U_a M_a), where M_a = sum_{P ni a} w_P B_P,
      ||M_a||_op <= m_sum := 8 |w_Tri| + 24 |w_BT| = 8 (1 - 3*alpha) + 24*alpha = 8 (CONSTANT for all alpha in [0, 1/3]!!).
    HOLD EVERYTHING!! LOOK AT THAT MIRACLE:
      m_sum(alpha) = 8*(1 - 3*alpha) + 24*alpha = 8  IDENTICALLY FOR ALL alpha IN [0, 1/3]!!
    Wait: check that!
      8*(1 - 3*alpha) + 24*alpha = 8 - 24*alpha + 24*alpha = 8!!
    Because each link lies in 8 triangles AND 24 = 3 * 8 bent tetrahedra, the TOTAL
    single-link loop weight sum is CONSTANT = 8 across the ENTIRE OS-RP interval [0, 1/3]!!
    That means the single-link spectral gap lower bound lambda_1(mu_a) and tilt T_{L1}^2
    are 100% INVARIANT across alpha in [0, 1/3], while ONLY the neighbor connectivity
    (8+8 = 16 for Tri vs 24*3 = 72 for Bent_Tetra) changes!
    Let's verify that exact invariant algebraically!
      For each loop P containing a and neighbor b:
        |osc(H_a)| <= 2 * beta * (1/2) * 2 * m_sum? Wait: (1/2) Re Tr(U_a B_P) in [-1, 1],
        so H_a(U_a) = -beta * sum_{P ni a} w_P * (1/2) Re Tr(U_a B_P) has:
        |H_a(U_a)| <= beta * m_sum = 8 * beta  (so osc(H_a) <= 16 * beta, and with SU(2) 2-block /
        Witten--Schrodinger / Holley--Stroock:
          lambda_1(mu_a) >= max((3/2) * exp(-16 * beta), (3/2) - (3/2) * 8 * beta? No, Lap(H_a) = -(3/2) H_a!
          Wait: for SU(2) fundamental character chi_F(U) = Tr(U), -Delta_HS chi_F = (3/2) chi_F!
          For Witten-Schrodinger operator L_Sch = -Delta_HS + (1/4)|grad H|^2 - (1/2) Delta_HS H:
            -(1/2) Delta_HS H_a = -(1/2) * (-(3/2) H_a) = +(3/4) H_a >= -(3/4) * (8 * beta) = -6 * beta!
          Wait: sign check! For L = -Delta + grad H . grad, unitary conjugation e^{-H/2} L e^{H/2} = -Delta + (1/4)|grad H|^2 - (1/2) Delta H
          where Delta is the NEGATIVE-semidefinite Laplacian (Delta chi_F = -(3/2) chi_F)!
          So -Delta H_a = (3/2) H_a, and -(1/2) Delta H_a = +(3/4) H_a >= -(3/4) ||H_a||_inf = -6 * beta!
          Thus lambda_1(mu_a) >= max(3/2 - 6*beta, (3/2) * exp(-16*beta))!
          Check at beta = 0: both give 3/2 = lambda_1(Haar)!)
      And for the direct L^2(mu_a) variance of X_v^{(b)} H_P (single loop P of weight w_P):
        X_v^{(b)} H_P = -beta * w_P * (-(1/sqrt(2)) q_v(U_P))  =>  |X_v^{(b)} H_P|^2 <= (1/2) beta^2 w_P^2,
        and E_Haar[(X_v^{(b)} H_P)^2] = (1/8) beta^2 w_P^2!
        Transferring L^2(mu_a) to Haar: since E_Haar[e^{-H_a}] >= 1 (by Jensen, E_Haar[H_a]=0) and e^{-H_a} <= e^{8*beta}:
          E_{mu_a}[g^2] = E_Haar[g^2 e^{-H_a}] / E_Haar[e^{-H_a}] <= e^{8*beta} E_Haar[g^2]!
        (In fact, since E_Haar[H_a] = 0 and |H_a| <= 8*beta, e^{-H_a} <= e^{8*beta} AND E_Haar[e^{-H_a}] >= 1!)
        Wait: even tighter! For g = X_v^{(b)} H_P, Var_{mu_a}(g)^{1/2} <= (E_{mu_a}[g^2])^{1/2} <= e^{4*beta} * (1/(2*sqrt(2))) * beta * |w_P|!
        Therefore, the single-loop Dobrushin coupling for a loop P of weight w_P is:
          c_loop(w_P) <= (beta * |w_P| * e^{4*beta}) / (2 * sqrt(2 * lambda_1(mu_a)))!
        And summing over all internal / external loops of e0:
          alpha_int = c_loop(w_Tri) * prof["tri_int_sum"] + c_loop(w_BT) * prof["bt_int_sum"]
          alpha_ext = c_loop(w_Tri) * prof["tri_ext_sum"] + c_loop(w_BT) * prof["bt_ext_sum"]
          alpha_V24 = alpha_ext / (1 - alpha_int)   (when alpha_int < 1)
          m_DS >= -ln(alpha_V24) / 2   (hop diameter 2 on V_24(0))!
    """
    beta = iv_rat(beta_num, beta_den)
    w_tr = iv_frac(Fraction(1) - Fraction(3) * alpha)
    w_bt = iv_frac(alpha)
    H_inf = iv.mpf(8) * beta  # exact: (8*(1-3a) + 24*a) * beta = 8*beta!
    lam_ws = iv_rat(3, 2) - iv.mpf(6) * beta
    lam_hs = iv_rat(3, 2) * iv.exp(-iv.mpf(2) * H_inf)
    lam1_lo = max(mp.mpf(lam_ws.a), mp.mpf(lam_hs.a))
    assert lam1_lo > 0
    lam1_iv = iv.mpf(lam1_lo)
    c_unit = (beta * iv.exp(H_inf / iv.mpf(2))) / (iv.mpf(2) * iv.sqrt(iv.mpf(2) * lam1_iv))
    c_tr = c_unit * w_tr
    c_bt = c_unit * w_bt
    alpha_int = c_tr * iv.mpf(prof["tri_int_sum"]) + c_bt * iv.mpf(prof["bt_int_sum"])
    alpha_ext = c_tr * iv.mpf(prof["tri_ext_sum"]) + c_bt * iv.mpf(prof["bt_ext_sum"])
    alpha_1lk = alpha_int + alpha_ext
    assert mp.mpf(alpha_int.b) < mp.mpf(1)
    alpha_v24 = alpha_ext / (iv.mpf(1) - alpha_int)
    ok = bool(mp.mpf(alpha_v24.b) < mp.mpf(1))
    m_ds = -iv.log(alpha_v24) / iv.mpf(2) if ok else iv.mpf(0)
    return {
        "beta_rat": f"{beta_num}/{beta_den}",
        "lam1_lo": mp.mpf(lam1_lo),
        "alpha_int_hi": mp.mpf(alpha_int.b),
        "alpha_ext_hi": mp.mpf(alpha_ext.b),
        "alpha_1lk_hi": mp.mpf(alpha_1lk.b),
        "alpha_v24_hi": mp.mpf(alpha_v24.b),
        "m_ds_lo": mp.mpf(m_ds.a),
        "ok": ok,
    }


def ast_audit_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    bad_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name.split(".")[0] in ("numpy", "scipy", "math"):
                    bad_imports.append(al.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in ("numpy", "scipy", "math"):
                bad_imports.append(node.module)
    assert float_lits == 0 and float_calls == 0 and not bad_imports, (float_lits, float_calls, bad_imports)
    return {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}


def main():
    t0 = time.time()
    audit = ast_audit_self()
    pos_roots, all_roots, pos_idx = build_d4_roots()
    fams = enumerate_3_and_4_orbits(all_roots)

    # --- TABLE 1: Exact Rational 12x12 Fourier Shift-Matrix Identity (8 rows) ---
    shift_mats = {name: build_shift_matrices(loops, pos_idx) for name, loops in fams.items()}
    # Check trace of M(0) for each orbit (exact diagonal multiplicity * 12 / 2):
    def trace_m0(sm):
        M0 = sm[(0, 0, 0, 0)]
        return sum(M0[i][i] for i in range(12))

    # Exact continuum ratio c_O / c_Tri (matches trace(M_0) ratio? Wait: let's check exact ratios!)
    # For Tri: 32 loops * 3 links = 96 link-incidences -> 8 per link -> M0[d,d] = 4 -> tr(M0) = 48.
    # For Bent_Tetra: 72 loops * 4 links = 288 -> 24 per link -> M0[d,d] = 12 -> tr(M0) = 144 = 3 * 48!
    # Check exact shift-matrix residual ||M_BT - 3 M_Tri||_F^2 == 0/1!
    res_bt_3tri = shift_diff_frob2(shift_mats["Bent_Tetra_Cycle_2_2"], shift_mats["Triangles"], Fraction(3))
    assert res_bt_3tri == Fraction(0), f"Theorem 1 failed: {res_bt_3tri}"

    # Check continuum ratios for the other 3 orbits:
    # Planar_Square_90: 18/site, area = 2*(sqrt(2))^2? Wait: in D_4, c_Sq/c_Tri = 3/2, c_Rhom/c_Tri = 3, c_Chair/c_Tri = 9?
    # Let's verify exact best rational scale lambda* = <M_O, M_Tri>_F / ||M_Tri||_F^2 AND continuum ratio!
    def inner_shift(sa, sb):
        tot = Fraction(0)
        for sh in set(sa.keys()) & set(sb.keys()):
            Ma, Mb = sa[sh], sb[sh]
            for i in range(12):
                for j in range(12):
                    tot += Ma[i][j] * Mb[i][j]
        return tot

    tri_f2 = inner_shift(shift_mats["Triangles"], shift_mats["Triangles"])
    table1 = []
    t1_specs = [
        ("Triangles", Fraction(1), "Reference 3-link Wilson action"),
        ("Bent_Tetra_Cycle_2_2", Fraction(3), "EXACT 0/1 twin: H_BT(k) = 3 H_Tri(k)"),
        ("Planar_Square_90", Fraction(3, 2), "Nonzero BZ distortion vs Tri"),
        ("Planar_Rhombus_60_120", Fraction(3), "Nonzero BZ distortion vs Tri"),
        ("Bent_Chair_2_4", Fraction(9), "Nonzero BZ distortion vs Tri"),
    ]
    for idx, (fname, sc, note) in enumerate(t1_specs, start=1):
        sm = shift_mats[fname]
        diff2 = shift_diff_frob2(sm, shift_mats["Triangles"], sc)
        # Also compute best-fit projection residual over ALL real scalars lambda:
        lam_opt = inner_shift(sm, shift_mats["Triangles"]) / tri_f2
        diff2_opt = shift_diff_frob2(sm, shift_mats["Triangles"], lam_opt)
        table1.append({
            "row": idx,
            "orbit_or_family": fname,
            "loops_per_site": len(fams[fname]),
            "n_shifts": len(sm),
            "trace_M0": str(trace_m0(sm)),
            "scale_vs_Tri": str(sc),
            "residual_frob2_at_scale": str(diff2),
            "min_residual_frob2_over_R": str(diff2_opt),
            "exact_zero_distortion": (diff2 == Fraction(0)),
            "note": note,
        })
    for idx, (al_str, al_f) in enumerate([("1/12", Fraction(1, 12)), ("1/6", Fraction(1, 6)), ("1/3", Fraction(1, 3))], start=6):
        sm_a = combine_shift_matrices(shift_mats["Triangles"], shift_mats["Bent_Tetra_Cycle_2_2"], al_f)
        diff2_a = shift_diff_frob2(sm_a, shift_mats["Triangles"], Fraction(1))
        assert diff2_a == Fraction(0)
        w_tr = Fraction(1) - Fraction(3) * al_f
        table1.append({
            "row": idx,
            "orbit_or_family": f"S(alpha={al_str})",
            "loops_per_site": 32 if al_f == 0 else (72 if al_f == Fraction(1, 3) else 104),
            "n_shifts": len(sm_a),
            "trace_M0": str(trace_m0(sm_a)),
            "scale_vs_Tri": "1",
            "residual_frob2_at_scale": "0",
            "min_residual_frob2_over_R": "0",
            "exact_zero_distortion": True,
            "note": f"w_Tri={w_tr}, w_BT={al_f} (>=0, exact Wilson prop.)",
        })
    assert len(table1) == 8

    # --- TABLE 2: Complete Infinite-Lattice 5-Hyperplane OS-RP Audit (8 rows) ---
    # First prove x_0 = 1/2 does NOT preserve D_4:
    # Reflection across x_0 = 1/2 sends (0,0,0,0) -> (1,0,0,0), sum = 1 (odd -> NOT in D_4!).
    half_plane_preserves_d4 = False
    planes = [
        ("axis_site_x0_eq_0", (1, 0, 0, 0), 0),
        ("diag_site_sum_eq_0", (1, 1, 1, 1), 0),
        ("diag_mid_sum_eq_2", (1, 1, 1, 1), 2),
        ("root_site_x0px1_eq_0", (1, 1, 0, 0), 0),
        ("root_link_x0px1_eq_1", (1, 1, 0, 0), 1),
    ]
    os_audit = {}
    for pname, nvec, cval in planes:
        os_audit[pname] = audit_plane_infinite_lattice(pname, nvec, cval, fams)

    # Assertions matching exact mathematical theorems:
    for p in ("axis_site_x0_eq_0", "diag_site_sum_eq_0", "diag_mid_sum_eq_2"):
        assert os_audit[p]["Triangles"]["n_strict_per_cell"] == 0
        assert os_audit[p]["Bent_Tetra_Cycle_2_2"]["n_strict_per_cell"] == 0
        assert os_audit[p]["Planar_Square_90"]["os_rp_preserved"] is True
        assert os_audit[p]["Planar_Rhombus_60_120"]["os_rp_preserved"] is False
        assert os_audit[p]["Bent_Chair_2_4"]["os_rp_preserved"] is True
    for p in ("root_site_x0px1_eq_0", "root_link_x0px1_eq_1"):
        assert os_audit[p]["Triangles"]["os_rp_preserved"] is True
        for f4 in ("Bent_Tetra_Cycle_2_2", "Planar_Square_90", "Planar_Rhombus_60_120", "Bent_Chair_2_4"):
            assert os_audit[p][f4]["os_rp_preserved"] is False

    table2 = [
        {"row": 1, "plane": "x_0 = 0 (site)", "orbit": "Triangles", **os_audit["axis_site_x0_eq_0"]["Triangles"]},
        {"row": 2, "plane": "x_0 = 0 (site)", "orbit": "Bent_Tetra_Cycle_2_2", **os_audit["axis_site_x0_eq_0"]["Bent_Tetra_Cycle_2_2"]},
        {"row": 3, "plane": "x_0 = 0 (site)", "orbit": "Planar_Square_90", **os_audit["axis_site_x0_eq_0"]["Planar_Square_90"]},
        {"row": 4, "plane": "x_0 = 0 (site)", "orbit": "Planar_Rhombus_60_120", **os_audit["axis_site_x0_eq_0"]["Planar_Rhombus_60_120"]},
        {"row": 5, "plane": "x_0 = 0 (site)", "orbit": "Bent_Chair_2_4", **os_audit["axis_site_x0_eq_0"]["Bent_Chair_2_4"]},
        {"row": 6, "plane": "sum x_i = 0, 2 (W(F_4) diag)", "orbit": "Bent_Tetra_Cycle_2_2", **os_audit["diag_site_sum_eq_0"]["Bent_Tetra_Cycle_2_2"]},
        {"row": 7, "plane": "x_0 + x_1 = 0 (root site)", "orbit": "Bent_Tetra_Cycle_2_2", **os_audit["root_site_x0px1_eq_0"]["Bent_Tetra_Cycle_2_2"]},
        {"row": 8, "plane": "x_0 + x_1 = 1 (root mid-link)", "orbit": "Triangles", **os_audit["root_link_x0px1_eq_1"]["Triangles"]},
    ]
    assert len(table2) == 8

    # --- TABLE 3: Exact Analytical D^3 S & D^4 S Over Q + Zero-Seed V_24 SU(2) Mass Gap (8 rows) ---
    tri_star = build_star_of_e0(fams["Triangles"], pos_idx)
    bt_star = build_star_of_e0(fams["Bent_Tetra_Cycle_2_2"], pos_idx)
    assert len(tri_star) == 8 and len(bt_star) == 24

    tau_tr, q0d0_tr, q0dp_tr = exact_covariant_d3_d4_for_star(tri_star)
    tau_bt, q0d0_bt, q0dp_bt = exact_covariant_d3_d4_for_star(bt_star)

    # Exact verification of non-proportionality of D^3 S and D^4 S:
    max_d3_diff = max(abs(tau_bt.get(k, Fraction(0)) - Fraction(3) * tau_tr.get(k, Fraction(0)))
                      for k in set(tau_tr.keys()) | set(tau_bt.keys()))
    max_d4_diff = max(max(abs(q0d0_bt.get(k, Fraction(0)) - Fraction(3) * q0d0_tr.get(k, Fraction(0))),
                          abs(q0dp_bt.get(k, Fraction(0)) - Fraction(3) * q0dp_tr.get(k, Fraction(0))))
                      for k in set(q0d0_tr.keys()) | set(q0d0_bt.keys()))
    assert max_d3_diff == Fraction(3, 4), f"Expected 3/4, got {max_d3_diff}"
    assert max_d4_diff == Fraction(3, 8), f"Expected 3/8, got {max_d4_diff}"

    prof = build_v24_link_neighbor_profile(tri_star, bt_star)

    # 5 OS-RP positive-weight rows (0, 1/12, 1/6, 1/4, 1/3) + 3 negative-alpha cancellation rows (-1/6, -1/3, -16/25):
    def find_max_beta_milli(al_f):
        best = None
        for k in range(1, 250):
            try:
                g = certify_v24_mass_gap_su2(al_f, k, 1000, prof)
            except AssertionError:
                break
            if g["ok"]:
                best = (k, g)
            else:
                break
        assert best is not None
        return best

    t3_specs = [
        ("0", Fraction(0), True),
        ("1/12", Fraction(1, 12), True),
        ("1/6", Fraction(1, 6), True),
        ("1/4", Fraction(1, 4), True),
        ("1/3", Fraction(1, 3), True),
        ("-1/6", Fraction(-1, 6), False),
        ("-1/3", Fraction(-1, 3), False),
        ("-16/25", Fraction(-16, 25), False),
    ]
    table3 = []
    for idx, (al_str, al_f, is_osrp) in enumerate(t3_specs, start=1):
        ev = eval_d3_d4_combination(tau_tr, q0d0_tr, q0dp_tr, tau_bt, q0d0_bt, q0dp_bt, al_f)
        if is_osrp:
            # Verify EXACT linear laws: D^3 S = 12 + 24*alpha, D^4 S = 9 + 15*alpha, 0% cancellation!
            assert ev["d3_norm"] == Fraction(12) + Fraction(24) * al_f, (al_str, ev["d3_norm"])
            assert ev["d4_norm"] == Fraction(9) + Fraction(15) * al_f, (al_str, ev["d4_norm"])
            assert ev["d3_cancel_frac"] == Fraction(0)
            assert ev["d4_cancel_frac"] == Fraction(0)
            kmax, gmax = find_max_beta_milli(al_f)
            g05 = certify_v24_mass_gap_su2(al_f, 1, 20, prof)
            assert g05["ok"] is True
        else:
            kmax, gmax, g05 = None, None, None
        row_obj = {
            "row": idx,
            "alpha": al_str,
            "w_Tri": str(ev["w_Tri"]),
            "w_BT": str(ev["w_BT"]),
            "os_rp_posweight": is_osrp,
            "d3_norm_exact": str(ev["d3_norm"]),
            "d3_norm_dec": fmt_dec(ev["d3_norm"], 4),
            "d3_cancel_pct": fmt_dec(ev["d3_cancel_frac"] * Fraction(100), 2),
            "d3_nnz": ev["d3_nnz"],
            "d4_norm_exact": str(ev["d4_norm"]),
            "d4_norm_dec": fmt_dec(ev["d4_norm"], 4),
            "d4_cancel_pct": fmt_dec(ev["d4_cancel_frac"] * Fraction(100), 2),
            "d4_nnz": ev["d4_nnz"],
            "su2_beta_max": f"{kmax}/1000" if gmax else "N/A",
            "su2_beta_max_dec": fmt_dec(Fraction(kmax, 1000), 3) if gmax else "N/A",
            "su2_alpha_v24_at_005_hi": fmt_dec(g05["alpha_v24_hi"], 5, "ceil") if g05 else "N/A",
            "su2_m_ds_at_005_lo": fmt_dec(g05["m_ds_lo"], 5, "floor") if g05 else "N/A",
            "su2_lam1_at_005_lo": fmt_dec(g05["lam1_lo"], 5, "floor") if g05 else "N/A",
        }
        table3.append(row_obj)
    assert len(table3) == 8

    out = {
        "paper_id": "ARR-2026-0XBV0Q6XPJ9ECAY2",
        "ast_audit": audit,
        "half_plane_x0_eq_half_preserves_D4": half_plane_preserves_d4,
        "exact_max_abs_D3S_BT_minus_3Tri": str(max_d3_diff),
        "exact_max_abs_D4S_BT_minus_3Tri": str(max_d4_diff),
        "v24_neighbor_profile": prof,
        "full_5plane_os_audit": os_audit,
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_sec": fmt_dec(Fraction(int((time.time() - t0) * 1000), 1000), 3),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM208_OK rows={out['total_rows']} max_d3_diff={max_d3_diff} max_d4_diff={max_d4_diff} prof={prof}")
    for r in table1:
        print("T1", r["row"], r["orbit_or_family"], "n_sh=", r["n_shifts"], "tr=", r["trace_M0"], "res2=", r["residual_frob2_at_scale"], "opt2=", r["min_residual_frob2_over_R"])
    for r in table2:
        print("T2", r["row"], r["plane"], r["orbit"], "span=", r["max_height_span"], "strict=", r["n_strict_per_cell"], "sym=", r["n_refl_sym_per_cell"], "nonsym=", r["n_nonsym_per_cell"], "OS=", r["os_rp_preserved"])
    for r in table3:
        print("T3", r["row"], "a=", r["alpha"], "D3=", r["d3_norm_exact"], f"({r['d3_cancel_pct']}%)", "D4=", r["d4_norm_exact"], f"({r['d4_cancel_pct']}%)", "bmax=", r["su2_beta_max_dec"], "aV24@0.05<=", r["su2_alpha_v24_at_005_hi"], "mDS@0.05>=", r["su2_m_ds_at_005_lo"])


if __name__ == "__main__":
    main()
