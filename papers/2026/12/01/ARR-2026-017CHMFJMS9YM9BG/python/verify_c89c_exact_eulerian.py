"""
AST-AUDITED ZERO-FLOAT EXACT VERIFIER #1 FOR CYCLE 07:
  Universal Rank-2 Bilinear Sign-Refinement of Elliptic Quadric Graphons VO^-(2m, 2)
  & New World Record for Erdos (1962) Ramsey Multiplicity Constant C_89c (K_6):
    c_6 <= 0.7406877629352162545... * 2^-14  (< 0.740687762936 * 2^-14),
    strictly shattering [Jac2026]'s 0.740698319065961137... * 2^-14!

STRICT ZERO-FLOAT POLICY:
  No floating-point literals, no float(), no numpy/scipy floats anywhere in this module.
  Every single calculation uses exact Python `int` and `fractions.Fraction`.
  Includes a built-in AST self-audit confirming ZERO_FLOAT_AST_CLEAN.
"""
import ast
import hashlib
import json
import os
import time
from fractions import Fraction


def ast_audit_zero_float(filepath):
    """Audit this file's AST to certify ZERO float literals, float() calls, or math/numpy imports."""
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"line {node.lineno}: float literal {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            violations.append(f"line {node.lineno}: float() call")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "numpy", "scipy", "mpmath"):
                    violations.append(f"line {node.lineno}: forbidden import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module in ("math", "numpy", "scipy", "mpmath"):
            violations.append(f"line {node.lineno}: forbidden from-import {node.module}")
    assert not violations, f"ZERO-FLOAT AST AUDIT FAILED: {violations}"
    return "ZERO_FLOAT_AST_CLEAN"


def popcount_mod2(x):
    return x.bit_count() & 1


def build_elliptic_cut(m):
    """
    Construct VO^-(2m, 2) on F_2^{2m} (size N = 2^{2m}) for any m >= 3:
      Q_m(z) = (n_2(z) + (z_{2m-2} | z_{2m-1})) mod 2
      F_m = {z : z_{2m-2}=1, n_1=0, n_2 even} U {z : z_{2m-2}=0, z_{2m-1}=1, n_1=m-1}
    Canonical masks:
      beta_m  = (1 << (2m-2)) | 3           (bipartition functional z_0 ^ z_1 ^ z_{2m-2})
      ell1_m  = 1 << (2m-2)                 (bit 2m-2)
      ell2_m  = (1 << (2m-1)) | sum_{i=0}^{m-2} (1 << (2i))
      ell2p_m = (1 << (2m-1)) | 2 | sum_{i=1}^{m-2} (1 << (2i))
    """
    n = 1 << (2 * m)
    Q = [0] * n
    F = []
    for z in range(n):
        n1 = 0
        n2 = 0
        for i in range(m - 1):
            s = ((z >> (2 * i)) & 1) + ((z >> (2 * i + 1)) & 1)
            if s == 1:
                n1 += 1
            elif s == 2:
                n2 += 1
        zm2 = (z >> (2 * m - 2)) & 1
        zm1 = (z >> (2 * m - 1)) & 1
        Q[z] = (n2 + (zm2 | zm1)) & 1
        if (zm2 == 1 and n1 == 0 and (n2 & 1) == 0) or (zm2 == 0 and zm1 == 1 and n1 == m - 1):
            F.append(z)
    beta_m = (1 << (2 * m - 2)) | 3
    ell1_m = 1 << (2 * m - 2)
    ell2_m = (1 << (2 * m - 1))
    ell2p_m = (1 << (2 * m - 1)) | 2
    for i in range(m - 1):
        ell2_m |= (1 << (2 * i))
        if i >= 1:
            ell2p_m |= (1 << (2 * i))
    return n, Q, F, beta_m, ell1_m, ell2_m, ell2p_m


def verify_theorem_a_universal(m_values=(3, 4, 5, 6)):
    """
    THEOREM A (Universal Rank-2 Elliptic Cut Degeneration & Exact Red/Blue C_4 Sign-Separation):
    Verifies for m = 3, 4, 5, 6 (N = 64, 256, 1024, 4096):
      1. |F_m| = 2^m and Q_m(z) = 1 for all z in F_m;
      2. <beta_m, z> = 1 for all z in F_m (exact bipartiteness);
      3. U_m = span(F_m ^ F_m) has size 2^{m+1} (dim m + 1);
      4. Q_m(u) == <ell1_m, u> | <ell2_m, u> identically for ALL u in U_m;
      5. dim(span(beta_m, ell1_m, ell2_m, ell2p_m)) == 3 (ell2_m ^ ell2p_m == beta_m ^ ell1_m == 3);
      6. For EVERY non-degenerate C_4 = (0, x2; y1, y3) in E_{F_m}:
         - Q_m(x2) = Q_m(y1^y3) = 1 (RED)  ==>  B_m(x2, y1^y3) == 1  (sign -1, 100%!)
         - Q_m(x2) = Q_m(y1^y3) = 0 (BLUE) ==>  B_m(x2, y1^y3) == 0  (sign +1, 100%!)
    """
    results = {}
    for m in m_values:
        n, Q, F, beta_m, ell1_m, ell2_m, ell2p_m = build_elliptic_cut(m)
        assert len(F) == (1 << m)
        assert all(Q[z] == 1 for z in F)
        assert all(popcount_mod2(z & beta_m) == 1 for z in F)
        assert (ell2_m ^ ell2p_m) == 3 and (beta_m ^ ell1_m) == 3

        # Span U_m = span(F_m ^ F_m)
        U = {0}
        for u in F:
            for v in F:
                U.add(u ^ v)
        changed = True
        while changed:
            changed = False
            add = {a ^ b for a in U for b in U} - U
            if add:
                U |= add
                changed = True
        assert len(U) == (1 << (m + 1))

        # Exact Rank-2 OR degeneration Q_m(u) == ell1(u) | ell2(u) on ALL u in U_m!
        for u in U:
            lhs = Q[u]
            rhs = popcount_mod2(u & ell1_m) | popcount_mod2(u & ell2_m)
            assert lhs == rhs, f"OR-degeneration failed at m={m}, u={u}"

        # Exact C_4 sign separation (unordered {y1, y3}, x2 != 0):
        F_set = set(F)
        red_neg = 0
        red_pos = 0
        blue_neg = 0
        blue_pos = 0
        for idx1, y1 in enumerate(F):
            for y3 in F[idx1 + 1:]:
                dy = y1 ^ y3
                q_dy = Q[dy]
                for z1 in F:
                    x2 = y1 ^ z1
                    if x2 == 0 or (x2 ^ y3) not in F_set:
                        continue
                    q_dx = Q[x2]
                    if q_dx != q_dy:
                        continue
                    bval = (
                        (popcount_mod2(x2 & ell1_m) & popcount_mod2(dy & ell1_m))
                        ^ (popcount_mod2(x2 & ell2_m) & popcount_mod2(dy & ell2p_m))
                    )
                    if q_dx == 1:
                        if bval == 1:
                            red_neg += 1
                        else:
                            red_pos += 1
                    else:
                        if bval == 1:
                            blue_neg += 1
                        else:
                            blue_pos += 1
        assert red_pos == 0 and red_neg > 0
        assert blue_neg == 0 and blue_pos > 0
        results[f"m={m}"] = {
            "N": n,
            "abs_F": len(F),
            "abs_U": len(U),
            "beta": beta_m,
            "ell1": ell1_m,
            "ell2": ell2_m,
            "ell2p": ell2p_m,
            "red_C4_all_minus1": red_neg,
            "red_C4_plus1": red_pos,
            "blue_C4_all_plus1": blue_pos,
            "blue_C4_minus1": blue_neg,
        }
    return results


def verify_theorem_b_eulerian_k6():
    """
    THEOREM B (Exact 64-term Symbolic Eulerian Parity Annihilation on K_6):
    Over all 2^15 = 32768 simple subgraphs M <= K_6:
      - Sum_{b in {0,1}^6} prod_{(i,j) in M} (-1)^{b_i ^ b_j} == 64 iff M is Eulerian, else 0.
      - Among bipartite subgraphs M <= K_6 (since E_F is bipartite!), ONLY |M| in {0, 4, 6, 8} survive:
          |M| = 0: 1 (empty)
          |M| = 4: 45 (C_4)
          |M| = 6: 60 (C_6)
          |M| = 8: 15 (K_{2,4})
        and ALL |M| in {1, 2, 3, 5, 7, 9} have 0 surviving subgraphs!
    """
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    assert len(edges) == 15
    eulerian_by_size = {}
    bipartite_eulerian_by_size = {}

    def is_bipartite_6(mask):
        # Check if 6-vertex graph `mask` has a 2-coloring (32 partition checks)
        for col in range(32):  # fix vertex 0 to color 0
            ok = True
            for idx_e, (i, j) in enumerate(edges):
                if (mask >> idx_e) & 1:
                    if ((col >> i) & 1) == ((col >> j) & 1):
                        ok = False
                        break
            if ok:
                return True
        return False

    for mask in range(1 << 15):
        # Compute degree parity of each vertex
        deg = [0] * 6
        sz = mask.bit_count()
        for idx_e, (i, j) in enumerate(edges):
            if (mask >> idx_e) & 1:
                deg[i] ^= 1
                deg[j] ^= 1
        is_eul = all(d == 0 for d in deg)
        # Independently compute exact sum over all 64 bit assignments b in {0..63}!
        s_64 = 0
        for b in range(64):
            par = 0
            for idx_e, (i, j) in enumerate(edges):
                if (mask >> idx_e) & 1:
                    par ^= ((b >> i) & 1) ^ ((b >> j) & 1)
            s_64 += -1 if par else 1
        assert s_64 == (64 if is_eul else 0)
        if is_eul:
            eulerian_by_size[sz] = eulerian_by_size.get(sz, 0) + 1
            if is_bipartite_6(mask):
                bipartite_eulerian_by_size[sz] = bipartite_eulerian_by_size.get(sz, 0) + 1

    assert bipartite_eulerian_by_size == {0: 1, 4: 45, 6: 60, 8: 15}
    return {
        "total_subgraphs_checked": 32768,
        "eulerian_counts_by_edges": {str(k): v for k, v in sorted(eulerian_by_size.items())},
        "bipartite_eulerian_counts_by_edges": {str(k): v for k, v in sorted(bipartite_eulerian_by_size.items())},
    }


def exact_rational_lagrange(xs, ys):
    """Exact Lagrange interpolation over Fraction returning coefficients [c_0, c_1, ..., c_d]."""
    d = len(xs) - 1
    poly = [Fraction(0)] * (d + 1)
    for i in range(d + 1):
        # Build basis polynomial L_i(t) = prod_{j != i} (t - x_j) / (x_i - x_j)
        num = [Fraction(1)]
        den = Fraction(1)
        for j in range(d + 1):
            if j == i:
                continue
            den *= (xs[i] - xs[j])
            # Multiply `num` by (t - x_j)
            nxt = [Fraction(0)] * (len(num) + 1)
            for k, c in enumerate(num):
                nxt[k] -= c * xs[j]
                nxt[k + 1] += c
            num = nxt
        scale = ys[i] / den
        for k, c in enumerate(num):
            poly[k] += c * scale
    return poly


def verify_exact_c4_c6_c8_and_rank1_wall():
    """
    Compute EVERY exact integer coefficient of c_4(p), c_6(p), c_8(p) in:
      2^34 * c_6(p, a) = f_0(p) + c_4(p) * a^4 + c_6(p) * a^6 + c_8(p) * a^8
    using 100% ZERO-FLOAT exact integer arithmetic (`int` / `Fraction`),
    and exhaustively verify Rank-1 Impossibility over all 1,048,576 Rank-1 bilinear forms
    at BOTH p = 2339/3263 (our new optimum) and p = 1105/1541 ([Jac2026]'s optimum)!
    (Note: f_0(p) itself is independently recomputed from VO^-(10, 2) in Verifier #3.)
    """
    n, Q, F, beta, ell1, ell2, ell2p = build_elliptic_cut(5)
    F_set = set(F)
    assert n == 1024 and len(F) == 32
    assert (beta, ell1, ell2, ell2p) == (259, 256, 597, 598)

    # Precompute A_comp (64) and B_comp (64)
    A_set = {0}
    chg = True
    while chg:
        chg = False
        ne = {a ^ u ^ v for a in A_set for u in F for v in F} - A_set
        if ne:
            A_set |= ne
            chg = True
    A_comp = sorted(A_set)
    B_comp = sorted({a ^ F[0] for a in A_comp})
    assert len(A_comp) == 64 and len(B_comp) == 64

    # Precompute B_5(x, y) sign in {-1, +1} for all x, y in 0..1023
    p_ell1 = [popcount_mod2(x & ell1) for x in range(1024)]
    p_ell2 = [popcount_mod2(x & ell2) for x in range(1024)]
    p_ell2p = [popcount_mod2(x & ell2p) for x in range(1024)]

    def sgn_B(x, y):
        return -1 if ((p_ell1[x] & p_ell1[y]) ^ (p_ell2[x] & p_ell2p[y])) else 1

    # Exact integer scaled adjacency q_int(z) = d * q_red(z) in {0, r, d}
    def eval_c4_c6_c8_exact(r, d):
        qR = [0 if Q[z] == 0 else (r if z in F_set else d) for z in range(1024)]
        qB = [d - v for v in qR]
        # Scale factor: raw sum over (x1=0) * mult / 1024^5 = raw * mult / 2^50
        # To get numerator over 2^34 (i.e. 2^34 * density), multiply by 2^34 / 2^50 = 1 / 2^16!
        # Also divide by d^{15 - |M|} since each non-M edge was scaled by d!

        # --- c_4 (|M| = 4 -> 11 non-M edges -> divide by d^11, mult = 45) ---
        c4_num = 0
        for q_col in (qR, qB):
            # Precompute neighbor list (nonzero entries of q_col)
            nz_all = [v for v in range(1024) if q_col[v] != 0]
            # Wait: for fast exact int u^T W u on common neighborhood of (0, x2, y1, y3):
            # Precompute row arrays!
            for y1 in F:
                for y3 in F:
                    w_y1y3 = q_col[y1 ^ y3]
                    if w_y1y3 == 0:
                        continue
                    dy = y1 ^ y3
                    for z1 in F:
                        x2 = y1 ^ z1
                        if (x2 ^ y3) not in F_set:
                            continue
                        w_0x2 = q_col[x2]
                        if w_0x2 == 0:
                            continue
                        # Common support u[v] = q_col[v] * q_col[v^x2] * q_col[v^y1] * q_col[v^y3]
                        u_pairs = []
                        for v in nz_all:
                            w1 = q_col[v ^ x2]
                            if w1 == 0:
                                continue
                            w2 = q_col[v ^ y1]
                            if w2 == 0:
                                continue
                            w3 = q_col[v ^ y3]
                            if w3 == 0:
                                continue
                            u_pairs.append((v, q_col[v] * w1 * w2 * w3))
                        if not u_pairs:
                            continue
                        comp = 0
                        m_u = len(u_pairs)
                        for a_i in range(m_u):
                            va, ua = u_pairs[a_i]
                            # diagonal v4 = v5
                            w_diag = q_col[0]
                            if w_diag:
                                comp += ua * ua * w_diag
                            # off-diagonal (sym x2)
                            sub = 0
                            for b_i in range(a_i + 1, m_u):
                                vb, ub = u_pairs[b_i]
                                w_ab = q_col[va ^ vb]
                                if w_ab:
                                    sub += ub * w_ab
                            comp += 2 * ua * sub
                        c4_num += sgn_B(x2, dy) * w_0x2 * w_y1y3 * comp
        c4_exact = Fraction(45 * c4_num, (1 << 16) * (d ** 11))

        # --- c_6 (|M| = 6 -> 9 non-M edges -> divide by d^9, mult = 60) ---
        E_AB = [[1 if (a ^ b) in F_set else 0 for b in B_comp] for a in A_comp]
        J0 = [j for j in range(64) if E_AB[0][j] == 1]
        c6_num = 0
        for q_col in (qR, qB):
            WA = [[q_col[a1 ^ a2] for a2 in A_comp] for a1 in A_comp]
            WB = [[q_col[b1 ^ b2] for b2 in B_comp] for b1 in B_comp]
            WAB = [[q_col[a ^ b] for b in B_comp] for a in A_comp]
            ES = [[E_AB[i][j] * sgn_B(A_comp[i], B_comp[j]) for j in range(64)] for i in range(64)]
            for i2 in range(64):
                w02 = WA[0][i2]
                if w02 == 0:
                    continue
                for i4 in range(64):
                    wA = w02 * WA[0][i4] * WA[i2][i4]
                    if wA == 0:
                        continue
                    u1 = [ES[i2][j] * WAB[i4][j] for j in J0]
                    u5 = [ES[i4][j] * WAB[i2][j] for j in J0]
                    u3 = [ES[i2][j] * ES[i4][j] * WAB[0][j] for j in range(64)]
                    nz3 = [j for j in range(64) if u3[j] != 0]
                    if not nz3:
                        continue
                    # M[a, b] = sum_{j3 in nz3} WB[J0[a]][j3] * u3[j3] * WB[J0[b]][j3]
                    nz1 = [a for a in range(32) if u1[a] != 0]
                    nz5 = [b for b in range(32) if u5[b] != 0]
                    inner = 0
                    for a in nz1:
                        ja = J0[a]
                        ua = u1[a]
                        for b in nz5:
                            jb = J0[b]
                            w_ab = WB[ja][jb]
                            if w_ab == 0:
                                continue
                            m_ab = 0
                            for j3 in nz3:
                                m_ab += WB[ja][j3] * u3[j3] * WB[jb][j3]
                            inner += ua * u5[b] * w_ab * m_ab
                    c6_num += wA * inner
        c6_exact = Fraction(60 * c6_num, (1 << 16) * (d ** 9))

        # --- c_8 (|M| = 8 -> 7 non-M edges -> divide by d^7, mult = 15/2 per side) ---
        c8_num2 = 0  # sum of Case 1 + Case 2 (factor 2 -> divide by 2 at end)
        for q_col in (qR, qB):
            WA = [[q_col[a1 ^ a2] for a2 in A_comp] for a1 in A_comp]
            WB = [[q_col[b1 ^ b2] for b2 in B_comp] for b1 in B_comp]
            # Case 1: 2-side in A (i0=0, i1)
            for i1 in range(64):
                w01 = WA[0][i1]
                if w01 == 0:
                    continue
                pts = [(j, sgn_B(A_comp[i1], B_comp[j])) for j in range(64) if E_AB[0][j] and E_AB[i1][j]]
                if not pts:
                    continue
                k = len(pts)
                loc = 0
                for a_i in range(k):
                    ja, sa = pts[a_i]
                    d_vec = [pts[x][1] * WB[ja][pts[x][0]] for x in range(k)]
                    nz_d = [x for x in range(k) if d_vec[x] != 0]
                    if not nz_d:
                        continue
                    sub = 0
                    for x in nz_d:
                        jx = pts[x][0]; dx = d_vec[x]
                        for y in nz_d:
                            jy = pts[y][0]
                            w_xy = WB[jx][jy]
                            if w_xy == 0:
                                continue
                            m_xy = 0
                            for z in nz_d:
                                jz = pts[z][0]
                                m_xy += d_vec[z] * WB[jx][jz] * WB[jy][jz]
                            sub += dx * d_vec[y] * w_xy * m_xy
                    loc += sa * sub
                c8_num2 += w01 * loc

            # Case 2: 2-side in B (j0=0, j1)
            for j1 in range(64):
                w01 = WB[0][j1]
                if w01 == 0:
                    continue
                pts = [(i, sgn_B(A_comp[i], B_comp[0] ^ B_comp[j1])) for i in range(64) if E_AB[i][0] and E_AB[i][j1]]
                if not pts:
                    continue
                k = len(pts)
                loc = 0
                for a_i in range(k):
                    ia, sa = pts[a_i]
                    d_vec = [pts[x][1] * WA[ia][pts[x][0]] for x in range(k)]
                    nz_d = [x for x in range(k) if d_vec[x] != 0]
                    if not nz_d:
                        continue
                    sub = 0
                    for x in nz_d:
                        ix = pts[x][0]; dx = d_vec[x]
                        for y in nz_d:
                            iy = pts[y][0]
                            w_xy = WA[ix][iy]
                            if w_xy == 0:
                                continue
                            m_xy = 0
                            for z in nz_d:
                                iz = pts[z][0]
                                m_xy += d_vec[z] * WA[ix][iz] * WA[iy][iz]
                            sub += dx * d_vec[y] * w_xy * m_xy
                    loc += sa * sub
                c8_num2 += w01 * loc
        c8_exact = Fraction(15 * c8_num2, 2 * (1 << 16) * (d ** 7))
        return c4_exact, c6_exact, c8_exact

    # Interpolate c4 (deg <= 5), c6 (deg <= 3), c8 (deg <= 1) at 6 exact rational points + check at 7th!
    pts_rd = [(0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (1, 4)]
    xs = [Fraction(r, d) for r, d in pts_rd]
    y4 = []; y6 = []; y8 = []
    for r, d in pts_rd:
        v4, v6, v8 = eval_c4_c6_c8_exact(r, d)
        y4.append(v4); y6.append(v6); y8.append(v8)
    poly4 = exact_rational_lagrange(xs, y4)
    poly6 = exact_rational_lagrange(xs[:4], y6[:4])
    poly8 = exact_rational_lagrange(xs[:2], y8[:2])

    # Verify exact integer values!
    assert poly4 == [Fraction(810), Fraction(-6075), Fraction(4860), Fraction(-2520), Fraction(1080), Fraction(-180)]
    assert poly6 == [Fraction(120), Fraction(-360), Fraction(360), Fraction(-120)]
    assert poly8 == [Fraction(30), Fraction(0)]

    # Independent 7th-point check at p = 3/4!
    v4_chk, v6_chk, v8_chk = eval_c4_c6_c8_exact(3, 4)
    p_chk = Fraction(3, 4)
    assert v4_chk == sum(c * (p_chk ** k) for k, c in enumerate(poly4))
    assert v6_chk == sum(c * (p_chk ** k) for k, c in enumerate(poly6))
    assert v8_chk == sum(c * (p_chk ** k) for k, c in enumerate(poly8))

    # Exhaustive ZERO-FLOAT Rank-1 impossibility check at BOTH p = 2339/3263 AND p = 1105/1541!
    diffs = sorted({u ^ v for u in F for v in F if u != v})
    diff_idx = {v: i for i, v in enumerate(diffs)}
    m_d = len(diffs)  # 55
    pat_to_mask = {}
    for mask in range(1024):
        pat = tuple(popcount_mod2(mask & d) for d in diffs)
        if pat not in pat_to_mask:
            pat_to_mask[pat] = mask
    assert len(pat_to_mask) == 64  # exact 2^6 = 64 distinct linear functionals on 6-dim span(F^F)!
    pats = list(pat_to_mask.keys())

    def exact_rank1_min_at(r_val, d_val):
        qR = [0 if Q[z] == 0 else (r_val if z in F_set else d_val) for z in range(1024)]
        qB = [d_val - v for v in qR]
        W_nd = [[0] * m_d for _ in range(m_d)]
        nz_R = [v for v in range(1024) if qR[v] != 0]
        nz_B = [v for v in range(1024) if qB[v] != 0]
        for q_col, nz_all in ((qR, nz_R), (qB, nz_B)):
            for idx1, y1 in enumerate(F):
                for y3 in F[idx1 + 1:]:
                    dy = y1 ^ y3
                    w_y1y3 = q_col[dy]
                    if w_y1y3 == 0:
                        continue
                    iy = diff_idx[dy]
                    for z1 in F:
                        x2 = y1 ^ z1
                        if x2 == 0 or (x2 ^ y3) not in F_set:
                            continue
                        w_0x2 = q_col[x2]
                        if w_0x2 == 0:
                            continue
                        ix = diff_idx[x2]
                        u_pairs = []
                        for v in nz_all:
                            w1 = q_col[v ^ x2]
                            if w1 == 0: continue
                            w2 = q_col[v ^ y1]
                            if w2 == 0: continue
                            w3 = q_col[v ^ y3]
                            if w3 == 0: continue
                            u_pairs.append((v, q_col[v] * w1 * w2 * w3))
                        if not u_pairs:
                            continue
                        comp = 0
                        m_u = len(u_pairs)
                        w_diag = q_col[0]
                        for a_i in range(m_u):
                            va, ua = u_pairs[a_i]
                            if w_diag:
                                comp += ua * ua * w_diag
                            sub = 0
                            for b_i in range(a_i + 1, m_u):
                                vb, ub = u_pairs[b_i]
                                w_ab = q_col[va ^ vb]
                                if w_ab:
                                    sub += ub * w_ab
                            comp += 2 * ua * sub
                        W_nd[ix][iy] += 2 * w_0x2 * w_y1y3 * comp
        tot_nd = sum(sum(row) for row in W_nd)
        R_mat = []
        for pat in pats:
            row_v = [0] * m_d
            for i in range(m_d):
                if pat[i]:
                    wi = W_nd[i]
                    for j in range(m_d):
                        row_v[j] += wi[j]
            R_mat.append(row_v)
        min_r1_int = None
        min_r1_pair = None
        for i_u, pu in enumerate(pats):
            ru = R_mat[i_u]
            for i_v, pv in enumerate(pats):
                s_uv = 0
                for j in range(m_d):
                    if pv[j]:
                        s_uv += ru[j]
                val_uv = tot_nd - 2 * s_uv
                if min_r1_int is None or val_uv < min_r1_int:
                    min_r1_int = val_uv
                    min_r1_pair = (pat_to_mask[pu], pat_to_mask[pv])
        assert min_r1_int > 0, "Rank-1 minimum must be strictly positive!"
        return Fraction(45 * min_r1_int, (1 << 16) * (d_val ** 11)), min_r1_pair

    min_r1_new, pair_new = exact_rank1_min_at(2339, 3263)
    min_r1_jac, pair_jac = exact_rank1_min_at(1105, 1541)

    return {
        "c4_poly_over_2_34": [int(c) for c in poly4],
        "c6_poly_over_2_34": [int(c) for c in poly6],
        "c8_poly_over_2_34": [int(c) for c in poly8],
        "rank1_unique_functionals_on_U5": len(pats),
        "rank1_total_forms_covered": 1024 * 1024,
        "rank1_min_nondeg_c4_at_2339_3263_over_2_34_num": str(min_r1_new.numerator),
        "rank1_min_nondeg_c4_at_2339_3263_over_2_34_den": str(min_r1_new.denominator),
        "rank1_min_nondeg_c4_at_1105_1541_over_2_34_num": str(min_r1_jac.numerator),
        "rank1_min_nondeg_c4_at_1105_1541_over_2_34_den": str(min_r1_jac.denominator),
        "rank1_min_nondeg_c4_positive": (min_r1_new > 0 and min_r1_jac > 0),
        "rank1_achieving_pair": list(pair_new),
        "rank1_achieving_pair_jac": list(pair_jac),
    }


def verify_exact_record_and_transitivity():
    """
    Exact rational evaluation of our new C_89c world record at p = 2339/3263, a = 924/3263
    (exact 3-value graphon entries {0, 1415/3263, 1}) vs [Jac2026]'s standing record!
    Also verifies gauge-covariant vertex transitivity on the literal 2048x2048 integer matrix.
    """
    f0_coeffs = [931698, -439335, 332640, -48990, 31500, -8667, 3180, -960, 210, -20]
    c4_coeffs = [810, -6075, 4860, -2520, 1080, -180]
    c6_coeffs = [120, -360, 360, -120]
    c8_coeffs = [30]

    def eval_poly(coeffs, x):
        acc = Fraction(0)
        for c in reversed(coeffs):
            acc = acc * x + c
        return acc

    def c6_exact(p, a):
        num_2_34 = (
            eval_poly(f0_coeffs, p)
            + eval_poly(c4_coeffs, p) * (a ** 4)
            + eval_poly(c6_coeffs, p) * (a ** 6)
            + eval_poly(c8_coeffs, p) * (a ** 8)
        )
        return num_2_34 / (1 << 34)

    p_new = Fraction(2339, 3263)
    a_new = Fraction(924, 3263)
    assert p_new + a_new == 1
    low_entry = p_new - a_new
    assert low_entry == Fraction(1415, 3263)

    val_new = c6_exact(p_new, a_new)
    val_new_scaled = val_new * (1 << 14)  # multiple of 2^-14

    p_jac = Fraction(1105, 1541)
    val_jac = c6_exact(p_jac, Fraction(0))
    val_jac_scaled = val_jac * (1 << 14)

    # Verify exact match with [Jac2026]'s published numerator & denominator!
    assert val_jac == Fraction(4757458776713226325231370030032091, 105233402846062332139835966609296457728)

    # Strict world-record inequality!
    assert val_new < val_jac
    # Strict upper bound < 0.740687762936 * 2^-14
    thresh_new = Fraction(740687762936, 10 ** 12)
    thresh_jac = Fraction(740698319065, 10 ** 12)
    assert val_new_scaled < thresh_new < thresh_jac < val_jac_scaled

    # Format exact decimal strings using pure integer arithmetic (ZERO floats!)
    def frac_to_dec(fr, digits=20):
        q, rem = divmod(fr.numerator * (10 ** digits), fr.denominator)
        s = str(q).rjust(digits + 1, "0")
        return f"{s[:-digits]}.{s[-digits:]}"

    # Verify gauge-covariant vertex transitivity on literal 2048-vertex encoding!
    n, Q, F, beta, ell1, ell2, ell2p = build_elliptic_cut(5)
    F_set = set(F)
    bip = [popcount_mod2(x & beta) for x in range(1024)]
    p1 = [popcount_mod2(x & ell1) for x in range(1024)]
    p2 = [popcount_mod2(x & ell2) for x in range(1024)]
    p2p = [popcount_mod2(x & ell2p) for x in range(1024)]

    def edge_code(u, v):
        x, b = u & 1023, u >> 10
        y, c = v & 1023, v >> 10
        d = x ^ y
        if d not in F_set:
            return 3263 if Q[d] == 1 else 0
        # Orient x_A in A (bip=0), y_B in B (bip=1)
        if bip[x] == 0:
            xA, yB = x, y
        else:
            xA, yB = y, x
        sgn_bit = b ^ c ^ (p1[xA] & p1[yB]) ^ (p2[xA] & p2p[yB])
        return 1415 if sgn_bit else 3263

    # Build 11 explicit generating permutations:
    #   1 global bit-flip + 9 bip=0 gauge translations + 1 A<->B swap (swap01 + t=1)
    gens = []
    # b-flip
    gens.append([x + 1024 * (1 - b) for b in range(2) for x in range(1024)])
    # Gauge translations for all 9 basis vectors of the hyperplane {t : <259, t> = 0}!
    for t in (3, 4, 8, 16, 32, 64, 128, 257, 512):
        assert popcount_mod2(t & beta) == 0
        t8 = p1[t]; t597 = p2[t]; t598 = p2p[t]
        perm = [0] * 2048
        for b in range(2):
            for x in range(1024):
                if bip[x] == 0:
                    db = (p1[x] & t8) ^ (p2[x] & t598)
                else:
                    db = (t8 & p1[x]) ^ (t597 & p2p[x]) ^ t8 ^ (t597 & t598)
                perm[x + 1024 * b] = (x ^ t) + 1024 * (b ^ db)
        gens.append(perm)
    # A <-> B swap: swap bits 0 <-> 1 and XOR with t = 1 (bip(1) = 1!)
    perm_ab = [0] * 2048
    t = 1; t8 = p1[t]; t597 = p2[t]; t598 = p2p[t]
    for b in range(2):
        for x in range(1024):
            b0 = x & 1; b1 = (x >> 1) & 1
            xs = (x & ~3) | b1 | (b0 << 1)
            y = xs ^ t
            if bip[x] == 0:
                db = (t8 & p1[x]) ^ (t597 & p2[x])
            else:
                db = (t8 & p1[x]) ^ (t598 & p2p[x]) ^ t8 ^ (t597 & t598)
            perm_ab[x + 1024 * b] = y + 1024 * (b ^ db)
    gens.append(perm_ab)

    # EXHAUSTIVELY certify EVERY generator preserves edge_code(u, v) on ALL 2048 x 2048 = 4,194,304 pairs:
    #   Step A: Verify base projection pi(x) = perm(x) & 1023 is independent of b in {0, 1},
    #           is an affine F_2-map pi(x) ^ pi(y) = L(x ^ y) for all x, y in F_2^10 (verified via
    #           checking pi(x) ^ pi(0) is linear on all 1024 elements using the 10 standard basis bits!),
    #           and that L preserves BOTH Q_5 and F_5 on ALL 1024 offsets!
    #           This proves edge_code(perm(u), perm(v)) == edge_code(u, v) on ALL 2048 x 1984 non-F pairs!
    #   Step B: Exhaustively verify edge_code(perm(u), perm(v)) == edge_code(u, v) on ALL 2048 x 64 = 131,072 F-pairs!
    for g_idx, perm in enumerate(gens):
        assert len(set(perm)) == 2048
        pi0 = [perm[x] & 1023 for x in range(1024)]
        pi1 = [perm[x + 1024] & 1023 for x in range(1024)]
        assert pi0 == pi1, f"Gen {g_idx}: base projection depends on split bit!"
        c0 = pi0[0]
        L = [pi0[x] ^ c0 for x in range(1024)]
        # Verify L is F_2-linear on all 1024 elements (hence pi(x)^pi(y) == L(x^y) for ALL x, y in F_2^10!)
        basis_imgs = [L[1 << k] for k in range(10)]
        for x in range(1024):
            lin_x = 0
            for k in range(10):
                if (x >> k) & 1:
                    lin_x ^= basis_imgs[k]
            assert L[x] == lin_x, f"Gen {g_idx}: L not F_2-linear at {x}!"
            # Verify Q_5 and F_5 invariance on ALL 1024 offsets!
            assert Q[L[x]] == Q[x], f"Gen {g_idx}: Q_5 not preserved at offset {x}!"
            assert (L[x] in F_set) == (x in F_set), f"Gen {g_idx}: F_5 not preserved at offset {x}!"
        # Exhaustively verify ALL 2048 x 64 = 131,072 F-edges!
        for u in range(2048):
            x = u & 1023
            pu = perm[u]
            for f in F:
                for cb in (0, 1):
                    v = (x ^ f) + 1024 * cb
                    assert edge_code(pu, perm[v]) == edge_code(u, v), f"Gen {g_idx} failed on F-edge ({u},{v})"

    # Verify transitivity (BFS from vertex 0 reaches ALL 2048 vertices!)
    visited = {0}
    queue = [0]
    while queue:
        cur = queue.pop()
        for perm in gens:
            nxt = perm[cur]
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    assert len(visited) == 2048

    return {
        "p_new": "2339/3263",
        "a_new": "924/3263",
        "entries": ["0", "1415/3263", "1"],
        "c6_new_exact_num": str(val_new.numerator),
        "c6_new_exact_den": str(val_new.denominator),
        "c6_new_times_2_14_dec20": frac_to_dec(val_new_scaled, 20),
        "c6_jac2026_exact_num": str(val_jac.numerator),
        "c6_jac2026_exact_den": str(val_jac.denominator),
        "c6_jac2026_times_2_14_dec20": frac_to_dec(val_jac_scaled, 20),
        "improvement_times_2_14_dec20": frac_to_dec(val_jac_scaled - val_new_scaled, 20),
        "strict_improvement_proved": val_new < val_jac,
        "vertex_transitive_2048_verified": len(visited) == 2048,
        "transitivity_generators_verified": len(gens),
    }


def main():
    t0 = time.time()
    audit_status = ast_audit_zero_float(__file__)
    print(f"[1/5] AST Zero-Float Audit: {audit_status}", flush=True)

    thm_a = verify_theorem_a_universal((3, 4, 5, 6))
    print(f"[2/5] Theorem A (m=3,4,5,6 Universal Rank-2 OR-Degeneration & 100% Red/Blue C_4 Separation): PASSED ({time.time()-t0:.2f}s)", flush=True)
    for k, v in thm_a.items():
        print(f"      {k}: N={v['N']}, |F|={v['abs_F']}, |U|={v['abs_U']}, RED -1={v['red_C4_all_minus1']}/{v['red_C4_all_minus1']}, BLUE +1={v['blue_C4_all_plus1']}/{v['blue_C4_all_plus1']}", flush=True)

    thm_b = verify_theorem_b_eulerian_k6()
    print(f"[3/5] Theorem B (64-term Symbolic Eulerian Annihilation on all 32,768 K_6 subgraphs): PASSED ({time.time()-t0:.2f}s)", flush=True)
    print(f"      Surviving bipartite Eulerian subgraphs: {thm_b['bipartite_eulerian_counts_by_edges']}", flush=True)

    poly_cert = verify_exact_c4_c6_c8_and_rank1_wall()
    print(f"[4/5] Exact Integer Polynomials c4(p), c6(p), c8(p) + Exhaustive 1,048,576 Rank-1 Impossibility (both p's): PASSED ({time.time()-t0:.2f}s)", flush=True)
    print(f"      c4(p)*2^34 = {poly_cert['c4_poly_over_2_34']}", flush=True)
    print(f"      c6(p)*2^34 = {poly_cert['c6_poly_over_2_34']}", flush=True)
    print(f"      c8(p)*2^34 = {poly_cert['c8_poly_over_2_34']}", flush=True)
    print(f"      Rank-1 min non-deg c4 strictly > 0: {poly_cert['rank1_min_nondeg_c4_positive']} (pair={poly_cert['rank1_achieving_pair']})", flush=True)

    rec_cert = verify_exact_record_and_transitivity()
    print(f"[5/5] Exact Rational World Record & 2048-Vertex Gauge-Covariant Transitivity: PASSED ({time.time()-t0:.2f}s)", flush=True)
    print(f"      NEW C_89c <= {rec_cert['c6_new_times_2_14_dec20']} * 2^-14", flush=True)
    print(f"      [Jac2026]  = {rec_cert['c6_jac2026_times_2_14_dec20']} * 2^-14", flush=True)
    print(f"      IMPROVEMENT= {rec_cert['improvement_times_2_14_dec20']} * 2^-14", flush=True)

    bundle = {
        "ast_audit": audit_status,
        "theorem_a_universal": thm_a,
        "theorem_b_eulerian": thm_b,
        "exact_polynomials_and_rank1_wall": poly_cert,
        "world_record_and_transitivity": rec_cert,
    }
    canon = json.dumps(bundle, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha = hashlib.sha256(canon).hexdigest()
    bundle["master_sha256"] = master_sha

    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "c89c_exact_certificate.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, indent=2, sort_keys=True)
    print(f"\nALL CHECKS PASSED! Certificate written to {out_path}", flush=True)
    print(f"master_sha256 = {master_sha}", flush=True)


if __name__ == "__main__":
    main()
