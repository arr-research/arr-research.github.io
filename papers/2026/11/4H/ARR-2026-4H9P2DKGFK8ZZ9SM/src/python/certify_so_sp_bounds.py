#!/usr/bin/env python3
"""
certify_so_sp_bounds.py — 140-digit zero-quadrature interval-arithmetic certifier
for YM-27 (ARR-2026-4H9P2DKGFK8ZZ9SM):
  Exact All-Coupling SO(N) and Sp(n) Lattice Yang-Mills Theory: Center-Symmetry
  Confinement-vs-Breaking Dichotomy, Exact Andreief Free-Energy Enclosures, and
  Bakry-Emery Negative-Dimension Duality in Large-N Factorization.

Zero black-box special functions, zero numerical quadrature, zero 64-bit IEEE-754
intermediate rounding in any certified bound. Direct mp.floor / mp.ceil outward
integers at scale 10^12 for zero-axiom Lean 4.36.0 verification.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140
SCALE = 10**12
SCALE_MP = mp.mpf(SCALE)


# ---------------------------------------------------------------------------
# Pure zero-quadrature 140-digit interval primitives
# ---------------------------------------------------------------------------

def iv_exp(x: mp.iv.mpf) -> mp.iv.mpf:
    return mp.iv.exp(x)


def iv_ln(x: mp.iv.mpf) -> mp.iv.mpf:
    if mp.mpf(x.a) <= 0:
        raise ValueError(f"iv_ln domain error: [{x.a}, {x.b}]")
    return mp.iv.log(x)


def iv_tanh(x: mp.iv.mpf) -> mp.iv.mpf:
    ep = iv_exp(x)
    em = iv_exp(-x)
    return (ep - em) / (ep + em)


def iv_bessel_i(nu: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Exact Maclaurin series + geometric tail enclosure for I_nu(x), nu >= 0, x >= 0."""
    n = abs(nu)
    if mp.mpf(x.b) == 0:
        return mp.iv.mpf(1) if n == 0 else mp.iv.mpf(0)
    hx = x / mp.iv.mpf(2)
    hx2 = hx * hx
    fact_n = mp.mpf(1)
    for k in range(2, n + 1):
        fact_n *= k
    term = (hx ** n) / mp.iv.mpf(fact_n)
    total = term
    x_hi = mp.mpf(x.b)
    k = 0
    while True:
        k += 1
        term = term * hx2 / mp.iv.mpf(k * (k + n))
        total = total + term
        ratio = (x_hi * x_hi) / (mp.mpf(4) * mp.mpf((k + 1) * (k + 1 + n)))
        if ratio < mp.mpf("0.5") and mp.mpf(term.b) < mp.mpf("1e-132"):
            tail = mp.mpf(term.b) * ratio / (mp.mpf(1) - ratio)
            return mp.iv.mpf([mp.mpf(total.a), mp.mpf(total.b) + tail])


