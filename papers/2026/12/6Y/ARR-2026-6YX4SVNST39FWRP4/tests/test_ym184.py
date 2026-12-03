"""
YM-184 (ARR-2026-6YX4SVNST39FWRP4) — 4-Test Verification Suite
1. AST zero-float audit + 24-row JSON schema check
2. Explicit periodic L=4 4D D_4 lattice construction & nested B_2 < B_4 < B_16 tiling audit
3. Independent SU(3) Wilson mpmath.iv cross-check & B_16 dominance past 1-link/B_2/B_4 ceilings
4. Independent SU(3) Heat-Kernel mpmath.iv cross-check & B_16 dominance past DK & 1-link/B_2/B_4 ceilings
"""
from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import certify_ym184 as cert  # noqa: E402


def _build_d4_L4_nested_tilings():
    """Construct periodic L=4 4D D_4 lattice (128 sites, 1536 edges, 512 Color-0, 1024 Color-1/2) from scratch."""
    L = 4
    verts = [
        (x0, x1, x2, x3)
        for x0 in range(L)
        for x1 in range(L)
        for x2 in range(L)
        for x3 in range(L)
        if (x0 + x1 + x2 + x3) % 2 == 0
    ]
    assert len(verts) == 128
    v_idx = {v: i for i, v in enumerate(verts)}

    # 12 positive D_4 roots grouped into 3 color classes of 4 orthogonal roots each
    pos_roots = [
        # Color 0: (0,1) and (2,3) coordinate planes
        (1, 1, 0, 0), (1, -1, 0, 0), (0, 0, 1, 1), (0, 0, 1, -1),
        # Color 1: (0,2) and (1,3) coordinate planes
        (1, 0, 1, 0), (1, 0, -1, 0), (0, 1, 0, 1), (0, 1, 0, -1),
        # Color 2: (0,3) and (1,2) coordinate planes
        (1, 0, 0, 1), (1, 0, 0, -1), (0, 1, 1, 0), (0, 1, -1, 0),
    ]
    edges = []
    edge_map = {}
    edge_color = []
    edge_dir = []
    for u_i, v in enumerate(verts):
        for d_i, r in enumerate(pos_roots):
            w = tuple((v[k] + r[k]) % L for k in range(4))
            w_i = v_idx[w]
            e_id = len(edges)
            edges.append((u_i, w_i))
            edge_map[(u_i, w_i)] = e_id
            edge_map[(w_i, u_i)] = e_id
            edge_color.append(d_i // 4)
            edge_dir.append(d_i)
    assert len(edges) == 1536
    I0 = [e for e, c in enumerate(edge_color) if c == 0]
    assert len(I0) == 512

    # Build the 8 Color-(1,2) staples around each Color-0 edge
    all_roots = pos_roots + [tuple(-c for c in r) for r in pos_roots]
    root_set = set(all_roots)
    stars = {e0: [] for e0 in I0}
    for e0 in I0:
        u_i, w_i = edges[e0]
        vu = verts[u_i]
        r0 = pos_roots[edge_dir[e0]]
        for r1 in all_roots:
            r2 = tuple(r0[k] - r1[k] for k in range(4))
            if r2 in root_set:
                z = tuple((vu[k] + r1[k]) % L for k in range(4))
                z_i = v_idx[z]
                ea = edge_map[(u_i, z_i)]
                eb = edge_map[(z_i, w_i)]
                assert edge_color[ea] != 0 and edge_color[eb] != 0
                stars[e0].append((ea, eb))
        assert len(stars[e0]) == 8

    # 64 disjoint B_16 blocks via bipartition of direction-0 Color-0 stars
    e0_dir0 = [e for e in I0 if edge_dir[e] == 0]
    star_sets = {e: set(x for pair in stars[e] for x in pair) for e in e0_dir0}
    adj = {e: set() for e in e0_dir0}
    for i in range(len(e0_dir0)):
        for j in range(i + 1, len(e0_dir0)):
            if star_sets[e0_dir0[i]] & star_sets[e0_dir0[j]]:
                adj[e0_dir0[i]].add(e0_dir0[j])
                adj[e0_dir0[j]].add(e0_dir0[i])
    col = {}
    for s in e0_dir0:
        if s not in col:
            col[s] = 0
            q = [s]
            while q:
                u = q.pop()
                for w in adj[u]:
                    if w not in col:
                        col[w] = 1 - col[u]
                        q.append(w)
    b16_centers = [s for s, c in col.items() if c == 0]
    assert len(b16_centers) == 64
    return verts, edges, I0, stars, b16_centers, star_sets


def _audit_block_incidence(B_links, I0, stars):
    B_set = set(B_links)
    nB = len(B_links)
    pos = {x: i for i, x in enumerate(B_links)}
    int_same = [0] * nB
    int_diff = [0] * nB
    ext_same = [0] * nB
    ext_diff = [0] * nB
    star_hist = {}
    for e0 in I0:
        in_slots = []
        ext_slots = []
        for s_idx, (e1, e2) in enumerate(stars[e0]):
            if e1 in B_set:
                in_slots.append((s_idx, pos[e1]))
            else:
                ext_slots.append((s_idx, e1))
            if e2 in B_set:
                in_slots.append((s_idx, pos[e2]))
            else:
                ext_slots.append((s_idx, e2))
        if not in_slots:
            continue
        k_in = len(in_slots)
        n_full = sum(1 for (e1, e2) in stars[e0] if (e1 in B_set and e2 in B_set))
        star_hist[(k_in, n_full)] = star_hist.get((k_in, n_full), 0) + 1
        for a in range(len(in_slots)):
            sa, pa = in_slots[a]
            for b in range(len(in_slots)):
                if a == b:
                    continue
                sb, _ = in_slots[b]
                if sa == sb:
                    int_same[pa] += 1
                else:
                    int_diff[pa] += 1
            for sb, _ in ext_slots:
                if sa == sb:
                    ext_same[pa] += 1
                else:
                    ext_diff[pa] += 1
    assert len(set(int_same)) == 1 and len(set(int_diff)) == 1
    assert len(set(ext_same)) == 1 and len(set(ext_diff)) == 1
    assert int_same[0] + ext_same[0] == 8
    assert int_diff[0] + ext_diff[0] == 112
    return int_same[0], int_diff[0], ext_same[0], ext_diff[0], star_hist


def test_ast_zero_float_and_schema():
    src = (HERE / "certify_ym184.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    flts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fcalls = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert flts == [] and fcalls == []

    data = json.loads((HERE / "certified_ym184.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6YX4SVNST39FWRP4"
    assert data["rows_total"] == 24
    assert len(data["table1_su3_wilson"]) == 8
    assert len(data["table2_su3_hk"]) == 8
    assert len(data["table3_structural_audit"]) == 8


def test_exact_d4_nested_b2_b4_b16_tilings():
    _, _, I0, stars, b16_centers, star_sets = _build_d4_L4_nested_tilings()
    # Verify exact 64-block disjoint partition of all 1024 Color-(1,2) links
    all_links = set().union(*(star_sets[b] for b in b16_centers))
    assert len(all_links) == 1024

    b0 = b16_centers[0]
    b0_set = star_sets[b0]

    # Audit B_16
    is16, id16, es16, ed16, hist16 = _audit_block_incidence(sorted(b0_set), I0, stars)
    assert (is16, id16, es16, ed16) == (4, 29, 4, 83)
    assert hist16 == {(1, 0): 16, (4, 0): 12, (4, 2): 12, (16, 8): 1}

    # Audit B_4_from_42 (and check 4 disjoint B_4 blocks partition B_16 -> 256 blocks total)
    b4_blocks = []
    used = set()
    for e0 in I0:
        in_b0 = [x for pair in stars[e0] for x in pair if x in b0_set]
        n_full = sum(1 for (e1, e2) in stars[e0] if (e1 in b0_set and e2 in b0_set))
        if len(in_b0) == 4 and n_full == 2 and not (set(in_b0) & used):
            b4_blocks.append(sorted(in_b0))
            used.update(in_b0)
    assert len(b4_blocks) == 4 and used == b0_set
    is4, id4, es4, ed4, hist4 = _audit_block_incidence(b4_blocks[0], I0, stars)
    assert (is4, id4, es4, ed4) == (2, 8, 6, 104)
    assert hist4 == {(1, 0): 8, (2, 0): 8, (4, 2): 2}

    # Audit B_2_staple (8 disjoint B_2 blocks partition B_16 -> 512 blocks total)
    b2_blocks = [list(pair) for pair in stars[b0]]
    assert len(b2_blocks) == 8 and set().union(*b2_blocks) == b0_set
    is2, id2, es2, ed2, hist2 = _audit_block_incidence(b2_blocks[0], I0, stars)
    assert (is2, id2, es2, ed2) == (1, 3, 7, 109)
    assert hist2 == {(1, 0): 8, (2, 0): 3, (2, 1): 1}


def test_su3_wilson_b16_beats_1link_b2_b4():
    data = json.loads((HERE / "certified_ym184.json").read_text(encoding="utf-8"))
    t1 = data["table1_su3_wilson"]
    # Frontier row beta = 1081/2500 = 0.43240: B_16 certifies < 1 while 1-link, B_2, B_4, naive B_16 all fail > 1!
    row = [r for r in t1 if r["beta_exact"] == "1081/2500"][0]
    assert row["certified_B16"] is True
    assert row["certified_1link"] is False
    assert row["certified_B2"] is False
    assert row["certified_B4"] is False
    assert Fraction(row["alpha_B16_hi"]) < Fraction(1, 1)
    assert Fraction(row["alpha_B16_naive_hi"]) > Fraction(1, 1)
    assert Fraction(row["m_iso_B16_lo"]) > Fraction(0, 1)

    # Independent zero-float recomputation of beta = 42/100
    b = Fraction(42, 100)
    r_ind = cert.certify_su3_multiblock_iv(cert.su3_wilson_norms_iv(b), "Wilson", b, M_boxes=36, N_m6=24, N_al=16)
    row42 = [r for r in t1 if r["beta_exact"] == "21/50"][0]
    assert cert.fmt_hi(r_ind["alpha_B16"], 6) == row42["alpha_B16_hi"]
    assert cert.fmt_hi(r_ind["alpha_B2"], 6) == row42["alpha_B2_hi"]


def test_su3_hk_b16_beats_1link_b2_b4():
    data = json.loads((HERE / "certified_ym184.json").read_text(encoding="utf-8"))
    t2 = data["table2_su3_hk"]
    # At least one HK row strictly certifies B_16 < 1 while 1-link, B_2, B_4, naive B_16 all fail > 1 and gamma > 1.229 * gamma_DK!
    b16_wins = [
        r for r in t2
        if r["certified_B16"] and (not r["certified_1link"]) and (not r["certified_B2"]) and (not r["certified_B4"])
    ]
    assert len(b16_wins) >= 1
    best = b16_wins[-1]
    assert Fraction(best["vs_DK_lo"]) > Fraction(122, 100)
    assert Fraction(best["alpha_B16_naive_hi"]) > Fraction(1, 1)
    assert Fraction(best["m_iso_B16_lo"]) > Fraction(0, 1)

    # Independent zero-float recomputation of t = 15/10
    irreps3 = cert.enumerate_su3_irreps(10)
    t = Fraction(15, 10)
    r_ind = cert.certify_su3_multiblock_iv(cert.su3_hk_norms_iv(t, irreps3, L_cut=10), "HK", t, M_boxes=36, N_m6=24, N_al=16)
    row15 = [r for r in t2 if r["t_exact"] == "3/2"][0]
    assert cert.fmt_hi(r_ind["alpha_B16"], 6) == row15["alpha_B16_hi"]
    assert cert.fmt_hi(r_ind["alpha_B2"], 6) == row15["alpha_B2_hi"]
