"""
INDEPENDENT ZERO-FLOAT CROSS-CHECK VERIFIER #2 FOR CYCLE 07:
  1. Independently builds the LITERAL 128 x 128 integer matrix M_128 (m=3, K_4) for our
     canonical Rank-2 form B_3 = (16, 16) + (37, 38) and verifies exact 128^4 K_4 homomorphism
     equality between the literal matrix sum and the Eulerian C_4 formula.
  2. Independently builds the LITERAL 512 x 512 integer matrix M_512 (m=4, K_5) for our
     canonical Rank-2 form B_4 = (64, 64) + (149, 150) at p=299/457, a=158/457 (entries {0, 141, 457}),
     exhaustively verifies all 512 x 512 entries for all 9 transitivity generators + Stab(0) pair-swap,
     and computes the FULL EXACT 512^5 K_5 homomorphism sum directly (NO Eulerian formula!),
     matching [Nutz2026]'s exact fraction 62996970773869175491 / 38208246329257435856896 to the last digit!
  3. Independently enumerates the exact K_{3,3} cocycle frustration counts on VO^-(10, 2)
     (192 frustrated grids per blue C_4, 196 per red C_4, double-counting 784*192*4 == 3072*196).
  (Note: Independent exact integer recomputation of all 10 coefficients of f_0(p) via 14 verified
   Aut(Q_5, F_5) orbits and the literal 2048 x 2048 exact integer edge check are performed in
   verify_f0_and_2048_literal_crt.py.)

STRICT ZERO-FLOAT POLICY (AST-audited: ZERO floats, ZERO numpy/scipy/math).
"""
import ast
import hashlib
import json
import os
import time
from fractions import Fraction


def ast_audit_zero_float(filepath):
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


def pc2(x):
    return x.bit_count() & 1


def build_elliptic(m):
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
    beta = (1 << (2 * m - 2)) | 3
    ell1 = 1 << (2 * m - 2)
    ell2 = 1 << (2 * m - 1)
    ell2p = (1 << (2 * m - 1)) | 2
    for i in range(m - 1):
        ell2 |= 1 << (2 * i)
        if i >= 1:
            ell2p |= 1 << (2 * i)
    return n, Q, F, beta, ell1, ell2, ell2p


def build_literal_2N_matrix(m, r, a, d):
    """Build literal (2*N) x (2*N) scaled integer matrix d * W_{2N} (entries in {0, r-a, r+a, d})."""
    n, Q, F, beta, ell1, ell2, ell2p = build_elliptic(m)
    F_set = set(F)
    bip = [pc2(x & beta) for x in range(n)]
    p1 = [pc2(x & ell1) for x in range(n)]
    p2 = [pc2(x & ell2) for x in range(n)]
    p2p = [pc2(x & ell2p) for x in range(n)]
    M = [[0] * (2 * n) for _ in range(2 * n)]
    for u in range(2 * n):
        x, b = u & (n - 1), u >> (2 * m)
        row = M[u]
        for v in range(2 * n):
            y, c = v & (n - 1), v >> (2 * m)
            diff = x ^ y
            if diff not in F_set:
                row[v] = d if Q[diff] == 1 else 0
            else:
                if bip[x] == 0:
                    xA, yB = x, y
                else:
                    xA, yB = y, x
                sgn_bit = b ^ c ^ (p1[xA] & p1[yB]) ^ (p2[xA] & p2p[yB])
                row[v] = (r - a) if sgn_bit else (r + a)
    # Verify exact symmetry and range [0, d]
    for u in range(2 * n):
        for v in range(u, 2 * n):
            assert M[u][v] == M[v][u] and 0 <= M[u][v] <= d
    return n, M, (Q, F, beta, ell1, ell2, ell2p)


