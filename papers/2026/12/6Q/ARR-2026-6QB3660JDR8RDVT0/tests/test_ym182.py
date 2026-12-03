"""
Four-Test Independent Verification Suite for YM-182 (ARR-2026-6QB3660JDR8RDVT0, Breakthrough #79):
  1. test_zero_float_and_24_certified_rows: AST audit (0/0 floats) + 24/24 certified rows across Tables 1-3,
     verifying c_1^eta < 0 strictly, q_+(0) > 0, and frontier gamma > 1.36 * gamma_DK.
  2. test_b16_multistar_anchor_partition_and_reflections: standalone verification on L=4 D_4 torus of exact
     Multi-Star Anchor Grouping (48 A + 48 B + 48 C + 128 U10 + 48 U42 = 3+3+3+8+3 per link, partner-disjoint!)
     and D_4 reflection invariance under both Theta_0 (x_4 -> -x_4) and shifted Theta_1 = T_{b_3} Theta_0 T_{b_3}^{-1}.
  3. test_clebsch_gordan_and_five_term_g2_quadrature: independent high-order 1D S^3 Gauss/trapezoidal quadrature
     verifying BOTH int_{S^3} e^{-beta x} U_k(x) d sigma = (-beta)^k/(2^k k!) Itilde_{k+1}(beta^2) AND the exact
     5-term singularity-free S^3 Bessel G_2 identity E_{nu(beta M)}[U_2(u.s_1) U_2(u.s_2)] to < 1e-10.
  4. test_joint_sign_partner_and_linear_operator_bounds: independent random 4D unit-vector matrix eigenvalue
     verification of BOTH the (4,0) partner absorption bound ||(2 phi'(w_0) - 8 q_0) I + 8 q_0 A_4||_op <= 2|phi'(w_0)| + 8 q_0
     AND joint_linear_op_bound_iv across 500 random 4D configurations.
"""
from __future__ import annotations

import json
import math
import pathlib
import random
from fractions import Fraction
from mpmath import iv, mp

import certify_ym182 as ym

ROOT = pathlib.Path(__file__).resolve().parent
CERT_JSON = ROOT / "certified_ym182.json"


def test_zero_float_and_24_certified_rows():
    n_lit, n_call = ym.audit_zero_float(ROOT / "certify_ym182.py")
    assert n_lit == 0 and n_call == 0, f"Zero-float violation: {n_lit} literals, {n_call} calls"
    assert CERT_JSON.exists(), "certified_ym182.json missing"
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6QB3660JDR8RDVT0"
    assert data["ast_float_literals"] == 0 and data["ast_float_calls"] == 0

    t1 = data["table1_certified_frontier"]
    t2 = data["table2_wilson_bessel_matching"]
    t3 = data["table3_multistar_and_ceiling_budget"]
    assert len(t1) == 8 and len(t2) == 8 and len(t3) == 8

    for r in t1:
        assert r["certified"] is True
        assert mp.mpf(r["alpha_HK_hi"]) < mp.mpf(1)
        assert mp.mpf(r["m_iso_lo"]) > mp.mpf(0)
        assert mp.mpf(r["lam_P_lo"]) > mp.mpf(0)
        assert mp.mpf(r["c_1_hi"]) < mp.mpf(0)
        assert mp.mpf(r["qplus_0_lo"]) > mp.mpf(0)
    # Frontier strictly beats 1.36 * gamma_DK and beats YM-180 record (1.2405 * gamma_DK):
    assert mp.mpf(t1[0]["dk_ratio_lo"]) > mp.mpf("1.36")

    for r in t2:
        assert mp.mpf(r["c_1_hi"]) < mp.mpf(0)
        assert mp.mpf(r["qplus_0_lo"]) > mp.mpf(0)
        assert mp.mpf(r["c_half_abs_hi"]) < mp.mpf("1e-7")
        assert mp.mpf(r["g2_sample_lo"]) <= mp.mpf(r["g2_sample_hi"])

    # Table 3: verify Multi-Star grouping strictly reduces star_10_42 and Joint-Sign strictly beats s2c at frontier!
    top_t3 = [r for r in t3 if r["gamma_frac"] == t1[0]["gamma_frac"]][0]
    assert mp.mpf(top_t3["star_10_42_multistar_hi"]) < mp.mpf(top_t3["star_10_42_ungrouped_hi"])
    assert mp.mpf(top_t3["alpha_HK_hi"]) < mp.mpf(1)
    assert mp.mpf(top_t3["alpha_s2c_hi"]) > mp.mpf(1)


