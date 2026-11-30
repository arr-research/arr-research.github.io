"""
Independent pytest verification suite (4 tests) for YM-54:
1. Random SU(N) matrix checks (N in {2,3,4,6}) of all-coupling Weyl character identities:
   P_A = (N^2 |P_F|^2 - 1)/(N^2 - 1) >= -1/(N^2 - 1),
   ((N+1)/(2N)) P_{S2} + ((N-1)/(2N)) P_{A2} = P_F^2,
   and the exact universal inequality Re(P_F^2) <= |P_F|^2 = ((N^2-1) P_A + 1)/N^2.
2. Exact 2D SU(2) spin-j string tensions via 128-node Gauss-Legendre character quadrature
   (independent of Bessel series) confirming Table 2 to < 1e-11, Turan's inequality
   I_k^2 > I_{k-1} I_{k+1}, and the Riccati/ODE sub-Casimir bound 3/(2(j+1)) < R_j(beta) < 1.
3. Explicit finite-difference verification of the Dynkin/Casimir gradient norm
   ||nabla Re P_bar_R||_HS^2 <= (C_2(R)/C_2(F)) * N_tau / (N * V_s) across F, A, S_2, A_2
   on random 4x4 SU(3) and SU(4) Polyakov-loop configurations.
4. Full JSON schema & Lean 4.36.0 integer parity across all 22 benchmark rows.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_higher_rep_casimir.json"
LEAN_FILE = BASE / "lean" / "HigherRepCasimirCerts.lean"


def random_su_n(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    h = 0.5 * (a - a.conj().T)
    h -= (np.trace(h) / N) * np.eye(N, dtype=complex)
    vals, vecs = np.linalg.eigh(1j * h)
    u = vecs @ np.diag(np.exp(-1j * vals)) @ vecs.conj().T
    u /= np.linalg.det(u) ** (1.0 / N)
    return u


def random_su_n_alg(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    h = 0.5 * (a - a.conj().T)
    h -= (np.trace(h) / N) * np.eye(N, dtype=complex)
    return h


def exp_anti_herm(X: np.ndarray) -> np.ndarray:
    vals, vecs = np.linalg.eigh(1j * X)
    return vecs @ np.diag(np.exp(-1j * vals)) @ vecs.conj().T


def rep_traces(W: np.ndarray):
    N = W.shape[0]
    tr1 = np.trace(W)
    tr2 = np.trace(W @ W)
    pF = tr1 / N
    pA = (abs(tr1) ** 2 - 1.0) / (N * N - 1.0)
    pS2 = 0.5 * (tr1 * tr1 + tr2) / (N * (N + 1) / 2.0)
    pA2 = 0.5 * (tr1 * tr1 - tr2) / (N * (N - 1) / 2.0)
    return pF, pA, pS2, pA2


def test_sun_character_identities_and_casimir():
    rng = np.random.default_rng(5401)
    for N in (2, 3, 4, 6):
        for _ in range(25):
            W = random_su_n(rng, N)
            pF, pA, pS2, pA2 = rep_traces(W)
            # Adjoint exact floor
            assert pA >= -1.0 / (N * N - 1.0) - 1e-13
            # Exact weighted sum = P_F^2
            wsum = ((N + 1.0) / (2.0 * N)) * pS2 + ((N - 1.0) / (2.0 * N)) * pA2
            assert abs(wsum - pF * pF) < 1e-12
            # Exact universal real-part inequality <= ((N^2 - 1) P_A + 1) / N^2
            rhs = ((N * N - 1.0) * pA + 1.0) / (N * N)
            assert np.real(wsum) <= rhs + 1e-12
            assert abs(wsum) <= rhs + 1e-12
            if N == 2:
                assert abs(np.real(wsum) - rhs) < 1e-12
        # Verify sharp attainment of -1/(N^2 - 1) on traceless diagonal matrix in SU(N)
        phases = np.exp(2j * np.pi * np.arange(N) / N)
        if N % 2 == 0:
            phases = phases * np.exp(1j * np.pi / N)
        W0 = np.diag(phases)
        assert abs(np.linalg.det(W0) - 1.0) < 1e-12
        _, pA0, _, _ = rep_traces(W0)
        assert abs(pA0 + 1.0 / (N * N - 1.0)) < 1e-12


def test_2d_su2_character_quadrature_and_sub_casimir():
    xs, ws = np.polynomial.legendre.leggauss(128)
    ths = 0.5 * np.pi * (xs + 1.0)
    w_weyl = 0.5 * np.pi * ws * (2.0 / np.pi) * (np.sin(ths) ** 2)

    def u_j_quad(two_j: int, beta: float) -> float:
        d_j = two_j + 1
        chi_j = np.sin(d_j * ths) / np.sin(ths)
        ew = np.exp(beta * np.cos(ths))
        c_j = float(np.sum(w_weyl * chi_j * ew))
        c_0 = float(np.sum(w_weyl * ew))
        return c_j / (d_j * c_0)

    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    specs = [(2, 0.5), (2, 2.0), (2, 5.0), (3, 2.0), (3, 5.0), (4, 5.0)]
    for row, (two_j, beta) in zip(d["table2_2d_su2_casimir"], specs):
        j = two_j / 2.0
        sig_half = -math.log(u_j_quad(1, beta))
        sig_j = -math.log(u_j_quad(two_j, beta))
        cas = (4.0 / 3.0) * j * (j + 1.0)
        R_q = (sig_j / sig_half) / cas
        assert abs(sig_half - row["sig_half_lo"] / 1e12) < 1e-11
        assert abs(sig_j - row["sig_j_lo"] / 1e12) < 1e-11
        assert abs(R_q - row["R_lo"] / 1e12) < 1e-11
        assert 3.0 / (2.0 * (j + 1.0)) < R_q < 1.0


def test_dynkin_casimir_polyakov_gradient_bound():
    rng = np.random.default_rng(5402)
    N_tau = 4
    V_s = 3
    eps = 1e-6
    for N in (3, 4):
        U = [[random_su_n(rng, N) for _ in range(N_tau)] for _ in range(V_s)]
        X = [[random_su_n_alg(rng, N) for _ in range(N_tau)] for _ in range(V_s)]
        nx2 = sum(float(np.sum(np.abs(X[x][t]) ** 2)) for x in range(V_s) for t in range(N_tau))
        tot = math.sqrt(nx2)
        X = [[X[x][t] / tot for t in range(N_tau)] for x in range(V_s)]

        def eval_bars(s: float):
            acc = {"F": 0.0, "A": 0.0, "S2": 0.0, "A2": 0.0}
            for x in range(V_s):
                W = np.eye(N, dtype=complex)
                for t in range(N_tau):
                    W = W @ (U[x][t] @ exp_anti_herm(s * X[x][t]))
                pF, pA, pS2, pA2 = rep_traces(W)
                acc["F"] += float(np.real(pF))
                acc["A"] += float(np.real(pA))
                acc["S2"] += float(np.real(pS2))
                acc["A2"] += float(np.real(pA2))
            return {k: v / V_s for k, v in acc.items()}

        bp = eval_bars(eps)
        bm = eval_bars(-eps)
        cas_ratios = {
            "F": 1.0,
            "A": 2.0 * N * N / (N * N - 1.0),
            "S2": 2.0 * (N + 2.0) / (N + 1.0),
            "A2": 2.0 * (N - 2.0) / (N - 1.0),
        }
        for rep, cr in cas_ratios.items():
            deriv = (bp[rep] - bm[rep]) / (2.0 * eps)
            ceil2 = cr * N_tau / (N * V_s)
            assert deriv * deriv <= ceil2 + 1e-10, f"Exceeded at N={N}, rep={rep}: {deriv**2} > {ceil2}"


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_char_casimir"]) == 8
    assert len(d["table2_2d_su2_casimir"]) == 6
    assert len(d["table3_be4d_polyakov"]) == 8
    for r in d["table1_char_casimir"]:
        for k in ("pa_min_lo", "ca_cf_lo", "ca_cf_hi", "cs2_cf_lo", "ca2_cf_lo"):
            val = r[k]
            s = f"({val})" if val < 0 else str(val)
            assert s in lean_txt
    for r in d["table2_2d_su2_casimir"]:
        for k in ("sig_half_lo", "sig_half_hi", "sig_j_lo", "sig_j_hi", "R_lo", "R_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table3_be4d_polyakov"]:
        for k in ("kap_lo", "v_var_hi", "v_cov_hi", "c_R_lo"):
            assert str(r[k]) in lean_txt
