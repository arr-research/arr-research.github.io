"""Independent 4-test pytest cross-check suite for YM-153 (Breakthrough #50 Milestone)."""

import json
import math
import pathlib
import numpy as np
from mpmath import mp

mp.dps = 60
ROOT = pathlib.Path(__file__).resolve().parent


def test_multistep_balaban_schur_woodbury_telescoping():
    # Independently test K = 3 steps of Balaban Gaussian-blocking Schur-Woodbury telescoping on random HPD matrices!
    rng = np.random.default_rng(153)
    dims = [16, 10, 6, 4]
    kappas = [1.7, 2.9, 4.3]
    A = rng.normal(size=(dims[0], dims[0])) + 1j * rng.normal(size=(dims[0], dims[0]))
    H0 = A.conj().T @ A + 2.0 * np.eye(dims[0])
    Qs = [
        rng.normal(size=(dims[j + 1], dims[j])) + 1j * rng.normal(size=(dims[j + 1], dims[j]))
        for j in range(3)
    ]

    def logdet_hpd(M):
        s, ld = np.linalg.slogdet(0.5 * (M + M.conj().T))
        assert s.real > 0.999999
        return float(ld)

    gamma_fine = 0.5 * logdet_hpd(H0)
    H = H0.copy()
    gamma_uv_sum = 0.0
    for Q, kap in zip(Qs, kappas):
        nc = Q.shape[0]
        M = H + kap * (Q.conj().T @ Q)
        gamma_uv_sum += 0.5 * (logdet_hpd(M) - nc * math.log(kap))
        H_schur = kap * np.eye(nc) - (kap ** 2) * (Q @ np.linalg.solve(M, Q.conj().T))
        H_woodbury = np.linalg.inv((1.0 / kap) * np.eye(nc) + Q @ np.linalg.solve(H, Q.conj().T))
        assert np.max(np.abs(H_schur - H_woodbury)) < 1e-11
        H = 0.5 * (H_schur + H_schur.conj().T)

    gamma_coarse = 0.5 * logdet_hpd(H)
    assert abs(gamma_fine - (gamma_uv_sum + gamma_coarse)) < 1e-11


def test_anisotropic_d4_triangle_stiffness_and_gauge_invariance():
    # Independently build the 12 positive roots and 32 triangles per site on D_4 in Bloch space at random k
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            pos_roots.append(tuple(1 if m in (i, j) else 0 for m in range(4)))
            pos_roots.append(tuple(1 if m == i else (-1 if m == j else 0) for m in range(4)))
    assert len(pos_roots) == 12
    pos_idx = {r: idx for idx, r in enumerate(pos_roots)}
    all_roots = pos_roots + [tuple(-c for c in r) for r in pos_roots]
    root_set = set(all_roots)

    # Unique 32 triangles per site (origin vertex canonicalized by lexicographically smallest vertex)
    tris = set()
    for u in all_roots:
        for v in all_roots:
            if u < v and tuple(v[m] - u[m] for m in range(4)) in root_set:
                verts = ((0, 0, 0, 0), u, v)
                # Shift each of the 3 vertices to origin and pick lexicographically smallest triangle rep
                reps = []
                for anchor in verts:
                    shifted = tuple(sorted(tuple(w[m] - anchor[m] for m in range(4)) for w in verts))
                    reps.append(shifted)
                tris.add(min(reps))
    assert len(tris) == 32
    tris = sorted(tris)

    # Check exact 8 spatial + 24 temporal split and exact background gauge invariance H_YM(xi_s, xi_t) d_0(k) == 0
    rng = np.random.default_rng(2026)
    k = rng.uniform(-math.pi, math.pi, size=4)
    d0 = np.array([np.exp(1j * np.dot(k, r)) - 1.0 for r in pos_roots], dtype=np.complex128)
    d1 = np.zeros((32, 12), dtype=np.complex128)
    is_sp = np.zeros(32, dtype=bool)
    for ti, (v0, v1, v2) in enumerate(tris):
        is_sp[ti] = (v0[0] == v1[0] == v2[0])
        for a, b in ((v0, v1), (v1, v2), (v2, v0)):
            step = tuple(b[m] - a[m] for m in range(4))
            if step in pos_idx:
                d1[ti, pos_idx[step]] += np.exp(1j * np.dot(k, a))
            else:
                nstep = tuple(-c for c in step)
                d1[ti, pos_idx[nstep]] -= np.exp(1j * np.dot(k, b))
    assert int(np.sum(is_sp)) == 8 and int(np.sum(~is_sp)) == 24

    for xi_s, xi_t in ((0.0, 1.0), (0.8, 1.0), (1.25, 1.0), (2.3, 0.7)):
        w = np.where(is_sp, xi_s, xi_t)
        H_ym = d1.conj().T @ (w[:, None] * d1)
        assert float(np.linalg.norm(H_ym @ d0)) < 1e-13

    # Verify small-k magnetic (F_12) vs electric (F_01) stiffness directly from H_ym(k) on plane-wave potentials!
    eps = 1e-4
    for xi_s, xi_t in ((0.0, 1.0), (0.8, 1.0), (1.25, 1.0)):
        # Constant F_12: A_r(k) = r_2 with k = (0, eps, 0, 0) => curl_{12} ~ i eps (u_1 v_2 - u_2 v_1)
        def eval_energy(k_vec, pol_axis):
            d1k = np.zeros((32, 12), dtype=np.complex128)
            for ti, (v0, v1, v2) in enumerate(tris):
                for a, b in ((v0, v1), (v1, v2), (v2, v0)):
                    step = tuple(b[m] - a[m] for m in range(4))
                    if step in pos_idx:
                        d1k[ti, pos_idx[step]] += np.exp(1j * np.dot(k_vec, a))
                    else:
                        nstep = tuple(-c for c in step)
                        d1k[ti, pos_idx[nstep]] -= np.exp(1j * np.dot(k_vec, b))
            A_vec = np.array([r[pol_axis] * np.exp(0.5j * np.dot(k_vec, r)) for r in pos_roots], dtype=np.complex128)
            w = np.where(is_sp, xi_s, xi_t)
            # By Stokes' theorem, triangle loop sum = i * eps * Sigma_{mu nu}(Delta) + O(eps^2)
            return float(np.real(np.vdot(A_vec, d1k.conj().T @ (w[:, None] * d1k) @ A_vec))) / (eps * eps)

        cB = eval_energy(np.array([0.0, eps, 0.0, 0.0]), 2)
        cE = eval_energy(np.array([eps, 0.0, 0.0, 0.0]), 1)
        assert abs(cB - (2.0 * xi_s + 2.0 * xi_t)) < 1e-6
        assert abs(cE - (4.0 * xi_t)) < 1e-6
        assert abs((cB / cE) - (xi_s + xi_t) / (2.0 * xi_t)) < 1e-6