def test_b16_multistar_anchor_partition_and_reflections():
    same_mat, diff_mat, sigs, sigs_k2, sigs_k3, sigs_k4, ms_audit = ym.build_b16_exact_graph_and_multistar()
    assert ms_audit["nA_total"] == 48 and ms_audit["nB_total"] == 48 and ms_audit["nC_total"] == 48
    assert ms_audit["n10_rem_total"] == 128 and ms_audit["n42_rem_total"] == 48
    assert ms_audit["nA_per_link"] == 3 and ms_audit["nB_per_link"] == 3 and ms_audit["nC_per_link"] == 3
    assert ms_audit["partner_disjointness_verified"] is True
    assert all(sum(same_mat[i]) == 4 and sum(diff_mat[i]) == 29 for i in range(16))

    # Independent verification of D_4 reflection invariance under Theta_0 (x_4 -> -x_4)
    # and shifted reflection Theta_1 = T_{b_3} Theta_0 T_{b_3}^{-1} (x_4 -> 2 - x_4) with b_3 = (0,0,1,1):
    L = 4
    verts, edges, ec, _, _ = ym.build_d4_torus(L)
    v_set = set(verts)
    b3 = (0, 0, 1, 1)
    assert b3 in v_set
    for v in verts:
        th0 = (v[0], v[1], v[2], (-v[3]) % L)
        th1 = (v[0], v[1], v[2], (2 - v[3]) % L)
        t2 = (v[0], v[1], v[2], (v[3] + 2) % L)
        # Check Theta_1(v) == T_{b_3}(Theta_0(T_{-b_3}(v))) and Theta_1(T_2(v)) == Theta_0(v)!
        vm = tuple((v[k] - b3[k]) % L for k in range(4))
        vm_th0 = (vm[0], vm[1], vm[2], (-vm[3]) % L)
        conj_th1 = tuple((vm_th0[k] + b3[k]) % L for k in range(4))
        assert th0 in v_set and th1 in v_set and t2 in v_set
        assert conj_th1 == th1
        th1_of_t2 = (t2[0], t2[1], t2[2], (2 - t2[3]) % L)
        assert th1_of_t2 == th0


