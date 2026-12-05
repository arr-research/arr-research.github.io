# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F149:
  Paley P(q), Peisert P*(p^2), OA(p, (p+1)/2), and Cubic/Quartic Generalized Paley GP(p, d).
Strict zero-float, zero-division (ast_floats=0, ast_divs=0).
"""
from __future__ import annotations

import ast
from collections import Counter, deque
from itertools import product
import json
import math
import pathlib
from typing import Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(mat: List[List[int]]) -> List[int]:
    """Exact integer Smith Normal Form diagonal via minimal-pivot Euclidean elimination."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [[int(x) for x in row] for row in mat]
    i = 0
    j = 0
    while i < m and j < n:
        best = None
        for r in range(i, m):
            row_r = A[r]
            for c in range(j, n):
                v = row_r[c]
                if v != 0:
                    av = -v if v < 0 else v
                    if best is None or av < best[0]:
                        best = (av, r, c)
                        if av == 1:
                            break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, r, c = best
        if r != i:
            A[i], A[r] = A[r], A[i]
        if c != j:
            for row in A:
                row[j], row[c] = row[c], row[j]
        if A[i][j] < 0:
            A[i] = [-x for x in A[i]]
        piv = A[i][j]
        changed = False
        for rr in range(i + 1, m):
            v = A[rr][j]
            if v != 0:
                q, rem = divmod(v, piv)
                for cc in range(j, n):
                    A[rr][cc] -= q * A[i][cc]
                if rem != 0:
                    changed = True
        if changed:
            continue
        for cc in range(j + 1, n):
            v = A[i][cc]
            if v != 0:
                q, rem = divmod(v, piv)
                for rr in range(i, m):
                    A[rr][cc] -= q * A[rr][j]
                if rem != 0:
                    changed = True
        if changed:
            continue
        bad = None
        for rr in range(i + 1, m):
            for cc in range(j + 1, n):
                if A[rr][cc] % piv != 0:
                    bad = (rr, cc)
                    break
            if bad is not None:
                break
        if bad is not None:
            br, _ = bad
            for cc in range(j, n):
                A[i][cc] += A[br][cc]
            continue
        i += 1
        j += 1
    diag = [-A[k][k] if A[k][k] < 0 else A[k][k] for k in range(min(m, n))]
    nz = sorted(x for x in diag if x > 0)
    z = len(diag) - len(nz)
    return nz + [0] * z


def diag_count_str(diag: List[int]) -> str:
    runs: List[List[int]] = []
    for x in diag:
        if runs and runs[-1][0] == x:
            runs[-1][1] += 1
        else:
            runs.append([x, 1])
    return "(" + ", ".join(f"{v}^{c}" if c > 1 else f"{v}" for v, c in runs) + ")"