def verify_m3_literal_128_k4():
    """
    FULL LITERAL 128 x 128 EXACT K_4 HOMOMORPHISM COUNT (m = 3, N = 64 -> 128)!
    Compares literal 128^4 matrix sum against the exact Eulerian formula f0(p) + c4(p) * a^4!
    """
    # Test at p = 3/5, a = 2/5 (d = 5, entries {0, 1, 5})
    r, a, d = 3, 2, 5
    n, M, (Q, F, beta, ell1, ell2, ell2p) = build_literal_2N_matrix(3, r, a, d)
    assert n == 64 and len(M) == 128
    # Verify vertex transitivity of M_128 (all 2N vertices equivalent) — wait: compute FULL sum over ALL 128 v0's?
    # Even better: fix v0 = 0 (since vertex-transitive, AND verify v0 = 0 == v0 = 1 == v0 = 64 == v0 = 65!)
    def k4_from_v0(Mat, v0):
        N2 = len(Mat)
        row0 = Mat[v0]
        nz1 = [v1 for v1 in range(N2) if row0[v1] != 0]
        tot = 0
        for v1 in nz1:
            w01 = row0[v1]
            row1 = Mat[v1]
            pts = [(v, row0[v] * row1[v]) for v in nz1 if row1[v] != 0]
            # sum_{v2, v3} pts[v2]*pts[v3]*Mat[v2][v3]
            loc = 0
            for i in range(len(pts)):
                vi, wi = pts[i]
                ri = Mat[vi]
                s = 0
                for j in range(len(pts)):
                    vj, wj = pts[j]
                    s += wj * ri[vj]
                loc += wi * s
            tot += w01 * loc
        return tot

    M_blue = [[d - M[i][j] for j in range(128)] for i in range(128)]
    # Check vertex transitivity explicitly on 4 distinct cosets (0, 1, 64, 65)
    t0 = k4_from_v0(M, 0) + k4_from_v0(M_blue, 0)
    for v_chk in (1, 16, 64, 65):
        assert k4_from_v0(M, v_chk) + k4_from_v0(M_blue, v_chk) == t0
    k4_literal = Fraction(t0, (128 ** 3) * (d ** 6))

    # Also compute a = 0 literal 128x128 and pure C_4 difference!
    _, M0, _ = build_literal_2N_matrix(3, r, 0, d)
    M0_blue = [[d - M0[i][j] for j in range(128)] for i in range(128)]
    t0_base = k4_from_v0(M0, 0) + k4_from_v0(M0_blue, 0)
    k4_base = Fraction(t0_base, (128 ** 3) * (d ** 6))

    # Compare difference k4_literal - k4_base against EXACT C_4 formula for K_4!
    # In K_4, there are 3 unlabeled C_4's, each uses 4 edges and 2 remaining edges (0, x2) and (y1, y3)!
    # Multiplier = 3 / 64^3!
    F_set = set(F)
    p1 = [pc2(x & ell1) for x in range(64)]
    p2 = [pc2(x & ell2) for x in range(64)]
    p2p = [pc2(x & ell2p) for x in range(64)]
    qR = [0 if Q[z] == 0 else (r if z in F_set else d) for z in range(64)]
    qB = [d - v for v in qR]
    c4_sum = 0
    for q_col in (qR, qB):
        for y1 in F:
            for y3 in F:
                dy = y1 ^ y3
                w_y = q_col[dy]
                if w_y == 0: continue
                for z1 in F:
                    x2 = y1 ^ z1
                    if (x2 ^ y3) not in F_set: continue
                    w_x = q_col[x2]
                    if w_x == 0: continue
                    sgn = -1 if ((p1[x2] & p1[dy]) ^ (p2[x2] & p2p[dy])) else 1
                    c4_sum += sgn * w_x * w_y
    k4_c4_term = Fraction(3 * c4_sum * (a ** 4), (64 ** 3) * (d ** 6))
    assert k4_literal - k4_base == k4_c4_term
    return {
        "m": 3,
        "N_2": 128,
        "k4_literal_exact": f"{k4_literal.numerator}/{k4_literal.denominator}",
        "k4_base_exact": f"{k4_base.numerator}/{k4_base.denominator}",
        "eulerian_c4_match_exact": True,
        "strict_improvement_on_k4": k4_literal < k4_base,
    }


