# SPDX-License-Identifier: MIT
"""Exact pure-integer verification for F138:
Smith Normal Forms of Levi Laplacians and Diameter-4 Distance Matrices
of Affine Planes and Asymmetric 2-Designs.
"""
from __future__ import annotations

import ast
import json
import pathlib
from collections import Counter, deque
from typing import Dict, List, Sequence, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(M: Sequence[Sequence[int]]) -> List[int]:
    """Exact pure-integer Smith normal form diagonal (nondecreasing positive, zeros at end)."""
    A = [list(row) for row in M]
    m = len(A)
    n = len(A[0]) if m else 0
    limit = m if m < n else n
    r = 0
    diag: List[int] = []
    while r < limit:
        while True:
            best = None
            for i in range(r, m):
                row_i = A[i]
                for j in range(r, n):
                    val = abs(row_i[j])
                    if val != 0 and (best is None or val < best[0]):
                        best = (val, i, j)
                        if val == 1:
                            break
                if best is not None and best[0] == 1:
                    break
            if best is None:
                return diag + [0] * (limit - len(diag))
            _, pi, pj = best
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for row in A:
                    row[r], row[pj] = row[pj], row[r]
            if A[r][r] < 0:
                A[r] = [-x for x in A[r]]
            piv = A[r][r]
            if piv == 1:
                nz_cols = [c for c in range(r + 1, n) if A[r][c] != 0]
                row_r = A[r]
                for i in range(r + 1, m):
                    row_i = A[i]
                    fac = row_i[r]
                    if fac != 0:
                        for c in nz_cols:
                            row_i[c] -= fac * row_r[c]
                        row_i[r] = 0
                for c in nz_cols:
                    row_r[c] = 0
                diag.append(1)
                r += 1
                break
            changed = False
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        changed = True
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad_row = -1
            for i in range(r + 1, m):
                row_i = A[i]
                for j in range(r + 1, n):
                    if row_i[j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                for j in range(r, n):
                    A[r][j] += A[bad_row][j]
                continue
            diag.append(piv)
            r += 1
            break
    return diag


def bareiss_det(M: Sequence[Sequence[int]]) -> int:
    """Exact fraction-free Bareiss integer determinant."""
    A = [list(row) for row in M]
    n = len(A)
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if swap is None:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def gf4_mul(a: int, b: int) -> int:
    """Multiplication in GF(4) ~ F_2[x]/(x^2 + x + 1)."""
    res = 0
    for i in range(2):
        if (b >> i) & 1:
            res ^= a << i
    if res & 4:
        res ^= 7
    return res


def ag2q_incidence(q: int) -> List[List[int]]:
    """Point-line incidence matrix N (v x b, v=q^2, b=q^2+q) of AG(2, q) ordered by parallel classes."""
    pts = [(x, y) for x in range(q) for y in range(q)]
    lines: List[set] = []
    if q == 4:
        for m in range(4):
            for c in range(4):
                lines.append({(x, gf4_mul(m, x) ^ c) for x in range(4)})
        for a in range(4):
            lines.append({(a, y) for y in range(4)})
    else:
        for m in range(q):
            for c in range(q):
                lines.append({(x, (m * x + c) % q) for x in range(q)})
        for a in range(q):
            lines.append({(a, y) for y in range(q)})
    return [[1 if pts[i] in lines[j] else 0 for j in range(len(lines))] for i in range(len(pts))]


def mat_mul(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> List[List[int]]:
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def transpose(A: Sequence[Sequence[int]]) -> List[List[int]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def check_bibd_axioms(N: Sequence[Sequence[int]], v: int, b: int, r: int, k: int, lam: int) -> None:
    assert len(N) == v and len(N[0]) == b
    assert v * r == b * k
    assert lam * (v - 1) == r * (k - 1)
    for row in N:
        assert sum(row) == r
    for j in range(b):
        assert sum(N[i][j] for i in range(v)) == k
    NNt = mat_mul(N, transpose(N))
    for i in range(v):
        for j in range(v):
            exp = r if i == j else lam
            assert NNt[i][j] == exp


def levi_operators(N: Sequence[Sequence[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]]]:
    """Return (A, L, Q) of the bipartite Levi graph Gamma(N)."""
    v = len(N)
    b = len(N[0])
    n = v + b
    r = sum(N[0])
    k = sum(N[i][0] for i in range(v))
    A = [[0] * n for _ in range(n)]
    L = [[0] * n for _ in range(n)]
    Q = [[0] * n for _ in range(n)]
    for i in range(v):
        L[i][i] = r
        Q[i][i] = r
    for j in range(b):
        L[v + j][v + j] = k
        Q[v + j][v + j] = k
    for i in range(v):
        for j in range(b):
            if N[i][j]:
                A[i][v + j] = 1
                A[v + j][i] = 1
                L[i][v + j] = -1
                L[v + j][i] = -1
                Q[i][v + j] = 1
                Q[v + j][i] = 1
    return A, L, Q


def distance_matrix_bfs(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    adj = [[j for j in range(n) if A[i][j]] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        assert all(d >= 0 for d in dist)
        D[s] = dist
    return D


def padic_val(x: int, p: int) -> int:
    if x == 0:
        return -1
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def padic_snf_profile(diag: Sequence[int], p: int) -> List[int]:
    return [padic_val(x, p) for x in diag]


def sts13_pair() -> Tuple[List[List[int]], List[List[int]]]:
    """Return cyclic STS(13) and Pasch-switched non-isomorphic STS(13)."""
    blocks_a = [
        {(0 + s) % 13, (1 + s) % 13, (4 + s) % 13} for s in range(13)
    ] + [
        {(0 + s) % 13, (2 + s) % 13, (7 + s) % 13} for s in range(13)
    ]
    # Explicit Pasch configuration in cyclic STS(13): indices 0, 13, 15, 20 on {0,1,2,4,7,9}
    # {0,1,4}, {0,2,7}, {2,4,9}, {1,7,9} -> switch to {0,1,7}, {0,2,4}, {1,4,9}, {2,7,9}
    old_idx = {0, 13, 15, 20}
    blocks_b = [blocks_a[i] for i in range(26) if i not in old_idx] + [
        {0, 1, 7}, {0, 2, 4}, {1, 4, 9}, {2, 7, 9}
    ]
    na = [[1 if pt in blk else 0 for blk in blocks_a] for pt in range(13)]
    nb = [[1 if pt in blk else 0 for blk in blocks_b] for pt in range(13)]
    return na, nb


def sts15_pair() -> Tuple[List[List[int]], List[List[int]]]:
    """Return PG(3,2) = STS(15)_A and Pasch-switched STS(15)_B."""
    import itertools
    pts = list(range(1, 16))
    blocks_a: List[set] = []
    seen = set()
    for a, b in itertools.combinations(pts, 2):
        t = tuple(sorted((a, b, a ^ b)))
        if t not in seen:
            seen.add(t)
            blocks_a.append(set(t))
    # Pasch configuration on {1,2,3,4,5,6} -> swap 4 triples preserving pairs
    pasch_idx = [i for i, blk in enumerate(blocks_a) if blk.issubset({1, 2, 3, 4, 5, 6, 7})][:4]
    # Deterministic Pasch search on first 4 triples spanning 6 pts
    comb = None
    for idx in itertools.combinations(range(len(blocks_a)), 4):
        pts6 = set().union(*(blocks_a[i] for i in idx))
        if len(pts6) == 6:
            comb = idx
            ps = sorted(pts6)
            break
    assert comb is not None
    old_pairs = {frozenset(p) for i in comb for p in itertools.combinations(blocks_a[i], 2)}
    all_tr = [set(t) for t in itertools.combinations(ps, 3)]
    blocks_b = None
    for cand in itertools.combinations(range(len(all_tr)), 4):
        cbl = [all_tr[i] for i in cand]
        if any(c in [blocks_a[j] for j in comb] for c in cbl):
            continue
        cpairs = [frozenset(p) for c in cbl for p in itertools.combinations(c, 2)]
        if len(cpairs) == 12 and set(cpairs) == old_pairs:
            blocks_b = [blocks_a[i] for i in range(len(blocks_a)) if i not in comb] + cbl
            break
    assert blocks_b is not None
    na = [[1 if pt in blk else 0 for blk in blocks_a] for pt in pts]
    nb = [[1 if pt in blk else 0 for blk in blocks_b] for pt in pts]
    return na, nb


def cyclic_2_7_14_6_3_2() -> List[List[int]]:
    """Explicit 2-(7, 14, 6, 3, 2) BIBD (doubled Fano base {0,1,3} & {0,2,6} mod 7)."""
    blocks = [{(0 + s) % 7, (1 + s) % 7, (3 + s) % 7} for s in range(7)] + [
        {(0 + s) % 7, (2 + s) % 7, (6 + s) % 7} for s in range(7)
    ]
    return [[1 if pt in blk else 0 for blk in blocks] for pt in range(7)]


def design_2_6_10_5_3_2() -> List[List[int]]:
    """Explicit 2-(6, 10, 5, 3, 2) BIBD with gcd(r,k)=gcd(5,3)=1 and lambda=2."""
    # Classical projective icosahedron design on 6 antipodal pairs:
    blocks = [
        {0, 1, 2}, {0, 1, 3}, {0, 2, 4}, {0, 3, 5}, {0, 4, 5},
        {1, 2, 5}, {1, 3, 4}, {1, 4, 5}, {2, 3, 4}, {2, 3, 5},
    ]
    return [[1 if pt in blk else 0 for blk in blocks] for pt in range(6)]


def complete_graph_laplacian(v: int) -> List[List[int]]:
    return [[(v - 1 if i == j else -1) for j in range(v)] for i in range(v)]


def block_diag(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> List[List[int]]:
    m, n = len(A), len(B)
    res = [[0] * (m + n) for _ in range(m + n)]
    for i in range(m):
        for j in range(m):
            res[i][j] = A[i][j]
    for i in range(n):
        for j in range(n):
            res[m + i][m + j] = B[i][j]
    return res


def diag_count_str(seq: Sequence[int]) -> str:
    cnt = Counter(seq)
    parts: List[str] = []
    for val in sorted(k for k in cnt if k > 0):
        c = cnt[val]
        parts.append(f"{val}^{c}" if c > 1 else str(val))
    if cnt.get(0, 0) > 0:
        c = cnt[0]
        parts.append(f"0^{c}" if c > 1 else "0")
    return "(" + ", ".join(parts) + ")"


def f2_rank(M: Sequence[Sequence[int]]) -> int:
    A = [[x & 1 for x in row] for row in M]
    m = len(A)
    n = len(A[0])
    rank = 0
    for col in range(n):
        piv = next((r for r in range(rank, m) if A[r][col] == 1), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        for r in range(m):
            if r != rank and A[r][col] == 1:
                for c in range(col, n):
                    A[r][c] ^= A[rank][c]
        rank += 1
    return rank


def main() -> int:
    s1 = s2 = s3 = 0
    bibd_summary: Dict[str, Dict] = {}

    # Suite 1: Theorem 2.1 -- Prime-away Levi-Laplacian collapse & dual Schur complement
    bibd_cases = [
        ("STS(13)_A", *sts13_pair()[:1], 13, 26, 6, 3, 1, (2, 5, 13), ()),
        ("STS(13)_B", sts13_pair()[1], 13, 26, 6, 3, 1, (2, 5, 13), ()),
        ("STS(15)_PG32", sts15_pair()[0], 15, 35, 7, 3, 1, (2, 5, 7), (3,)),
        ("STS(15)_Pasch", sts15_pair()[1], 15, 35, 7, 3, 1, (2, 5, 7), (3,)),
        ("BIBD(7,14,6,3,2)", cyclic_2_7_14_6_3_2(), 7, 14, 6, 3, 2, (2, 5, 7), ()),
        ("BIBD(6,10,5,3,2)", design_2_6_10_5_3_2(), 6, 10, 5, 3, 2, (2, 5, 7), (3,)),
    ]
    snf_cache: Dict[str, List[int]] = {}
    snfN_cache: Dict[str, List[int]] = {}
    for name, N, v, b, r, k, lam, p_away, p_at_k in bibd_cases:
        check_bibd_axioms(N, v, b, r, k, lam)
        A_bip, L, Q = levi_operators(N)
        # Verify unimodular sign-flip equivalence Q = S * L * S for S = diag(I_v, -I_b) and full SNF(L) == SNF(Q)
        nv = v + b
        for ii in range(nv):
            si = 1 if ii < v else -1
            for jj in range(nv):
                sj = 1 if jj < v else -1
                assert Q[ii][jj] == si * L[ii][jj] * sj
        snN = snf_diag(N)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        assert snL == snQ, f"Bipartite L!=Q on {name}"
        snf_cache[name] = snL
        snfN_cache[name] = snN
        s1 += 1

        # Compare against I_b (+) lam * L(K_v) at all p nmid k
        LKv = [[lam * x for x in row] for row in complete_graph_laplacian(v)]
        rhs_away = [1] * b + snf_diag(LKv)
        for p in p_away:
            assert k % p != 0
            assert padic_snf_profile(snL, p) == padic_snf_profile(rhs_away, p), f"Thm2.1(i) fail {name} p={p}"
            s1 += 1

        # Dual Schur complement M(N) = kr I_b - N^T N when p nmid r
        NtN = mat_mul(transpose(N), N)
        M_dual = [[(k * r if i == j else 0) - NtN[i][j] for j in range(b)] for i in range(b)]
        rhs_dual = [1] * v + snf_diag(M_dual)
        for p in p_at_k:
            assert r % p != 0
            assert padic_snf_profile(snL, p) == padic_snf_profile(rhs_dual, p), f"Thm2.1(ii) fail {name} p={p}"
            s1 += 1

        entry_bibd: Dict[str, object] = {
            "v": v, "b": b, "r": r, "k": k, "lam": lam,
            "snf_N": diag_count_str(snN),
            "snf_L": diag_count_str(snL),
        }
        if name.startswith("STS(15)"):
            snD_bibd = snf_diag(distance_matrix_bfs(A_bip))
            assert snD_bibd == [1, 1] + [2] * 47 + [1498], f"STS(15) D fail {name}"
            entry_bibd["snf_D"] = diag_count_str(snD_bibd)
            s1 += 1
        bibd_summary[name] = entry_bibd

    # Explicit STS(15) structural contrast: N separates PG(3,2) from Pasch at p=2, while L/Q are completely invariant!
    assert snfN_cache["STS(15)_PG32"] != snfN_cache["STS(15)_Pasch"]
    assert snf_cache["STS(15)_PG32"] == snf_cache["STS(15)_Pasch"]
    assert snf_cache["STS(13)_A"] == snf_cache["STS(13)_B"]
    s1 += 3

    # Suite 2: Theorem 3.1 -- All-q Global Integer SNF for AG(2, q), q in {2, 3, 4, 5, 7}
    ag_summary: Dict[str, Dict] = {}
    for q in (2, 3, 4, 5, 7):
        v = q * q
        b = q * q + q
        r = q + 1
        k = q
        N = ag2q_incidence(q)
        check_bibd_axioms(N, v, b, r, k, 1)
        A, L, Q = levi_operators(N)
        snN = snf_diag(N)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        assert snL == snQ
        # Verify N^T N = q I_b + (J_{q+1} - I_{q+1}) (x) J_q
        NtN = mat_mul(transpose(N), N)
        M_ag = [[q * (q + 1) * (1 if i == j else 0) - NtN[i][j] for j in range(b)] for i in range(b)]
        for i in range(b):
            for j in range(b):
                same_cls = (i // q) == (j // q)
                exp_ntn = q if i == j else (0 if same_cls else 1)
                assert NtN[i][j] == exp_ntn
                exp_mag = (q * q if i == j else 0) + (1 if same_cls else 0) - 1
                assert M_ag[i][j] == exp_mag
        s2 += 1

        # Global closed-form SNF(L) = (1^{q^2+q}, q, (q^2)^{q^2-q-2}, (q^3)^q, 0)
        expected_L = (
            [1] * (q * q + q)
            + [q]
            + [q * q] * (q * q - q - 2)
            + [q * q * q] * q
            + [0]
        )
        assert snL == expected_L, f"Thm3.1 mismatch q={q}"
        if q <= 5:
            snM = snf_diag(M_ag)
            for p in (2, 3, 5, 7):
                if q % p == 0:
                    assert padic_snf_profile(snL, p) == padic_snf_profile([1] * v + snM, p)
        else:
            # Verify nullvector 1_b in ker(M_AG(7)) and 42 difference eigenvectors M_AG(7) w = 49 w
            assert all(sum(row) == 0 for row in M_ag)
            for c in range(8):
                for j in range(1, 7):
                    w = [0] * b
                    w[c * 7] = 1
                    w[c * 7 + j] = -1
                    Mw = [sum(M_ag[i][k2] * w[k2] for k2 in range(b)) for i in range(b)]
                    assert Mw == [49 * x for x in w]
            # Verify 7-dimensional parallel-class quotient eigenspace: M_AG(7) (u (x) 1_7) = 56 (u (x) 1_7)
            for c in range(1, 8):
                u = [0] * b
                for j in range(7):
                    u[j] = 1
                    u[c * 7 + j] = -1
                Mu = [sum(M_ag[i][k2] * u[k2] for k2 in range(b)) for i in range(b)]
                assert Mu == [56 * x for x in u]
            snM = []
        s2 += 2

        if q == 4:
            # Composite q=4: N has 2-torsion (1^9, 2^2, 4^5), which completely vanishes in L/Q
            assert snN == [1] * 9 + [2] * 2 + [4] * 5
            s2 += 1

        # Suite 3: Theorem 4.1 -- Diameter-4 Distance Matrix D(Gamma(AG(2, q)))
        D_bfs = distance_matrix_bfs(A)
        # Verify closed-form block formula for D
        n_tot = v + b
        D_blk = [[0] * n_tot for _ in range(n_tot)]
        for i in range(v):
            for j in range(v):
                D_blk[i][j] = 0 if i == j else 2
        for i in range(v):
            for j in range(b):
                val = 1 if N[i][j] == 1 else 3
                D_blk[i][v + j] = val
                D_blk[v + j][i] = val
        for i in range(b):
            for j in range(b):
                if i == j:
                    D_blk[v + i][v + j] = 0
                elif (i // q) == (j // q):
                    D_blk[v + i][v + j] = 4
                else:
                    D_blk[v + i][v + j] = 2
        assert D_bfs == D_blk
        s3 += 1

        # Verify parallel-class eigenvectors (0_v, u (x) 1_q) with sum(u)=0 give eigenvalue 2(q-2)
        lam_par = 2 * (q - 2)
        for c in range(1, q + 1):
            vec = [0] * n_tot
            for j in range(q):
                vec[v + j] = 1
                vec[v + c * q + j] = -1
            Dw = [sum(D_blk[i][k2] * vec[k2] for k2 in range(n_tot)) for i in range(n_tot)]
            assert Dw == [lam_par * x for x in vec]
        s3 += 1

        # Verify 2x2 Perron quotient P_2(q)
        P2 = [
            [2 * q * q - 2, 3 * q * q + q - 2],
            [3 * q * q - 2 * q, 2 * q * q + 4 * q - 4],
        ]
        c_cubic = 5 * q * q * q - 16 * q * q + 20 * q - 8
        detP2 = P2[0][0] * P2[1][1] - P2[0][1] * P2[1][0]
        assert detP2 == -(q + 1) * c_cubic
        # Check D action on (1_v, 0) and (0, 1_b)
        v1 = [1] * v + [0] * b
        v2 = [0] * v + [1] * b
        Dv1 = [sum(D_blk[i][k2] * v1[k2] for k2 in range(n_tot)) for i in range(n_tot)]
        Dv2 = [sum(D_blk[i][k2] * v2[k2] for k2 in range(n_tot)) for i in range(n_tot)]
        assert Dv1[:v] == [P2[0][0]] * v and Dv1[v:] == [P2[1][0]] * b
        assert Dv2[:v] == [P2[0][1]] * v and Dv2[v:] == [P2[1][1]] * b
        s3 += 1

        # Verify F_2-rank = 2 and SNF(D)
        assert f2_rank(D_blk) == 2
        snD = snf_diag(D_blk)
        assert snD[:2] == [1, 1]
        assert all(x % 2 == 0 for x in snD[2:])
        if q == 2:
            assert snD == [1, 1, 2, 2, 8, 0, 0, 0, 0, 0]
            assert snD.count(0) == q * q + q - 1
        elif q in (3, 5, 7):
            top_exp = 2 * abs(q - 2) * (q + 1) * abs(c_cubic)
            assert snD == [1, 1] + [2] * (q * q - 1) + [2 * (q - 2)] * (q * q + q - 2) + [top_exp]
        else:  # q == 4
            assert snD == [1, 1] + [2] * 14 + [4] * 18 + [8, 680]
        s3 += 2

        sign_exp = 1 if (q * q) % 2 == 0 else -1
        det_closed = sign_exp * (q + 1) * c_cubic * (2 ** (2 * q * q + q - 2)) * ((q - 2) ** (q * q + q - 1))
        if q <= 4:
            det_exact = bareiss_det(D_blk)
            assert det_exact == det_closed
        else:
            # Verify unsigned product of SNF(D) equals |det_closed|
            prod_snf = 1
            for x in snD:
                prod_snf *= x
            assert prod_snf == abs(det_closed)
        s3 += 1

        ag_summary[str(q)] = {
            "v": v, "b": b, "n": n_tot,
            "snf_N": diag_count_str(snN),
            "snf_L": diag_count_str(snL),
            "snf_M": diag_count_str(snM),
            "snf_D": diag_count_str(snD),
            "det_D": str(det_closed),
            "top_D": snD[-1],
            "c_cubic": c_cubic,
        }

    # Suite 4: AST Purity check
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, (ast.Div, ast.AugAssign)) and (
            isinstance(node, ast.Div) or isinstance(node.op, ast.Div)
        ):
            divs += 1
    assert floats == 0 and divs == 0
    s4 = 1

    total = s1 + s2 + s3 + s4
    out = {
        "suites": {"S1_bibd_schur": s1, "S2_ag2q_snf": s2, "S3_distance_spectrum_det": s3, "S4_ast_purity": s4},
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "bibd_summary": bibd_summary,
        "ag_summary": ag_summary,
    }
    DATA_DIR.joinpath("f138_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F138_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
