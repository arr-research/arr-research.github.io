#!/usr/bin/env python3
"""
Reproducible numerical adversarial falsification script for Open Problems 9.1-9.3
(separate from the strictly zero-float symbolic verifier verify_unitary_mult_finite_free.py).

Documents exact seeds, search domains, and precision for:
  - Open Problem 9.1: Infinitesimal Unitary Lidskii Majorization (J_theta x + J_phi y prec x boxplus_n y)
  - Open Problem 9.2: Multiplicative Finite Free Stam for Psi_n^boxtimes on P_n^+ (50-digit mpmath)
  - Open Problem 9.3: Compact Unitary Finite Free EPI (CU-EPI) with alpha_n = 4 / (n*(n-1))
"""

from __future__ import annotations

import json
from math import comb, factorial
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.optimize import minimize


def unit_conv_poly(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    n = len(p) - 1
    return np.array([((-1) ** k) * p[k] * q[k] / comb(n, k) for k in range(n + 1)], dtype=complex)


def unit_conv_angles(th: np.ndarray, ph: np.ndarray) -> np.ndarray:
    r = unit_conv_poly(np.poly(np.exp(1j * th)), np.poly(np.exp(1j * ph)))
    return np.sort(np.angle(np.roots(r)))


def add_conv_roots(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    n = len(a)
    pa, pb = np.poly(a), np.poly(b)
    c = np.zeros(n + 1)
    for k in range(n + 1):
        c[k] = sum(
            (factorial(n - i) * factorial(n - (k - i)) / (factorial(n) * factorial(n - k))) * pa[i] * pb[k - i]
            for i in range(k + 1)
        )
    return np.sort(np.real(np.roots(c)))


def analytic_jacs_unit(th: np.ndarray, ph: np.ndarray):
    n = len(th)
    u, v = np.exp(1j * th), np.exp(1j * ph)
    p, q = np.poly(u), np.poly(v)
    r = unit_conv_poly(p, q)
    w = np.roots(r)
    psi = np.angle(w)
    idx = np.argsort(psi)
    w, psi = w[idx], psi[idx]
    denom = w * np.polyval(np.polyder(r), w)
    J1, J2 = np.zeros((n, n)), np.zeros((n, n))
    for j in range(n):
        pj = np.concatenate([[0.0], np.poly(np.delete(u, j))])
        J1[:, j] = np.real(u[j] * np.polyval(unit_conv_poly(pj, q), w) / denom)
        qj = np.concatenate([[0.0], np.poly(np.delete(v, j))])
        J2[:, j] = np.real(v[j] * np.polyval(unit_conv_poly(p, qj), w) / denom)
    return psi, J1, J2


def chi_unit(ang: np.ndarray) -> float:
    n = len(ang)
    return float(sum(np.log(abs(2.0 * np.sin((ang[i] - ang[j]) / 2.0))) for i in range(n) for j in range(i + 1, n)))


def check_open_problem_1(seed: int = 777) -> dict:
    rng = np.random.default_rng(seed)
    out = {"seed": seed, "domain": "th, ph in [-pi, pi]^n; u, v in 1^perp normalized"}
    for n in [3, 4]:
        best_viol = -1e9
        for _ in range(15):
            def neg_viol(x):
                th, ph, u, v = x[:n], x[n:2*n], x[2*n:3*n], x[3*n:4*n]
                u, v = u - u.mean(), v - v.mean()
                nu = np.linalg.norm(u) + np.linalg.norm(v)
                if nu < 1e-6:
                    return 0.0
                u, v = u / nu, v / nu
                try:
                    _, J1, J2 = analytic_jacs_unit(th, ph)
                    if not (np.all(np.isfinite(J1)) and np.all(np.isfinite(J2))):
                        return 10.0
                    if np.max(np.abs(J1.sum(1) - 1)) > 1e-3 or np.max(np.abs(J2.sum(1) - 1)) > 1e-3:
                        return 10.0
                    lhs = np.sort(J1 @ u + J2 @ v)[::-1]
                    rhs = np.sort(add_conv_roots(u, v))[::-1]
                    return -float(np.max(np.cumsum(lhs) - np.cumsum(rhs)))
                except Exception:
                    return 10.0
            x0 = np.concatenate([rng.uniform(-np.pi, np.pi, 2 * n), rng.standard_normal(2 * n)])
            res = minimize(neg_viol, x0, method="Nelder-Mead", options={"maxiter": 1000})
            if -res.fun > best_viol and -res.fun < 5.0:
                best_viol = -res.fun
        out[f"n={n}_max_violation"] = float(best_viol)
    return out


def check_open_problem_2(seed: int = 123) -> dict:
    mp.mp.dps = 50
    rng = np.random.default_rng(seed)

    def poly_mp(roots):
        c = [mp.mpf(1)]
        for r in roots:
            nc = [mp.mpf(0)] * (len(c) + 1)
            for i, val in enumerate(c):
                nc[i] += val
                nc[i + 1] -= val * r
            c = nc
        return c

    def psi_mp(r):
        return sum(2 * r[i] * r[j] / (r[i] - r[j]) ** 2 for i in range(len(r)) for j in range(i + 1, len(r)))

    def mult_conv_np(r1, r2):
        n = len(r1)
        c1, c2 = np.poly(r1), np.poly(r2)
        out_c = np.array([((-1) ** k) * c1[k] * c2[k] / comb(n, k) for k in range(n + 1)])
        return np.sort(np.real(np.roots(out_c)))

    def psi_np(r):
        return float(sum(2.0 * r[i] * r[j] / ((r[i] - r[j]) ** 2) for i in range(len(r)) for j in range(i + 1, len(r))))

    out = {"seed": seed, "mpmath_dps": 50, "domain": "log-root gaps exp(x) with x in [-2.5, 2.5]^{2(n-1)}"}
    for n in [3, 4, 5]:
        best_val, best_x = 1e9, None
        for _ in range(15):
            def obj(x):
                xc = np.clip(x, -2.5, 2.5)
                y1 = np.concatenate([[0.0], np.cumsum(np.exp(xc[:n - 1]))])
                y2 = np.concatenate([[0.0], np.cumsum(np.exp(xc[n - 1:]))])
                r1, r2 = np.exp(y1), np.exp(y2)
                r12 = mult_conv_np(r1, r2)
                if np.any(r12 <= 0) or np.min(np.diff(r12)) < 1e-10:
                    return 1e6
                return 1.0 / psi_np(r12) - 1.0 / psi_np(r1) - 1.0 / psi_np(r2)
            x0 = rng.uniform(-1.5, 1.5, 2 * (n - 1))
            res = minimize(obj, x0, method="Nelder-Mead", options={"maxiter": 1200})
            if res.fun < best_val:
                best_val, best_x = res.fun, np.clip(res.x, -2.5, 2.5)
        y1 = np.concatenate([[0.0], np.cumsum(np.exp(best_x[:n - 1]))])
        y2 = np.concatenate([[0.0], np.cumsum(np.exp(best_x[n - 1:]))])
        r1 = [mp.exp(mp.mpf(str(v))) for v in y1]
        r2 = [mp.exp(mp.mpf(str(v))) for v in y2]
        c1, c2 = poly_mp(r1), poly_mp(r2)
        c12 = [mp.mpf(-1) ** k * c1[k] * c2[k] / mp.binomial(n, k) for k in range(n + 1)]
        r12 = sorted([mp.re(rt) for rt in mp.polyroots(c12, maxsteps=1000, extraprec=50)])
        gap = 1 / psi_mp(r12) - 1 / psi_mp(r1) - 1 / psi_mp(r2)
        out[f"n={n}_mp50_min_gap"] = mp.nstr(gap, 10)
    return out


def check_open_problem_3(seed: int = 99) -> dict:
    rng = np.random.default_rng(seed)
    out = {"seed": seed, "domain": "th, ph in [-pi, pi]^n (uniform, near-equidistant, clustered restarts)"}
    for n in [3, 4, 5]:
        chi_max = 0.5 * n * np.log(n)
        alpha = 4.0 / (n * (n - 1))
        best = 1e9
        for trial in range(18):
            def obj(x):
                th, ph = x[:n], x[n:]
                psi = unit_conv_angles(th, ph)
                Ep = np.exp(alpha * (chi_unit(th) - chi_max))
                Eq = np.exp(alpha * (chi_unit(ph) - chi_max))
                Epq = np.exp(alpha * (chi_unit(psi) - chi_max))
                return Epq - (Ep + Eq - Ep * Eq)
            if trial < 6:
                x0 = np.concatenate([np.arange(n) * 2 * np.pi / n, np.arange(n) * 2 * np.pi / n]) + 0.1 * rng.standard_normal(2 * n)
            elif trial < 12:
                x0 = 0.2 * rng.standard_normal(2 * n)
            else:
                x0 = rng.uniform(-np.pi, np.pi, 2 * n)
            res = minimize(obj, x0, method="Nelder-Mead", options={"maxiter": 1200})
            if res.fun < best:
                best = res.fun
        out[f"n={n}_min_gap"] = float(best)
    return out


def main() -> None:
    report = {
        "open_problem_1_unitary_lidskii": check_open_problem_1(),
        "open_problem_2_mult_stam_mp50": check_open_problem_2(),
        "open_problem_3_compact_unitary_epi": check_open_problem_3(),
    }
    out_path = Path(__file__).resolve().parent.parent / "data" / "adversarial_open_problems.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