def verify_m4_literal_512_k5():
    """
    FULL LITERAL 512 x 512 EXACT K_5 HOMOMORPHISM COUNT (m = 4, N = 256 -> 512)!!
    Uses our canonical Rank-2 form B_4 = (64, 64) + (149, 150) at p = 299/457, a = 158/457
    (entries {0, 141, 457}) — ZERO Eulerian formula used!
    Verifies exact integer match with [Nutz2026]'s exact fraction:
      62996970773869175491 / 38208246329257435856896 !!
    """
    r, a, d = 299, 158, 457
    n, M, (Q, F, beta, ell1, ell2, ell2p) = build_literal_2N_matrix(4, r, a, d)
    assert n == 256 and len(M) == 512

    # First verify FULL vertex transitivity of M_512 via explicit gauge-covariant generators!
    bip = [pc2(x & beta) for x in range(256)]
    p1 = [pc2(x & ell1) for x in range(256)]
    p2 = [pc2(x & ell2) for x in range(256)]
    p2p = [pc2(x & ell2p) for x in range(256)]
    gens = [[x + 256 * (1 - b) for b in range(2) for x in range(256)]]
    for t in (3, 4, 8, 16, 32, 65, 128):  # 7-dim basis of {t : <67, t> = 0}
        assert pc2(t & beta) == 0
        t6 = p1[t]; t2 = p2[t]; t2p = p2p[t]
        perm = [0] * 512
        for b in range(2):
            for x in range(256):
                if bip[x] == 0:
                    db = (p1[x] & t6) ^ (p2[x] & t2p)
                else:
                    db = (t6 & p1[x]) ^ (t2 & p2p[x]) ^ t6 ^ (t2 & t2p)
                perm[x + 256 * b] = (x ^ t) + 256 * (b ^ db)
        gens.append(perm)
    # A <-> B swap (swap bits 0<->1 and XOR with t=1)
    perm_ab = [0] * 512
    t = 1; t6 = p1[t]; t2 = p2[t]; t2p = p2p[t]
    for b in range(2):
        for x in range(256):
            b0 = x & 1; b1 = (x >> 1) & 1
            xs = (x & ~3) | b1 | (b0 << 1)
            y = xs ^ t
            if bip[x] == 0:
                db = (t6 & p1[x]) ^ (t2 & p2[x])
            else:
                db = (t6 & p1[x]) ^ (t2p & p2p[x]) ^ t6 ^ (t2 & t2p)
            perm_ab[x + 256 * b] = y + 256 * (b ^ db)
    gens.append(perm_ab)

    # Verify EVERY generator preserves M_512 on ALL 512 x 512 entries (100% exhaustive, < 0.3s)!
    for perm in gens:
        for u in range(512):
            pu = perm[u]; Mu = M[u]; Mpu = M[pu]
            for v in range(512):
                assert Mpu[perm[v]] == Mu[v]
    # Verify 1 single orbit of size 512!
    vis = {0}; q = [0]
    while q:
        c = q.pop()
        for perm in gens:
            nx = perm[c]
            if nx not in vis:
                vis.add(nx); q.append(nx)
    assert len(vis) == 512

    # Also verify Stab(0) pair-swap (pair 1 <-> pair 2, bits (2,3) <-> (4,5)) to cut v1 work in half!
    perm_p12 = [0] * 512
    for b in range(2):
        for x in range(256):
            a1 = (x >> 2) & 3; a2 = (x >> 4) & 3
            y = x ^ (a1 << 2) ^ (a2 << 4) ^ (a2 << 2) ^ (a1 << 4)
            perm_p12[x + 256 * b] = y + 256 * b
    for u in range(512):
        pu = perm_p12[u]
        for v in range(512):
            assert M[pu][perm_p12[v]] == M[u][v]
    assert perm_p12[0] == 0

    # Group v1 in 0..511 into orbits under perm_p12
    v1_reps = []
    seen = set()
    for v1 in range(512):
        if v1 in seen: continue
        v1b = perm_p12[v1]
        if v1b == v1:
            v1_reps.append((v1, 1)); seen.add(v1)
        else:
            v1_reps.append((v1, 2)); seen.add(v1); seen.add(v1b)

    # Exact K_5 homomorphism sum anchored at v0 = 0 using pure Python `int` (ZERO floats!)
    # Note: 512^4 * 457^10 ~ 2.6e37, easily fits in Python `int` (or mod 3 61-bit primes? Actually
    # even direct Python `int` with sparse neighbors on 512 vertices: ~270 reps x 130 neighbors x 130^2
    # = 6e8 ops -> let's use exact mod-p CRT with 2 primes? No, Python int arithmetic is already fast if
    # we do exact K_3 = sum_{a} w[a] * sum_{b, c} ... wait: 270 * 130^3 / 6 ~ 1e8 ops (~4 seconds in pure Python)!
    def exact_k5_from_0(Mat):
        row0 = Mat[0]
        tot = 0
        for v1, mult in v1_reps:
            w01 = row0[v1]
            if w01 == 0:
                continue
            row1 = Mat[v1]
            pts = [(v, row0[v] * row1[v]) for v in range(512) if row0[v] and row1[v]]
            k = len(pts)
            if k == 0:
                continue
            # Precompute compressed k x k matrix and weights
            idx_v = [p[0] for p in pts]
            ws = [p[1] for p in pts]
            # Weighted K_3 sum: sum_{a,b,c} ws[a]ws[b]ws[c] W[a,b]W[a,c]W[b,c]
            # Exploit symmetry (a <= b <= c) for 6x speedup!!
            # Wait: for diagonal/coinciding vertices:
            #   a == b == c: mult 1
            #   two equal, one distinct: mult 3
            #   a < b < c: mult 6
            # Let's build dense k x k rows and accumulate cleanly!
            Wloc = [[Mat[vi][vj] for vj in idx_v] for vi in idx_v]
            loc = 0
            for a_i in range(k):
                wa = ws[a_i]
                ra = Wloc[a_i]
                # Precompute d[x] = ws[x] * ra[x] for x >= a_i
                # Case a == b == c:
                waa = ra[a_i]
                if waa:
                    loc += (wa * wa * wa) * (waa * waa * waa)
                # Case a == b < c (mult 3) and a < b == c (mult 3) and a < b < c (mult 6):
                for b_i in range(a_i + 1, k):
                    wab = ra[b_i]
                    if wab == 0:
                        continue
                    wb = ws[b_i]
                    rb = Wloc[b_i]
                    # a == b < c: (a_i, a_i, b_i) -> 3 * wa^2 * wb * ra[a_i] * wab^2
                    if waa:
                        loc += 3 * (wa * wa * wb) * waa * (wab * wab)
                    # a < b == c: (a_i, b_i, b_i) -> 3 * wa * wb^2 * wab^2 * rb[b_i]
                    wbb = rb[b_i]
                    if wbb:
                        loc += 3 * (wa * wb * wb) * (wab * wab) * wbb
                    # a < b < c: 6 * wa * wb * wab * sum_{c > b} ws[c] * ra[c] * rb[c]
                    s_c = 0
                    for c_i in range(b_i + 1, k):
                        wac = ra[c_i]
                        if wac:
                            wbc = rb[c_i]
                            if wbc:
                                s_c += ws[c_i] * wac * wbc
                    if s_c:
                        loc += 6 * wa * wb * wab * s_c
            tot += mult * w01 * loc
        return tot

    M_blue = [[d - M[i][j] for j in range(512)] for i in range(512)]
    t_red = exact_k5_from_0(M)
    t_blue = exact_k5_from_0(M_blue)
    k5_exact = Fraction(t_red + t_blue, (512 ** 4) * (d ** 10))
    nutz_exact = Fraction(62996970773869175491, 38208246329257435856896)
    assert k5_exact == nutz_exact, f"MISMATCH! Got {k5_exact} vs {nutz_exact}"
    return {
        "m": 4,
        "N_2": 512,
        "canonical_B4": "x_6 y_6 ^ <149, x><150, y>",
        "vertex_transitive_512_exhaustive": True,
        "k5_literal_512x512_num": str(k5_exact.numerator),
        "k5_literal_512x512_den": str(k5_exact.denominator),
        "matches_Nutz2026_exact_fraction": True,
    }


