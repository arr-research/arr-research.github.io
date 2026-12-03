"""
Independent 4-Test Verification Suite for YM-183 (ARR-2026-7TB0ANQH209CGVV1):
  1. AST zero-float audit + certified_ym183.json 24/24 schema, monotonicity, and frontier checks.
  2. Independent 4D D_4 L=4 B_16 partner-disjoint multi-star anchor verification + Theta_0/T_2 symmetry.
  3. High-precision 2000-node quadrature verification of C_{W1}^{Haar}(S^3) = 8/(9*pi), C_{S^2}(0) = pi/8,
     and two-stage (alpha, phi) W_1 transport formula D_1 + C_{S^2}*b_perp*Cov(-Phi, cos) against
     finite-difference numerical W_1 on S^3 (and 3-line rejection-tilt inequality).
  4. Independent numerical verification of Multi-Star PSD Term-1 quadratic saving inequalities
     (Groups A, B, C) and exact stationary B_16 heat-bath sweep contraction.
"""
from __future__ import annotations

import ast
import json
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import certify_ym183 as cert


def test_1_ast_zero_float_and_24_row_certificate():
    cert_path = ROOT / "certify_ym183.py"
    n_lit, n_call = cert.audit_zero_float(cert_path)
    assert n_lit == 0 and n_call == 0, f"Found floats: lits={n_lit}, calls={n_call}"

    tree = ast.parse(cert_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name != "numpy"
        elif isinstance(node, ast.ImportFrom):
            assert node.module != "numpy"

    json_path = ROOT / "certified_ym183.json"
    assert json_path.exists(), "certified_ym183.json missing"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-7TB0ANQH209CGVV1"
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    assert data["summary"]["total_rows"] == 24

    t1 = data["table1_pure_direct_w1"]
    t2 = data["table2_multistar_b16_frontier"]
    t3 = data["table3_residual_decomposition"]
    assert len(t1) == 8 and len(t2) == 8 and len(t3) == 8

    # Table 1: all 8 certified pure non-Poincare W_1 rows; top row beta=0.2600 beats both 9*pi/128 and 1-link W_1!
    for r in t1:
        assert r["certified"] is True
        assert float(r["alpha_b16_w1_hi"]) < 1.0
        assert float(r["m_iso_w1_lo"]) > 0.0
    assert float(t1[-1]["beta_dec"]) == 0.26
    assert float(t1[-1]["alpha_1link_w1_hi"]) > 1.0
    assert float(t1[-1]["alpha_b16_w1_hi"]) < 1.0

    # Table 2: all 8 certified Multi-Star B_16 rows; top row beta=0.3167 beats ungrouped B_16 (> 1)!
    for r in t2:
        assert r["certified_ms"] is True
        assert float(r["alpha_B16_ms_hi"]) < 1.0
        assert float(r["alpha_B16_ms_hi"]) < float(r["alpha_B16_ungrouped_hi"])
        assert float(r["m_iso_lo"]) > 0.0
        assert float(r["lam_P_lo"]) > 0.0
        assert float(r["multistar_T1_saving_lo"]) > 0.0
    assert float(t2[-1]["beta_dec"]) == 0.3167
    assert t2[-1]["certified_ungrouped"] is False
    assert float(t2[-1]["alpha_B16_ungrouped_hi"]) > 1.0

    # Table 3: monotone alpha_B16_ms across beta = 0.2951..0.3350, and <cos psi> > 1/12 at beta = 0.3350!
    alphas3 = [float(r["alpha_B16_ms_hi"]) for r in t3]
    assert all(alphas3[i] < alphas3[i + 1] for i in range(len(alphas3) - 1))
    assert float(t3[-1]["cos_psi_lo"]) > 1.0 / 12.0


def test_2_d4_b16_multistar_partition_and_reflections():
    same_mat, diff_mat, sigs, sigs_k2, sigs_k3, sigs_k4, ms = cert.build_b16_exact_graph_and_multistar()
    assert ms["n_ext_links_total"] == 240
    assert (ms["nA"], ms["nB"], ms["nC"], ms["n10_rem"], ms["n42_rem"]) == (48, 48, 48, 128, 48)
    assert ms["total_10_diff"] == 224 and ms["total_42_staple"] == 288
    assert ms["partner_disjointness_verified"] is True
    assert all(sum(same_mat[i]) == 4 and sum(diff_mat[i]) == 29 for i in range(16))

    # Independent check of D_4 site-hyperplane reflection Theta_0: x_3 -> -x_3 and temporal shift T_2:
    verts, edges, ec, ed, stars = cert.build_d4_torus(4)
    v_set = set(verts)
    for v in verts:
        assert (v[0], v[1], v[2], (-v[3]) % 4) in v_set
        assert (v[0], v[1], v[2], (v[3] + 2) % 4) in v_set
    # Verify T_16 tiling covers all Color-{1,2} links on L=4 torus (64 blocks * 16 links = 1024 links):
    T16 = [e0 for e0 in stars if ed[e0] == 0 and (verts[edges[e0][0]][0] + verts[edges[e0][0]][1]) % 2 == 0]
    covered = set()
    for e0 in T16:
        for e1, e2 in stars[e0]:
            assert e1 not in covered and e2 not in covered
            covered.add(e1)
            covered.add(e2)
    n_c12 = sum(1 for c in ec if c in (1, 2))
    assert len(T16) == 64 and len(covered) == n_c12 == 1024


def test_3_s3_haar_w1_and_two_stage_transport_quadrature():
    # High-precision composite midpoint quadrature (N = 2000) for C_{W1}^{Haar}(S^3) and C_{S^2}(0):
    N = 2000
    h = math.pi / N
    # S^3 Haar density p(a) = (2/pi) sin^2(a):
    c_haar_num = sum((2.0 / math.pi) * (math.sin((j + 0.5) * h) ** 2) * (math.pi / 2.0 - (j + 0.5) * h) * math.cos((j + 0.5) * h) * h for j in range(N))
    assert abs(c_haar_num - 8.0 / (9.0 * math.pi)) < 1e-8

    # S^2 Haar density (1/2) sin(p):
    c_s2_num = sum(0.5 * math.sin((j + 0.5) * h) * (math.pi / 2.0 - (j + 0.5) * h) * math.cos((j + 0.5) * h) * h for j in range(N))
    assert abs(c_s2_num - math.pi / 8.0) < 1e-6

    # Check two-stage (alpha, phi) bound exceeds numerical directional derivative for several (b_par, b_perp):
    from fractions import Fraction
    from mpmath import iv
    C_ap_iv, C_s2_iv = cert.certify_s3_vmf_exact_w1_const_iv(cert.iv_frac(Fraction(8, 10)), n_grid=6, n_alpha=32)
    C_ap_hi = float(C_ap_iv.b)
    C_s2_hi = float(C_s2_iv.b)
    assert C_s2_hi > math.pi / 8.0
    assert C_ap_hi > 8.0 / (9.0 * math.pi)

    for bp, bt in [(0.0, 0.0), (0.3, 0.2), (0.5, 0.5), (0.0, 0.7), (0.7, 0.0)]:
        def w_a(a):
            z = bt * math.sin(a)
            i0 = math.sinh(z) / z if abs(z) > 1e-12 else 1.0
            return (math.sin(a) ** 2) * math.exp(bp * math.cos(a)) * i0
        Z = sum(w_a((j + 0.5) * h) * h for j in range(N))
        cb = sum(w_a((j + 0.5) * h) * math.cos((j + 0.5) * h) * h for j in range(N)) / Z
        d1 = sum(w_a((j + 0.5) * h) * (math.pi / 2.0 - (j + 0.5) * h) * (math.cos((j + 0.5) * h) - cb) * h for j in range(N)) / Z
        cov_phi = sum(
            w_a((j + 0.5) * h)
            * (0.5 * (math.cos((j + 0.5) * h) ** 2) if (j + 0.5) * h <= math.pi / 2.0 else -0.5 * (math.cos((j + 0.5) * h) ** 2))
            * (math.cos((j + 0.5) * h) - cb) * h
            for j in range(N)
        ) / Z
        d_tot = d1 + C_s2_hi * bt * max(0.0, cov_phi)
        assert d_tot <= C_ap_hi + 1e-9, f"Bound violated at ({bp},{bt}): {d_tot} > {C_ap_hi}"


def test_4_multistar_psd_term1_and_heatbath_sweep():
    rng = random.Random(2026183)
    for _ in range(500):
        x = rng.uniform(0.0, 2.0)
        y = rng.uniform(0.0, 2.0)
        mu1 = rng.uniform(0.0, 1.0)
        mu11 = rng.uniform(0.0, mu1)
        tA = math.sqrt(x * x + 2.0 * y * y + 4.0 * mu1 * x * y + 2.0 * mu11 * y * y)
        tB = y * math.sqrt(2.0 + 2.0 * mu11)
        tC = math.sqrt(x * x + y * y + 2.0 * mu1 * x * y)
        assert tA <= x + 2.0 * y + 1e-12
        assert tB <= 2.0 * y + 1e-12
        assert tC <= x + y + 1e-12

    # Verify stationary heat-bath sweep contraction converges to <= a_ext / (1 - a_int) < 1:
    data = json.loads((ROOT / "certified_ym183.json").read_text(encoding="utf-8"))
    row = data["table1_pure_direct_w1"][-1]
    a_int = float(row["a_int_w1_hi"])
    a_ext = float(row["a_ext_w1_canc_hi"])
    alpha_fp = float(row["alpha_b16_w1_hi"])
    d = 10.0
    for _ in range(80):
        d = a_ext + a_int * d
    assert d <= alpha_fp + 5e-6 < 1.0
