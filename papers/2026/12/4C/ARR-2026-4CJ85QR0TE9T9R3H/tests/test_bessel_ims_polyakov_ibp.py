"""Independent 4-test pytest cross-check suite for YM-152 (Breakthrough #49)."""

import json
import math
import pathlib
import numpy as np
from scipy.integrate import quad
from scipy.special import j1, jn_zeros
from mpmath import mp

mp.dps = 80
ROOT = pathlib.Path(__file__).resolve().parent


def test_4d_bessel_link_transitivity_and_operator_square():
    # 1) Cross-check j_{1,1} against scipy.special.jn_zeros and verify exact link-uniform Z_0 on 4D D_4 & Z^4!
    j11 = float(jn_zeros(1, 1)[0])
    data = json.loads((ROOT / "certified_tables.json").read_text(encoding="utf-8"))
    r0 = data["table1"][0]
    assert float(r0["lo"]) <= j11 <= float(r0["hi"])

    R = 2.6
    def phi(r):
        u = r / R
        out = np.zeros_like(u)
        m = u < 1.0 - 1e-14
        out[m] = np.where(u[m] < 1e-8, 0.5 * j11, j1(j11 * u[m]) / np.where(u[m] < 1e-8, 1.0, u[m]))
        return out

    # Enumerate D_4 sites in [-4, 4]^4
    g = np.arange(-4, 5)
    pts = np.stack(np.meshgrid(g, g, g, g, indexing="ij"), axis=-1).reshape(-1, 4)
    d4_sites = pts[(np.sum(pts, axis=1) & 1) == 0].astype(float)
    # Test 12 positive D_4 link midpoints
    mids = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                v = [0.0, 0.0, 0.0, 0.0]; v[i] = 0.5; v[j] = 0.5 * s
                mids.append(v)
    zvals = [float(np.sum(phi(np.linalg.norm(d4_sites - np.array(m)[None, :], axis=1)) ** 2)) for m in mids]
    assert max(zvals) - min(zvals) < 1e-13

    # 2) Independently check operator-square lower bound on random matrices B_0, dB
    rng = np.random.default_rng(152)
    B0 = rng.normal(size=(12, 8))
    dB = 0.08 * rng.normal(size=(12, 8))
    l0 = float(np.linalg.eigvalsh(B0.T @ B0)[0])
    sig = float(np.linalg.norm(dB, ord=2))
    l_pert = float(np.linalg.eigvalsh((B0 + dB).T @ (B0 + dB))[0])
    assert l_pert >= max(0.0, math.sqrt(l0) - sig) ** 2 - 1e-12


def test_polyakov_twist_bianchi_projection_on_z4_tori():
    def p00(L, alpha):
        ks = 2.0 * math.pi * np.arange(L) / L
        s = [(2.0 * np.sin(0.5 * (ks + alpha[m]))) ** 2 for m in range(4)]
        num = s[0][:, None, None, None] + s[1][None, :, None, None]
        den = num + s[2][None, None, :, None] + s[3][None, None, None, :]
        return float(np.mean(np.where(den > 1e-14, num / np.where(den > 1e-14, den, 1.0), 0.0)))

    for L in (2, 4, 6):
        assert abs(1.0 / p00(L, (0.0, 0.0, 0.0, 0.0)) - (2.0 * L ** 4) / (L ** 4 - 1.0)) < 1e-12
        assert abs(1.0 / p00(L, (math.pi / L,) * 4) - 2.0) < 1e-12
    assert abs(1.0 / p00(2, (math.pi / 2, math.pi / 2, 0.0, 0.0)) - 12.0 / 7.0) < 1e-12
    assert abs(1.0 / p00(2, (math.pi / 2, 0.0, 0.0, 0.0)) - 105.0 / 59.0) < 1e-12


def test_4d_ibp_tail_integrals_against_scipy_quad():
    # Independently check 4D p=0 and p=1 spherical tail integrals via numerical quadrature
    for R, mu in ((2.0, 1.0), (4.0, 1.0), (4.0, 0.5)):
        i0_num, _ = quad(lambda r: (r ** 3) * math.exp(-mu * r), R, math.inf)
        i1_num, _ = quad(lambda r: r * math.exp(-mu * r), R, math.inf)
        u = mu * R
        i0_ex = math.exp(-u) * (u ** 3 + 3 * u ** 2 + 6 * u + 6) / (mu ** 4)
        i1_ex = math.exp(-u) * (u + 1) / (mu ** 2)
        assert abs(i0_num - i0_ex) < 1e-11
        assert abs(i1_num - i1_ex) < 1e-11
        assert i1_ex < i0_ex / (R * R)


def test_certified_json_24_rows():
    data = json.loads((ROOT / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    tot = 0
    for k in ("table1", "table2", "table3"):
        assert len(data[k]) == 8
        for r in data[k]:
            assert mp.mpf(r["lo"]) <= mp.mpf(r["hi"])
            tot += 1
    assert tot == 24
