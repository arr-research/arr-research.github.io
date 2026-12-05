# SPDX-License-Identifier: MIT
"""Exact pure-integer verification for F139:
Integral Smith Normal Forms of Asymmetric Rook Laplacians, Arbitrary d-Dimensional
Hamming-Box Distance Matrices, and General Cartesian Rank Collapse.
"""
from __future__ import annotations

import ast
import itertools
import json
import math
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


def box_matrices(dims: Sequence[int]) -> Tuple[List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    """Return (A, L, Q, D) of the Cartesian product K_{n_1} [] ... [] K_{n_d}."""
    pts = list(itertools.product(*(range(n) for n in dims)))
    N = len(pts)
    deg = sum(n - 1 for n in dims)
    A = [[0] * N for _ in range(N)]
    D = [[0] * N for _ in range(N)]
    for i in range(N):
        pi = pts[i]
        for j in range(i + 1, N):
            pj = pts[j]
            hd = sum(1 for t in range(len(dims)) if pi[t] != pj[t])
            D[i][j] = hd
            D[j][i] = hd
            if hd == 1:
                A[i][j] = 1
                A[j][i] = 1
    L = [[deg if i == j else -A[i][j] for j in range(N)] for i in range(N)]
    Q = [[deg if i == j else A[i][j] for j in range(N)] for i in range(N)]
    return A, L, Q, D


def rook_laplacian_theory(m: int, n: int) -> List[int]:
    if m > n:
        m, n = n, m
    s = m + n
    g = math.gcd(m, n)
    ell = (m * n) // g
    vals = (
        [1] * (m + n - 2)
        + [s] * (m * n - 2 * m - 2 * n + 5)
        + [g * s] * (m - 2)
        + [n * s] * (n - m)
        + [ell * s] * (m - 2)
    )
    return sorted(vals) + [0]


def sorted_gcd_invariants(dims: Sequence[int]) -> List[int]:
    """Compute G_1 | G_2 | ... | G_{d-2} cleanly by sorting p-adic valuations per prime."""
    d = len(dims)
    primes = set()
    for x in dims:
        t = x
        p = 2
        while p * p <= t:
            while t % p == 0:
                primes.add(p)
                t //= p
            p += 1
        if t > 1:
            primes.add(t)
    gs = [1] * d
    for p in sorted(primes):
        vals = []
        for x in dims:
            v = 0
            t = x
            while t % p == 0:
                t //= p
                v += 1
            vals.append(v)
        vals.sort()
        for idx, e in enumerate(vals):
            gs[idx] *= p ** e
    return gs[: d - 2]


def phi_box(dims: Sequence[int]) -> int:
    """Exact integer Phi(n_1,...,n_d) = d * prod(n_i) - sum_j prod_{i!=j} n_i."""
    prod_all = 1
    for x in dims:
        prod_all *= x
    d = len(dims)
    sub_sum = sum(prod_all // x for x in dims)
    return d * prod_all - sub_sum


def box_distance_theory(dims: Sequence[int]) -> List[int]:
    d = len(dims)
    N = 1
    for x in dims:
        N *= x
    R = sum(x - 1 for x in dims)
    gs = sorted_gcd_invariants(dims)
    prod_g = 1
    for g in gs:
        prod_g *= g
    top = phi_box(dims) // prod_g
    return [1] * (R - d + 2) + gs + [top] + [0] * (N - R - 1)


def arrowhead_M(dims: Sequence[int]) -> List[List[int]]:
    d = len(dims)
    M = [[0] * (d + 1) for _ in range(d + 1)]
    for i, ni in enumerate(dims):
        M[0][i + 1] = ni - 1
        M[i + 1][0] = 1
        M[i + 1][i + 1] = -ni
    return M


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


def cartesian_adj(A1: Sequence[Sequence[int]], A2: Sequence[Sequence[int]]) -> List[List[int]]:
    n1, n2 = len(A1), len(A2)
    N = n1 * n2
    A = [[0] * N for _ in range(N)]
    for i1 in range(n1):
        for j1 in range(n2):
            u = i1 * n2 + j1
            for i2 in range(n1):
                for j2 in range(n2):
                    w = i2 * n2 + j2
                    if (i1 == i2 and A2[j1][j2]) or (j1 == j2 and A1[i1][i2]):
                        A[u][w] = 1
    return A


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


def main() -> int:
    s1 = s2 = s3 = 0
    rook_summary: Dict[str, Dict] = {}
    box_summary: Dict[str, Dict] = {}
    hamming_summary: Dict[str, Dict] = {}

    # Suite 1: Theorem 2.1 -- Asymmetric Rook's Graph K_m [] K_n across L, D, Q
    for m in range(2, 8):
        for n in range(m, 9):
            if m * n > 48:
                continue
            A, L, Q, D = box_matrices((m, n))
            snL = snf_diag(L)
            snD = snf_diag(D)
            snQ = snf_diag(Q)
            assert snL == rook_laplacian_theory(m, n), f"Rook L fail ({m},{n})"
            assert snD == [1] * (m + n - 2) + [2 * m * n - m - n] + [0] * ((m - 1) * (n - 1)), f"Rook D fail ({m},{n})"
            if m == 2 and n == 2:
                assert snQ == snL
            else:
                assert snQ[-1] > 0, f"Rook non-bipartite Q singular ({m},{n})"
            s1 += 3
            if (m, n) in ((2, 2), (2, 3), (3, 4), (3, 6), (4, 4), (4, 6), (5, 7)):
                rook_summary[f"{m}x{n}"] = {
                    "m": m, "n": n, "N": m * n,
                    "snf_L": diag_count_str(snL),
                    "snf_D": diag_count_str(snD),
                    "snf_Q": diag_count_str(snQ),
                }

    # Suite 2: Theorem 3.1 -- Arbitrary d-Dimensional Box Distance Tensor Collapse
    full_box_cases = [
        (2, 3, 4), (2, 3, 5), (2, 4, 6), (3, 4, 5),
        (3, 3, 6), (2, 2, 4), (2, 4, 4), (2, 2, 2, 4),
    ]
    for dims in full_box_cases:
        _, _, _, D = box_matrices(dims)
        snD = snf_diag(D)
        expD = box_distance_theory(dims)
        assert snD == expD, f"Box full D fail {dims}"
        snM = snf_diag(arrowhead_M(dims))
        d = len(dims)
        R = sum(x - 1 for x in dims)
        N = 1
        for x in dims:
            N *= x
        assert [1] * (R - d) + snM + [0] * (N - R - 1) == expD, f"Arrowhead mismatch {dims}"
        s2 += 2
        key = "x".join(str(x) for x in dims)
        box_summary[key] = {
            "dims": list(dims), "N": N, "rank": R + 1,
            "gs": sorted_gcd_invariants(dims),
            "phi": phi_box(dims),
            "snf_D": diag_count_str(expD),
        }

    # High-dimensional arrowhead checks up to 5D (N = 1,399,680 collapsed to 6x6!)
    arrow_only = [(3, 6, 9), (4, 4, 6), (2, 4, 4, 4), (2, 2, 4, 4), (3, 9, 9, 9), (2, 6, 10, 15), (6, 10, 15, 21), (4, 6, 10, 12), (6, 12, 18, 30, 36)]
    for dims in arrow_only:
        d = len(dims)
        R = sum(x - 1 for x in dims)
        N = 1
        for x in dims:
            N *= x
        expD = box_distance_theory(dims)
        snM = snf_diag(arrowhead_M(dims))
        assert [1] * (R - d) + snM + [0] * (N - R - 1) == expD
        s2 += 1
        key = "x".join(str(x) for x in dims)
        box_summary[key] = {
            "dims": list(dims), "N": N, "rank": R + 1,
            "gs": sorted_gcd_invariants(dims),
            "phi": phi_box(dims),
            "snf_D": diag_count_str(expD),
        }

    # Suite 3: Theorem 4.1 -- Uniform H(d, q) D-specialization, L vs Q bipartiteness, & General Cartesian Nullity
    for d, q in ((2, 2), (3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (4, 3), (2, 4), (3, 4), (2, 5), (3, 5)):
        dims = (q,) * d
        A, L, Q, D = box_matrices(dims)
        snD = snf_diag(D)
        N = q ** d
        R = d * (q - 1)
        expD = [1] * (R - (d - 2)) + [q] * (d - 2) + [d * q * (q - 1)] + [0] * (N - R - 1)
        assert snD == expD, f"H({d},{q}) D fail"
        assert expD == box_distance_theory(dims)
        s3 += 1
        if N <= 125:
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            if q == 2:
                assert snL == snQ
            else:
                assert snQ[-1] > 0
            s3 += 1
        hamming_summary[f"H({d},{q})"] = {
            "d": d, "q": q, "N": N, "rank_D": R + 1, "null_D": N - R - 1,
            "snf_D": diag_count_str(snD),
            "lq_checked": (N <= 125),
        }

    # General Cartesian D(G1 [] G2) nullity bound >= (n1 - 1)(n2 - 1) on 12 non-complete graphs
    def cycle_adj(k: int) -> List[List[int]]:
        return [[1 if (j == (i + 1) % k or j == (i - 1) % k) else 0 for j in range(k)] for i in range(k)]

    def path_adj(k: int) -> List[List[int]]:
        return [[1 if abs(i - j) == 1 else 0 for j in range(k)] for i in range(k)]

    def k23_adj() -> List[List[int]]:
        M = [[0] * 5 for _ in range(5)]
        for i in (0, 1):
            for j in (2, 3, 4):
                M[i][j] = M[j][i] = 1
        return M

    def wheel_adj(k: int) -> List[List[int]]:
        M = [[0] * (k + 1) for _ in range(k + 1)]
        for i in range(k):
            M[i][k] = M[k][i] = 1
            nxt = (i + 1) % k
            M[i][nxt] = M[nxt][i] = 1
        return M

    def petersen_adj() -> List[List[int]]:
        edges = [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
            (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
            (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
        ]
        M = [[0] * 10 for _ in range(10)]
        for u, w in edges:
            M[u][w] = M[w][u] = 1
        return M

    P3 = path_adj(3)
    P4 = path_adj(4)
    P5 = path_adj(5)
    C3 = cycle_adj(3)
    C4 = cycle_adj(4)
    C5 = cycle_adj(5)
    K3 = C3
    claw = [[0, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]]
    K23 = k23_adj()
    W5 = wheel_adj(4)
    Pet = petersen_adj()
    non_complete_pairs = [
        ("C3[]P3", C3, P3), ("C4[]K3", C4, K3), ("P3[]claw", P3, claw), ("C4[]claw", C4, claw),
        ("P4[]C5", P4, C5), ("P3[]P4", P3, P4), ("C5[]K3", C5, K3), ("P5[]C4", P5, C4),
        ("K23[]P3", K23, P3), ("W5[]P3", W5, P3), ("W5[]C4", W5, C4), ("Pet[]P3", Pet, P3),
    ]
    cartesian_summary: Dict[str, Dict] = {}
    for cname, A1, A2 in non_complete_pairs:
        n1, n2 = len(A1), len(A2)
        D_prod = distance_from_adj(cartesian_adj(A1, A2))
        sn_prod = snf_diag(D_prod)
        rk = sum(1 for x in sn_prod if x != 0)
        nl = sn_prod.count(0)
        assert rk <= n1 + n2 - 1
        assert nl >= (n1 - 1) * (n2 - 1)
        if cname == "P4[]C5":
            assert rk == n1 + n2 - 1 and nl == (n1 - 1) * (n2 - 1)
        cartesian_summary[cname] = {"n1": n1, "n2": n2, "N": n1 * n2, "rank": rk, "nullity": nl, "bound_min_null": (n1 - 1) * (n2 - 1), "snf_D": diag_count_str(sn_prod)}
        s3 += 1

    # Suite 4: AST Purity Check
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
        "suites": {"S1_rook_ALQD": s1, "S2_box_arrowhead": s2, "S3_hamming_cartesian": s3, "S4_ast_purity": s4},
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "rook_summary": rook_summary,
        "box_summary": box_summary,
        "hamming_summary": hamming_summary,
        "cartesian_summary": cartesian_summary,
    }
    DATA_DIR.joinpath("f139_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F139_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
