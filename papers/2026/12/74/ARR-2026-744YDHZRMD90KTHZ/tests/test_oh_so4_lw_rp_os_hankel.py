#!/usr/bin/env python3
"""Independent pytest cross-checks (4/4) for YM-134 (ARR-2026-744YDHZRMD90KTHZ)."""
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import certify_oh_so4_lw_rp_os_hankel as cert


def test_zero_float_ast_and_24_rows():
    audit = cert.ast_audit(cert.__file__)
    assert audit == {"float_literals": 0, "float_calls": 0}
    data_path = Path(__file__).resolve().parent.parent / "data" / "certified_tables.json"
    d = json.loads(data_path.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-744YDHZRMD90KTHZ"
    assert len(d["table1"]) == 8 and len(d["table2"]) == 8 and len(d["table3"]) == 8


def test_os_diag_rp_triangle_vertices_exact():
    # Verify all 3 vertices v1, v2, v3 of T_{OS+diag} satisfy:
    # sum w_k = 1, alpha_4(w) = 0 (2 w1 + w2 - w4? wait: alpha_4 = sum w_k (2 - k) = w1 - w3 - 2 w4 == 0),
    # and 4*beta_4(w) + beta_6(w) == -4!
    verts = [
        (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4), Fraction(0)),
        (Fraction(5, 12), Fraction(1, 4), Fraction(1, 4), Fraction(1, 12)),
        (Fraction(3, 8), Fraction(3, 8), Fraction(1, 8), Fraction(1, 8)),
    ]
    for w in verts:
        assert sum(w, Fraction(0)) == Fraction(1)
        assert all(x >= 0 for x in w)
        a4 = sum((w[k - 1] * Fraction(2 - k) for k in range(1, 5)), Fraction(0))
        b4 = sum((w[k - 1] * Fraction(5 * k * (2 - k), 4) for k in range(1, 5)), Fraction(0))
        b6 = sum((w[k - 1] * Fraction(5 * k * k - 20 * k + 16) for k in range(1, 5)), Fraction(0))
        assert a4 == 0 and Fraction(4) * b4 + b6 == Fraction(-4)


def test_range2_rp_algebraic_determinant_identities():
    # Opposite-residue real poles: G(t) = c_m * l_m^t - c_p * l_p^t
    cm, cp, lm, lp = Fraction(5, 4), Fraction(1, 4), Fraction(3, 5), Fraction(1, 5)
    G = [cm * (lm ** t) - cp * (lp ** t) for t in range(4)]
    assert G[0] * G[2] - G[1] ** 2 == -cm * cp * (lm - lp) ** 2
    assert G[1] * G[3] - G[2] ** 2 == -cm * cp * lm * lp * (lm - lp) ** 2
    # Ferromagnetic positive residues with opposite-sign poles (lp > 0, lm < 0):
    lp2, lm2 = Fraction(3, 5), Fraction(-1, 5)
    Gf = [cp * (lp2 ** t) + cm * (lm2 ** t) for t in range(4)]
    assert Gf[0] * Gf[2] - Gf[1] ** 2 == cp * cm * (lp2 - lm2) ** 2 > 0
    assert Gf[1] * Gf[3] - Gf[2] ** 2 == cp * cm * lp2 * lm2 * (lp2 - lm2) ** 2 < 0


def test_chebyshev_l1_norm_and_hankel_psd():
    for u in [Fraction(1, 2), Fraction(1, 3), Fraction(2, 5)]:
        for n in range(1, 6):
            cn = cert.shifted_cheb_coeffs(n - 1, u)
            assert sum((abs(c) for c in cn), Fraction(0)) == cert.eval_poly(cert.cheb_poly_coeffs(n - 1), Fraction(2) / u + Fraction(1))
    # Shifted Hankel u*H_2^{(0)} - H_2^{(1)} PSD for a gapped 2-atom measure supported in [0, u]
    u = Fraction(1, 2)
    s = [Fraction(1, 2) * (Fraction(1, 4) ** k) + Fraction(1, 2) * (Fraction(1, 2) ** k) for k in range(4)]
    M00 = u * s[0] - s[1]
    M01 = u * s[1] - s[2]
    M11 = u * s[2] - s[3]
    assert M00 > 0 and M00 * M11 - M01 * M01 >= 0
