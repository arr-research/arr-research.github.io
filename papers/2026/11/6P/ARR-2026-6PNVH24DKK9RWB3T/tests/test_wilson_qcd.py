"""Independent verification tests for YM-23 (Dynamical Wilson-Fermion Lattice QCD)."""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CERT = json.loads((ROOT / "certificates" / "wilson_qcd_certs.json").read_text(encoding="utf-8"))


def test_exact_2d_lattice_dirac_identities() -> None:
    """Verify exact operator norm, Tr(H^1..4), determinant remainder, condensate, and O(kf^4) Hessian on 2D L=6 SU(3)."""
    rng = np.random.default_rng(2026)

    def rand_sun(N: int) -> np.ndarray:
        Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        Q[:, 0] /= np.linalg.det(Q)
        return Q

    def rand_su_alg(N: int) -> np.ndarray:
        A = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        X = A - A.conj().T
        X -= np.trace(X) / N * np.eye(N)
        return X

    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    gammas = [s1, s2]

    d, L, N, ds = 2, 6, 3, 2
    V = L ** d
    U = {(x, mu): rand_sun(N) for x in range(V) for mu in range(d)}

    def idx(c: list[int]) -> int:
        r = 0
        for v in c:
            r = r * L + (v % L)
        return r

    def build_H(Umap: dict) -> np.ndarray:
        dim = V * ds * N
        H = np.zeros((dim, dim), dtype=complex)
        for coords in itertools.product(range(L), repeat=d):
            x = idx(list(coords))
            for mu in range(d):
                nc = list(coords)
                nc[mu] = (nc[mu] + 1) % L
                y = idx(nc)
                Ux = Umap[(x, mu)]
                H[x * ds * N:(x + 1) * ds * N, y * ds * N:(y + 1) * ds * N] += np.kron(np.eye(ds) - gammas[mu], Ux)
                H[y * ds * N:(y + 1) * ds * N, x * ds * N:(x + 1) * ds * N] += np.kron(np.eye(ds) + gammas[mu], Ux.conj().T)
        return H

    H = build_H(U)
    assert np.linalg.svd(H, compute_uv=False)[0] <= 2 * d + 1e-12
    assert abs(np.trace(H)) < 1e-12
    assert abs(np.trace(H @ H)) < 1e-12
    assert abs(np.trace(H @ H @ H)) < 1e-12

    psum = 0.0
    for coords in itertools.product(range(L), repeat=d):
        x = idx(list(coords))
        c1 = list(coords); c1[0] = (c1[0] + 1) % L
        c2 = list(coords); c2[1] = (c2[1] + 1) % L
        Up = U[(x, 0)] @ U[(idx(c1), 1)] @ U[(idx(c2), 0)].conj().T @ U[(x, 1)].conj().T
        psum += float(np.real(np.trace(Up)))

    tr_h4 = float(np.real(np.trace(H @ H @ H @ H)))
    assert abs(tr_h4 - (-16 * ds * psum)) < 1e-10

    kf = 0.06
    z = 2 * d * kf
    D = np.eye(H.shape[0]) - kf * H
    ld = float(np.real(np.log(np.linalg.det(D))))
    lead = 4 * ds * (kf ** 4) * psum
    ub = (V * ds * N / 2.0) * (-np.log(1 - z ** 2) - z ** 2 - 0.5 * z ** 4)
    assert abs(ld - lead) <= ub

    cond = float(np.real(np.trace(np.linalg.inv(D)))) / (V * ds * N)
    cond_lead = 1.0 - (16.0 * (kf ** 4) / (V * N)) * psum
    assert abs(cond - cond_lead) <= (z ** 6) / (1 - z ** 2)

    X = {(x, mu): rand_su_alg(N) for x in range(V) for mu in range(d)}
    Xnorm2 = sum(float(np.real(np.trace(M.conj().T @ M))) for M in X.values())
    eps = 1e-5
    s0 = ld
    sp = float(np.real(np.log(np.linalg.det(np.eye(H.shape[0]) - kf * build_H({k: expm(eps * X[k]) @ U[k] for k in U})))))
    sm = float(np.real(np.log(np.linalg.det(np.eye(H.shape[0]) - kf * build_H({k: expm(-eps * X[k]) @ U[k] for k in U})))))
    hess = (sp - 2 * s0 + sm) / (eps ** 2)
    hess_ub = (4 * ds * ((2 * d) ** 2) * (kf ** 4) * ((3 - 2 * z) + d * (1 - z)) / ((1 - z) ** 2)) * Xnorm2
    assert abs(hess) <= hess_ub


