# SPDX-License-Identifier: MIT
"""
Pure-integer exact verification for F140:
Symplectic Generalized Quadrangles W(q), Non-Isomorphic Dual Parabolic Quadrics Q(4,q),
Asymmetric Dual Polar Spaces Q(5,2)/H(3,4), and Grassmann G_2(4,2).
Zero floating-point literals, zero division operators (/), AST-checked.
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


def snf_diag(mat: Sequence[Sequence[int]]) -> List[int]:
    """Exact pure-integer Smith normal form with unit-pivot fast path."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [list(row) for row in mat]
    diag: List[int] = []
    r = 0
    limit = m if m < n else n
    while r < limit:
        while True:
            best_abs = 0
            best_pos = (-1, -1)
            for i in range(r, m):
                row_i = A[i]
                for j in range(r, n):
                    v = abs(row_i[j])
                    if v != 0 and (best_abs == 0 or v < best_abs):
                        best_abs = v
                        best_pos = (i, j)
                        if v == 1:
                            break
                if best_abs == 1:
                    break
            if best_pos[0] == -1:
                diag.extend([0] * (limit - r))
                return diag
            pi, pj = best_pos
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for row in A:
                    row[r], row[pj] = row[pj], row[r]
            if A[r][r] < 0:
                row_r = A[r]
                for j in range(r, n):
                    row_r[j] = -row_r[j]
            piv = A[r][r]
            if piv == 1:
                row_r = A[r]
                nz_cols = [j for j in range(r + 1, n) if row_r[j] != 0]
                for i in range(r + 1, m):
                    c = A[i][r]
                    if c != 0:
                        row_i = A[i]
                        row_i[r] = 0
                        for j in nz_cols:
                            row_i[j] -= c * row_r[j]
                for j in nz_cols:
                    row_r[j] = 0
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


