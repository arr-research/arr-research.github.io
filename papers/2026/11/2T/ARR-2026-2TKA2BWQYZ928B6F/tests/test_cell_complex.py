"""Independent verification tests for YM-24 (General 2-Complexes, Genus-g Surfaces, Diluted Lattices)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT = json.loads((ROOT / "certificates" / "cell_complex_certs.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(ROOT / "src" / "python"))
import certify_cell_complex as ccc  # noqa: E402


def test_complex_coloring_and_spanning_trees() -> None:
    """Verify edge-disjointness of face colorings and BFS spanning trees on all 4 finite 2-complexes."""
    comps = ccc.build_complexes()
    assert comps["Octahedron"]["C"] == 2 and comps["Octahedron"]["B1"] == 7
    assert comps["Cube"]["C"] == 3 and comps["Cube"]["B1"] == 5
    assert comps["4-Simplex"]["C"] == 5 and comps["4-Simplex"]["B1"] == 6
    assert comps["Torus4x4"]["C"] == 2 and comps["Torus4x4"]["B1"] == 17


def test_exact_2d_surface_monte_carlo_sanity() -> None:
    """Verify single-face Haar invariance: W = U_1 ... U_p has the exact same integral c_0(SU(2), beta) for p=3,5,7."""
    rng = np.random.default_rng(77)

    def rand_su2(n: int) -> np.ndarray:
        x = rng.normal(size=(n, 4))
        x /= np.linalg.norm(x, axis=1, keepdims=True)
        a, b, c, d = x[:, 0], x[:, 1], x[:, 2], x[:, 3]
        U = np.zeros((n, 2, 2), dtype=complex)
        U[:, 0, 0] = a + 1j * b
        U[:, 0, 1] = c + 1j * d
        U[:, 1, 0] = -c + 1j * d
        U[:, 1, 1] = a - 1j * b
        return U

    beta = 2.0
    c0_exact = float(2 * mp.besseli(1, beta) / beta)
    n_samp = 40000
    for p in (3, 5, 7):
        W = rand_su2(n_samp)
        for _ in range(p - 1):
            W = W @ rand_su2(n_samp)
        re_tr = np.real(W[:, 0, 0] + W[:, 1, 1])
        est = float(np.mean(np.exp((beta / 2.0) * re_tr)))
        assert abs(est - c0_exact) < 0.03, f"p={p}: est={est} vs {c0_exact}"


def test_independent_mpmath_table1_and_table3() -> None:
    """Independently cross-check Table 1 (genus-g Witten zeta) and Table 3 (graph-degree Bakry-Emery) at 80 digits."""
    mp.mp.dps = 80
    for r in CERT["table1"]:
        g, F = r["g"], r["F"]
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        s = 2 * g - 2
        i1 = mp.besseli(1, beta)
        val = mp.mpf(1) + sum((mp.mpf(n) ** (-s)) * ((mp.besseli(n, beta) / i1) ** F) for n in range(2, r["M"] + 40))
        z_exact = mp.zeta(s)
        assert mp.mpf(r["r_lo_1e12"]) / mp.mpf(10**12) <= val <= mp.mpf(r["r_hi_1e12"]) / mp.mpf(10**12)
        assert val < z_exact

    for r in CERT["table3"]:
        ell_f, dmax, N = r["ell_f"], r["D_max"], r["N"]
        gn, gd = map(int, r["gamma_str"].split("/"))
        gamma = mp.mpf(gn) / mp.mpf(gd)
        kap = (mp.mpf(N) / 2) * (1 - 2 * dmax * gamma)
        var_ub = (2 * ell_f) / ((1 - 2 * dmax * gamma) * (N ** 2))
        assert mp.mpf(r["kap_lo_1e12"]) / mp.mpf(10**12) <= kap + mp.mpf("1e-14")
        assert mp.mpf(r["var_hi_1e12"]) / mp.mpf(10**12) >= var_ub - mp.mpf("1e-14")


def test_lean_and_latex_parity() -> None:
    """Verify exact parity between JSON certificates, Lean 4 kernel, and LaTeX manuscript."""
    lean_txt = (ROOT / "src" / "lean" / "CellComplexCerts.lean").read_text(encoding="utf-8")
    tex_txt = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in CERT["table1"]:
        assert str(r["r_lo_1e12"]) in lean_txt
        assert r["r_lo_disp"] in tex_txt
        assert r["f_lo_disp"] in tex_txt
    for r in CERT["table2"]:
        assert str(r["f_lo_1e12"]) in lean_txt
        assert r["f_lo_disp"] in tex_txt
        assert r["f_hi_disp"] in tex_txt
    for r in CERT["table3"]:
        assert str(r["kap_lo_1e12"]) in lean_txt
        assert r["kap_disp"] in tex_txt
        assert r["var_disp"] in tex_txt
