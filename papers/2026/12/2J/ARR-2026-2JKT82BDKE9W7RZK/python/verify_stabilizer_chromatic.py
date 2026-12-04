"""Zero-float exact certification suite for:
The Stabilizer and Hypergraph-State Chromatic Chasm.

Every spectral computation, orthogonality check, coloring verification,
and branch-and-bound independence certification uses ONLY exact integer
and exact cyclotomic ring arithmetic (Z, Z[i], Z[omega_p]). Zero floating-
point literals, zero float() calls, zero numpy/scipy floating-point FFTs.
"""

from __future__ import annotations

import ast
import itertools
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Layer 0: AST zero-float self-audit
# ---------------------------------------------------------------------------

FORBIDDEN_CALLS = {"float", "complex", "sqrt", "exp", "log", "sin", "cos"}
FORBIDDEN_IMPORTS = {"numpy", "scipy", "cmath", "mpmath"}


def audit_zero_float_ast(filepath: Path) -> None:
    src = filepath.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    raise AssertionError(f"Forbidden import at line {node.lineno}: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in FORBIDDEN_IMPORTS:
                raise AssertionError(f"Forbidden from-import at line {node.lineno}: {node.module}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                raise AssertionError(f"Forbidden call at line {node.lineno}: {node.func.id}()")
            if isinstance(node.func, ast.Attribute) and node.func.attr in FORBIDDEN_CALLS:
                raise AssertionError(f"Forbidden method call at line {node.lineno}: .{node.func.attr}()")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden true-division '/' at line {node.lineno}; use '//' or Fraction")


# ---------------------------------------------------------------------------
# Exact integer & cyclotomic helpers
# ---------------------------------------------------------------------------

def fwht_int(arr: List[int]) -> List[int]:
    """Exact integer Fast Walsh-Hadamard Transform of length 2^k."""
    w = list(arr)
    n = len(w)
    step = 1
    while step < n:
        for st in range(0, n, 2 * step):
            for i in range(step):
                a = w[st + i]
                b = w[st + step + i]
                w[st + i] = a + b
                w[st + step + i] = a - b
        step <<= 1
    return w


def z4_dft_1d(vec: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """Exact Gaussian-integer Z[i] 4-point DFT: F_{k,j} = i^{-k j}."""
    # (a + b i) * (-i) = (b, -a); * (-1) = (-a, -b); * (i) = (-b, a)
    x0, x1, x2, x3 = vec
    def add(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] + v[0], u[1] + v[1])
    def sub(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] - v[0], u[1] - v[1])
    def mul_neg_i(u: Tuple[int, int]) -> Tuple[int, int]:
        return (u[1], -u[0])
    def mul_pos_i(u: Tuple[int, int]) -> Tuple[int, int]:
        return (-u[1], u[0])
    y0 = add(add(x0, x1), add(x2, x3))
    y1 = add(add(x0, mul_neg_i(x1)), add(sub((0, 0), x2), mul_pos_i(x3)))
    y2 = add(sub(x0, x1), sub(x2, x3))
    y3 = add(add(x0, mul_pos_i(x1)), add(sub((0, 0), x2), mul_neg_i(x3)))
    return [y0, y1, y2, y3]


def cyclotomic_prime_sum_is_zero(counts: Sequence[int], p: int) -> bool:
    """For prime p, sum_{r=0}^{p-1} counts[r] * omega_p^r == 0 iff all counts[r] are equal.
    Proof: Phi_p(x) = 1 + x + ... + x^{p-1} is irreducible over Q."""
    assert len(counts) == p
    c0 = counts[0]
    return all(c == c0 for c in counts)


def exact_max_clique_bitset(adj_masks: List[int]) -> List[int]:
    """Exact Tomita-style branch-and-bound maximum clique solver using pure Python int bitsets."""
    n = len(adj_masks)
    best: List[int] = []

    def expand(cur: List[int], cand: int) -> None:
        nonlocal best
        if not cand:
            if len(cur) > len(best):
                best = list(cur)
            return
        rem = cand
        order: List[int] = []
        colors: List[int] = []
        c = 0
        while rem:
            c += 1
            avail = rem
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                order.append(v)
                colors.append(c)
                rem ^= lsb
                avail ^= lsb
                avail &= ~adj_masks[v]
        for i in range(len(order) - 1, -1, -1):
            if len(cur) + colors[i] <= len(best):
                return
            v = order[i]
            cur.append(v)
            expand(cur, cand & adj_masks[v])
            cur.pop()
            cand ^= (1 << v)

    expand([], (1 << n) - 1)
    return best


# ---------------------------------------------------------------------------
# Theorem 1: Flat Hadamard-basis quantum p^n-coloring & disjunctive product
# ---------------------------------------------------------------------------

def verify_theorem_1() -> Dict[str, object]:
    # 1a. Verify exact orthogonality of Hadamard-basis rank-1 quantum coloring for p=2, n=2
    # u_f in {+-1}^4, H = Walsh-Hadamard 4x4 matrix; for any orthogonal pair u_f, u_g:
    # <diag(u_f) H e_a, diag(u_g) H e_a> = sum_x u_f(x) u_g(x) |H_{x,a}|^2 = <u_f, u_g> = 0.
    H4 = [
        [1, 1, 1, 1],
        [1, -1, 1, -1],
        [1, 1, -1, -1],
        [1, -1, -1, 1],
    ]
    for a in range(4):
        for b in range(4):
            ip = sum(H4[x][a] * H4[x][b] for x in range(4))
            assert ip == (4 if a == b else 0)
    # Check RM(2, 2)/{0,1} (8 vertices) exact quantum 4-coloring orthogonality on all edges
    xs2 = list(range(4))
    vecs2 = []
    for u in range(2):
        for b in range(4):
            v = [
                1 if ((((x >> 0) & 1) & ((x >> 1) & 1) if u else 0)
                      ^ (((x >> 0) & 1) & ((b >> 0) & 1))
                      ^ (((x >> 1) & 1) & ((b >> 1) & 1))) == 0 else -1
                for x in xs2
            ]
            vecs2.append(v)
    edges2 = 0
    for i in range(8):
        for j in range(i + 1, 8):
            ip_uv = sum(vecs2[i][x] * vecs2[j][x] for x in range(4))
            if ip_uv == 0:
                edges2 += 1
                # Verify all 4 color vectors (a=0..3) are mutually orthogonal between i and j!
                for a in range(4):
                    col_ip = sum((vecs2[i][x] * H4[x][a]) * (vecs2[j][x] * H4[x][a]) for x in range(4))
                    assert col_ip == 0
    # Verify clique of size 4 among linear characters (u=0, b=0..3)
    for i in range(4):
        for j in range(i + 1, 4):
            assert sum(vecs2[i][x] * vecs2[j][x] for x in range(4)) == 0

    # 1b. Verify exact disjunctive product embedding Gamma_RM(2,2) * Gamma_RM(2,2) inside Gamma_RM(2,4)
    # Two separable pairs (f1, f2) and (g1, g2) are orthogonal in F_2^4 iff
    # (sum_{x1} (-1)^{f1^g1}) * (sum_{x2} (-1)^{f2^g2}) == 0 iff f1~g1 OR f2~g2!
    for i1 in range(8):
        for i2 in range(8):
            for j1 in range(8):
                for j2 in range(8):
                    if (i1, i2) == (j1, j2):
                        continue
                    ip1 = sum(vecs2[i1][x] * vecs2[j1][x] for x in range(4))
                    ip2 = sum(vecs2[i2][x] * vecs2[j2][x] for x in range(4))
                    ip_tens = sum(
                        (vecs2[i1][x1] * vecs2[i2][x2]) * (vecs2[j1][x1] * vecs2[j2][x2])
                        for x1 in range(4) for x2 in range(4)
                    )
                    assert ip_tens == ip1 * ip2
                    assert (ip_tens == 0) == (ip1 == 0 or ip2 == 0)

    print("THEOREM_1_VERIFIED")
    return {"rm22_edges": edges2}


# ---------------------------------------------------------------------------
# Theorem 2: Odd-prime stabilizer collapse (r=2) vs cubic qutrit chasm (r=3)
# ---------------------------------------------------------------------------

def verify_theorem_2() -> Dict[str, object]:
    # 2a. Odd-prime stabilizer collapse: for p in {3, 5} and n in {1, 2}, verify that EVERY
    # pure quadratic Gauss sum sum_{x in F_p^n} omega_p^{x^T Q x} is NON-ZERO in Z[omega_p],
    # proving the constant-b fibers give an exact classical p^n-coloring of Gamma_GRM_p(2, n)!
    checked_odd = {}
    for p in (3, 5):
        for n in (1, 2):
            pts = list(itertools.product(range(p), repeat=n))
            # Monomials of degree 2 (symmetric Q): x_i x_j for i <= j
            quad_monos = []
            for i in range(n):
                for j in range(i, n):
                    quad_monos.append([(pt[i] * pt[j]) % p for pt in pts])
            total_Q = 0
            for coeffs in itertools.product(range(p), repeat=len(quad_monos)):
                total_Q += 1
                cnt = [0] * p
                for idx in range(len(pts)):
                    val = sum(c * m[idx] for c, m in zip(coeffs, quad_monos)) % p
                    cnt[val] += 1
                # Must NEVER vanish!
                assert not cyclotomic_prime_sum_is_zero(cnt, p), (
                    f"Unexpected vanishing Gauss sum at p={p}, n={n}, coeffs={coeffs}"
                )
            checked_odd[(p, n)] = total_Q

    # 2b. Cubic two-qutrit hypergraph states Gamma_GRM_3(3, 2) (N = 3^7 = 2187, chi_q = 9)
    pts32 = [(x, y) for x in range(3) for y in range(3)]
    monos32 = [
        [x for x, y in pts32],
        [y for x, y in pts32],
        [(x * x) % 3 for x, y in pts32],
        [(x * y) % 3 for x, y in pts32],
        [(y * y) % 3 for x, y in pts32],
        [(x * x * y) % 3 for x, y in pts32],
        [(x * y * y) % 3 for x, y in pts32],
    ]
    balanced_p3: Set[Tuple[int, ...]] = set()
    for coeffs in itertools.product(range(3), repeat=7):
        cnt = [0, 0, 0]
        for idx in range(9):
            val = (
                coeffs[0] * monos32[0][idx]
                + coeffs[1] * monos32[1][idx]
                + coeffs[2] * monos32[2][idx]
                + coeffs[3] * monos32[3][idx]
                + coeffs[4] * monos32[4][idx]
                + coeffs[5] * monos32[5][idx]
                + coeffs[6] * monos32[6][idx]
            ) % 3
            cnt[val] += 1
        if cyclotomic_prime_sum_is_zero(cnt, 3):
            balanced_p3.add(coeffs)
    assert len(balanced_p3) == 560

    # Exact zero-float Z[omega_3] 7D Fourier transform for all 2187 eigenvalues!
    # Represent a + b*omega_3 (since 1 + omega_3 + omega_3^2 = 0, omega_3^2 = -1 - omega_3).
    # 1D 3-point DFT:
    #   Y[0] = X[0] + X[1] + X[2]
    #   Y[1] = X[0] + omega_3^2 * X[1] + omega_3 * X[2]
    #   Y[2] = X[0] + omega_3 * X[1] + omega_3^2 * X[2]
    def mul_w(u: Tuple[int, int]) -> Tuple[int, int]:
        # (a + b w) * w = a w + b(-1 - w) = (-b) + (a - b) w
        return (-u[1], u[0] - u[1])

    def mul_w2(u: Tuple[int, int]) -> Tuple[int, int]:
        # (a + b w) * (-1 - w) = (-a + b) + (-a) w
        return (u[1] - u[0], -u[0])

    def add3(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] + v[0], u[1] + v[1])

    # Flatten 3^7 array in base-3 lexicographic order
    arr3: List[Tuple[int, int]] = [(0, 0)] * 2187
    for c in balanced_p3:
        idx = 0
        for d in c:
            idx = idx * 3 + d
        arr3[idx] = (1, 0)

    stride = 1
    for _axis in range(7):
        step = stride * 3
        for base in range(0, 2187, step):
            for off in range(stride):
                i0 = base + off
                i1 = i0 + stride
                i2 = i1 + stride
                x0, x1, x2 = arr3[i0], arr3[i1], arr3[i2]
                arr3[i0] = add3(add3(x0, x1), x2)
                arr3[i1] = add3(add3(x0, mul_w2(x1)), mul_w(x2))
                arr3[i2] = add3(add3(x0, mul_w(x1)), mul_w2(x2))
        stride = step

    eigs_p3: List[int] = []
    for a, b in arr3:
        assert b == 0, f"Non-integer eigenvalue in symmetric Cayley graph: ({a}, {b})"
        eigs_p3.append(a)
    spec_p3 = dict(sorted(Counter(eigs_p3).items(), reverse=True))
    assert spec_p3 == {560: 1, 20: 924, -7: 560, -16: 630, -70: 72}
    # Hoffman tightness: 1 + 560 / 70 == 9
    assert Fraction(1) + Fraction(560, 70) == Fraction(9, 1)

    # Exact 14-block unsatisfiability certificate proving alpha(GRM_3(3,2)) <= 225 and chi >= 10
    all_h = list(itertools.product(range(3), repeat=5))
    b_list = list(itertools.product(range(3), repeat=2))
    h2i = {h: i for i, h in enumerate(all_h)}
    unbal_p3 = {
        h: {b for b in b_list if (b + h) not in balanced_p3}
        for h in all_h
    }

    def sub3(u: Tuple[int, ...], v: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple((x - y) % 3 for x, y in zip(u, v))

    # The 14-block minimal uncoverable core B_14 (0-indexed h-tuples in F_3^5):
    core14_h = [
        (0, 0, 0, 0, 0),
        (0, 1, 0, 1, 0),
        (0, 1, 2, 0, 2),
        (0, 1, 2, 1, 0),
        (0, 2, 0, 1, 0),
        (0, 2, 2, 0, 1),
        (1, 0, 1, 1, 0),
        (1, 0, 1, 2, 1),
        (1, 1, 2, 0, 0),
        (1, 2, 1, 0, 2),
        (1, 2, 1, 1, 2),
        (2, 1, 2, 1, 0),
        (2, 2, 0, 2, 2),
        (2, 2, 2, 1, 1),
    ]
    assert len(core14_h) == 14 and len(set(core14_h)) == 14
    core14_idx = [h2i[h] for h in core14_h]

    # Precompute exact pairwise shift-compatibility bitmasks among the 14 blocks
    compat_core: List[List[List[int]]] = [
        [[0] * 9 for _ in range(14)] for _ in range(14)
    ]
    for i in range(14):
        for j in range(14):
            ud = unbal_p3[sub3(core14_h[j], core14_h[i])]
            for bi, bv1 in enumerate(b_list):
                m = 0
                for bj, bv2 in enumerate(b_list):
                    if sub3(bv2, bv1) in ud:
                        m |= (1 << bj)
                compat_core[i][j][bi] = m

    # Exhaustive MRV backtracking with WLOG b(h_0) = (0,0) (justified by F_3^2 translation invariance)
    dom = [compat_core[0][j][0] for j in range(14)]
    dom[0] = 1
    assigned = [False] * 14
    assigned[0] = True
    nodes = 0

    def bt14(na: int) -> bool:
        nonlocal nodes
        nodes += 1
        if na == 14:
            return True
        bi = -1
        bc = 10
        for i in range(14):
            if not assigned[i]:
                c = dom[i].bit_count()
                if c == 0:
                    return False
                if c < bc:
                    bc = c
                    bi = i
                    if c == 1:
                        break
        assigned[bi] = True
        dv = dom[bi]
        for b in range(9):
            if not ((dv >> b) & 1):
                continue
            saved: List[Tuple[int, int]] = []
            ok = True
            for j in range(14):
                if not assigned[j]:
                    old = dom[j]
                    new = old & compat_core[bi][j][b]
                    if new == 0:
                        ok = False
                        break
                    if new != old:
                        saved.append((j, old))
                        dom[j] = new
            if ok and bt14(na + 1):
                return True
            for j, old in saved:
                dom[j] = old
        assigned[bi] = False
        return False

    sat = bt14(1)
    assert sat is False, "B_14 unexpectedly satisfiable!"
    # By vertex-transitive averaging: 14 * alpha <= 13 * 243 => alpha <= 225 => chi >= 10
    alpha_ub = (13 * 243) // 14
    assert alpha_ub == 225
    assert 9 * alpha_ub < 2187 <= 10 * alpha_ub
    assert Fraction(243, alpha_ub) == Fraction(27, 25)

    print("THEOREM_2_VERIFIED")
    return {
        "odd_prime_quad_checked": checked_odd,
        "grm332_spec": spec_p3,
        "grm332_core14_nodes": nodes,
        "grm332_alpha_ub": alpha_ub,
    }


# ---------------------------------------------------------------------------
# Theorem 3: Real qubit graph-state phase transition at n = 4: Gamma_RM(2, n)
# ---------------------------------------------------------------------------

def build_rm2(n: int) -> Tuple[int, Set[int], Dict[int, Set[int]]]:
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(edges)
    xs = list(range(1 << n))
    quad_cols = [
        [((x >> i) & 1) & ((x >> j) & 1) for x in xs]
        for i, j in edges
    ]
    S_set: Set[int] = set()
    unbal: Dict[int, Set[int]] = {}
    for um in range(1 << m):
        q = [0] * (1 << n)
        for idx in range(m):
            if (um >> idx) & 1:
                col = quad_cols[idx]
                for x in range(1 << n):
                    q[x] ^= col[x]
        vec = [1 - 2 * v for v in q]
        w = fwht_int(vec)
        ub: Set[int] = set()
        for bm in range(1 << n):
            if w[bm] == 0:
                S_set.add((um << n) | bm)
            else:
                ub.add(bm)
        unbal[um] = ub
    return m, S_set, unbal


def verify_theorem_3() -> Dict[str, object]:
    # 3a. Small-qubit collapse for n = 1, 2, 3 via explicit codimension-2 minority-flat 2^n-coloring
    for n in (1, 2, 3):
        m, S_set, unbal = build_rm2(n)
        N = 1 << (m + n)
        # Construct I_0 = {0} union {(1 + l1(x))(1 + l2(x)) mod {0,1} : span(l1, l2) in Gr(2, n)}
        # Each rank-2 quadratic U has a unique linear shift b(U) such that wt(q_U + b(U).x) == 2^{n-2}
        # AND (q_U + b(U).x)(0) == 0 => actually (1+l1)(1+l2) = 1 + l1 + l2 + l1*l2 has constant 1,
        # so modulo {0,1} it is l1*l2 + l1 + l2, which takes value 0 at x=0 and has weight 3*2^{n-2}
        # (equivalently complement takes value 1 at x=0 and has minority weight 2^{n-2}).
        xs = list(range(1 << n))
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        qcols = [[((x >> i) & 1) & ((x >> j) & 1) for x in xs] for i, j in edges]
        lcols = [[(x >> i) & 1 for x in xs] for i in range(n)]
        I0: List[int] = [0]
        for um in range(1, 1 << m):
            q = [0] * (1 << n)
            for idx in range(m):
                if (um >> idx) & 1:
                    for x in range(1 << n):
                        q[x] ^= qcols[idx][x]
            found_b = []
            for bm in range(1 << n):
                f = [q[x] for x in range(1 << n)]
                for idx in range(n):
                    if (bm >> idx) & 1:
                        for x in range(1 << n):
                            f[x] ^= lcols[idx][x]
                # Since f(0) = 0, its complement g = 1 ^ f has g(0) = 1; require wt(g) == 2^{n-2}
                # i.e. wt(f) == 3 * 2^{n-2} (for n >= 2).
                if sum(f) == 3 * (1 << (n - 2)):
                    found_b.append(bm)
            assert len(found_b) == 1, f"Expected unique minority-flat shift at n={n}, um={um}"
            I0.append((um << n) | found_b[0])
        assert len(I0) == (1 << m)
        # Verify I0 is independent AND its 2^n linear translates partition ALL N vertices!
        for a in I0:
            for b in I0:
                if a != b:
                    assert (a ^ b) not in S_set
        covered: Set[int] = set()
        for c in range(1 << n):
            cls = [v ^ c for v in I0]
            for a in cls:
                for b in cls:
                    if a != b:
                        assert (a ^ b) not in S_set
                covered.add(a)
        assert len(covered) == N

    # 3b. Exact n = 4 certification (Gamma_RM(2, 4), N = 1024, deg = 435, chi_q = 16)
    m4, S24, unbal4 = build_rm2(4)
    assert m4 == 6 and len(S24) == 435

    # Exact integer FWHT 5-level spectrum
    ind24 = [1 if v in S24 else 0 for v in range(1024)]
    w24 = fwht_int(ind24)
    spec24 = dict(sorted(Counter(w24).items(), reverse=True))
    assert spec24 == {435: 1, 51: 35, 3: 840, -29: 120, -45: 28}

    # Verify rank distribution: 1 zero, 35 rank-2 (4 unbalanced b), 28 rank-4 bent (16 unbalanced b)
    rank2 = [u for u in range(1, 64) if len(unbal4[u]) == 4]
    rank4 = [u for u in range(1, 64) if len(unbal4[u]) == 16]
    assert len(rank2) == 35 and len(rank4) == 28

    # Exhaustively find all full rank-2 coverings (size 36) and verify ZERO bent extensions!
    sols_r2: List[Dict[int, int]] = []

    def bt_r2(idx: int, chosen: Dict[int, int]) -> None:
        if idx == len(rank2):
            sols_r2.append(dict(chosen))
            return
        u = rank2[idx]
        for b in unbal4[u]:
            if all((b ^ b2) in unbal4[u ^ u2] for u2, b2 in chosen.items()):
                chosen[u] = b
                bt_r2(idx + 1, chosen)
                del chosen[u]

    bt_r2(0, {0: 0})
    assert len(sols_r2) == 16
    for sol in sols_r2:
        for u in rank4:
            valid = [b for b in range(16) if all((b ^ b2) in unbal4[u ^ u2] for u2, b2 in sol.items())]
            assert len(valid) == 0, "Unexpected bent extension of rank-2 covering!"

    # Exhaustive zero-float branch-and-bound: bent-only alpha = 16 and full alpha = 36!
    r4_verts = [(u, b) for u in rank4 for b in sorted(unbal4[u])]
    compat_r4 = [0] * len(r4_verts)
    for i, (u1, b1) in enumerate(r4_verts):
        mask = 0
        for j, (u2, b2) in enumerate(r4_verts):
            if i != j and u1 != u2 and (b1 ^ b2) in unbal4[u1 ^ u2]:
                mask |= (1 << j)
        compat_r4[i] = mask
    clq_r4 = exact_max_clique_bitset(compat_r4)
    assert len(clq_r4) == 16

    non_verts = [(u, b) for u in range(1, 64) for b in sorted(unbal4[u])]
    assert len(non_verts) == 588
    compat_all = [0] * len(non_verts)
    for i, (u1, b1) in enumerate(non_verts):
        mask = 0
        for j, (u2, b2) in enumerate(non_verts):
            if i != j and u1 != u2 and (b1 ^ b2) in unbal4[u1 ^ u2]:
                mask |= (1 << j)
        compat_all[i] = mask
    clq_all = exact_max_clique_bitset(compat_all)
    alpha24 = len(clq_all) + 1
    assert alpha24 == 36
    # Verify both optimal families: sols_r2[0] (1 + 35 + 0) and clq_all (1 + 19 + 16)
    opt_mixed = [(0, 0)] + [non_verts[i] for i in clq_all]
    r2_mix = sum(1 for u, _ in opt_mixed if u != 0 and len(unbal4[u]) == 4)
    r4_mix = sum(1 for u, _ in opt_mixed if u != 0 and len(unbal4[u]) == 16)
    assert (r2_mix, r4_mix) == (19, 16)
    for i in range(len(opt_mixed)):
        for j in range(i + 1, len(opt_mixed)):
            u1, b1 = opt_mixed[i]
            u2, b2 = opt_mixed[j]
            assert (((u1 ^ u2) << 4) | (b1 ^ b2)) not in S24

    # Verify explicit 5-dimensional linear coset 32-coloring of Gamma_RM(2, 4)!
    basis5 = [922, 163, 857, 762, 305]
    subspace32 = [0]
    for bv in basis5:
        subspace32 = subspace32 + [x ^ bv for x in subspace32]
    assert len(set(subspace32)) == 32
    for v in subspace32:
        assert v not in S24
    # Cosets of a linear independent subspace in a Cayley graph form an exact 32-coloring!
    coset_reps: List[int] = []
    seen_cosets: Set[int] = set()
    for v in range(1024):
        if v not in seen_cosets:
            coset_reps.append(v)
            cls = [v ^ s for s in subspace32]
            for a in cls:
                seen_cosets.add(a)
                for b in cls:
                    if a != b:
                        assert (a ^ b) not in S24
    assert len(coset_reps) == 32 and len(seen_cosets) == 1024

    print("THEOREM_3_VERIFIED")
    return {
        "rm24_spec": spec24,
        "rm24_alpha": alpha24,
        "rm24_bent_alpha": len(clq_r4),
        "rm24_rank2_sols": len(sols_r2),
        "rm24_coset_colors": len(coset_reps),
    }


# ---------------------------------------------------------------------------
# Theorem 4: Complex flat stabilizer phase transition at n = 3
# ---------------------------------------------------------------------------

def build_complex_flat(n: int) -> Tuple[List[Tuple[int, Tuple[int, ...]]], Set[Tuple[int, Tuple[int, ...]]]]:
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(edges)
    xs = list(range(1 << n))
    qcols = [[((x >> i) & 1) & ((x >> j) & 1) for x in xs] for i, j in edges]
    lcols = [[(x >> i) & 1 for x in xs] for i in range(n)]
    verts = [(um, c) for um in range(1 << m) for c in itertools.product(range(4), repeat=n)]
    S_set: Set[Tuple[int, Tuple[int, ...]]] = set()
    for um in range(1 << m):
        q = [0] * (1 << n)
        for idx in range(m):
            if (um >> idx) & 1:
                for x in range(1 << n):
                    q[x] ^= qcols[idx][x]
        base = [2 * v for v in q]
        for c_tup in itertools.product(range(4), repeat=n):
            c0 = c1 = c2 = c3 = 0
            for x in range(1 << n):
                ph = base[x]
                for idx in range(n):
                    if c_tup[idx] and lcols[idx][x]:
                        ph = (ph + c_tup[idx]) & 3
                if ph == 0:
                    c0 += 1
                elif ph == 1:
                    c1 += 1
                elif ph == 2:
                    c2 += 1
                else:
                    c3 += 1
            if c0 == c2 and c1 == c3:
                S_set.add((um, c_tup))
    return verts, S_set


def verify_theorem_4() -> Dict[str, object]:
    # 4a. Exact classical 2^n-colorings for n = 1 (N=4) and n = 2 (N=32)
    verts1, S1 = build_complex_flat(1)
    assert len(verts1) == 4 and len(S1) == 1
    # n=1: I0 = {(0, (0,)), (0, (1,))}, translate by (0, (2,))
    I0_1 = [(0, (0,)), (0, (1,))]
    for s in (0, 2):
        cls = [(0, ((c[0] + s) & 3,)) for _, c in I0_1]
        for a in cls:
            for b in cls:
                if a != b:
                    assert (0, ((b[1][0] - a[1][0]) & 3,)) not in S1

    verts2, S2 = build_complex_flat(2)
    assert len(verts2) == 32 and len(S2) == 9
    I0_2 = [
        (0, (0, 0)), (0, (0, 1)), (0, (1, 0)), (0, (1, 1)),
        (1, (0, 0)), (1, (0, 3)), (1, (3, 0)), (1, (3, 3)),
    ]
    cov2: Set[Tuple[int, Tuple[int, ...]]] = set()
    for r in (0, 2):
        for s in (0, 2):
            cls = [(u, ((c[0] + r) & 3, (c[1] + s) & 3)) for u, c in I0_2]
            for a in cls:
                cov2.add(a)
                for b in cls:
                    if a != b:
                        d = (a[0] ^ b[0], ((b[1][0] - a[1][0]) & 3, (b[1][1] - a[1][1]) & 3))
                        assert d not in S2
    assert len(cov2) == 32

    # 4b. Exact n = 3 certification: Gamma_Stab^flat(3, 2) (N = 512, deg = 161, chi_q = 8)
    verts3, S3 = build_complex_flat(3)
    assert len(verts3) == 512 and len(S3) == 161

    # Exact zero-float Z[i] 6D Fourier transform on F_2^3 x Z_4^3!
    # Index: ((u0, u1, u2), (c0, c1, c2)) packed into 0..511 as (u << 6) | (c0 << 4) | (c1 << 2) | c2
    arr: List[Tuple[int, int]] = [(0, 0)] * 512
    for u, (c0, c1, c2) in S3:
        arr[(u << 6) | (c0 << 4) | (c1 << 2) | c2] = (1, 0)

    # First 3 axes (Z_4^3, strides 1, 4, 16) via exact 4-point Gaussian-integer DFT
    for stride in (1, 4, 16):
        step = stride * 4
        for base in range(0, 512, step):
            for off in range(stride):
                idxs = [base + off + k * stride for k in range(4)]
                res = z4_dft_1d([arr[k] for k in idxs])
                for k, val in zip(idxs, res):
                    arr[k] = val

    # Next 3 axes (F_2^3, strides 64, 128, 256) via exact 2-point Walsh-Hadamard
    for stride in (64, 128, 256):
        step = stride * 2
        for base in range(0, 512, step):
            for off in range(stride):
                i0 = base + off
                i1 = i0 + stride
                a0, b0 = arr[i0]
                a1, b1 = arr[i1]
                arr[i0] = (a0 + a1, b0 + b1)
                arr[i1] = (a0 - a1, b0 - b1)

    eigs_cf3: List[int] = []
    for re, im in arr:
        assert im == 0, f"Non-real eigenvalue in symmetric Cayley graph: ({re}, {im})"
        eigs_cf3.append(re)
    spec_cf3 = dict(sorted(Counter(eigs_cf3).items(), reverse=True))
    assert spec_cf3 == {161: 1, 25: 21, 17: 7, 9: 7, 5: 168, 1: 168, -3: 56, -15: 28, -23: 56}
    assert Fraction(1) + Fraction(161, 23) == Fraction(8, 1)

    # Exhaustive zero-float branch-and-bound: exact alpha(ComplexFlat(3)) == 36!
    v0 = (0, (0, 0, 0))
    non_cf3 = [v for v in verts3 if v != v0 and v not in S3]
    assert len(non_cf3) == 350

    def diff3(v1: Tuple[int, Tuple[int, ...]], v2: Tuple[int, Tuple[int, ...]]) -> Tuple[int, Tuple[int, ...]]:
        return (v1[0] ^ v2[0], ((v2[1][0] - v1[1][0]) & 3, (v2[1][1] - v1[1][1]) & 3, (v2[1][2] - v1[1][2]) & 3))

    compat_cf3 = [0] * len(non_cf3)
    for i, v1 in enumerate(non_cf3):
        mask = 0
        for j, v2 in enumerate(non_cf3):
            if i != j and diff3(v1, v2) not in S3:
                mask |= (1 << j)
        compat_cf3[i] = mask

    clq_cf3 = exact_max_clique_bitset(compat_cf3)
    alpha_cf3 = len(clq_cf3) + 1
    assert alpha_cf3 == 36
    I36 = [v0] + [non_cf3[i] for i in clq_cf3]
    for i in range(36):
        for j in range(i + 1, 36):
            assert diff3(I36[i], I36[j]) not in S3

    # Verify explicit DSATUR coloring <= 27 colors (zero monochromatic edges across all 512 verts)
    adj_cf3: List[List[int]] = [[] for _ in range(512)]
    for i in range(512):
        for j in range(i + 1, 512):
            if diff3(verts3[i], verts3[j]) in S3:
                adj_cf3[i].append(j)
                adj_cf3[j].append(i)
    color = [-1] * 512
    sat_sets: List[Set[int]] = [set() for _ in range(512)]
    for _ in range(512):
        v = max((i for i in range(512) if color[i] == -1), key=lambda i: (len(sat_sets[i]), len(adj_cf3[i]), -i))
        c = 0
        while c in sat_sets[v]:
            c += 1
        color[v] = c
        for nb in adj_cf3[v]:
            sat_sets[nb].add(c)
    num_colors = max(color) + 1
    assert num_colors <= 27
    for i in range(512):
        for j in adj_cf3[i]:
            assert color[i] != color[j]

    print("THEOREM_4_VERIFIED")
    return {
        "cf3_spec": spec_cf3,
        "cf3_alpha": alpha_cf3,
        "cf3_dsatur_colors": num_colors,
    }


# ---------------------------------------------------------------------------
# Theorem 5: Pure sign-free real graph-state contrast (b = 0)
# ---------------------------------------------------------------------------

def verify_theorem_5() -> Dict[str, object]:
    results = {}
    for n in (1, 2, 3, 4, 5):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(edges)
        xs = list(range(1 << n))
        qcols = [[((x >> i) & 1) & ((x >> j) & 1) for x in xs] for i, j in edges]
        half = 1 << (n - 1)
        S_pure: Set[int] = set()
        for um in range(1, 1 << m):
            q = [0] * (1 << n)
            mm = um
            idx = 0
            while mm:
                if mm & 1:
                    col = qcols[idx]
                    for x in range(1 << n):
                        q[x] ^= col[x]
                mm >>= 1
                idx += 1
            if sum(q) == half:
                S_pure.add(um)
        if n in (1, 2):
            assert len(S_pure) == 0
            results[n] = {"deg": 0, "chi": 1}
        elif n == 3:
            assert S_pure == {0b111}
            results[n] = {"deg": 1, "chi": 2}
        elif n == 4:
            assert len(S_pure) == 10
            # Verify EVERY balanced pure 4-vertex graph has odd edge count (3 or 5)!
            edge_counts = Counter(u.bit_count() for u in S_pure)
            assert edge_counts == {3: 4, 5: 6}
            # Edge-count parity coloring is an exact 2-coloring of all 64 pure 4-qubit graph states!
            for u in range(64):
                for s in S_pure:
                    v = u ^ s
                    assert (u.bit_count() & 1) != (v.bit_count() & 1)
            results[n] = {"deg": 10, "chi": 2, "edge_counts": dict(edge_counts)}
        elif n == 5:
            assert len(S_pure) == 317
            # Find explicit triangle (0, s1, s2) with s1, s2, s1^s2 in S_pure => chi >= 3!
            tri = None
            sp_list = sorted(S_pure)
            for i, s1 in enumerate(sp_list):
                for s2 in sp_list[i + 1:]:
                    if (s1 ^ s2) in S_pure:
                        tri = (0, s1, s2)
                        break
                if tri is not None:
                    break
            assert tri is not None
            results[n] = {"deg": 317, "triangle": tri}

    print("THEOREM_5_VERIFIED")
    return results


def main() -> None:
    audit_zero_float_ast(Path(__file__).resolve())
    print("ZERO_FLOAT_AST_CLEAN")
    verify_theorem_1()
    verify_theorem_2()
    verify_theorem_3()
    verify_theorem_4()
    verify_theorem_5()
    print("ALL_EXACT_CHECKS_PASSED")


if __name__ == "__main__":
    main()