def ops_from_adj(A: List[List[int]]) -> Tuple[int, int, List[List[int]], List[List[int]], List[List[int]]]:
    n = len(A)
    degs = [sum(row) for row in A]
    assert len(set(degs)) == 1
    deg = degs[0]
    L = [[(deg if i == j else -A[i][j]) for j in range(n)] for i in range(n)]
    Q = [[(deg if i == j else A[i][j]) for j in range(n)] for i in range(n)]
    adj = [[j for j in range(n) if A[i][j]] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(x >= 0 for x in dist)
        D[s] = dist
    diam = max(max(row) for row in D)
    return deg, diam, L, Q, D


def build_paley_prime(p: int) -> List[List[int]]:
    qr = set((x * x) % p for x in range(1, p))
    return [[1 if (i != j and (i - j) % p in qr) else 0 for j in range(p)] for i in range(p)]


def build_gf_p2_paley_and_peisert(p: int) -> Tuple[List[List[int]], List[List[int]]]:
    # p == 3 (mod 4): -1 is non-square in F_p, so F_{p^2} = F_p[i]/(i^2 + 1)
    def mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        return ((x[0] * y[0] - x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    elts = [(a, b) for a in range(p) for b in range(p)]
    ord_m = p * p - 1
    gen = None
    for e in elts[1:]:
        cur = e
        k = 1
        while cur != (1, 0):
            cur = mul(cur, e)
            k += 1
        if k == ord_m:
            gen = e
            break
    assert gen is not None
    pows = [(1, 0)]
    for _ in range(ord_m - 1):
        pows.append(mul(pows[-1], gen))
    idx_map = {v: k for k, v in enumerate(elts)}
    pal_set = set(idx_map[pows[k]] for k in range(0, ord_m, 2))
    pei_set = set(idx_map[pows[k]] for k in range(ord_m) if k % 4 in (0, 1))

    def from_cset(cset: set) -> List[List[int]]:
        n = p * p
        A = [[0] * n for _ in range(n)]
        for x in range(n):
            xa, xb = elts[x]
            for y in range(x + 1, n):
                diff = ((xa - elts[y][0]) % p, (xb - elts[y][1]) % p)
                if idx_map[diff] in cset:
                    A[x][y] = A[y][x] = 1
        return A

    return from_cset(pal_set), from_cset(pei_set)


def build_paley_25() -> List[List[int]]:
    def mul(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return ((u[0] * v[0] + 2 * u[1] * v[1]) % 5, (u[0] * v[1] + u[1] * v[0]) % 5)

    elts = [(a, b) for a in range(5) for b in range(5)]
    sq = set(mul(e, e) for e in elts[1:])
    return [
        [1 if (i != j and ((elts[i][0] - elts[j][0]) % 5, (elts[i][1] - elts[j][1]) % 5) in sq) else 0 for j in range(25)]
        for i in range(25)
    ]


def build_paley_81() -> List[List[int]]:
    # F_81 = F_3[x]/(x^4 + x + 2) -> x^4 = 2x + 1 (mod 3)
    def mul(a: Tuple[int, int, int, int], b: Tuple[int, int, int, int]) -> Tuple[int, int, int, int]:
        res = [0] * 7
        for i in range(4):
            for j in range(4):
                res[i + j] = (res[i + j] + a[i] * b[j]) % 3
        for k in range(6, 3, -1):
            c = res[k]
            if c:
                res[k - 3] = (res[k - 3] + 2 * c) % 3
                res[k - 4] = (res[k - 4] + c) % 3
        return (res[0], res[1], res[2], res[3])

    elts = list(product(range(3), repeat=4))
    sq = set(mul(e, e) for e in elts[1:])
    return [
        [1 if (i != j and tuple((elts[i][t] - elts[j][t]) % 3 for t in range(4)) in sq) else 0 for j in range(81)]
        for i in range(81)
    ]


def build_noncyclic_oa53() -> List[List[int]]:
    """Construct the unique non-cyclic order-5 Latin square OA(5,3) SRG(25,12,5,6)."""
    ls5 = [
        [0, 1, 2, 3, 4],
        [1, 0, 3, 4, 2],
        [2, 3, 4, 0, 1],
        [3, 4, 1, 2, 0],
        [4, 2, 0, 1, 3],
    ]
    for r in ls5:
        assert set(r) == set(range(5))
    for c in range(5):
        assert {ls5[r][c] for r in range(5)} == set(range(5))
    pts = [(r, c) for r in range(5) for c in range(5)]
    A = [[0] * 25 for _ in range(25)]
    for i in range(25):
        r1, c1 = pts[i]
        for j in range(i + 1, 25):
            r2, c2 = pts[j]
            if r1 == r2 or c1 == c2 or ls5[r1][c1] == ls5[r2][c2]:
                A[i][j] = A[j][i] = 1
    return A


def build_oa74_nonharmonic() -> List[List[int]]:
    """Construct OA(7,4) with non-harmonic slope set {inf, 0, 1, 3} mod 7."""
    pts = [(x, y) for x in range(7) for y in range(7)]
    n = 49
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = (pts[i][0] - pts[j][0]) % 7
            dy = (pts[i][1] - pts[j][1]) % 7
            ok = (dx == 0) or (dy == 0)
            if not ok:
                sl = (dy * pow(dx, -1, 7)) % 7
                ok = sl in (1, 3)
            if ok:
                A[i][j] = A[j][i] = 1
    return A


def edge_cn_edges_hist(A: List[List[int]]) -> List[Tuple[int, int]]:
    """Distribution of edge counts inside common neighborhoods N(u) \\cap N(v) across edges uv."""
    n = len(A)
    hist: Counter = Counter()
    for u in range(n):
        for v in range(u + 1, n):
            if A[u][v]:
                cn = [w for w in range(n) if A[u][w] and A[v][w]]
                ec = sum(1 for a in range(len(cn)) for b in range(a + 1, len(cn)) if A[cn[a]][cn[b]])
                hist[ec] += 1
    return sorted(hist.items())


def build_gen_paley(p: int, d: int) -> List[List[int]]:
    assert (p - 1) % (2 * d) == 0
    g = next(x for x in range(2, p) if len(set(pow(x, k, p) for k in range(1, p))) == p - 1)
    cd = set(pow(g, d * k, p) for k in range((p - 1) // d))
    return [[1 if (i != j and (i - j) % p in cd) else 0 for j in range(p)] for i in range(p)]


def main() -> int:
    s1 = s2 = s3 = 0
    paley_summary: Dict[str, Dict] = {}
    mates_summary: Dict[str, Dict] = {}
    gp_summary: Dict[str, Dict] = {}

    # Suite 1: Prime Paley graphs P(p) for p == 1 (mod 4) up to p=97
    for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97):
        A = build_paley_prime(p)
        deg, diam, L, Q, D = ops_from_adj(A)
        m = (p - 1) // 4
        assert deg == 2 * m and diam == 2
        snD = snf_diag(D)
        tq_abs = abs(p - 9) // 4
        lam_q = 6 * m
        g = math.gcd(tq_abs, 4)
        exp_D = [1] * (2 * m) + [g] + [tq_abs] * (2 * m - 1) + [math.lcm(tq_abs, lam_q)]
        assert snD == exp_D
        if p % 8 == 5:
            assert exp_D == [1] * (2 * m + 1) + [tq_abs] * (2 * m - 1) + [tq_abs * lam_q]
        s1 += 2

        if p <= 61:
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert snA == [1] * (2 * m) + [m] * (2 * m) + [2 * m]
            assert snL == [1] * (2 * m) + [m] + [p * m] * (2 * m - 1) + [0]
            assert snQ[-1] > 0
            s1 += 2
        else:
            snA = []
            snL = []
            snQ = []

        paley_summary[f"P({p})"] = {
            "q": p, "deg": deg, "diam": diam, "tq": (p - 9) // 4,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
        }

    # Suite 2: Prime-power Paley P(9), P(25), P(49), P(81) + Peisert P*(49) & OA mates
    Ap9, Apei9 = build_gf_p2_paley_and_peisert(3)
    Ap25 = build_paley_25()
    Aoa5 = build_noncyclic_oa53()
    Ap49, Apei49 = build_gf_p2_paley_and_peisert(7)
    Aoa7 = build_oa74_nonharmonic()
    Ap81 = build_paley_81()

    # Non-isomorphism invariants for q=25 and q=49 mates
    assert edge_cn_edges_hist(Ap25) == [(3, 150)]
    assert edge_cn_edges_hist(Aoa5) == [(3, 126), (4, 24)]
    assert edge_cn_edges_hist(Ap49) == [(25, 588)]
    assert edge_cn_edges_hist(Apei49) == [(22, 588)]
    assert edge_cn_edges_hist(Aoa7) == [(22, 588)]
    s2 += 5

    mate_list = [
        ("Paley(9)", Ap9, 9),
        ("Peisert(9)", Apei9, 9),
        ("Paley(25)", Ap25, 25),
        ("OA(5,3)", Aoa5, 25),
        ("Paley(49)", Ap49, 49),
        ("Peisert(49)", Apei49, 49),
        ("OA(7,4)", Aoa7, 49),
        ("Paley(81)", Ap81, 81),
    ]
    for nm, A, qv in mate_list:
        deg, diam, L, Q, D = ops_from_adj(A)
        assert deg == (qv - 1) // 2 and diam == 2
        snD = snf_diag(D)
        if qv <= 49:
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            s2 += 1
        else:
            # P(81): check L and D explicitly
            snA = []
            snL = snf_diag(L)
            snQ = []
            s2 += 1
        mates_summary[nm] = {
            "q": qv, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
        }

    # Check singular collapse at q=9, ties/separation at q=25 and q=49, and char-3 fracturing at q=81
    assert mates_summary["Paley(9)"]["snf_D"] == "(1^4, 12, 0^4)"
    assert mates_summary["Paley(25)"]["snf_D"] == "(1^12, 4^12, 36)"
    assert mates_summary["Paley(25)"]["snf_L"] == "(1^9, 5^3, 30^5, 150^7, 0)"
    assert mates_summary["OA(5,3)"]["snf_L"] == "(1^11, 5, 30^3, 150^9, 0)"
    for fld in ("snf_A", "snf_Q", "snf_D"):
        assert mates_summary["Paley(25)"][fld] == mates_summary["OA(5,3)"][fld]
    assert mates_summary["Paley(49)"]["snf_D"] == "(1^24, 2, 10^23, 360)"
    for fld in ("snf_A", "snf_L", "snf_Q", "snf_D"):
        assert mates_summary["Paley(49)"][fld] == mates_summary["Peisert(49)"][fld] == mates_summary["OA(7,4)"][fld]
    assert mates_summary["Paley(81)"]["snf_D"] == "(1^16, 3^24, 6^26, 18^14, 1080)"
    assert mates_summary["Paley(81)"]["snf_L"] == "(1^16, 3^16, 9^8, 180^10, 540^16, 1620^14, 0)"
    s2 += 12

    # Suite 3: Generalized Paley Cubic GP(p, 3) and Quartic GP(p, 4)
    gp_specs = [(p, 3) for p in (7, 13, 19, 31, 37, 43)] + [(p, 4) for p in (17, 41, 73)]
    for p, d in gp_specs:
        A = build_gen_paley(p, d)
        deg, diam, L, Q, D = ops_from_adj(A)
        assert deg == (p - 1) // d
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL[-1] == 0 and snQ[-1] > 0 and all(x > 0 for x in snD)
        gp_summary[f"GP({p},{d})"] = {
            "p": p, "d": d, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
        }
        s3 += 2
    assert gp_summary["GP(7,3)"]["diam"] == 3 and gp_summary["GP(17,4)"]["diam"] == 3
    assert gp_summary["GP(37,3)"]["snf_L"] == "(1^24, 47, 1739^11, 0)"
    assert gp_summary["GP(73,4)"]["snf_D"] == "(1^54, 2, 16^17, 1008)"
    s3 += 4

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
        "suites": {
            "S1_paley_prime_laws": s1,
            "S2_prime_power_peisert_oa_mates": s2,
            "S3_generalized_paley_cubic_quartic": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "paley_summary": paley_summary,
        "mates_summary": mates_summary,
        "gp_summary": gp_summary,
    }
    DATA_DIR.joinpath("f149_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F149_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
