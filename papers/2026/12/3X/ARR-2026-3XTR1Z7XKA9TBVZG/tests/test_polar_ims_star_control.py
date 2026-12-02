"""Independent 4-test pytest cross-check suite for YM-149."""

from fractions import Fraction
import json
import math
import pathlib
import numpy as np
from mpmath import mp

mp.dps = 80
ROOT = pathlib.Path(__file__).resolve().parent


def test_polar_hessian_and_skew_commutator_spectrum():
    # 1. Independently verify polar-blocking second variation against numerical finite differences on SU(2)
    def qmul(a, b):
        return np.array([
            a[0]*b[0] - np.dot(a[1:], b[1:]),
            *(a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:]))
        ])

    def qconj(a):
        return np.array([a[0], -a[1], -a[2], -a[3]])

    def qexp(xi):
        th = np.linalg.norm(xi) / 2.0
        if th < 1e-14:
            return np.array([1.0, *(xi / 2.0)])
        return np.array([math.cos(th), *(math.sin(th) * xi / (2.0 * th))])

    rng = np.random.default_rng(149)
    # 6 length-2 paths with random SU(2) links
    U = [qexp(0.35 * rng.normal(size=3)) for _ in range(12)]
    V = qexp(0.25 * rng.normal(size=3))
    xi = [rng.normal(size=3) for _ in range(12)]

    def eval_S(t):
        S = np.zeros(4)
        for a in range(6):
            u1 = qmul(U[2*a], qexp(t * xi[2*a]))
            u2 = qmul(U[2*a+1], qexp(t * xi[2*a+1]))
            S += qmul(u1, u2)
        return S

    def eval_P(t):
        S = eval_S(t)
        Q = S / np.linalg.norm(S)
        R = qmul(V, qconj(Q))
        return 4.0 * (1.0 - R[0])

    S0 = eval_S(0.0)
    r = np.linalg.norm(S0)
    Q0 = S0 / r
    R0_q = qmul(V, qconj(Q0))
    eps = 1e-3
    st_p1 = qmul(eval_S(eps), qconj(Q0))
    st_m1 = qmul(eval_S(-eps), qconj(Q0))
    st_p2 = qmul(eval_S(2.0 * eps), qconj(Q0))
    st_m2 = qmul(eval_S(-2.0 * eps), qconj(Q0))
    st_0 = qmul(S0, qconj(Q0))
    s_d1 = (-st_p2 + 8.0 * st_p1 - 8.0 * st_m1 + st_m2) / (12.0 * eps)
    s_d2 = (-st_p2 + 16.0 * st_p1 - 30.0 * st_0 + 16.0 * st_m1 - st_m2) / (12.0 * eps * eps)
    DQ_xi = (2.0 / r) * s_d1[1:]
    formula = R0_q[0] * float(np.dot(DQ_xi, DQ_xi)) - (4.0 / r) * float(np.dot(R0_q[1:], s_d2[1:])) + (4.0 / r) * float(s_d1[0] * np.dot(R0_q[1:], DQ_xi))
    fd = (-eval_P(2.0 * eps) + 16.0 * eval_P(eps) - 30.0 * eval_P(0.0) + 16.0 * eval_P(-eps) - eval_P(-2.0 * eps)) / (12.0 * eps * eps)
    assert abs(formula - fd) < 1e-8

    # 2. Independently verify eigenvalues of i S_m = cot((2r-1)pi/(2m)) for m = 2..6
    for m in range(2, 7):
        S = np.zeros((m, m))
        for j in range(m):
            for k in range(m):
                if k > j:
                    S[j, k] = 1.0
                elif k < j:
                    S[j, k] = -1.0
        ev = np.sort(np.linalg.eigvalsh(1j * S))
        exact = np.sort([1.0 / math.tan((2 * r - 1) * math.pi / (2 * m)) for r in range(1, m + 1)])
        assert np.max(np.abs(ev - exact)) < 1e-13


def test_ims_plaquette_eigenvalues_d4_vs_z4():
    # Independently check 3x3 D4 triangle and 4x4 Z4 square IMS kernel eigenvalues
    for m in (1, 2, 3, 4):
        s2 = math.sin(math.pi / (8 * m)) ** 2
        K_d4 = s2 * (np.ones((3, 3)) - np.eye(3))
        K_z4 = s2 * np.array([[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]], dtype=float)
        assert abs(np.linalg.eigvalsh(K_d4)[0] - (-s2)) < 1e-15
        assert abs(np.linalg.eigvalsh(K_z4)[0] - (-2.0 * s2)) < 1e-15