def iv_det(mat: list[list[mp.iv.mpf]]) -> mp.iv.mpf:
    """Exact Leibniz/Laplace determinant for small m <= 4 in mpmath.iv."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a, b, c = mat[0]
        d, e, f = mat[1]
        g, h, i = mat[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if n == 4:
        acc = mp.iv.mpf(0)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            s = mat[0][col] * iv_det(sub)
            acc = acc + s if col % 2 == 0 else acc - s
        return acc
    raise ValueError(f"Unsupported determinant size {n}")


def iv_c0_u1_classical(family: str, rank: int, alpha: mp.iv.mpf, need_u1: bool = True) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """
    Exact finite Andreief Toeplitz-Hankel Bessel determinants (ZERO q-sum, ZERO truncation!):
      - family == "SO_odd"  (SO(2m+1), rank=m, N=2m+1, x = 2*alpha/N):
          c_0 = exp(alpha/N) * det[I_{|j-k|}(x) - I_{j+k-1}(x)]_{j,k=1..m}
      - family == "SO_even" (SO(2m),   rank=m, N=2m,   x = alpha/m):
          c_0 = det[eps_j * (I_{|j-k|}(x) + I_{j+k-2}(x))]_{j,k=1..m}, eps_1=1/2, eps_{j>=2}=1
      - family == "Sp"      (Sp(n),    rank=n, N=2n,   x = alpha/n):
          c_0 = det[I_{|j-k|}(x) - I_{j+k}(x)]_{j,k=1..n}
    Returns (c_0, u_1 = d/d(alpha) ln c_0).
    """
    if mp.mpf(alpha.b) == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)

    if family == "SO_odd":
        N = 2 * rank + 1
        x = mp.iv.mpf(2) * alpha / mp.iv.mpf(N)
        dx_da = mp.iv.mpf(2) / mp.iv.mpf(N)
        max_nu = 2 * rank + 2
        I_tbl = [iv_bessel_i(nu, x) for nu in range(max_nu + 1)]
        def gI(nu: int) -> mp.iv.mpf:
            return I_tbl[abs(nu)]
        def dI(nu: int) -> mp.iv.mpf:
            return (gI(nu - 1) + gI(nu + 1)) / mp.iv.mpf(2)

        M = [[gI(j - k) - gI(j + k - 1) for k in range(1, rank + 1)] for j in range(1, rank + 1)]
        det_val = iv_det(M)
        pref = iv_exp(alpha / mp.iv.mpf(N))
        c0 = pref * det_val
        if not need_u1:
            return c0, mp.iv.mpf(0)
        ddet_dx = mp.iv.mpf(0)
        for row in range(rank):
            Md = [
                [
                    (dI(j - k) - dI(j + k - 1)) if (j - 1) == row else M[j - 1][k - 1]
                    for k in range(1, rank + 1)
                ]
                for j in range(1, rank + 1)
            ]
            ddet_dx = ddet_dx + iv_det(Md)
        u1 = mp.iv.mpf(1) / mp.iv.mpf(N) + dx_da * (ddet_dx / det_val)
        return c0, u1

    elif family == "SO_even":
        x = alpha / mp.iv.mpf(rank)
        dx_da = mp.iv.mpf(1) / mp.iv.mpf(rank)
        max_nu = 2 * rank + 2
        I_tbl = [iv_bessel_i(nu, x) for nu in range(max_nu + 1)]
        def gI(nu: int) -> mp.iv.mpf:
            return I_tbl[abs(nu)]
        def dI(nu: int) -> mp.iv.mpf:
            return (gI(nu - 1) + gI(nu + 1)) / mp.iv.mpf(2)
        def eps(j: int) -> mp.iv.mpf:
            return mp.iv.mpf(1) / mp.iv.mpf(2) if j == 1 else mp.iv.mpf(1)

        M = [[eps(j) * (gI(j - k) + gI(j + k - 2)) for k in range(1, rank + 1)] for j in range(1, rank + 1)]
        c0 = iv_det(M)
        if not need_u1:
            return c0, mp.iv.mpf(0)
        ddet_dx = mp.iv.mpf(0)
        for row in range(rank):
            Md = [
                [
                    eps(j) * (dI(j - k) + dI(j + k - 2)) if (j - 1) == row else M[j - 1][k - 1]
                    for k in range(1, rank + 1)
                ]
                for j in range(1, rank + 1)
            ]
            ddet_dx = ddet_dx + iv_det(Md)
        u1 = dx_da * (ddet_dx / c0)
        return c0, u1

    elif family == "Sp":
        x = alpha / mp.iv.mpf(rank)
        dx_da = mp.iv.mpf(1) / mp.iv.mpf(rank)
        max_nu = 2 * rank + 2
        I_tbl = [iv_bessel_i(nu, x) for nu in range(max_nu + 1)]
        def gI(nu: int) -> mp.iv.mpf:
            return I_tbl[abs(nu)]
        def dI(nu: int) -> mp.iv.mpf:
            return (gI(nu - 1) + gI(nu + 1)) / mp.iv.mpf(2)

        M = [[gI(j - k) - gI(j + k) for k in range(1, rank + 1)] for j in range(1, rank + 1)]
        c0 = iv_det(M)
        if not need_u1:
            return c0, mp.iv.mpf(0)
        ddet_dx = mp.iv.mpf(0)
        for row in range(rank):
            Md = [
                [
                    (dI(j - k) - dI(j + k)) if (j - 1) == row else M[j - 1][k - 1]
                    for k in range(1, rank + 1)
                ]
                for j in range(1, rank + 1)
            ]
            ddet_dx = ddet_dx + iv_det(Md)
        u1 = dx_da * (ddet_dx / c0)
        return c0, u1

    raise ValueError(f"Unknown family {family}")


def classical_fe_enclosure(d: int, family: str, rank: int, beta: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.mpf]:
    """
    Exact all-coupling thermodynamic-limit per-site free-energy enclosure:
      - d = 2: exact ln c_0(G, beta)
      - d >= 3:
          f_hi = (d - 1) ln c_0(G, (d/2) beta)
          f_lo = sup_{alpha >= 0} { (d-1) beta u1^2 + binom(d-1, 2) beta u1^4 + (d-1)(ln c_0(alpha) - alpha u1) }
    """
    if d == 2:
        c0, _ = iv_c0_u1_classical(family, rank, beta, need_u1=False)
        val = iv_ln(c0)
        return val, val, mp.mpf(beta.mid)

    c0_ub, _ = iv_c0_u1_classical(family, rank, mp.iv.mpf(d) / mp.iv.mpf(2) * beta, need_u1=False)
    f_hi = mp.iv.mpf(d - 1) * iv_ln(c0_ub)

    # Fast 64-bit heuristic ONLY to pick a clean rational witness alpha_exact
    import numpy as np
    from scipy.special import ive

    b_mid = float(mp.mpf(beta.mid))
    comb = (d - 1) * (d - 2) // 2

    def eval_gb_float(af: float) -> float:
        if af <= 0.0:
            return 0.0
        if family == "SO_odd":
            N = 2 * rank + 1
            xf = 2.0 * af / N
            dx_da = 2.0 / N
            ks = np.arange(0, 2 * rank + 3)
            iv_s = ive(ks, xf)
            gI = lambda nu: float(iv_s[abs(nu)])
            dI = lambda nu: 0.5 * (gI(nu - 1) + gI(nu + 1))
            M = np.array([[gI(j - k) - gI(j + k - 1) for k in range(1, rank + 1)] for j in range(1, rank + 1)])
            det_s = float(np.linalg.det(M))
            if det_s <= 0:
                return -1e99
            ddet = sum(float(np.linalg.det(np.array([
                [dI(j - k) - dI(j + k - 1) if (j - 1) == r else M[j - 1, k - 1] for k in range(1, rank + 1)]
                for j in range(1, rank + 1)
            ]))) for r in range(rank))
            lnc0 = af / N + rank * xf + math.log(det_s)
            u1 = 1.0 / N + dx_da * (ddet / det_s)
        elif family == "SO_even":
            xf = af / rank
            dx_da = 1.0 / rank
            ks = np.arange(0, 2 * rank + 3)
            iv_s = ive(ks, xf)
            gI = lambda nu: float(iv_s[abs(nu)])
            dI = lambda nu: 0.5 * (gI(nu - 1) + gI(nu + 1))
            eps = lambda j: 0.5 if j == 1 else 1.0
            M = np.array([[eps(j) * (gI(j - k) + gI(j + k - 2)) for k in range(1, rank + 1)] for j in range(1, rank + 1)])
            det_s = float(np.linalg.det(M))
            if det_s <= 0:
                return -1e99
            ddet = sum(float(np.linalg.det(np.array([
                [eps(j) * (dI(j - k) + dI(j + k - 2)) if (j - 1) == r else M[j - 1, k - 1] for k in range(1, rank + 1)]
                for j in range(1, rank + 1)
            ]))) for r in range(rank))
            lnc0 = rank * xf + math.log(det_s)
            u1 = dx_da * (ddet / det_s)
        else:  # Sp
            xf = af / rank
            dx_da = 1.0 / rank
            ks = np.arange(0, 2 * rank + 3)
            iv_s = ive(ks, xf)
            gI = lambda nu: float(iv_s[abs(nu)])
            dI = lambda nu: 0.5 * (gI(nu - 1) + gI(nu + 1))
            M = np.array([[gI(j - k) - gI(j + k) for k in range(1, rank + 1)] for j in range(1, rank + 1)])
            det_s = float(np.linalg.det(M))
            if det_s <= 0:
                return -1e99
            ddet = sum(float(np.linalg.det(np.array([
                [dI(j - k) - dI(j + k) if (j - 1) == r else M[j - 1, k - 1] for k in range(1, rank + 1)]
                for j in range(1, rank + 1)
            ]))) for r in range(rank))
            lnc0 = rank * xf + math.log(det_s)
            u1 = dx_da * (ddet / det_s)
        return (d - 1) * b_mid * (u1 ** 2) + comb * b_mid * (u1 ** 4) + (d - 1) * (lnc0 - af * u1)

    cands = [0.0] + [b_mid * m for m in [0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0]]
    best_a, best_v = 0.0, -1e99
    for ac in cands:
        v = eval_gb_float(ac)
        if v > best_v:
            best_v, best_a = v, ac
    if best_a > 0.0:
        lo_a, hi_a = 0.5 * best_a, 1.6 * best_a
        phi_g = (math.sqrt(5.0) - 1.0) / 2.0
        for _ in range(42):
            c1 = hi_a - phi_g * (hi_a - lo_a)
            c2 = lo_a + phi_g * (hi_a - lo_a)
            if eval_gb_float(c1) < eval_gb_float(c2):
                lo_a = c1
            else:
                hi_a = c2
        best_a = 0.5 * (lo_a + hi_a)
        if eval_gb_float(best_a) <= 0.0:
            best_a = 0.0

    alpha_int = int(round(best_a * 10000))
    alpha_iv = mp.iv.mpf(alpha_int) / mp.iv.mpf(10000)
    if alpha_int == 0:
        f_lo = mp.iv.mpf(0)
    else:
        c0_a, u1_a = iv_c0_u1_classical(family, rank, alpha_iv, need_u1=True)
        f_lo = (
            mp.iv.mpf(d - 1) * beta * (u1_a ** 2)
            + mp.iv.mpf(comb) * beta * (u1_a ** 4)
            + mp.iv.mpf(d - 1) * (iv_ln(c0_a) - alpha_iv * u1_a)
        )
        if mp.mpf(f_lo.a) < 0:
            alpha_int = 0
            f_lo = mp.iv.mpf(0)
    return f_lo, f_hi, mp.mpf(alpha_int) / mp.mpf(10000)


# ---------------------------------------------------------------------------
# Outward rounding helpers
# ---------------------------------------------------------------------------

def floor_1e12(x: mp.mpf) -> int:
    return int(mp.floor(mp.mpf(x) * SCALE_MP))


def ceil_1e12(x: mp.mpf) -> int:
    return int(mp.ceil(mp.mpf(x) * SCALE_MP))


def fmt_floor_6(val_1e12: int) -> str:
    q = val_1e12 // 10**6
    if q < 0:
        aq = -q
        return f"-{aq // 10**6}.{aq % 10**6:06d}"
    return f"{q // 10**6}.{q % 10**6:06d}"


def fmt_ceil_6(val_1e12: int) -> str:
    q = -((-val_1e12) // 10**6)
    if q < 0:
        aq = -q
        return f"-{aq // 10**6}.{aq % 10**6:06d}"
    return f"{q // 10**6}.{q % 10**6:06d}"


def main() -> None:
    out_dir = Path(__file__).resolve().parents[2] / "certificates"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 8 Simultaneous Center-Symmetry Dichotomy Benchmarks (Theorem 2.1)
    # Z_2 confinement for ALL Sp(n) and SO(2m) vs pure-gauge SO(3) vector gluelump breaking
    # (d, rho_num, rho_den, rho_str, beta_num, beta_den, beta_str)
    t1_specs = [
        (3, 55, 100, "0.55", 1,  50, "0.02"),
        (3, 55, 100, "0.55", 1,  20, "0.05"),
        (3, 55, 100, "0.55", 2,  25, "0.08"),
        (3, 55, 100, "0.55", 1,  12, "1/12"),
        (4, 39, 100, "0.39", 1, 200, "0.005"),
        (4, 39, 100, "0.39", 1, 100, "0.01"),
        (4, 39, 100, "0.39", 1,  60, "1/60"),
        (4, 39, 100, "0.39", 1,  50, "0.02"),
    ]
    table1 = []
    for idx, (d, rn, rd, rstr, bn, bd, bstr) in enumerate(t1_specs, 1):
        rho = mp.iv.mpf(rn) / mp.iv.mpf(rd)
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        ratio = iv_tanh(beta) / (rho ** 4)
        assert mp.mpf(ratio.b) < 1, f"T1 Row {idx}: tanh(beta) >= rho_d^4!"
        sigma_lo = -iv_ln(ratio)
        _, u1_so3 = iv_c0_u1_classical("SO_odd", 1, beta, need_u1=True)
        # V_vec^{ub}(d, beta) = 8 ln(1/u1(SO(3), beta)) + 4(8d - 19) beta
        n_plaq = 2 * (8 * d - 19)
        v_vec_ub = mp.iv.mpf(8) * (-iv_ln(u1_so3)) + mp.iv.mpf(2 * n_plaq) * beta

        sig_i = floor_1e12(sigma_lo.a)
        u1_i = floor_1e12(u1_so3.a)
        v_i = ceil_1e12(v_vec_ub.b)
        assert sig_i > 0 and u1_i > 0 and v_i > 0
        table1.append({
            "row": idx, "d": d,
            "rho_num": rn, "rho_den": rd, "rho_str": rstr,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "n_plaq": n_plaq,
            "sigma_lo_1e12": sig_i, "sigma_lo_disp": fmt_floor_6(sig_i),
            "u1_so3_lo_1e12": u1_i, "u1_so3_lo_disp": fmt_floor_6(u1_i),
            "v_vec_ub_1e12": v_i, "v_vec_ub_disp": fmt_ceil_6(v_i),
        })
        print(f"T1 R{idx}: {d}D b={bstr:5s} -> sig_Z2>={fmt_floor_6(sig_i)} u1_SO3>={fmt_floor_6(u1_i)} V_SO3<={fmt_ceil_6(v_i)}")

    # Table 2: 8 Exact 2D & All-Coupling 4D Andreief Free-Energy Enclosures (Theorem 3.1)
    # (d, label, family, rank, N, dimG, beta_num, beta_den, beta_str)
    t2_specs = [
        (2, "SO(3)", "SO_odd",  1, 3,  3,  6, 1, "6"),
        (2, "SO(4)", "SO_even", 2, 4,  6,  8, 1, "8"),
        (2, "Sp(2)", "Sp",      2, 4, 10,  8, 1, "8"),
        (2, "Sp(3)", "Sp",      3, 6, 21, 12, 1, "12"),
        (4, "SO(4)", "SO_even", 2, 4,  6,  8, 1, "8"),
        (4, "SO(5)", "SO_odd",  2, 5, 10, 12, 1, "12"),
        (4, "Sp(2)", "Sp",      2, 4, 10, 16, 1, "16"),
        (4, "Sp(3)", "Sp",      3, 6, 21, 32, 1, "32"),
    ]
    table2 = []
    for idx, (d, lbl, fam, rnk, N, dimG, bn, bd, bstr) in enumerate(t2_specs, 1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        f_lo, f_hi, a_wit = classical_fe_enclosure(d, fam, rnk, beta)
        f_lo_i = floor_1e12(f_lo.a)
        f_hi_i = ceil_1e12(f_hi.b)
        gap_i = f_hi_i - f_lo_i
        assert f_lo_i <= f_hi_i and f_lo_i > 0
        table2.append({
            "row": idx, "d": d, "group": lbl, "family": fam, "rank": rnk, "N": N, "dimG": dimG,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "alpha_used": f"{float(a_wit):.4f}",
            "f_lo_1e12": f_lo_i, "f_hi_1e12": f_hi_i, "gap_1e12": gap_i,
            "f_lo_disp": fmt_floor_6(f_lo_i), "f_hi_disp": fmt_ceil_6(f_hi_i),
            "gap_disp": fmt_ceil_6(gap_i),
        })
        print(f"T2 R{idx}: {d}D {lbl:5s} b={bstr:2s} a={float(a_wit):8.4f} -> [{fmt_floor_6(f_lo_i)}, {fmt_ceil_6(f_hi_i)}] gap={fmt_ceil_6(gap_i)}")

    # Table 3: 8 Matched-Dimension 4D SO(N) vs Sp(N/2) Bakry-Emery Duality Certificates (Theorem 4.1)
    # Fixed 't Hooft coupling gamma = beta / N^2 = 1/192 (exact half of SU(N)'s 1/96!), so 1/4 - 24*gamma = 1/8 = 0.125!
    # (label, group_sign_sG, N, beta_num, beta_den, beta_str)
    t3_specs = [
        ("SO(6)",  -2,  6,   3, 16, "3/16"),
        ("Sp(3)",  +2,  6,   3, 16, "3/16"),
        ("SO(10)", -2, 10,  25, 48, "25/48"),
        ("Sp(5)",  +2, 10,  25, 48, "25/48"),
        ("SO(20)", -2, 20,  25, 12, "25/12"),
        ("Sp(10)", +2, 20,  25, 12, "25/12"),
        ("SO(40)", -2, 40,  25,  3, "25/3"),
        ("Sp(20)", +2, 40,  25,  3, "25/3"),
    ]
    table3 = []
    d = 4
    for idx, (lbl, sG, N, bn, bd, bstr) in enumerate(t3_specs, 1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        ric = mp.iv.mpf(N + sG) / mp.iv.mpf(4)
        h_ym = mp.iv.mpf(8 * (d - 1)) * beta / mp.iv.mpf(N)
        kap = ric - h_ym
        assert mp.mpf(kap.a) > 0, f"T3 Row {idx}: kap <= 0!"
        kap_n = kap / mp.iv.mpf(N)
        var_ub = mp.iv.mpf(4) / (kap * mp.iv.mpf(N))

        kap_i = floor_1e12(kap.a)
        kap_n_i = floor_1e12(kap_n.a)
        var_i = max(ceil_1e12(var_ub.b), (4 * SCALE * SCALE + kap_i * N - 1) // (kap_i * N))
        table3.append({
            "row": idx, "group": lbl, "d": d, "sG": sG, "N": N,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "kap_lo_1e12": kap_i, "kap_disp": fmt_floor_6(kap_i),
            "kap_over_N_1e12": kap_n_i, "kap_over_N_disp": fmt_floor_6(kap_n_i),
            "var_hi_1e12": var_i, "var_disp": fmt_ceil_6(var_i),
        })
        print(f"T3 R{idx}: 4D {lbl:6s} (N={N:2d}, s={sG:+d}) b={bstr:4s} -> kap={fmt_floor_6(kap_i)} kap/N={fmt_floor_6(kap_n_i)} Var<={fmt_ceil_6(var_i)}")

    payload = {
        "scale": SCALE,
        "precision_digits": 140,
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    out_path = out_dir / "so_sp_bounds_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"\nWrote 24 certified benchmarks to {out_path}")


if __name__ == "__main__":
    main()