def gf2_rank(mat: Sequence[Sequence[int]]) -> int:
    """Exact rank over F_2 using pure-integer Gaussian elimination."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [[x & 1 for x in row] for row in mat]
    rk = 0
    for c in range(n):
        piv = -1
        for r in range(rk, m):
            if A[r][c] == 1:
                piv = r
                break
        if piv == -1:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(rk + 1, m):
            if A[r][c] == 1:
                for j in range(c, n):
                    A[r][j] ^= A[rk][j]
        rk += 1
    return rk


def distance_from_adj(A: Sequence[Sequence[int]]) -> List[List[int]]:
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
        assert all(x >= 0 for x in dist)
        D[s] = dist
    return D


def lqd_from_adj(A: Sequence[Sequence[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]]]:
    n = len(A)
    deg = sum(A[0])
    L = [[deg if i == j else -A[i][j] for j in range(n)] for i in range(n)]
    Q = [[deg if i == j else A[i][j] for j in range(n)] for i in range(n)]
    D = distance_from_adj(A)
    return L, Q, D


def f4_mul(a: int, b: int) -> int:
    res = 0
    for i in range(2):
        if (a >> i) & 1:
            for j in range(2):
                if (b >> j) & 1:
                    d = i + j
                    res ^= 3 if d == 2 else (1 << d)
    return res


def build_wq(q: int) -> Tuple[List[List[int]], List[List[int]]]:
    """Return (adjacency matrix A, point-line incidence matrix N_inc) of W(q)."""
    pts: List[Tuple[int, int, int, int]] = []
    seen = set()
    if q == 4:
        inv4 = {1: 1, 2: 3, 3: 2}
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    for d in range(4):
                        vec = (a, b, c, d)
                        if vec == (0, 0, 0, 0):
                            continue
                        for t in vec:
                            if t != 0:
                                inv = inv4[t]
                                norm = tuple(f4_mul(x, inv) for x in vec)
                                break
                        if norm not in seen:
                            seen.add(norm)
                            pts.append(norm)
        n_pts = len(pts)
        pt_idx = {v: idx for idx, v in enumerate(pts)}
        A = [[0] * n_pts for _ in range(n_pts)]
        lines_set = set()
        for i in range(n_pts):
            x = pts[i]
            for j in range(i + 1, n_pts):
                y = pts[j]
                s = f4_mul(x[0], y[1]) ^ f4_mul(x[1], y[0]) ^ f4_mul(x[2], y[3]) ^ f4_mul(x[3], y[2])
                if s == 0:
                    A[i][j] = A[j][i] = 1
                    line_pts = [i]
                    for c in (0, 1, 2, 3):
                        w = tuple(y[t] ^ f4_mul(c, x[t]) for t in range(4))
                        for comp in w:
                            if comp != 0:
                                inv = inv4[comp]
                                nw = tuple(f4_mul(z, inv) for z in w)
                                break
                        line_pts.append(pt_idx[nw])
                    lines_set.add(tuple(sorted(line_pts)))
        lines_list = sorted(lines_set)
        N_inc = [[0] * len(lines_list) for _ in range(n_pts)]
        for col_idx, lp in enumerate(lines_list):
            for p_idx in lp:
                N_inc[p_idx][col_idx] = 1
        return A, N_inc
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    vec = (a, b, c, d)
                    if vec == (0, 0, 0, 0):
                        continue
                    for t in vec:
                        if t != 0:
                            inv = pow(t, -1, q)
                            norm = tuple((x * inv) % q for x in vec)
                            break
                    if norm not in seen:
                        seen.add(norm)
                        pts.append(norm)
    n_pts = len(pts)
    A = [[0] * n_pts for _ in range(n_pts)]
    for i in range(n_pts):
        x = pts[i]
        for j in range(i + 1, n_pts):
            y = pts[j]
            if (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q == 0:
                A[i][j] = A[j][i] = 1
    N_inc: List[List[int]] = []
    if q <= 5:
        lines = set()
        for i in range(n_pts):
            row_i = A[i]
            for j in range(i + 1, n_pts):
                if row_i[j]:
                    row_j = A[j]
                    ln = [i, j] + [k for k in range(n_pts) if row_i[k] and row_j[k]]
                    lines.add(tuple(sorted(ln)))
        lines_s = sorted(lines)
        N_inc = [[0] * len(lines_s) for _ in range(n_pts)]
        for col, ln in enumerate(lines_s):
            for row in ln:
                N_inc[row][col] = 1
    return A, N_inc


def build_q4q(p: int) -> List[List[int]]:
    """Return adjacency matrix A of parabolic quadric Q(4, p) for odd prime p."""
    pts: List[Tuple[int, int, int, int, int]] = []
    seen = set()
    for x0 in range(p):
        for x1 in range(p):
            for x2 in range(p):
                for x3 in range(p):
                    for x4 in range(p):
                        vec = (x0, x1, x2, x3, x4)
                        if vec == (0, 0, 0, 0, 0):
                            continue
                        if (x0 * x0 + x1 * x2 + x3 * x4) % p != 0:
                            continue
                        for t in vec:
                            if t != 0:
                                inv = pow(t, -1, p)
                                norm = tuple((u * inv) % p for u in vec)
                                break
                        if norm not in seen:
                            seen.add(norm)
                            pts.append(norm)
    N = len(pts)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        x = pts[i]
        for j in range(i + 1, N):
            y = pts[j]
            if (2 * x[0] * y[0] + x[1] * y[2] + x[2] * y[1] + x[3] * y[4] + x[4] * y[3]) % p == 0:
                A[i][j] = A[j][i] = 1
    return A


def build_q52_and_h34() -> Tuple[List[List[int]], List[List[int]], List[List[int]]]:
    """Return (A(Q(5,2)), A(H(3,4)), incidence N in {0,1}^{27x45})."""
    qpts = [
        [(m >> i) & 1 for i in range(6)]
        for m in range(1, 64)
        if ((m & 1) * ((m >> 1) & 1) + ((m >> 2) & 1) * ((m >> 3) & 1)
            + ((m >> 4) & 1) ** 2 + ((m >> 4) & 1) * ((m >> 5) & 1) + ((m >> 5) & 1) ** 2) % 2 == 0
    ]
    A_q52 = [[0] * 27 for _ in range(27)]
    lines = set()
    for i in range(27):
        for j in range(i + 1, 27):
            z = [qpts[i][k] ^ qpts[j][k] for k in range(6)]
            if (z[0] * z[1] + z[2] * z[3] + z[4] ** 2 + z[4] * z[5] + z[5] ** 2) % 2 == 0:
                A_q52[i][j] = A_q52[j][i] = 1
                k_idx = qpts.index(z)
                lines.add(tuple(sorted((i, j, k_idx))))
    lines_s = sorted(lines)
    N_inc = [[0] * 45 for _ in range(27)]
    for col, ln in enumerate(lines_s):
        for row in ln:
            N_inc[row][col] = 1
    # Collinearity on 45 lines: two lines intersect iff column dot product == 1
    A_h34 = [[0] * 45 for _ in range(45)]
    for b1 in range(45):
        for b2 in range(b1 + 1, 45):
            if sum(N_inc[p][b1] * N_inc[p][b2] for p in range(27)) == 1:
                A_h34[b1][b2] = A_h34[b2][b1] = 1
    return A_q52, A_h34, N_inc


def build_grassmann_g242() -> List[List[int]]:
    vecs = [x for x in range(1, 16)]
    subs = sorted({tuple(sorted((a, b, a ^ b))) for a in vecs for b in vecs if a < b})
    N = len(subs)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        si = set(subs[i])
        for j in range(i + 1, N):
            if len(si & set(subs[j])) == 1:
                A[i][j] = A[j][i] = 1
    return A


def levi_laplacian(N_inc: Sequence[Sequence[int]], r_deg: int, k_deg: int) -> List[List[int]]:
    v = len(N_inc)
    b = len(N_inc[0])
    L_lev = [[r_deg if i == j else 0 for j in range(v)] + [-N_inc[i][col] for col in range(b)] for i in range(v)]
    L_lev += [[-N_inc[row][i] for row in range(v)] + [k_deg if i == j else 0 for j in range(b)] for i in range(b)]
    return L_lev


def wq_theory_L(q: int) -> List[int]:
    N = (q + 1) * (q * q + 1)
    g = (q * (q * q + 1)) // 2
    s1 = q * q + 1
    top = s1 * (q + 1) * (q + 1)
    return sorted([1] * (g + 1) + [s1] * (q * q - 1) + [N] + [top] * (g - 1)) + [0]


def wq_theory_Q(q: int) -> List[int]:
    g = (q * (q * q + 1)) // 2
    s_mid = q * q + 2 * q - 1
    s_top = (q * q - 1) * s_mid
    return sorted([1] * (g + 1) + [s_mid] * (q * q - 1) + [(q + 1) * s_mid] + [s_top] * (g - 1) + [2 * q * s_top])


def p_local_strip_pow2(seq: Sequence[int]) -> List[int]:
    """Remove powers of 2 from invariant factors to verify odd-part equality between duals."""
    out = []
    for x in seq:
        if x == 0:
            out.append(0)
            continue
        t = x
        while t % 2 == 0:
            t //= 2
        out.append(t)
    return sorted(y for y in out if y != 0) + ([0] * out.count(0))


def main() -> int:
    s1 = s2 = s3 = 0
    wq_summary: Dict[str, Dict] = {}
    dual_split_summary: Dict[str, Dict] = {}
    polar_summary: Dict[str, Dict] = {}

    # Suite 1: Symplectic W(q) for q in {2, 3, 4, 5}
    wq_cache: Dict[int, Tuple[List[List[int]], List[List[int]], List[int], List[int], List[int]]] = {}
    for q in (2, 3, 4, 5):
        A, N_inc = build_wq(q)
        N = (q + 1) * (q * q + 1)
        assert len(A) == N
        L, Q, D = lqd_from_adj(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL == wq_theory_L(q), f"W({q}) L fail"
        assert snQ == wq_theory_Q(q), f"W({q}) Q fail"
        g = (q * (q * q + 1)) // 2
        f = (q * (q + 1) * (q + 1)) // 2
        assert snD[: g + 1] == [1] * (g + 1)
        wq_cache[q] = (A, N_inc, snL, snQ, snD)
        s1 += 4
        levi_str = "--"
        snf_n_str = "--"
        if N_inc:
            # Verify N N^T = (q+1) I + A(W(q))
            for i in range(N):
                for j in range(N):
                    val = sum(N_inc[i][c] * N_inc[j][c] for c in range(N))
                    exp = (q + 1) if i == j else A[i][j]
                    assert val == exp
            snN = snf_diag(N_inc)
            if q == 4:
                assert snN == [1] * 50 + [2] + [0] * 34
            else:
                assert snN == [1] * (f + 1) + [0] * g
            snf_n_str = diag_count_str(snN)
            s1 += 2
            if q <= 3:
                L_lev = levi_laplacian(N_inc, q + 1, q + 1)
                snLev = snf_diag(L_lev)
                levi_str = diag_count_str(snLev)
                assert snLev[: 2 * (f + 1)] == [1] * (2 * (f + 1))
                assert snLev[-2] == N * (q + 1) and snLev[-1] == 0
                s1 += 2
        wq_summary[f"W({q})"] = {
            "q": q, "N": N, "f": f, "g": g,
            "snf_N": snf_n_str,
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
            "snf_L_levi": levi_str,
        }

    # Suite 2: Non-Isomorphic Dual Splitting W(q) vs Q(4, q) for odd primes q in {3, 5}
    for q in (3, 5):
        A_w, N_inc, snLw, snQw, snDw = wq_cache[q]
        A_q = build_q4q(q)
        N = (q + 1) * (q * q + 1)
        assert len(A_q) == N
        Lq, Qq, Dq = lqd_from_adj(A_q)
        snLq, snQq, snDq = snf_diag(Lq), snf_diag(Qq), snf_diag(Dq)

        # Verify shared odd-prime localizations away from p = 2
        assert p_local_strip_pow2(snLw) == p_local_strip_pow2(snLq)
        assert p_local_strip_pow2(snQw) == p_local_strip_pow2(snQq)
        assert p_local_strip_pow2(snDw) == p_local_strip_pow2(snDq)
        s2 += 3

        # Exact delta_q = g - q^2 = q*(q-1)^2 // 2 split across L, Q, D
        g = (q * (q * q + 1)) // 2
        f = (q * (q + 1) * (q + 1)) // 2
        delta_q = (q * (q - 1) * (q - 1)) // 2
        assert delta_q == g - q * q
        assert snLw.count(1) == g + 1 and snLq.count(1) == q * q + 1 and snLq.count(2) == delta_q
        assert snQw.count(1) == g + 1 and snQq.count(1) == q * q + 1 and snQq.count(2) == delta_q
        assert snDw.count(1) == g + 1 and snDq.count(1) == q * q + 1 and snDq.count(2) == delta_q

        # Verify block/top halving across ALL THREE operators L, Q, D:
        s_top_L = (q * q + 1) * (q + 1) * (q + 1)
        assert snLw.count(s_top_L) == g - 1
        assert snLq.count(s_top_L // 2) == delta_q and snLq.count(s_top_L) == q * q - 1

        m_q = q * q + 2 * q - 1
        s_pen_Q = (q * q - 1) * m_q
        assert snQw.count(s_pen_Q) == g - 1
        exp_half_pen_Q = delta_q + 1 if (q * q - 1) // 2 == q + 1 else delta_q
        assert snQq.count(s_pen_Q // 2) == exp_half_pen_Q and snQq.count(s_pen_Q) == q * q - 1
        assert snQw[-1] == 2 * q * s_pen_Q and snQq[-1] == 2 * q * s_pen_Q

        if q == 3:
            assert snDw.count(8) == g and snDq.count(4) == (q * q - 1) + delta_q and snDq.count(8) == q * q
            assert snDw[-1] == 264 and snDq[-1] == 264
        else:
            assert snDw.count(24) == g - 1 and snDq.count(12) == delta_q + 1 and snDq.count(24) == q * q - 1
            assert snDw[-1] == 3360 and snDq[-1] == 3360

        # Direct F_2 rank of N_inc (no hardcoding!) vs N N^T and N^T N
        rk_N_2 = gf2_rank(N_inc)
        assert rk_N_2 == f + 1
        NNt_mod2 = [[((q + 1 if i == j else A_w[i][j]) & 1) for j in range(N)] for i in range(N)]
        NtN_mod2 = [[((q + 1 if i == j else A_q[i][j]) & 1) for j in range(N)] for i in range(N)]
        rk_w_2 = gf2_rank(NNt_mod2)
        rk_q_2 = gf2_rank(NtN_mod2)
        assert rk_w_2 == g + 1 and rk_q_2 == q * q + 1
        assert (rk_N_2 - rk_q_2) - (rk_N_2 - rk_w_2) == delta_q
        s2 += 12

        dual_split_summary[f"q={q}"] = {
            "q": q, "N": N, "g": g, "delta_q": delta_q,
            "rk2_N": rk_N_2, "rk2_NNt_W": rk_w_2, "rk2_NtN_Q": rk_q_2,
            "W_snf_L": diag_count_str(snLw), "Q4_snf_L": diag_count_str(snLq),
            "W_snf_Q": diag_count_str(snQw), "Q4_snf_Q": diag_count_str(snQq),
            "W_snf_D": diag_count_str(snDw), "Q4_snf_D": diag_count_str(snDq),
        }

    # Suite 3: Asymmetric Polar GQ(2,4) Q(5,2) vs GQ(4,2) H(3,4) and Grassmann G_2(4,2)
    A_q52, A_h34, N_52 = build_q52_and_h34()
    snN52 = snf_diag(N_52)
    assert snN52 == [1] * 21 + [0] * 6
    L_lev52 = levi_laplacian(N_52, 5, 3)
    sn_lev52 = snf_diag(L_lev52)
    assert diag_count_str(sn_lev52) == "(1^42, 3^10, 9^5, 27^8, 135^6, 0)"

    Lq52, Qq52, Dq52 = lqd_from_adj(A_q52)
    Lh34, Qh34, Dh34 = lqd_from_adj(A_h34)
    sn_q52 = (snf_diag(Lq52), snf_diag(Qq52), snf_diag(Dq52))
    sn_h34 = (snf_diag(Lh34), snf_diag(Qh34), snf_diag(Dh34))
    assert diag_count_str(sn_q52[0]) == "(1^7, 9^13, 45, 135^5, 0)"
    assert diag_count_str(sn_q52[1]) == "(1^7, 11^13, 55^6, 220)"
    assert diag_count_str(sn_q52[2]) == "(1^7, 3^14, 9^5, 378)"
    assert diag_count_str(sn_h34[0]) == "(1^15, 3^6, 15^4, 45^5, 135^14, 0)"
    assert diag_count_str(sn_h34[1]) == "(1^15, 3^5, 9^5, 45^6, 135^13, 1080)"
    assert diag_count_str(sn_h34[2]) == "(1^25, 5^19, 380)"

    A_g242 = build_grassmann_g242()
    Lg, Qg, Dg = lqd_from_adj(A_g242)
    sn_g = (snf_diag(Lg), snf_diag(Qg), snf_diag(Dg))
    assert diag_count_str(sn_g[0]) == "(1^13, 3^2, 21^6, 315^13, 0)"
    assert diag_count_str(sn_g[1]) == "(1^13, 3^2, 15^6, 315^13, 1260)"
    assert diag_count_str(sn_g[2]) == "(1^21, 5^13, 250)"
    s3 = 12

    polar_summary["Q(5,2)"] = {
        "N": 27, "deg": 10, "snf_L": diag_count_str(sn_q52[0]),
        "snf_Q": diag_count_str(sn_q52[1]), "snf_D": diag_count_str(sn_q52[2]),
        "snf_L_levi": diag_count_str(sn_lev52), "snf_N": diag_count_str(snN52),
    }
    polar_summary["H(3,4)"] = {
        "N": 45, "deg": 12, "snf_L": diag_count_str(sn_h34[0]),
        "snf_Q": diag_count_str(sn_h34[1]), "snf_D": diag_count_str(sn_h34[2]),
    }
    polar_summary["G_2(4,2)"] = {
        "N": 35, "deg": 18, "snf_L": diag_count_str(sn_g[0]),
        "snf_Q": diag_count_str(sn_g[1]), "snf_D": diag_count_str(sn_g[2]),
    }

    # Suite 4: AST Purity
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
        "suites": {"S1_symplectic_W": s1, "S2_dual_Q4q": s2, "S3_polar_duals_grassmann": s3, "S4_ast_purity": s4},
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "wq_summary": wq_summary,
        "dual_split_summary": dual_split_summary,
        "polar_summary": polar_summary,
    }
    DATA_DIR.joinpath("f140_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F140_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