def test_static_slice_isotropy_and_extremal_sextic_spread():
    # Independently check O(|k|^4) cancellation + exact extremal O(|k|^6) spread (110 vs 100 = 1/720, 111 vs 100 = 1/1620)!
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            pos_roots.append(tuple(1 if m in (i, j) else 0 for m in range(4)))
            pos_roots.append(tuple(1 if m == i else (-1 if m == j else 0) for m in range(4)))

    kmag = 0.05
    u100 = np.array([0.0, kmag, 0.0, 0.0])
    u110 = np.array([0.0, kmag / math.sqrt(2.0), kmag / math.sqrt(2.0), 0.0])
    u111 = np.array([0.0, kmag / math.sqrt(3.0), kmag / math.sqrt(3.0), kmag / math.sqrt(3.0)])

    def lap_d4(kv):
        return sum(4.0 * (math.sin(0.5 * float(np.dot(kv, r))) ** 2) for r in pos_roots) / 6.0

    rel_110 = (lap_d4(u110) - lap_d4(u100)) / (kmag ** 2)
    rel_111 = (lap_d4(u111) - lap_d4(u100)) / (kmag ** 2)
    assert abs(rel_110 / (kmag ** 4) - (1.0 / 720.0)) < 1e-5
    assert abs(rel_111 / (kmag ** 4) - (1.0 / 1620.0)) < 1e-5

    # Verify global extremality of (1,1,0)/sqrt(2) and (1,0,0) on S^2 via 5000 random unit vectors!
    rng = np.random.default_rng(153)
    dirs = rng.normal(size=(5000, 3))
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    # c6(u) = (6 sum u_i^6 + 30 sum_{i!=j} u_i^4 u_j^2) / 2160
    s6 = np.sum(dirs ** 6, axis=1)
    s4 = np.sum(dirs ** 4, axis=1)
    # sum_{i!=j} u_i^4 u_j^2 = (sum u_i^4)(sum u_j^2) - sum u_i^6 = s4 - s6
    c6 = (6.0 * s6 + 30.0 * (s4 - s6)) / 2160.0
    assert float(np.min(c6)) >= (1.0 / 360.0) - 1e-12
    assert float(np.max(c6)) <= (1.0 / 240.0) + 1e-12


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
