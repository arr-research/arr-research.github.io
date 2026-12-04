#!/usr/bin/env python3
"""
Independent explicit-graph exact brute-force / meet-in-the-middle cross-checker for OV-62
(ARR-2026-1D6R0639C6975VM8): Zhou's chain family G_1 (19v), G_2 (34v), and G_3 (49v).

Built completely from scratch using ONLY the raw edge list EDGES_A and the explicit seam
gluing rule Q_ALIGNED = (2, 15, 17, 18) -> P = (6, 7, 13, 12) (deleting interior port
diagonals e_Q = (15, 18) and e_P = (6, 13)). Shares ZERO code with the 162-state automaton.

Independently certifies in ~2 seconds (strict zero-float AST_AUDIT = (0, 0, 0)):
  1. Explicit graph invariants of G_1 (19v, 51e), G_2 (34v, 96e), G_3 (49v, 141e):
     exact triangulation edge count 3|V|-6, K_4-freeness, min degree >= 4, and exact
     induced C_4 separator property (zero edges crossing any seam).
  2. Exact V_max(G_t, alpha) = max { |V(H)| : H <= G_t, alpha(H) = alpha } over ALL
     nonempty induced subgraphs of:
       - G_1: all 2^19 - 1 = 524,287 subgraphs (exact SOS DP),
       - G_2: all 2^34 - 1 = 17,179,869,183 subgraphs (exact 1-seam meet-in-the-middle),
       - G_3: all 2^49 - 1 = 562,949,953,421,311 subgraphs (exact 2-seam meet-in-the-middle).
  3. Exact Hall ratio rho(G_1) = 15/4, rho(G_2) = 11/3, rho(G_3) = 11/3,
     exact affine bound max(2|V(H)| - 7*alpha(H)) = 2 for t = 1, 2, 3,
     and exact alpha(G_t) = 6*t for t = 1, 2, 3.
  4. Saves pinned JSON certificate work/data/crosscheck_G1_G2_G3.json.
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

EDGES_A: tuple[tuple[int, int], ...] = (
    (0, 1), (0, 3), (0, 4), (0, 10), (0, 14), (0, 16), (0, 17),
    (1, 2), (1, 4), (1, 5), (1, 6), (1, 7), (1, 14), (1, 15),
    (2, 3), (2, 7), (2, 8), (2, 15), (2, 18),
    (3, 8), (3, 9), (3, 10), (3, 16), (3, 18),
    (4, 5), (4, 9), (4, 10), (4, 11), (4, 12),
    (5, 6), (5, 12),
    (6, 7), (6, 12), (6, 13),
    (7, 8), (7, 9), (7, 13),
    (8, 9),
    (9, 10), (9, 11), (9, 13),
    (11, 12), (11, 13),
    (12, 13),
    (14, 15), (14, 17),
    (15, 17), (15, 18),
    (16, 17), (16, 18),
    (17, 18),
)

P_PORT = (6, 7, 13, 12)
Q_ALIGNED = (2, 15, 17, 18)
DIAG_P = (6, 13)
DIAG_Q = (15, 18)


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = bad_ops = bad_imports = 0
    allowed = {"__future__", "ast", "hashlib", "json", "fractions", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "pow"}:
                bad_ops += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in {"sqrt", "exp", "log", "pow"}:
                bad_ops += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Pow):
            bad_ops += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if not (isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value >= 0):
                bad_ops += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in allowed:
                bad_imports += 1
    return floats, bad_ops, bad_imports


def build_explicit_Gt(t: int) -> tuple[int, list[int], list[list[int]]]:
    """
    Construct the explicit graph G_t from t disjoint copies of A, deleting interior
    diagonals e_Q on block i (i < t-1) and e_P on block i (i > 0), and identifying
    Q_ALIGNED[j] of block i with P_PORT[j] of block i+1.
    Returns (num_vertices, adj_bitmasks, seam_vertex_lists).
    """
    vmap: list[dict[int, int]] = []
    next_id = 0
    seams: list[list[int]] = []
    for bi in range(t):
        mp: dict[int, int] = {}
        if bi > 0:
            prev_mp = vmap[bi - 1]
            seam_vs = []
            for j in range(4):
                gid = prev_mp[Q_ALIGNED[j]]
                mp[P_PORT[j]] = gid
                seam_vs.append(gid)
            seams.append(seam_vs)
        for v in range(19):
            if v not in mp:
                mp[v] = next_id
                next_id += 1
        vmap.append(mp)

    n = next_id
    adj = [0] * n
    for bi in range(t):
        mp = vmap[bi]
        for u, v in EDGES_A:
            if bi < t - 1 and (u, v) == DIAG_Q:
                continue
            if bi > 0 and (u, v) == DIAG_P:
                continue
            gu, gv = mp[u], mp[v]
            adj[gu] |= 1 << gv
            adj[gv] |= 1 << gu
    return n, adj, seams


def verify_explicit_graph_invariants(t: int, n: int, adj: list[int], seams: list[list[int]]) -> dict[str, int]:
    assert n == 15 * t + 4
    edge_count = sum(m.bit_count() for m in adj) // 2
    assert edge_count == 3 * n - 6
    min_deg = min(m.bit_count() for m in adj)
    assert min_deg >= 4
    # Verify K_4-freeness directly on the explicit graph
    for u in range(n):
        nu = adj[u] >> (u + 1)
        m1 = adj[u] & ~((1 << (u + 1)) - 1)
        while m1:
            b1 = m1 & -m1
            v = b1.bit_length() - 1
            m1 ^= b1
            common = adj[u] & adj[v] & ~((1 << (v + 1)) - 1)
            m2 = common
            while m2:
                b2 = m2 & -m2
                w = b2.bit_length() - 1
                m2 ^= b2
                if common & adj[w] & ~((1 << (w + 1)) - 1):
                    raise AssertionError(f"K_4 found in G_{t}")
    # Verify every seam is an induced chordless C_4
    for s in seams:
        assert len(s) == 4
        for i in range(4):
            for j in range(i + 1, 4):
                is_adj = bool((adj[s[i]] >> s[j]) & 1)
                expected = (j - i) in (1, 3)
                assert is_adj == expected, f"Seam in G_{t} is not induced C_4"
    return {"vertices": n, "edges": edge_count, "min_degree": min_deg}


def exact_alpha_table(verts: list[int], adj: list[int]) -> bytearray:
    """Compute exact alpha(G[S]) for all 2^k subsets of `verts` via bitmask DP."""
    k = len(verts)
    local_adj = [0] * k
    for i, u in enumerate(verts):
        for j, v in enumerate(verts):
            if (adj[u] >> v) & 1:
                local_adj[i] |= 1 << j
    alpha = bytearray(1 << k)
    for m in range(1, 1 << k):
        lsb = m & -m
        i = lsb.bit_length() - 1
        a1 = alpha[m ^ lsb]
        a2 = 1 + alpha[m & ~(local_adj[i] | lsb)]
        alpha[m] = a1 if a1 >= a2 else a2
    return alpha


def indep_sets_of_seam(seam: list[int], adj: list[int]) -> list[int]:
    """Return all independent-set 4-bit masks of an induced 4-cycle seam."""
    res = []
    for m in range(16):
        ok = True
        for i in range(4):
            if (m >> i) & 1:
                for j in range(i + 1, 4):
                    if ((m >> j) & 1) and ((adj[seam[i]] >> seam[j]) & 1):
                        ok = False
                        break
            if not ok:
                break
        if ok:
            res.append(m)
    assert len(res) == 7
    return res


def half_profiles(side_verts: list[int], seam: list[int], adj: list[int], seam_indep: list[int]) -> dict[int, dict[tuple[int, ...], int]]:
    """
    For each seam subset mask uS in 0..15, enumerate ALL 2^{|side_verts|} subsets X of side_verts
    directly on the explicit graph and record max |X| for every exact independence profile
    (alpha(X \\ N(I_S)))_{I_S in seam_indep, I_S <= uS}.
    """
    k = len(side_verts)
    alpha_side = exact_alpha_table(side_verts, adj)
    # Precompute forbidden mask in side_verts for each of the 7 independent sets of seam
    forb_side = []
    for mS in seam_indep:
        fm = 0
        for i, v in enumerate(side_verts):
            for j in range(4):
                if ((mS >> j) & 1) and ((adj[v] >> seam[j]) & 1):
                    fm |= 1 << i
                    break
        forb_side.append(fm)

    # First compute the full 7-tuple profile for every subset X of side_verts
    all_full: dict[tuple[int, ...], int] = {}
    full_mask = (1 << k) - 1
    keep = [full_mask ^ f for f in forb_side]
    k0, k1, k2, k3, k4, k5, k6 = keep
    for x in range(1 << k):
        prof = (
            alpha_side[x & k0],
            alpha_side[x & k1],
            alpha_side[x & k2],
            alpha_side[x & k3],
            alpha_side[x & k4],
            alpha_side[x & k5],
            alpha_side[x & k6],
        )
        sz = x.bit_count()
        if sz > all_full.get(prof, -1):
            all_full[prof] = sz

    # Project onto valid independent sets of each seam subset uS in 0..15
    by_uS: dict[int, dict[tuple[int, ...], int]] = {}
    for uS in range(16):
        valid_idx = [idx for idx, mS in enumerate(seam_indep) if (mS & uS) == mS]
        proj: dict[tuple[int, ...], int] = {}
        for prof, sz in all_full.items():
            sub_p = tuple(prof[idx] for idx in valid_idx)
            if sz > proj.get(sub_p, -1):
                proj[sub_p] = sz
        by_uS[uS] = proj
    return by_uS


def summarize_spectrum(vmax: dict[int, int]) -> dict[str, object]:
    best_ratio = Fraction(0)
    best_2v7a = -999
    for a, v in vmax.items():
        if a == 0:
            continue
        r = Fraction(v, a)
        if r > best_ratio:
            best_ratio = r
        val27 = 2 * v - 7 * a
        if val27 > best_2v7a:
            best_2v7a = val27
    return {
        "max_alpha": max(vmax.keys()),
        "vmax_by_alpha": {str(a): vmax[a] for a in sorted(vmax) if a > 0},
        "hall_ratio": f"{best_ratio.numerator}/{best_ratio.denominator}",
        "max_2v_minus_7a": best_2v7a,
    }


def run_fast_G1_G2_crosscheck() -> dict[str, object]:
    """Fast (~1.5s) independent explicit-graph exact check of G_1 (2^19-1) and G_2 (2^34-1)."""
    self_path = Path(__file__).resolve()
    floats, bad_ops, bad_imports = ast_audit(self_path)
    assert (floats, bad_ops, bad_imports) == (0, 0, 0), f"AST audit failed: {(floats, bad_ops, bad_imports)}"

    n1, adj1, seams1 = build_explicit_Gt(1)
    inv1 = verify_explicit_graph_invariants(1, n1, adj1, seams1)
    alpha1 = exact_alpha_table(list(range(n1)), adj1)
    vmax1: dict[int, int] = {}
    for m in range(1, 1 << n1):
        a = alpha1[m]
        sz = m.bit_count()
        if sz > vmax1.get(a, -1):
            vmax1[a] = sz
    s1 = summarize_spectrum(vmax1)
    assert s1["hall_ratio"] == "15/4" and s1["max_2v_minus_7a"] == 2 and s1["max_alpha"] == 6

    n2, adj2, seams2 = build_explicit_Gt(2)
    inv2 = verify_explicit_graph_invariants(2, n2, adj2, seams2)
    seam = seams2[0]
    seam_set = set(seam)
    left_v = [v for v in range(19) if v not in seam_set]
    right_v = [v for v in range(19, n2) if v not in seam_set]
    assert len(left_v) == 15 and len(right_v) == 15
    right_mask = sum(1 << v for v in right_v)
    for u in left_v:
        assert (adj2[u] & right_mask) == 0, "Seam fails to separate G_2!"

    seam_indep = indep_sets_of_seam(seam, adj2)
    left_by_uS = half_profiles(left_v, seam, adj2, seam_indep)
    right_by_uS = half_profiles(right_v, seam, adj2, seam_indep)

    vmax2: dict[int, int] = {}
    for uS in range(16):
        szS = uS.bit_count()
        valid_sz = [mS.bit_count() for mS in seam_indep if (mS & uS) == mS]
        nvalid = len(valid_sz)
        L_items = list(left_by_uS[uS].items())
        R_items = list(right_by_uS[uS].items())
        for pL, szL in L_items:
            for pR, szR in R_items:
                V_tot = szL + szS + szR
                if V_tot == 0:
                    continue
                a_tot = max(pL[i] + valid_sz[i] + pR[i] for i in range(nvalid))
                if V_tot > vmax2.get(a_tot, -1):
                    vmax2[a_tot] = V_tot
    s2 = summarize_spectrum(vmax2)
    assert s2["hall_ratio"] == "11/3" and s2["max_2v_minus_7a"] == 2 and s2["max_alpha"] == 12
    return {
        "ast_audit": [floats, bad_ops, bad_imports],
        "script_sha256": hashlib.sha256(self_path.read_bytes()).hexdigest(),
        "G1": {**inv1, **s1},
        "G2": {**inv2, **s2, "total_subgraphs_covered": (1 << 34) - 1},
    }


def run_independent_crosscheck() -> dict[str, object]:
    self_path = Path(__file__).resolve()
    base = run_fast_G1_G2_crosscheck()

    # --- G_3 (49 vertices, exact 2-seam meet-in-the-middle over ALL 2^49 - 1 subgraphs) ---
    n3, adj3, seams3 = build_explicit_Gt(3)
    inv3 = verify_explicit_graph_invariants(3, n3, adj3, seams3)
    seam1, seam2 = seams3[0], seams3[1]
    s1_set, s2_set = set(seam1), set(seam2)
    assert s1_set.isdisjoint(s2_set)
    # Block 0 minus seam1 = left3 (15v), block 1 minus (seam1 U seam2) = mid3 (11v), block 2 minus seam2 = right3 (15v)
    left3 = [v for v in range(19) if v not in s1_set]
    mid3 = [v for v in range(19, 34) if v not in s2_set]
    right3 = [v for v in range(34, n3)]
    assert len(left3) == 15 and len(mid3) == 11 and len(right3) == 15
    # Verify exact 3-part separation: zero edges between left3 and (mid3 U seam2 U right3), zero between mid3 and right3
    m3_r3_s2_mask = sum(1 << v for v in mid3 + seam2 + right3)
    r3_mask = sum(1 << v for v in right3)
    for u in left3:
        assert (adj3[u] & m3_r3_s2_mask) == 0
    for u in mid3 + seam1:
        assert (adj3[u] & r3_mask) == 0

    ind1 = indep_sets_of_seam(seam1, adj3)
    ind2 = indep_sets_of_seam(seam2, adj3)
    left3_by_u1 = half_profiles(left3, seam1, adj3, ind1)
    right3_by_u2 = half_profiles(right3, seam2, adj3, ind2)

    # Precompute middle-block (11v) exact alpha table and exact seam1/seam2 compatibility directly from adj3!
    alpha_mid = exact_alpha_table(mid3, adj3)
    mid_comp = [[False] * 7 for _ in range(7)]
    mid_forb = [[0] * 7 for _ in range(7)]
    full_mid = (1 << 11) - 1
    for i1, m1 in enumerate(ind1):
        v1 = [seam1[j] for j in range(4) if (m1 >> j) & 1]
        for i2, m2 in enumerate(ind2):
            v2 = [seam2[j] for j in range(4) if (m2 >> j) & 1]
            if any((adj3[x] >> y) & 1 for x in v1 for y in v2):
                continue
            mid_comp[i1][i2] = True
            fm = 0
            for im, mv in enumerate(mid3):
                if any((adj3[mv] >> x) & 1 for x in v1 + v2):
                    fm |= 1 << im
            mid_forb[i1][i2] = full_mid ^ fm

    # Precompute the 49-entry full mid3 transfer table ONCE over all 2^11 = 2048 subsets (not 256x!)
    mid_full: dict[tuple[int, ...], int] = {}
    for xm in range(1 << 11):
        szm = xm.bit_count()
        full_mat = tuple(
            alpha_mid[xm & mid_forb[i1][i2]] if mid_comp[i1][i2] else -100
            for i1 in range(7)
            for i2 in range(7)
        )
        if szm > mid_full.get(full_mat, -1):
            mid_full[full_mat] = szm
    mid_full_items = list(mid_full.items())

    # Propagate exact (u1, left_profile) across mid3 to exact (u2, left_plus_mid_profile).
    lm_by_u2: dict[int, dict[tuple[int, ...], int]] = {u2: {} for u2 in range(16)}
    for u1 in range(16):
        sz1 = u1.bit_count()
        idx1 = [i for i, m in enumerate(ind1) if (m & u1) == m]
        n1v = len(idx1)
        isz1 = [ind1[i].bit_count() for i in idx1]
        rel_L: dict[tuple[int, ...], list[tuple[int, int]]] = {}
        for pL, szL in left3_by_u1[u1].items():
            b0 = pL[0]
            rel = tuple(pL[j] - b0 + isz1[j] for j in range(n1v))
            rel_L.setdefault(rel, []).append((b0, szL + sz1))
        rel_L_items = list(rel_L.items())
        for u2 in range(16):
            idx2 = [i for i, m in enumerate(ind2) if (m & u2) == m]
            n2v = len(idx2)
            # Project deduplicated mid_full onto (idx1, idx2)
            mid_mats: dict[tuple[int, ...], int] = {}
            for full_mat, szm in mid_full_items:
                mat = tuple(full_mat[i1 * 7 + i2] for i1 in idx1 for i2 in idx2)
                if szm > mid_mats.get(mat, -1):
                    mid_mats[mat] = szm
            out_dict = lm_by_u2[u2]
            for rel, base_list in rel_L_items:
                for mat, szm in mid_mats.items():
                    prof2_rel = []
                    for j2 in range(n2v):
                        best_a = -100
                        for j1 in range(n1v):
                            mv = mat[j1 * n2v + j2]
                            if mv >= 0:
                                cand = rel[j1] + mv
                                if cand > best_a:
                                    best_a = cand
                        prof2_rel.append(best_a)
                    for b0, szL1 in base_list:
                        sz_lm = szL1 + szm
                        tprof2 = tuple(a + b0 for a in prof2_rel)
                        if sz_lm > out_dict.get(tprof2, -1):
                            out_dict[tprof2] = sz_lm

    vmax3: dict[int, int] = {}
    for u2 in range(16):
        sz2 = u2.bit_count()
        valid_sz2 = [m2.bit_count() for m2 in ind2 if (m2 & u2) == m2]
        nvalid2 = len(valid_sz2)
        LM_items = list(lm_by_u2[u2].items())
        R_items = list(right3_by_u2[u2].items())
        for pLM, szLM in LM_items:
            for pR, szR in R_items:
                V_tot = szLM + sz2 + szR
                if V_tot == 0:
                    continue
                a_tot = max(pLM[i] + valid_sz2[i] + pR[i] for i in range(nvalid2))
                if V_tot > vmax3.get(a_tot, -1):
                    vmax3[a_tot] = V_tot
    s3 = summarize_spectrum(vmax3)
    assert s3["hall_ratio"] == "11/3" and s3["max_2v_minus_7a"] == 2 and s3["max_alpha"] == 18

    report = {
        "ast_audit": base["ast_audit"],
        "script_sha256": base["script_sha256"],
        "G1": base["G1"],
        "G2": base["G2"],
        "G3": {**inv3, **s3, "total_subgraphs_covered": (1 << 49) - 1},
        "overall": "ALL_PASS",
    }
    out_path = self_path.parents[1] / "data" / "crosscheck_G1_G2_G3.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    rep = run_independent_crosscheck()
    print(f"AST_AUDIT = {tuple(rep['ast_audit'])}")
    print(f"G1: V={rep['G1']['vertices']}, E={rep['G1']['edges']}, rho={rep['G1']['hall_ratio']}, max(2V-7a)={rep['G1']['max_2v_minus_7a']}, alpha={rep['G1']['max_alpha']}")
    print(f"G2: V={rep['G2']['vertices']}, E={rep['G2']['edges']}, rho={rep['G2']['hall_ratio']}, max(2V-7a)={rep['G2']['max_2v_minus_7a']}, alpha={rep['G2']['max_alpha']}, vmax={rep['G2']['vmax_by_alpha']}")
    print(f"G3: V={rep['G3']['vertices']}, E={rep['G3']['edges']}, rho={rep['G3']['hall_ratio']}, max(2V-7a)={rep['G3']['max_2v_minus_7a']}, alpha={rep['G3']['max_alpha']}, vmax={rep['G3']['vmax_by_alpha']}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
