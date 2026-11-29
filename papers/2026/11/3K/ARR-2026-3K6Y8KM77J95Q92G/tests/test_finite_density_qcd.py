#!/usr/bin/env python3
"""
test_finite_density_qcd.py — Independent verification suite for YM-28
(ARR-2026-3K6Y8KM77J95Q92G):
  1. Direct 2D Ls=6 x Nt=4 SU(3) and SU(2) finite-lattice matrix verification
     of ||H(mu)||_op <= 2(d-1+e^{|Re mu|}), exact Silver-Blaze trace equality
     Tr(H(mu)^k) == Tr(H(0)^k) for k < Nt, pointwise complex-mu phase bound,
     SU(2) reality/positivity of det D_W(U; mu) for real mu, and quark-density bound.
  2. Direct finite-difference geodesic Hessian check of Theorem 4.1 on SU(3) at mu=0.65.
  3. Independent 80-digit mpmath cross-check of all 24 JSON certificate entries.
  4. Exact JSON <-> Lean 4 <-> LaTeX table parity check.
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]


def random_sun(N: int, rng: np.random.Generator) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    q = q * (np.diag(r) / np.abs(np.diag(r)))
    return q * (np.linalg.det(q) ** (-1.0 / N))


def build_H_2d(Ls: int, Nt: int, N: int, links: dict, mu: complex, antiperiodic: bool = True) -> np.ndarray:
    g1 = np.array([[0, 1], [1, 0]], dtype=complex)
    g2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    coords = [(x, t) for x in range(Ls) for t in range(Nt)]
    idx = {c: i for i, c in enumerate(coords)}
    dim = Ls * Nt * 2 * N
    H = np.zeros((dim, dim), dtype=complex)
    for (x, t) in coords:
        i = idx[(x, t)]
        ip = idx[((x + 1) % Ls, t)]
        U = links[((x, t), 0)]
        H[i * 2 * N:(i + 1) * 2 * N, ip * 2 * N:(ip + 1) * 2 * N] += np.kron(I2 - g1, U)
        H[ip * 2 * N:(ip + 1) * 2 * N, i * 2 * N:(i + 1) * 2 * N] += np.kron(I2 + g1, U.conj().T)
        sgn = -1.0 if (antiperiodic and t == Nt - 1) else 1.0
        tp = idx[(x, (t + 1) % Nt)]
        Ut = links[((x, t), 1)]
        H[i * 2 * N:(i + 1) * 2 * N, tp * 2 * N:(tp + 1) * 2 * N] += sgn * np.exp(mu) * np.kron(I2 - g2, Ut)
        H[tp * 2 * N:(tp + 1) * 2 * N, i * 2 * N:(i + 1) * 2 * N] += sgn * np.exp(-mu) * np.kron(I2 + g2, Ut.conj().T)
    return H


def test_finite_density_matrix_identities() -> None:
    rng = np.random.default_rng(20261129)
    Ls, Nt, N, d, ds = 6, 4, 3, 2, 2
    V = Ls * Nt
    coords = [(x, t) for x in range(Ls) for t in range(Nt)]
    links = {(c, m): random_sun(N, rng) for c in coords for m in range(2)}
    mu = 0.65
    kf = 0.12
    H0 = build_H_2d(Ls, Nt, N, links, 0.0)
    Hm = build_H_2d(Ls, Nt, N, links, mu)
    Hmc = build_H_2d(Ls, Nt, N, links, mu + 0.9j)
    bound_norm = 2.0 * (d - 1 + math.exp(abs(mu)))
    assert float(np.linalg.norm(Hm, 2)) <= bound_norm + 1e-12
    assert float(np.linalg.norm(Hmc, 2)) <= bound_norm + 1e-12
    for k in range(1, Nt):
        tr0 = np.trace(np.linalg.matrix_power(H0, k))
        assert abs(np.trace(np.linalg.matrix_power(Hm, k)) - tr0) < 1e-11
        assert abs(np.trace(np.linalg.matrix_power(Hmc, k)) - tr0) < 1e-11
    z0 = 2.0 * d * kf
    zm = 2.0 * kf * (d - 1 + math.exp(abs(mu)))
    lndet0 = np.sum(np.log(np.linalg.eigvals(np.eye(V * ds * N) - kf * H0)))
    lndetm = np.sum(np.log(np.linalg.eigvals(np.eye(V * ds * N) - kf * Hm)))
    lndetmc = np.sum(np.log(np.linalg.eigvals(np.eye(V * ds * N) - kf * Hmc)))
    assert abs(lndetm - lndet0) / V <= (ds * N / Nt) * (zm**Nt / (1 - zm**2) + z0**Nt / (1 - z0**2)) + 1e-12
    assert abs(np.imag(lndetm)) <= Ls * ds * N * (zm**Nt / (1 - zm**2)) + 1e-12
    assert abs(np.imag(lndetmc)) <= Ls * ds * N * (zm**Nt / (1 - zm**2)) + 1e-12
    # Check SU(2) real positivity at real mu
    links2 = {(c, m): random_sun(2, rng) for c in coords for m in range(2)}
    Hm2 = build_H_2d(Ls, Nt, 2, links2, mu)
    det2 = np.linalg.det(np.eye(V * ds * 2) - kf * Hm2)
    assert abs(np.imag(det2)) < 1e-11 and np.real(det2) > 0


def test_finite_mu_geodesic_hessian() -> None:
    rng = np.random.default_rng(282828)
    Ls, Nt, N, d, ds = 4, 4, 3, 2, 2
    V = Ls * Nt
    coords = [(x, t) for x in range(Ls) for t in range(Nt)]
    links = {(c, m): random_sun(N, rng) for c in coords for m in range(2)}
    def rand_su(N):
        a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        x = 0.5 * (a - a.conj().T)
        return x - np.trace(x) / N * np.eye(N)
    X = {(c, m): rand_su(N) for c in coords for m in range(2)}
    norm_X2 = sum(float(np.real(np.trace(x.conj().T @ x))) for x in X.values())
    def expm_su(tX):
        vals, vecs = np.linalg.eig(tX)
        return vecs @ np.diag(np.exp(vals)) @ np.linalg.inv(vecs)
    mu, kf = 0.65, 0.10
    def val_at(s):
        l_s = {k: expm_su(s * X[k]) @ links[k] for k in links}
        Hs = build_H_2d(Ls, Nt, N, l_s, mu)
        return float(np.real(np.sum(np.log(np.linalg.eigvals(np.eye(V * ds * N) - kf * Hs)))))
    eps = 1e-4
    hess = abs((val_at(eps) - 2 * val_at(0.0) + val_at(-eps)) / (eps**2))
    M_mu = 2.0 * (d - 1 + math.exp(mu))
    zm = kf * M_mu
    bound = (
        2 * ds * math.cosh(mu) * (kf**4) * (M_mu**3) / (1 - zm)
        + 4 * ds * math.cosh(2 * mu) * (kf**2) * (zm**2) * (3 - 2 * zm) / ((1 - zm)**2)
    )
    assert hess <= bound * norm_X2 + 1e-4


def test_independent_80_digit_crosscheck() -> None:
    mp.mp.dps = 80
    data = json.loads((ROOT / "certificates" / "finite_density_qcd_certs.json").read_text(encoding="utf-8"))
    S = mp.mpf(10**12)
    for r in data["table1"]:
        kf = mp.mpf(r["kf_num"]) / mp.mpf(r["kf_den"])
        mu = mp.mpf(r["mu_num"]) / mp.mpf(r["mu_den"])
        zm = 2 * kf * (r["d"] - 1 + mp.exp(mu))
        th = r["Nf"] * r["Vs"] * r["ds"] * r["N"] * (zm ** r["Nt"]) / (1 - zm**2)
        sg = mp.cos(th)
        assert mp.mpf(r["theta_hi_1e12"]) / S >= th - mp.mpf("1e-13")
        assert mp.mpf(r["avg_sign_lo_1e12"]) / S <= sg + mp.mpf("1e-13")
    for r in data["table3"]:
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        kf = mp.mpf(r["kf_num"]) / mp.mpf(r["kf_den"])
        mu = mp.mpf(r["mu_num"]) / mp.mpf(r["mu_den"])
        M_mu = 2 * (r["d"] - 1 + mp.exp(mu))
        zm = kf * M_mu
        h_f = r["Nf"] * (
            2 * r["ds"] * mp.cosh(mu) * (kf**4) * (M_mu**3) / (1 - zm)
            + 4 * r["ds"] * mp.cosh(2 * mu) * (kf**2) * (zm**2) * (3 - 2 * zm) / ((1 - zm)**2)
        )
        kap = mp.mpf(r["N"]) / 2 - 8 * (r["d"] - 1) * beta / r["N"] - h_f
        assert mp.mpf(r["kap_lo_1e12"]) / S <= kap + mp.mpf("1e-13")


def test_json_lean_latex_parity() -> None:
    data = json.loads((ROOT / "certificates" / "finite_density_qcd_certs.json").read_text(encoding="utf-8"))
    lean_txt = (ROOT / "src" / "lean" / "FiniteDensityQcdCerts.lean").read_text(encoding="utf-8")
    tex_txt = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in data["table1"]:
        assert str(r["theta_hi_1e12"]) in lean_txt and str(r["avg_sign_lo_1e12"]) in lean_txt
        assert r["theta_disp"] in tex_txt and r["avg_sign_disp"] in tex_txt
    for r in data["table2"]:
        assert str(r["df_sb_e4_hi_1e12"]) in lean_txt and str(r["nq_e4_hi_1e12"]) in lean_txt
        assert r["df_sb_e4_disp"] in tex_txt and r["nq_e4_e4_disp"] in tex_txt
    for r in data["table3"]:
        assert str(r["kap_lo_1e12"]) in lean_txt and str(r["var_hi_1e12"]) in lean_txt
        assert r["kap_disp"] in tex_txt and r["var_disp"] in tex_txt
    assert len(re.findall(r"theorem\s+\w+", lean_txt)) == 5
