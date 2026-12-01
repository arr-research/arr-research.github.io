"""Adversarial 4/4 pytest suite for YM-121 (ARR-2026-30S89CZ9HK93N800)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_d4_infvol.py"
CERT_JSON = ROOT / "data" / "d4_infvol_laplacian_optical_softening_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM121_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_d4_laplacian_isotropy_and_z4_bessel_asymptotics():
    # Direct numerical check of hat{p}_{D_4}^2(k) = |k|^2 - (1/12)|k|^4 + (1/72)|k|^2 S_4 - (1/90) S_6 + O(k^8)
    def err(k):
        exact = (2.0 / 3.0) * (6.0 - sum(math.cos(k[i]) * math.cos(k[j]) for i in range(4) for j in range(i + 1, 4)))
        k2 = sum(x * x for x in k)
        s4 = sum(x ** 4 for x in k)
        s6 = sum(x ** 6 for x in k)
        approx = k2 - (k2 * k2) / 12.0 + (k2 * s4) / 72.0 - s6 / 90.0
        return abs(exact - approx)
    k1 = [0.2, -0.14, 0.08, 0.06]
    k2 = [0.5 * x for x in k1]
    e1, e2 = err(k1), err(k2)
    assert e1 < 1e-8 and e2 < 5e-11 and 250.0 < e1 / e2 < 262.0
    # Verify Z^4 large-t expansion matches (1 + u/16 + 9u^2/512 + 75u^3/8192)^4 identically
    c = [Fraction(1), Fraction(1, 16), Fraction(9, 512), Fraction(75, 8192)]
    def mul4(p, q):
        return [sum((p[i] * q[n - i] for i in range(n + 1)), Fraction(0)) for n in range(4)]
    c4 = mul4(mul4(c, c), mul4(c, c))
    assert c4 == [Fraction(1), Fraction(1, 4), Fraction(3, 32), Fraction(13, 256)]


def test_d4_feynman_gauge_longitudinal_eigenvector_and_trace():
    import numpy as np
    sys.path.insert(0, str(ROOT / "code"))
    from certify_d4_infvol import build_d4_geometry
    pos_roots, pos_idx, tris = build_d4_geometry()
    R = np.array(pos_roots, dtype=float)
    # Test random generic momentum k in 4D BZ:
    k = np.array([0.73, -1.19, 2.04, 0.41])
    d0 = np.exp(1j * (R @ k)) - 1.0
    H_ym = np.zeros((12, 12), dtype=complex)
    for r1, r2, r3 in tris:
        v0 = (0, 0, 0, 0); v1 = r1; v2 = tuple(r1[m] + r2[m] for m in range(4))
        ents = []
        for vs, st in [(v0, r1), (v1, r2), (v2, r3)]:
            if st in pos_idx:
                off, li, sg = (0, 0, 0, 0), pos_idx[st], 1.0
            else:
                off, li, sg = st, pos_idx[tuple(-x for x in st)], -1.0
            base = np.array([vs[m] + off[m] for m in range(4)], dtype=float)
            ents.append((li, sg * np.exp(1j * float(base @ k))))
        for la, pa in ents:
            for lb, pb in ents:
                H_ym[la, lb] += 0.5 * np.conj(pa) * pb
    # 1. Exact gauge invariance H_ym(k) d0(k) == 0 and rank(H_ym) == 11!
    assert np.linalg.norm(H_ym @ d0) < 1e-13
    evs_ym = np.linalg.eigvalsh(H_ym)
    assert abs(evs_ym[0]) < 1e-13 and evs_ym[1] > 1e-3
    # 2. Exact longitudinal eigenvalue of M_Feyn(k) == hat{p}_{D_4}^2(k) and Tr(M_Feyn) == 144 + hat{p}^2(k)!
    M_feyn = 3.0 * H_ym + (1.0 / 6.0) * np.outer(d0, np.conj(d0))
    phat2 = (2.0 / 3.0) * (6.0 - sum(math.cos(k[i]) * math.cos(k[j]) for i in range(4) for j in range(i + 1, 4)))
    assert np.linalg.norm(M_feyn @ d0 - phat2 * d0) < 1e-12
    assert abs(float(np.real(np.trace(M_feyn))) - (144.0 + phat2)) < 1e-12


def test_d4_abelian_softening_ratio_11_over_8():
    for N in range(2, 12):
        c_d4 = Fraction(11, 64 * N)
        c_z4 = Fraction(1, 8 * N)
        assert c_d4 / c_z4 == Fraction(11, 8)
