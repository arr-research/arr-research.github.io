"""
Segregated seeded numerical explorer for Open Problems in:
  "Finite Free Otto-Villani Theory: Exact Transport-Entropy, Log-Sobolev,
   HWI, and Vieta-Sturm-Liouville Spectral Curvature Inequalities Across
   Classical Weyl Chambers" (Lluis Eriksson, 2026).

STRICT SEPARATION NOTICE:
  All theorems in the paper are proved analytically and verified with ZERO floats
  in scripts/verify_finite_free_otto_villani.py and lean/FiniteFreeOttoVillani.lean.
  This script is strictly segregated exploratory numerics (seed = 20261203)
  estimating optimal global constants for Open Problems 1 and 2.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.hermite_e import hermeroots
from scipy.optimize import minimize


REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "data" / "adversarial_open_problems.json"


def probe_circular_lsi_and_t2(ds: list[int], rng: np.random.Generator) -> dict:
    out = {}
    for d in ds:
        th_star = np.array([2 * np.pi * k / d for k in range(d)])
        chi_star = 0.5 * d * np.log(d)
        best_lsi = (d - 1) / 2.0
        best_t2 = (d - 1) / 2.0

        def eval_u(u: np.ndarray) -> tuple[float, float]:
            u = np.sort(u)
            diffs = u[:, None] - u[None, :]
            mask = np.triu(np.ones((d, d), dtype=bool), k=1)
            s = np.sin(np.abs(diffs[mask]) / 2.0)
            if np.min(s) < 1e-10:
                return 1e9, 1e9
            dchi = chi_star - float(np.sum(np.log(2.0 * s)))
            if dchi < 1e-10:
                return 1e9, 1e9
            np.fill_diagonal(diffs, 1.0)
            cot_mat = 0.5 / np.tan(diffs / 2.0)
            np.fill_diagonal(cot_mat, 0.0)
            phi = float(np.sum(np.sum(cot_mat, axis=1) ** 2))
            best_w2 = 1e9
            for sh in range(d):
                v = np.roll(u, sh)
                v = np.where(v < v[0] - 1e-12, v + 2 * np.pi, v)
                df = v - th_star
                df -= np.mean(df)
                w2 = float(np.sum(df ** 2))
                if w2 < best_w2:
                    best_w2 = w2
            return (0.5 * phi) / dchi, dchi / (0.5 * best_w2)

        for _ in range(40):
            u0 = np.sort(rng.uniform(0.05, 2 * np.pi - 0.05, size=d))
            r1 = minimize(lambda z: eval_u(z)[0], u0, method="Nelder-Mead", options={"maxiter": 600})
            lsi_v, t2_v = eval_u(r1.x)
            best_lsi = min(best_lsi, lsi_v)
            best_t2 = min(best_t2, t2_v)
        out[f"d={d}"] = {
            "global_curvature_d_over_4": d / 4.0,
            "local_spectral_gap": (d - 1) / 2.0,
            "empirical_inf_LSI": round(best_lsi, 5),
            "empirical_inf_T2": round(best_t2, 5),
            "ratio_LSI_over_spectral_gap": round(best_lsi / ((d - 1) / 2.0), 5),
        }
    return out


def probe_fixed_var_hermite(ds: list[int], rng: np.random.Generator) -> dict:
    out = {}
    for d in ds:
        r_star = np.sort(hermeroots([0] * d + [1]))
        target_var = float(d * (d - 1))
        diffs0 = r_star[:, None] - r_star[None, :]
        mask = np.triu(np.ones((d, d), dtype=bool), k=1)
        logD0 = float(np.sum(np.log(np.abs(diffs0[mask]))))

        def eval_x(x_raw: np.ndarray) -> tuple[float, float]:
            x = np.sort(x_raw - np.mean(x_raw))
            nrm2 = float(np.sum(x ** 2))
            if nrm2 < 1e-12:
                return 1e9, 1e9
            x = x * np.sqrt(target_var / nrm2)
            diffs = x[:, None] - x[None, :]
            if np.min(np.abs(diffs[mask])) < 1e-8:
                return 1e9, 1e9
            dF = logD0 - float(np.sum(np.log(np.abs(diffs[mask]))))
            if dF < 1e-10:
                return 1e9, 1e9
            np.fill_diagonal(diffs, 1.0)
            inv = 1.0 / diffs
            np.fill_diagonal(inv, 0.0)
            phi = float(np.sum(np.sum(inv, axis=1) ** 2))
            gn2 = phi - 0.25 * target_var
            w2 = float(np.sum((x - r_star) ** 2))
            return (0.5 * gn2) / dF, dF / (0.5 * w2)

        best_lsi = 1.5
        best_t2 = 1.5
        for _ in range(40):
            x0 = rng.normal(size=d)
            r1 = minimize(lambda z: eval_x(z)[0], x0, method="Nelder-Mead", options={"maxiter": 600})
            lsi_v, t2_v = eval_x(r1.x)
            best_lsi = min(best_lsi, lsi_v)
            best_t2 = min(best_t2, t2_v)
        out[f"d={d}"] = {
            "local_fixed_var_spectral_gap": 1.5,
            "empirical_inf_LSI": round(best_lsi, 5),
            "empirical_inf_T2": round(best_t2, 5),
        }
    return out


def main() -> None:
    rng = np.random.default_rng(20261203)
    res = {
        "seed": 20261203,
        "disclaimer": "Exploratory numerics for Open Problems only; not used to prove any theorem.",
        "open_problem_1_circular_optimal_constants": probe_circular_lsi_and_t2([3, 4, 5, 6], rng),
        "open_problem_2_fixed_var_hermite_constants": probe_fixed_var_hermite([3, 4, 5, 6], rng),
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