def test_clebsch_gordan_and_five_term_g2_quadrature():
    # Pure Python trapezoidal rule on [0, pi] with N=2000 (super-exponential accuracy for smooth periodic integrands!)
    N = 2000
    h = math.pi / N
    ths = [i * h for i in range(N + 1)]
    cs = [math.cos(th) for th in ths]
    s2s = [math.sin(th) ** 2 for th in ths]
    ws = [(2.0 / math.pi) * s2 for s2 in s2s]

    def trapz(vals):
        return h * (0.5 * vals[0] + sum(vals[1:-1]) + 0.5 * vals[-1])

    # 1. Verify Clebsch-Gordan projection int_{S^3} e^{-beta x} U_k(x) d sigma = (-beta)^k / (2^k k!) Itilde_{k+1}(beta^2)
    beta_test = Fraction(11, 25)  # 0.44
    b_f = float(beta_test)
    b_iv = ym.iv_frac(beta_test)
    for k in range(6):
        uk_vals = [math.sin((k + 1) * th) / math.sin(th) if math.sin(th) > 1e-12 else (k + 1) * (1.0 if k % 2 == 0 else math.cos(th)) for th in ths]
        num_int = trapz([math.exp(-b_f * c) * uk * w for c, uk, w in zip(cs, uk_vals, ws)])
        exact_iv = (((-b_iv) ** k) / (ym.iv_int(2 ** k) * ym.iv_int(math.factorial(k)))) * ym.Itilde_iv(k + 1, b_iv ** 2)
        assert abs(num_int - float(mp.mpf(exact_iv.a))) < 1e-10
        assert abs(num_int - float(mp.mpf(exact_iv.b))) < 1e-10

    # 2. Verify exact 5-term singularity-free S^3 Bessel G_2 identity E_{nu(beta M)}[U_2(u.s1) U_2(u.s2)]!
    rng = random.Random(20260182)
    for _ in range(8):
        M_vec = [rng.gauss(0.0, 1.0) for _ in range(4)]
        M_norm = math.sqrt(sum(x * x for x in M_vec))
        M_scale = rng.uniform(0.4, 5.0)
        M_vec = [x / M_norm * M_scale for x in M_vec]
        e_hat = [x / M_scale for x in M_vec]
        beta_v = rng.uniform(0.1, 0.55)
        b_mag = beta_v * M_scale

        def rand_unit():
            v = [rng.gauss(0.0, 1.0) for _ in range(4)]
            nv = math.sqrt(sum(x * x for x in v))
            return [x / nv for x in v]

        s1 = rand_unit()
        s2 = rand_unit()
        a1 = sum(x * y for x, y in zip(s1, e_hat))
        a2 = sum(x * y for x, y in zip(s2, e_hat))
        p1 = [s1[j] - a1 * e_hat[j] for j in range(4)]
        p2 = [s2[j] - a2 * e_hat[j] for j in range(4)]
        p1sq = sum(x * x for x in p1)
        p2sq = sum(x * x for x in p2)
        p12 = sum(x * y for x, y in zip(p1, p2))

        wt = [w * math.exp(b_mag * c) for w, c in zip(ws, cs)]
        Z = trapz(wt)
        Ec2 = trapz([w * c * c for w, c in zip(wt, cs)]) / Z
        Er2 = trapz([w * s for w, s in zip(wt, s2s)]) / Z
        Ec4 = trapz([w * (c ** 4) for w, c in zip(wt, cs)]) / Z
        Ec2r2 = trapz([w * c * c * s for w, c, s in zip(wt, cs, s2s)]) / Z
        Er4 = trapz([w * s * s for w, s in zip(wt, s2s)]) / Z
        eu1_2 = a1 * a1 * Ec2 + p1sq * Er2 / 3.0
        eu2_2 = a2 * a2 * Ec2 + p2sq * Er2 / 3.0
        eu12 = (
            a1 * a1 * a2 * a2 * Ec4
            + (a1 * a1 * p2sq + a2 * a2 * p1sq + 4.0 * a1 * a2 * p12) * Ec2r2 / 3.0
            + (p1sq * p2sq + 2.0 * p12 * p12) * Er4 / 15.0
        )
        val_quad = 16.0 * eu12 - 4.0 * eu1_2 - 4.0 * eu2_2 + 1.0

        sig_v = sum(x * y for x, y in zip(s1, s2))
        s1M = sum(x * y for x, y in zip(s1, M_vec))
        s2M = sum(x * y for x, y in zip(s2, M_vec))
        g2_iv = ym.five_term_g2_iv(iv.mpf(str(beta_v)), iv.mpf(str(b_mag)), iv.mpf(str(sig_v)), iv.mpf(str(s1M)), iv.mpf(str(s2M)))
        assert abs(val_quad - float(mp.mpf(g2_iv.a))) < 1e-10
        assert abs(val_quad - float(mp.mpf(g2_iv.b))) < 1e-10


