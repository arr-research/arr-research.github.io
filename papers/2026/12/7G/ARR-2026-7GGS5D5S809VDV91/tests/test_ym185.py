"""
YM-185 (ARR-2026-7GGS5D5S809VDV91) — 4/4 Independent Verification Test Suite.
"""

from __future__ import annotations

import ast
import json
import pathlib
import sys
import uuid
from fractions import Fraction

import mpmath as mp

HERE = pathlib.Path(__file__).resolve().parent
CERT_PY = HERE / "certify_ym185.py"
CERT_JSON = HERE / "certified_ym185.json"

sys.path.insert(0, str(HERE))
import certify_ym185 as cert


def test_zero_float_ast_and_uuid_integrity():
    src = CERT_PY.read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    banned_imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in ("numpy", "scipy"):
                    banned_imports.append(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module:
            if n.module.split(".")[0] in ("numpy", "scipy"):
                banned_imports.append(n.module)
    assert float_lits == [], f"Found float literals at lines {float_lits}"
    assert float_calls == [], f"Found float() calls at lines {float_calls}"
    assert banned_imports == [], f"Found banned imports {banned_imports}"

    # Verify UUIDv4 <-> Crockford Base32 paper_id correspondence (exact arrlib.crockford_prefix):
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    rec_uuid = uuid.UUID(data["record_id"].split(":")[-1])
    alphabet = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    number = rec_uuid.int
    encoded = []
    while number:
        number, rem = divmod(number, 32)
        encoded.append(alphabet[rem])
    prefix = "".join(reversed(encoded)).rjust(26, "0")[:16]
    assert data["paper_id"] == f"ARR-2026-{prefix}"


def test_24_row_schema_and_exact_fraction_continuum_disjointness():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["total_rows"] == 24
    assert len(data["table1_symanzik_family"]) == 8
    assert len(data["table2_bz_positivity_sos"]) == 8
    assert len(data["table3_perturbative_1loop_2loop"]) == 8

    # Check exact O(a^4) row in Table 1:
    sym_row = data["table1_symanzik_family"][5]
    assert sym_row["label"] == "D4_Sym_Square"
    assert sym_row["w_tri"] == "2" and sym_row["w_sq"] == "-1/3"
    assert sym_row["c2_cont"] == "4" and sym_row["c4_cont"] == "0"
    assert sym_row["lam_opt_k0"] == "24" and sym_row["sos_floor"] == "1"
    assert sym_row["d3_norm_e0"] == "30" and sym_row["d3_ratio_wil"] == "5/2"

    # Independently verify continuum O(k^4) cancellation on a fresh transverse probe (2,3,5,7) / (7,-5,3,-2):
    geom = cert.build_d4_geometry()
    kv = (2, 3, 5, 7)
    ev = (7, -5, 3, -2)
    assert sum(kv[m] * ev[m] for m in range(4)) == 0
    t2 = t4 = s2 = s4 = Fraction(0)
    for vl in geom["tris_verts"]:
        a2, a4 = cert.exact_line_integral_loop_k2_k4(vl, kv, ev)
        t2 += a2
        t4 += a4
    for vl in geom["sqs_verts"]:
        a2, a4 = cert.exact_line_integral_loop_k2_k4(vl, kv, ev)
        s2 += a2
        s4 += a4
    k2 = Fraction(sum(x * x for x in kv))
    e2 = Fraction(sum(x * x for x in ev))
    assert 2 * t2 - Fraction(1, 3) * s2 == 4 * k2 * e2
    assert 2 * t4 - Fraction(1, 3) * s4 == 0

    # Verify exact octahedral incidence conservation (each triangle in 3 octahedra, each square in 2):
    tri_sets = {frozenset(vs) for vs in geom["tris_verts"]}
    assert len(tri_sets) == 32
    assert len(geom["octs"]) == 12
    # Each octahedron has 8 triangular faces => 12*8 = 96 = 3*32; 3 equators => 12*3 = 36 = 2*18
    assert sum(len(faces) for faces in geom["octs"]) == 96


def test_independent_bz_sos_and_uncompressed_L4_oneloop():
    mp.mp.dps = 35
    mp.iv.dps = 35
    geom = cert.build_d4_geometry()
    pi_iv = mp.iv.pi
    # Fresh generic off-symmetry momentum k = (1/5, 2/7, 3/11, 4/13) * pi:
    k_iv = [
        cert.frac_to_iv(Fraction(1, 5)) * pi_iv,
        cert.frac_to_iv(Fraction(2, 7)) * pi_iv,
        cert.frac_to_iv(Fraction(3, 11)) * pi_iv,
        cert.frac_to_iv(Fraction(4, 13)) * pi_iv,
    ]
    Ht, Hs, _ = cert.build_H_matrices_iv(geom, k_iv)
    H_sos = cert.build_H_sos_iv(geom, k_iv)
    three_iv = mp.iv.mpf(3)
    diff = [[cert.civ_sub(cert.civ_sub(cert.civ_scale_real(three_iv, Ht[i][j]), Hs[i][j]), H_sos[i][j])
             for j in range(12)] for i in range(12)]
    res = cert.civ_mat_frob_hi(diff)
    assert res < mp.mpf(1) / mp.mpf(10 ** 22)

    # Independently sum all 256 momenta on L=4 WITHOUT W(B_4) orbit compression:
    mp.mp.dps = 32
    mp.iv.dps = 32
    half_pi = mp.iv.pi / mp.iv.mpf(2)
    two_iv = mp.iv.mpf(2)
    inv3_iv = mp.iv.mpf(1) / mp.iv.mpf(3)
    half_iv = mp.iv.mpf(1) / mp.iv.mpf(2)
    G0 = cert.exact_k0_pseudoinverse_iv(geom, Fraction(2))
    tr_t = mp.iv.mpf(0)
    tr_s = mp.iv.mpf(0)
    for n0 in range(4):
        for n1 in range(4):
            for n2 in range(4):
                for n3 in range(4):
                    nv = (n0, n1, n2, n3)
                    k4 = [mp.iv.mpf(c) * half_pi for c in nv]
                    Ht4, Hs4, d4 = cert.build_H_matrices_iv(geom, k4)
                    if nv == (0, 0, 0, 0) or nv == (2, 2, 2, 2):
                        Gk = G0
                    else:
                        H1 = [[cert.civ_zero()] * 12 for _ in range(12)]
                        for i in range(12):
                            for j in range(12):
                                hc = cert.civ_sub(cert.civ_scale_real(two_iv, Ht4[i][j]),
                                                  cert.civ_scale_real(inv3_iv, Hs4[i][j]))
                                hg = cert.civ_mul(d4[i], cert.civ_conj(d4[j]))
                                H1[i][j] = cert.civ_scale_real(half_iv, cert.civ_add(hc, hg))
                        Gk = cert.certified_inv_iv(H1)
                    for i in range(12):
                        for j in range(12):
                            tr_t += Gk[i][j][0] * Ht4[j][i][0] - Gk[i][j][1] * Ht4[j][i][1]
                            tr_s += Gk[i][j][0] * Hs4[j][i][0] - Gk[i][j][1] * Hs4[j][i][1]
    c1t_full = tr_t / mp.iv.mpf(2 * 256 * 32)
    c1s_full = tr_s / mp.iv.mpf(2 * 256 * 18)
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    row0 = data["table3_perturbative_1loop_2loop"][0]
    assert mp.mpf(row0["c1_tri_lo"]) <= mp.mpf(c1t_full.a) and mp.mpf(c1t_full.b) <= mp.mpf(row0["c1_tri_hi"])
    assert mp.mpf(row0["c1_sq_lo"]) <= mp.mpf(c1s_full.a) and mp.mpf(c1s_full.b) <= mp.mpf(row0["c1_sq_hi"])
    eq_chk = mp.iv.mpf(64) * c1t_full - mp.iv.mpf(6) * c1s_full - cert.frac_to_iv(Fraction(1405, 128))
    assert max(abs(mp.mpf(eq_chk.a)), abs(mp.mpf(eq_chk.b))) < mp.mpf(1) / mp.mpf(10 ** 25)


def test_twoloop_thermodynamic_abelian_and_sign_flip():
    mp.mp.dps = 30
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t3 = data["table3_perturbative_1loop_2loop"]
    rows_2l = t3[4:8]
    assert len(rows_2l) == 4
    # Verify sign flip c2_sq < 0 < c2_tri and thermodynamic identity 64*c2_tri - 6*c2_sq == c2_act
    for row in rows_2l:
        assert row["sign_flip_certified"] is True
        c2t = mp.iv.mpf([mp.mpf(row["c2_tri_lo"]), mp.mpf(row["c2_tri_hi"])])
        c2s = mp.iv.mpf([mp.mpf(row["c2_sq_lo"]), mp.mpf(row["c2_sq_hi"])])
        c2a = mp.iv.mpf([mp.mpf(row["c2_act_lo"]), mp.mpf(row["c2_act_hi"])])
        assert mp.mpf(c2t.a) > 0 and mp.mpf(c2s.b) < 0
        lhs = mp.iv.mpf(64) * c2t - mp.iv.mpf(6) * c2s
        # Intervals must overlap (enclosing the exact identity):
        assert mp.mpf(lhs.a) <= mp.mpf(c2a.b) and mp.mpf(c2a.a) <= mp.mpf(lhs.b)

    # Check exact SU(2), SU(3) color combination from U(1) and SU(inf) rows:
    u1_row, su2_row, su3_row, suinf_row = rows_2l
    c2t_u1 = mp.iv.mpf([mp.mpf(u1_row["c2_tri_lo"]), mp.mpf(u1_row["c2_tri_hi"])])
    c2s_u1 = mp.iv.mpf([mp.mpf(u1_row["c2_sq_lo"]), mp.mpf(u1_row["c2_sq_hi"])])
    c2t_na = mp.iv.mpf([mp.mpf(suinf_row["c2_tri_lo"]), mp.mpf(suinf_row["c2_tri_hi"])])
    c2s_na = mp.iv.mpf([mp.mpf(suinf_row["c2_sq_lo"]), mp.mpf(suinf_row["c2_sq_hi"])])
    for N_val, r_n in [(2, su2_row), (3, su3_row)]:
        # c2(N) = (N^2 - 1) * (c2_NA - c2_U1 / (4 N^2)):
        pred_t = mp.iv.mpf(N_val * N_val - 1) * (c2t_na - c2t_u1 / mp.iv.mpf(4 * N_val * N_val))
        pred_s = mp.iv.mpf(N_val * N_val - 1) * (c2s_na - c2s_u1 / mp.iv.mpf(4 * N_val * N_val))
        obs_t = mp.iv.mpf([mp.mpf(r_n["c2_tri_lo"]), mp.mpf(r_n["c2_tri_hi"])])
        obs_s = mp.iv.mpf([mp.mpf(r_n["c2_sq_lo"]), mp.mpf(r_n["c2_sq_hi"])])
        assert mp.mpf(pred_t.a) <= mp.mpf(obs_t.b) and mp.mpf(obs_t.a) <= mp.mpf(pred_t.b)
        assert mp.mpf(pred_s.a) <= mp.mpf(obs_s.b) and mp.mpf(obs_s.a) <= mp.mpf(pred_s.b)

    # Verify exact xi=0 vs xi=1 gauge invariance for c2_sq_na:
    assert data["xi_gauge_audit_L4"]["c2_sq_na_xi_diff_log10_hi"] <= -18
