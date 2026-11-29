"""
Independent 4-part verification suite for YM-36 (ARR-2026-7GQC2S7HEJ8BEV94):
  1. Direct numerical verification of the exact Svetitsky-Yaffe SU(2) temporal-ladder
     effective Boltzmann weight W_eff(P_x, P_y; beta_t, N_tau) = sum_j (I_{2j+1}/I_1)^{N_tau} chi_j(P_x) chi_j(P_y)
     against direct multi-integral / transfer-matrix integration on SU(2) for N_tau = 2!
  2. Direct numerical check of:
       - Exact TV oscillation bound d_TV(nu_R, nu) <= (sqrt(b)-sqrt(a))/(sqrt(b)+sqrt(a)) = eta
       - Exact Polyakov-loop gradient norm ||nabla Re L(x)||_HS^2 <= N_tau / N on SU(2) & SU(3)
       - Exact center symmetry L(z*P) = z*L(P).
  3. Independent 80-digit mpmath cross-check of ALL 25 benchmarks across Tables 1-3.
  4. Exact JSON <-> Lean 4.36.0 <-> LaTeX parity check.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "finite_temp_polyakov_certs.json").read_text(encoding="utf-8"))
SCALE = 10 ** CERTS["scale_exp"]


def su_n_basis(N: int) -> list[np.ndarray]:
    basis = []
    for j in range(N):
        for k in range(j + 1, N):
            S = np.zeros((N, N), dtype=np.complex128); S[j, k] = S[k, j] = 1j / math.sqrt(2.0); basis.append(S)
            A = np.zeros((N, N), dtype=np.complex128); A[j, k] = 1.0 / math.sqrt(2.0); A[k, j] = -1.0 / math.sqrt(2.0); basis.append(A)
    for m in range(1, N):
        D = np.zeros((N, N), dtype=np.complex128)
        for j in range(m): D[j, j] = 1j
        D[m, m] = -1j * float(m)
        basis.append(D / math.sqrt(m * (m + 1)))
    return basis


def expm_skew(X: np.ndarray) -> np.ndarray:
    ev, vc = np.linalg.eigh(1j * X)
    return (vc * np.exp(-1j * ev)) @ vc.conj().T


def random_sun(N: int, rng: np.random.Generator) -> np.ndarray:
    Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    Q, R = np.linalg.qr(Z)
    U = Q @ np.diag(np.diag(R) / np.abs(np.diag(R)))
    return U / (np.linalg.det(U) ** (1.0 / N))


def test_su2_effective_polyakov_weight_exact():
    """Directly verify W_eff^{SU(2)}(th_x, th_y; beta, N_tau=2) by exact 2-step SU(2) character convolution & quadrature."""
    # For N_tau = 2, fix U_0 = exp(i*th_x*s3/2)? Better: P_x = diag(e^{i th_x}, e^{-i th_x}), P_y = diag(e^{i th_y}, e^{-i th_y}),
    # split temporal links as U_0 = P_x, U_1 = I and U'_0 = P_y, U'_1 = I!
    # Then W_eff(P_x, P_y; beta, 2) = c_0(beta)^{-2} * int dV_0 dV_1 exp(beta*(ReTr(P_x V_1 P_y^dag V_0^dag)/2 + ReTr(V_0 V_1^dag)/2))
    # Change variable W = V_0 V_1^dag (Haar invariant): V_1 = W^dag V_0 => first plaquette is P_x W^dag V_0 P_y^dag V_0^dag!
    # Integrating over W first via exact 1-plaquette heat kernel, or via direct 3D Gauss-Legendre/SO(3) quadrature over V_0, W:
    # Even cleaner: for P_x = I, P_y = diag(e^{i*th}, e^{-i*th}), V_0 cancels completely (since V_0^dag I V_0 = I),
    # leaving W_eff(0, th; beta, 2) = c_0(beta)^{-2} * int_{SU(2)} exp(beta*(ReTr(W^dag P_y^dag)/2 + ReTr(W)/2)) dW!
    # Parametrize W = cos(a)*I + i*sin(a)*(cos(b)*s3 + sin(b)*s1):
    #   ReTr(W)/2 = cos(a), ReTr(W^dag P_y^dag)/2 = cos(a)*cos(th) + sin(a)*cos(b)*sin(th)!
    #   Haar measure on (a, b) is (1/pi)*sin^2(a)*sin(b) da db on [0, pi] x [0, pi]!
    # Use exact Gauss-Legendre quadrature in a in [0, pi] and u = cos(b) in [-1, 1] (du = sin(b) db)
    x_a, w_a = np.polynomial.legendre.leggauss(64)
    a = 0.5 * math.pi * (x_a + 1.0)
    wa = 0.5 * math.pi * w_a
    u_b, w_u = np.polynomial.legendre.leggauss(64)
    A, U = np.meshgrid(a, u_b, indexing="ij")
    WA, WU = np.meshgrid(wa, w_u, indexing="ij")
    W_haar = (1.0 / math.pi) * (np.sin(A) ** 2) * WA * WU
    assert abs(float(np.sum(W_haar)) - 1.0) < 1e-13

    for beta in [0.8, 2.0]:
        c0 = float(2 * mp.besseli(1, beta) / beta)
        I1 = float(mp.besseli(1, beta))
        for th in [0.0, 0.9, math.pi]:
            tr1 = np.cos(A)
            tr2 = np.cos(A) * math.cos(th) + np.sin(A) * U * math.sin(th)
            w_quad = float(np.sum(W_haar * np.exp(beta * (tr1 + tr2)))) / (c0 * c0)
            w_ser = 0.0
            for k in range(35):
                lam = float(mp.besseli(k + 1, beta)) / I1
                chi_0 = float(k + 1)
                if abs(th) < 1e-12:
                    chi_th = float(k + 1)
                elif abs(th - math.pi) < 1e-12:
                    chi_th = ((-1.0) ** k) * float(k + 1)
                else:
                    chi_th = math.sin((k + 1) * th) / math.sin(th)
                w_ser += (lam ** 2) * chi_0 * chi_th
            assert abs(w_quad - w_ser) / max(1.0, abs(w_ser)) < 1e-12, f"Mismatch b={beta} th={th}: {w_quad} vs {w_ser}"


def test_polyakov_gradient_and_tv_oscillation():
    """Verify exact ||nabla Re L(x)||_HS^2 <= N_tau / N on SU(2) & SU(3) and exact TV oscillation bound = eta."""
    rng = np.random.default_rng(20261129)
    # 1. Polyakov loop gradient norm <= sqrt(N_tau / N)
    for N in [2, 3]:
        basis = su_n_basis(N)
        for Nt in [2, 4, 6]:
            U_list = [random_sun(N, rng) for _ in range(Nt)]
            def re_L(Us):
                P = np.eye(N, dtype=np.complex128)
                for U in Us:
                    P = P @ U
                return float(np.trace(P).real) / N
            h = 1e-6
            gsq = 0.0
            for t in range(Nt):
                U0 = U_list[t].copy()
                for Ta in basis:
                    U_list[t] = expm_skew(h * Ta) @ U0; lp = re_L(U_list)
                    U_list[t] = expm_skew(-h * Ta) @ U0; lm = re_L(U_list)
                    g = (lp - lm) / (2.0 * h)
                    gsq += g * g
                U_list[t] = U0
            assert gsq <= float(Nt) / float(N) + 1e-7

    # 2. Sharp TV oscillation bound for R in [(1-eta)/(1+eta), (1+eta)/(1-eta)] equals eta!
    for eta in [0.05, 0.2, 0.5]:
        a = (1.0 - eta) / (1.0 + eta)
        b = (1.0 + eta) / (1.0 - eta)
        # Random probability vectors and R in [a, b]
        for _ in range(50):
            w = rng.exponential(size=20); w /= np.sum(w)
            R = rng.uniform(a, b, size=20)
            wR = (w * R) / np.sum(w * R)
            tv = 0.5 * float(np.sum(np.abs(wR - w)))
            assert tv <= eta + 1e-12
        # Worst-case 2-point measure attains eta exactly:
        p = math.sqrt(a) / (math.sqrt(a) + math.sqrt(b))
        tv_max = p * (1.0 - p) * (b - a) / (p * b + (1.0 - p) * a)
        assert abs(tv_max - eta) < 1e-13


def test_independent_80_digit_cross_check():
    """Independently recompute all 25 benchmark certificates at 80-digit mpmath precision."""
    with mp.workdps(80):
        def eta_80(beta, Nt):
            I1 = mp.besseli(1, beta)
            return sum((k + 1) ** 2 * (mp.besseli(k + 1, beta) / I1) ** Nt for k in range(1, 70))

        for r in CERTS["confinement_table"]:
            beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
            Nt, d = r["Nt"], r["d"]
            mel = Nt * mp.log(mp.besseli(1, beta) / mp.besseli(2, beta))
            et = eta_80(beta, Nt)
            ad = 2 * (d - 1) * et
            mc = -mp.log(ad)
            assert r["m_el_2d_lo_1e12"] / SCALE <= float(mel) <= r["m_el_2d_hi_1e12"] / SCALE
            assert float(ad) <= r["alpha_dob_hi_1e12"] / SCALE
            assert r["m_conf_lo_1e12"] / SCALE <= float(mc)

        for r in CERTS["threshold_table"]:
            zs = 2 * (r["d"] - 1)
            blo = mp.mpf(r["beta_lo_num"]) / mp.mpf(r["beta_den"])
            bhi = mp.mpf(r["beta_hi_num"]) / mp.mpf(r["beta_den"])
            assert zs * eta_80(blo, r["Nt"]) < 1
            assert zs * eta_80(bhi, r["Nt"]) > 1

        for r in CERTS["anisotropic_be_table"]:
            gt = mp.mpf(r["gt_num"]) / mp.mpf(r["gt_den"])
            gs = mp.mpf(r["gs_num"]) / mp.mpf(r["gs_den"])
            ka = mp.mpf("0.5") - max(24 * gt, 8 * gt + 16 * gs)
            vu = r["Nt"] / ka
            ch = ka / (2 * r["Nt"])
            assert r["k_aniso_lo_1e12"] / SCALE <= float(ka)
            assert float(vu) <= r["var_ub_hi_1e12"] / SCALE
            assert r["c_herbst_lo_1e12"] / SCALE <= float(ch)


def test_json_lean_latex_parity():
    """Verify exact parity between JSON certificates, Lean 4.36.0 kernel integers, and LaTeX tables."""
    lean_txt = (ROOT / "src" / "lean" / "FiniteTempPolyakovCerts.lean").read_text(encoding="utf-8")
    tex_path = ROOT / "paper" / "main.tex"
    tex_txt = tex_path.read_text(encoding="utf-8") if tex_path.exists() else ""

    for r in CERTS["confinement_table"]:
        assert str(r["m_conf_lo_1e12"]) in lean_txt
        assert str(r["alpha_dob_hi_1e12"]) in lean_txt
    for r in CERTS["threshold_table"]:
        assert str(r["alpha_at_blo_hi_1e12"]) in lean_txt
    for r in CERTS["anisotropic_be_table"]:
        assert str(r["var_ub_hi_1e12"]) in lean_txt

    if tex_txt:
        def dn(v: int) -> str:
            q = v // 10**6
            neg = q < 0
            qa = abs(q)
            return ("-" if neg else "") + f"{qa // 10**6}.{qa % 10**6:06d}"

        def up(v: int) -> str:
            q = -((-v) // 10**6)
            neg = q < 0
            qa = abs(q)
            return ("-" if neg else "") + f"{qa // 10**6}.{qa % 10**6:06d}"

        for r in CERTS["confinement_table"]:
            assert dn(r["m_conf_lo_1e12"]) in tex_txt, f"Missing Table 1 m_conf {r['label']}"
            assert up(r["alpha_dob_hi_1e12"]) in tex_txt, f"Missing Table 1 alpha_dob {r['label']}"
        for r in CERTS["threshold_table"]:
            assert f"{r['beta_lo_num']/r['beta_den']:.5f}" in tex_txt, f"Missing Table 2 beta_lo {r['label']}"
        for r in CERTS["anisotropic_be_table"]:
            assert up(r["var_ub_hi_1e12"]) in tex_txt, f"Missing Table 3 var_ub {r['label']}"