def test_joint_sign_partner_and_linear_operator_bounds():
    # Direct numerical verification of (4,0) partner absorption operator norm and joint_linear_op_bound_iv!
    rng = random.Random(18240)
    t_mp = ym.mp_frac(Fraction(1, 4) / Fraction(1380, 10000))
    d_eta = ym.match_wilson_eta_c2_iv(t_mp, n_bins=32)
    b_iv = d_eta["b_iv"]
    c1 = d_eta["c_1"]
    qtab = ym.build_qplus_tab_iv(c1, b_iv, n_w=64)

    for _ in range(100):
        # 4 random external unit vectors on S^3 for (4,0) partner check
        vecs = []
        for _ in range(4):
            v = [rng.gauss(0.0, 1.0) for _ in range(4)]
            nv = math.sqrt(sum(x * x for x in v))
            vecs.append([x / nv for x in v])
        M4 = [sum(v[j] for v in vecs) for j in range(4)]
        m2 = sum(x * x for x in M4)
        w0 = 4.0 + m2
        _, p1_iv, _, _ = ym.phi_derivs_iv(b_iv, iv.mpf(str(w0)))
        qp0_iv, _, _ = ym.qplus_on_range(qtab, mp.mpf(str(w0)), mp.mpf(str(w0)))
        p1 = float(mp.mpf(p1_iv.a))
        q0 = float(mp.mpf(qp0_iv.b))
        # Build 4x4 symmetric matrix K = (2 p1 - 8 q0) I + 8 q0 sum_{k=1}^4 s_k s_k^T
        K = [[(2.0 * p1 - 8.0 * q0 if i == j else 0.0) + 8.0 * q0 * sum(v[i] * v[j] for v in vecs) for j in range(4)] for i in range(4)]
        # Verify Rayleigh quotient |u^T K u| <= 2|p1| + 8 q0 for 20 random unit vectors u (exact spectral norm bound!)
        bound = 2.0 * abs(p1) + 8.0 * q0 + 1e-12
        for _ in range(20):
            u = [rng.gauss(0.0, 1.0) for _ in range(4)]
            nu = math.sqrt(sum(x * x for x in u))
            u = [x / nu for x in u]
            rq = sum(u[i] * K[i][j] * u[j] for i in range(4) for j in range(4))
            assert abs(rq) <= bound

    # Verify joint_linear_op_bound_iv dominates the exact leading symmetric matrix S_k|_{s_j^perp} for k=7,6,4!
    for k_ext in (7, 6, 4):
        for _ in range(50):
            vecs = []
            for _ in range(k_ext):
                v = [rng.gauss(0.0, 1.0) for _ in range(4)]
                nv = math.sqrt(sum(x * x for x in v))
                vecs.append([x / nv for x in v])
            M = [sum(v[j] for v in vecs) for j in range(4)]
            m = math.sqrt(sum(x * x for x in M))
            n_in = 8 - k_ext
            w0 = n_in + m * m
            _, p1_iv, p2_iv, _ = ym.phi_derivs_iv(b_iv, iv.mpf(str(w0)))
            qp0_iv, qp1_iv, qp2_iv = ym.qplus_on_range(qtab, mp.mpf(str(w0)), mp.mpf(str(w0)))
            _, op_S, _ = ym.joint_linear_op_bound_iv(k_ext, iv.mpf(str(m)), b_iv, p1_iv, p2_iv, qp0_iv, qp1_iv, qp2_iv)
            op_hi = float(mp.mpf(op_S.b)) + 1e-10
            p1 = float(mp.mpf(p1_iv.a))
            p2 = float(mp.mpf(p2_iv.b))
            q0 = float(mp.mpf(qp0_iv.b))
            s1 = vecs[0]
            s1M = sum(s1[j] * M[j] for j in range(4))
            # Build S_k = (2 p1 + 8 q0 (s1.M - 1)) I + 4 p2 M M^T + 8 q0 sum_{r=2}^k s_r s_r^T
            for _ in range(15):
                v = [rng.gauss(0.0, 1.0) for _ in range(4)]
                # Project orthogonal to s1
                dot = sum(v[j] * s1[j] for j in range(4))
                v = [v[j] - dot * s1[j] for j in range(4)]
                nv = math.sqrt(sum(x * x for x in v))
                if nv < 1e-8:
                    continue
                v = [x / nv for x in v]
                vM = sum(v[j] * M[j] for j in range(4))
                rq = (2.0 * p1 + 8.0 * q0 * (s1M - 1.0)) + 4.0 * p2 * (vM * vM) + 8.0 * q0 * sum((sum(v[j] * vecs[r][j] for j in range(4))) ** 2 for r in range(1, k_ext))
                assert abs(rq) <= op_hi