def test_full_264x264_d4_and_64x64_z4_neumann_star_control():
    # Independently construct full 264x264 D4 and 64x64 Z4 2-hop Neumann Hessians and verify c_loc formulas!
    def add4(a, b):
        return tuple(a[i] + b[i] for i in range(4))

    E4 = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    sites = [(a, b, c, d) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3) for d in range(-2, 3) if abs(a) + abs(b) + abs(c) + abs(d) <= 2]
    s2i = {p: i for i, p in enumerate(sites)}
    links = []
    l2i = {}
    for u in sites:
        for mu in range(4):
            v = add4(u, E4[mu])
            if v in s2i:
                l2i[(u, v)] = (len(links), 1)
                l2i[(v, u)] = (len(links), -1)
                links.append((u, v))
    nL = len(links)
    assert len(sites) == 41 and nL == 64
    D1 = []
    for u in sites:
        for mu in range(4):
            for nu in range(mu + 1, 4):
                p1, p2, p3 = add4(u, E4[mu]), add4(add4(u, E4[mu]), E4[nu]), add4(u, E4[nu])
                if p1 in s2i and p2 in s2i and p3 in s2i:
                    r = np.zeros(nL)
                    for a, b in [(u, p1), (p1, p2), (p2, p3), (p3, u)]:
                        lid, sg = l2i[(a, b)]
                        r[lid] += sg
                    D1.append(r)
    D1 = np.array(D1)
    Qm = []
    for mu in range(4):
        for sgn in (1, -1):
            st = tuple(sgn * c for c in E4[mu])
            r = np.zeros(nL)
            for a, b in [((0, 0, 0, 0), st), (st, add4(st, st))]:
                lid, sg = l2i[(a, b)]
                r[lid] += sg
            Qm.append(r)
    Qm = np.array(Qm)
    D0i = []
    for u in sites:
        if any((c & 1) != 0 for c in u):
            r = np.zeros(nL)
            for mu in range(4):
                for sgn in (1, -1):
                    v = add4(u, tuple(sgn * c for c in E4[mu]))
                    if (u, v) in l2i:
                        lid, sg = l2i[(u, v)]
                        r[lid] -= sg
            D0i.append(r)
    D0i = np.array(D0i)
    v0 = np.zeros(nL)
    for mu in range(4):
        for sgn in (1, -1):
            lid, sg = l2i[((0, 0, 0, 0), tuple(sgn * c for c in E4[mu]))]
            v0[lid] -= sg
    for kap, alp in [(1.0, 1.0), (4.0, 1.0), (3.0, 2.0)]:
        H = D1.T @ D1 + kap * (Qm.T @ Qm) + alp * (D0i.T @ D0i)
        c_num = 1.0 / float(v0 @ np.linalg.solve(H, v0))
        c_ex = (kap * alp) / (2.0 * (alp + 4.0 * kap))
        assert abs(c_num - c_ex) < 1e-12

    # Full 264x264 D4 2-hop star
    roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s1 in (1, -1):
                for s2 in (1, -1):
                    v = [0, 0, 0, 0]
                    v[i] = s1
                    v[j] = s2
                    roots.append(tuple(v))
    rset = set(roots)
    coarse = [tuple(s if k == i else 0 for k in range(4)) for i in range(4) for s in (2, -2)]
    coarse += [(a, b, c, d) for a in (1, -1) for b in (1, -1) for c in (1, -1) for d in (1, -1)]
    sd4 = [(0, 0, 0, 0)] + roots + coarse
    s2i = {p: i for i, p in enumerate(sd4)}
    links = []
    l2i = {}
    for u in sd4:
        for r in roots:
            v = add4(u, r)
            if v in s2i and u < v:
                l2i[(u, v)] = (len(links), 1)
                l2i[(v, u)] = (len(links), -1)
                links.append((u, v))
    nL = len(links)
    assert len(sd4) == 49 and nL == 264
    D1 = []
    for u in sd4:
        for r1 in roots:
            v = add4(u, r1)
            if v not in s2i or not (u < v):
                continue
            for r2 in roots:
                w = add4(v, r2)
                if w in s2i and v < w and tuple(u[i] - w[i] for i in range(4)) in rset:
                    row = np.zeros(nL)
                    for a, b in [(u, v), (v, w), (w, u)]:
                        lid, sg = l2i[(a, b)]
                        row[lid] += sg
                    D1.append(row)
    D1 = np.array(D1)
    Qm = []
    for w in coarse:
        mids = [r for r in roots if tuple(w[i] - r[i] for i in range(4)) in rset]
        row = np.zeros(nL)
        for m in mids:
            l1, s1 = l2i[((0, 0, 0, 0), m)]
            l2, s2 = l2i[(m, w)]
            row[l1] += s1 / len(mids)
            row[l2] += s2 / len(mids)
        Qm.append(row)
    Qm = np.array(Qm)
    D0i = []
    for m in roots:
        row = np.zeros(nL)
        for r in roots:
            v = add4(m, r)
            if (m, v) in l2i:
                lid, sg = l2i[(m, v)]
                row[lid] -= sg
        D0i.append(row)
    D0i = np.array(D0i)
    v0 = np.zeros(nL)
    for r in roots:
        lid, sg = l2i[((0, 0, 0, 0), r)]
        v0[lid] -= sg
    for c_ym in (0.5, 2.0):
        for kap, alp in [(1.0, 1.0), (4.0, 1.0), (3.0, 2.0)]:
            H = c_ym * (D1.T @ D1) + kap * (Qm.T @ Qm) + alp * (D0i.T @ D0i)
            c_num = 1.0 / float(v0 @ np.linalg.solve(H, v0))
            c_ex = (49.0 * kap * alp) / (24.0 * (kap + 36.0 * alp))
            assert abs(c_num - c_ex) < 1e-12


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