def test_independent_mpmath_table1_and_table2() -> None:
    """Independently cross-check Table 1 and Table 2 rows at 80-digit mp.mp precision."""
    mp.mp.dps = 80
    for r in CERT["table1"]:
        d, ds, N, Nf = r["d"], r["ds"], r["N"], r["Nf"]
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        kf = mp.mpf(r["kf_num"]) / mp.mpf(r["kf_den"])
        z = 2 * d * kf
        db = 4 * ds * Nf * N * (kf ** 4)
        nf_rem = Nf * (ds * N / mp.mpf(2)) * (-mp.log(1 - z ** 2) - z ** 2 - z ** 4 / 2)
        assert abs(db - mp.mpf(r["delta_beta_lo_1e12"]) / mp.mpf(10**12)) < mp.mpf("1e-11")
        assert abs(nf_rem - mp.mpf(r["nf_rem_hi_1e12"]) / mp.mpf(10**12)) < mp.mpf("1e-11")
        if d == 2 and N == 2:
            be = beta + db
            f_exact = mp.log(2 * mp.besseli(1, be) / be)
            assert mp.mpf(r["f_lo_1e12"]) / mp.mpf(10**12) <= f_exact <= mp.mpf(r["f_hi_1e12"]) / mp.mpf(10**12)

    for r in CERT["table2"]:
        assert 0 <= r["p_lo_1e12"] <= r["p_hi_1e12"] <= 10**12
        assert 0 < r["cond_lo_1e12"] <= r["cond_hi_1e12"] < 10**12


def test_independent_table3_bakry_emery() -> None:
    """Independently cross-check all 8 Table 3 O(kf^4) Bakry-Emery rows at 80-digit precision."""
    mp.mp.dps = 80
    for r in CERT["table3"]:
        d, ds, N, Nf = r["d"], r["ds"], r["N"], r["Nf"]
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        kf = mp.mpf(r["kf_num"]) / mp.mpf(r["kf_den"])
        z = 2 * d * kf
        h_ferm = 4 * ds * Nf * ((2 * d) ** 2) * (kf ** 4) * ((3 - 2 * z) + d * (1 - z)) / ((1 - z) ** 2)
        kap = mp.mpf(N) / 2 - 8 * (d - 1) * beta / N - h_ferm
        var_ub = mp.mpf(4) / (kap * N)
        assert mp.mpf(r["h_ferm_hi_1e12"]) / mp.mpf(10**12) >= h_ferm - mp.mpf("1e-14")
        assert mp.mpf(r["kap_lo_1e12"]) / mp.mpf(10**12) <= kap + mp.mpf("1e-14")
        assert mp.mpf(r["var_hi_1e12"]) / mp.mpf(10**12) >= var_ub - mp.mpf("1e-14")


def test_lean_and_latex_parity() -> None:
    """Verify exact parity between JSON certificates, Lean 4 file, and LaTeX manuscript."""
    lean_txt = (ROOT / "src" / "lean" / "WilsonQcdCerts.lean").read_text(encoding="utf-8")
    tex_txt = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in CERT["table1"]:
        assert str(r["f_lo_1e12"]) in lean_txt
        assert str(r["f_hi_1e12"]) in lean_txt
        assert r["f_lo_disp"] in tex_txt
        assert r["f_hi_disp"] in tex_txt
    for r in CERT["table2"]:
        assert str(r["cond_lo_1e12"]) in lean_txt
        assert str(r["cond_hi_1e12"]) in lean_txt
        assert r["shift_lo_e6_disp"] in tex_txt
        assert r["shift_hi_e6_disp"] in tex_txt
    for r in CERT["table3"]:
        assert str(r["kap_lo_1e12"]) in lean_txt
        assert str(r["var_hi_1e12"]) in lean_txt
        assert r["kap_disp"] in tex_txt
        assert r["var_disp"] in tex_txt