def verify_k33_cocycle_counts():
    """
    Verify exact K_{3,3} cocycle frustration counts on VO^-(10, 2):
    every blue C_4 sits in 192 frustrated K_{3,3} grids, every red C_4 sits in 196,
    satisfying the exact double-counting identity 784 * 192 * 4 == 3072 * 196.
    """
    n, Q, F, beta, ell1, ell2, ell2p = build_elliptic(5)
    F_set = set(F)
    A_set = {0}
    chg = True
    while chg:
        chg = False
        ne = {a ^ u ^ v for a in A_set for u in F for v in F} - A_set
        if ne: A_set |= ne; chg = True
    A_arr = sorted(A_set)
    B_arr = sorted({a ^ F[0] for a in A_set})
    nb_B = {a: {a ^ u for u in F} for a in A_arr}
    nb_A = {b: {b ^ u for u in F} for b in B_arr}

    k33_blue = set(); k33_red = set()
    n_blue = 0; n_red = 0
    for idx1, y1 in enumerate(F):
        for y3 in F[idx1 + 1:]:
            dy = y1 ^ y3
            common_A = (nb_A[y1] & nb_A[y3]) - {0}
            for x3 in common_A:
                if Q[x3] == 0 and Q[dy] == 0:
                    n_blue += 1
                    cnt = 0
                    for x2 in common_A:
                        if x2 != x3 and Q[x2] == 1 and Q[x2 ^ x3] == 1:
                            ys = nb_B[0] & nb_B[x3] & nb_B[x2]
                            for y2 in ys:
                                if y2 != y1 and y2 != y3 and Q[y1 ^ y2] == 1 and Q[y2 ^ y3] == 1:
                                    cnt += 1
                    k33_blue.add(cnt)
                elif Q[x3] == 1 and Q[dy] == 1:
                    n_red += 1
                    cnt_r = 0
                    for x_o in common_A:
                        if x_o == x3: continue
                        if Q[x_o] != Q[x_o ^ x3]:
                            ys = nb_B[0] & nb_B[x3] & nb_B[x_o]
                            for y_o in ys:
                                if y_o != y1 and y_o != y3 and Q[y1 ^ y_o] != Q[y3 ^ y_o]:
                                    cnt_r += 1
                    k33_red.add(cnt_r)
    assert k33_blue == {192} and k33_red == {196}
    assert n_blue == 784 and n_red == 3072
    # Note the exact double-counting identity:
    # Each blue C_4 has 192 K_{3,3}'s -> 784 * 192 = 150,528;
    # Each red C_4 has 196 K_{3,3}'s -> 3072 * 196 / 4 = 150,528!! EXACT MATCH!!
    assert 784 * 192 * 4 == 3072 * 196
    return {
        "n_red_C4_from_0": n_red,
        "n_blue_C4_from_0": n_blue,
        "k33_per_blue_C4": 192,
        "k33_per_red_C4": 196,
        "double_counting_identity_exact": (784 * 192 * 4 == 3072 * 196),
    }


def main():
    t0 = time.time()
    audit = ast_audit_zero_float(__file__)
    print(f"[1/4] AST Zero-Float Audit: {audit}", flush=True)

    c_m3 = verify_m3_literal_128_k4()
    print(f"[2/4] Literal 128x128 (m=3, K_4) Exact Matrix == Eulerian Formula: PASSED ({time.time()-t0:.2f}s)", flush=True)

    c_k33 = verify_k33_cocycle_counts()
    print(f"[3/4] Exact K_{{3,3}} Cocycle Frustration (192/blue, 196/red, 784*192*4 == 3072*196): PASSED ({time.time()-t0:.2f}s)", flush=True)

    c_m4 = verify_m4_literal_512_k5()
    print(f"[4/4] FULL LITERAL 512x512 (m=4, K_5) Exact Matrix == [Nutz2026] ({c_m4['k5_literal_512x512_num']}/{c_m4['k5_literal_512x512_den']}): PASSED ({time.time()-t0:.2f}s)", flush=True)

    bundle = {
        "ast_audit": audit,
        "m3_literal_128_k4": c_m3,
        "m4_literal_512_k5": c_m4,
        "k33_cocycle_frustration": c_k33,
    }
    canon = json.dumps(bundle, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha = hashlib.sha256(canon).hexdigest()
    bundle["crosscheck_sha256"] = sha
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "c89c_crosscheck_certificate.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, indent=2, sort_keys=True)
    print(f"\nALL CROSS-CHECKS PASSED! crosscheck_sha256 = {sha}", flush=True)


if __name__ == "__main__":
    main()
