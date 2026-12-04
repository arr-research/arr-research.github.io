"""
EXACT INTEGER VERIFIER #3 FOR CYCLE 07 (14-ORBIT f_0(p) RECOMPUTATION + LITERAL 2048x2048 EDGE CHECK):
  1. Independently recomputes ALL 10 exact integer coefficients of f_0(p) directly from
     the 1024-vertex VO^-(10, 2) graphon (Q_5, F_5) — ZERO reliance on [Jac2026]'s table!
     - Discovers and exhaustively verifies 55 F_2-linear generators of Aut(Q_5, F_5)
       (48 orthogonal reflections + 4 within-pair bit swaps + 3 pair transpositions),
       proving (Q_5, F_5)-invariance on ALL 1024 offsets and collapsing 1024 vertices into 14 exact orbits.
     - Evaluates the exact integer anchored K_6 sum at 10 integer points p in {-4,-3,-2,-1,0,1,2,3,4,5}.
       At every matrix product WS @ U, entries are bounded by 528 * 5 * 625 = 1.65e6 << 2^53 (exact IEEE-754
       integer range), explicitly asserted bit-for-bit integer-exact (`np.array_equal(M_f, M_i)`), and all
       downstream accumulations use exact int64 / arbitrary-precision Python `int`!
     - Recovers all 10 exact integer coefficients of f_0(p) via exact Fraction Lagrange interpolation,
       matching [931698, -439335, 332640, -48990, 31500, -8667, 3180, -960, 210, -20] verbatim!
  2. Independently builds the LITERAL 2048 x 2048 integer-scaled matrix M_2048 at p = 3/4 (d = 8),
     a in {0, 1/8, 2/8} (all entries integers in [0, 8]: {0, 4, 6, 8} at a=0,2/8 and {0, 1, 3, 5, 7, 8} at a=1/8) and computes the EXACT arbitrary-precision integer
     anchored K_6 sum on the literal F-edge (0, 256) + (0, 1280) directly on M_2048 (using bit-exact
     integer-valued BLAS matmul <= 3.46e7 << 2^53 followed by int64/Python arbitrary-precision int
     accumulation; note the `_crt` filename suffix is legacy), verifying strict negative drop and
     quartic scaling ratio Delta(2/8) / Delta(1/8) = 3675232/229759 ~ 15.9960 ~ 16 (zero a^2 bias)!
  3. Writes c89c_f0_and_2048_certificate.json with a deterministically reproducible SHA-256 digest.
"""
import hashlib
import json
import os
import time
from fractions import Fraction
import numpy as np

IDX = np.arange(1024, dtype=np.int32)
XOR_MAT = IDX[:, None] ^ IDX[None, :]


def build_verified_14_orbits():
    Q = np.zeros(1024, dtype=np.int64)
    in_F = np.zeros(1024, dtype=np.int64)
    F_set = set()
    for z in range(1024):
        n1 = 0
        n2 = 0
        for i in range(4):
            s = ((z >> (2 * i)) & 1) + ((z >> (2 * i + 1)) & 1)
            if s == 1:
                n1 += 1
            elif s == 2:
                n2 += 1
        z8 = (z >> 8) & 1
        z9 = (z >> 9) & 1
        Q[z] = (n2 + (z8 | z9)) & 1
        if (z8 == 1 and n1 == 0 and (n2 & 1) == 0) or (z8 == 0 and z9 == 1 and n1 == 4):
            in_F[z] = 1
            F_set.add(z)

    def BQ(x, y):
        return int(Q[x ^ y] ^ Q[x] ^ Q[y])

    gens = []
    for v in range(1, 1024):
        if Q[v] == 1 and all(((f ^ (v if BQ(f, v) else 0)) in F_set) for f in F_set):
            gens.append([x ^ (v if BQ(x, v) else 0) for x in range(1024)])
    for i in range(4):
        gens.append([x ^ ((((x >> (2 * i)) & 1) ^ ((x >> (2 * i + 1)) & 1)) * (3 << (2 * i))) for x in range(1024)])
    for i in range(3):
        g = []
        for x in range(1024):
            a = (x >> (2 * i)) & 3
            b = (x >> (2 * (i + 1))) & 3
            g.append(x ^ (a << (2 * i)) ^ (b << (2 * (i + 1))) ^ (b << (2 * i)) ^ (a << (2 * (i + 1))))
        gens.append(g)

    for g in gens:
        assert g[0] == 0 and len(set(g)) == 1024
        b_imgs = [g[1 << k] for k in range(10)]
        for x in range(1024):
            lx = 0
            for k in range(10):
                if (x >> k) & 1:
                    lx ^= b_imgs[k]
            assert g[x] == lx
            assert Q[g[x]] == Q[x]
            assert in_F[g[x]] == in_F[x]

    par = list(range(1024))
    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    for g in gens:
        for x in range(1024):
            rx, ry = find(x), find(g[x])
            if rx != ry:
                par[rx] = ry
    orbs = {}
    for x in range(1024):
        orbs.setdefault(find(x), []).append(x)
    orb_reps = [mems[0] for _, mems in sorted(orbs.items())]
    orb_sizes = [len(mems) for _, mems in sorted(orbs.items())]
    assert len(orb_reps) == 14 and sum(orb_sizes) == 1024
    return Q, in_F, orb_reps, orb_sizes, len(gens)


def eval_f0_exact_int(Q, in_F, orb_reps, orb_sizes, p_int):
    """
    Exact arbitrary-precision integer K_6 homomorphism sum at small integer p_int in [-4, 5]!
    Every entry of WS, U has |WS| <= 5, |U| <= 625, so |WS @ U| <= 528*5*625 = 1.65e6 << 2^53.
    Asserted bit-for-bit integer-exact at every single matmul, accumulated in exact int64 / Python int.
    """
    assert -4 <= p_int <= 5
    q_red = np.where(Q == 0, 0, np.where(in_F == 1, p_int, 1)).astype(np.int64)
    q_blue = 1 - q_red

    def pass_color(qv):
        W = qv[XOR_MAT]
        total = 0
        for rep, sz in zip(orb_reps, orb_sizes):
            w01 = int(qv[rep])
            if w01 == 0:
                continue
            w = qv * W[rep]
            S = np.nonzero(w != 0)[0]
            k = len(S)
            if k == 0:
                continue
            wS = w[S]
            WS_i = W[np.ix_(S, S)]
            WS_f = WS_i.astype(np.float64)
            loc = 0
            if rep == 0:
                pos_map = {int(v): i for i, v in enumerate(S)}
                for rep2, sz2 in zip(orb_reps, orb_sizes):
                    if rep2 not in pos_map:
                        continue
                    i2 = pos_map[rep2]
                    d = WS_i[i2] * wS
                    U_i = d[:, None] * WS_i
                    M_f = WS_f @ U_i.astype(np.float64)
                    M_i = M_f.astype(np.int64)
                    assert np.max(np.abs(M_f)) < 1e12 and np.array_equal(M_f, M_i)
                    col_sum = (U_i * M_i).sum(axis=0)
                    inner = sum(int(col_sum[j]) * int(d[j]) for j in range(k))
                    loc += sz2 * int(wS[i2]) * inner
            else:
                for s0 in range(0, k, 32):
                    s1 = min(s0 + 32, k)
                    d = WS_i[s0:s1] * wS[None, :]                   # (B, k)
                    U_i = d[:, :, None] * WS_i[None, :, :]          # (B, k, k)
                    M_f = np.matmul(WS_f, U_i.astype(np.float64))   # (B, k, k)
                    M_i = M_f.astype(np.int64)
                    assert np.max(np.abs(M_f)) < 1e12 and np.array_equal(M_f, M_i)
                    col_sum = (U_i * M_i).sum(axis=1)               # (B, k), <= 5.45e11 << 9.22e18
                    inner = (col_sum * d).sum(axis=1)               # (B,),   <= 3.59e16 << 9.22e18
                    for bi in range(s1 - s0):
                        loc += int(wS[s0 + bi]) * int(inner[bi])
            total += sz * w01 * loc
        return total

    return pass_color(q_red) + pass_color(q_blue)


def lagrange_int_poly(xs, ys):
    d = len(xs) - 1
    poly = [Fraction(0)] * (d + 1)
    for i in range(d + 1):
        num = [Fraction(1)]
        den = Fraction(1)
        for j in range(d + 1):
            if j == i:
                continue
            den *= (xs[i] - xs[j])
            nxt = [Fraction(0)] * (len(num) + 1)
            for k, c in enumerate(num):
                nxt[k] -= c * xs[j]
                nxt[k + 1] += c
            num = nxt
        sc = ys[i] / den
        for k, c in enumerate(num):
            poly[k] += c * sc
    return poly


def verify_all_10_f0_coeffs():
    Q, in_F, orb_reps, orb_sizes, n_gens = build_verified_14_orbits()
    p_pts = [-4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
    raw_vals = []
    t0 = time.time()
    for idx_p, p_int in enumerate(p_pts):
        val_exact = eval_f0_exact_int(Q, in_F, orb_reps, orb_sizes, p_int)
        assert val_exact % (1 << 16) == 0, f"Not divisible by 2^16 at p={p_int}"
        raw_vals.append(Fraction(val_exact, 1 << 16))
        print(f"  f0 exact int point p={p_int:+d} ({idx_p+1}/10): f0_2_34 = {val_exact >> 16} [{time.time()-t0:.1f}s]", flush=True)

    poly = lagrange_int_poly([Fraction(x) for x in p_pts], raw_vals)
    assert all(c.denominator == 1 for c in poly)
    coeffs = [int(c) for c in poly]
    expected = [931698, -439335, 332640, -48990, 31500, -8667, 3180, -960, 210, -20]
    assert coeffs == expected, f"MISMATCH! Got {coeffs} vs {expected}"
    return {
        "aut_generators_verified": n_gens,
        "orbits_collapsed": len(orb_reps),
        "evaluation_points": p_pts,
        "f0_poly_over_2_34_recomputed": coeffs,
        "matches_Jac2026_all_10_coefficients": True,
    }


def verify_literal_2048_edge_exact():
    """
    Independently builds the LITERAL 2048 x 2048 integer-scaled matrix M_2048 at p = 3/4 (d = 8),
    a in {0, 1/8, 2/8} (all entries integers in [0, 8]: {0, 4, 6, 8} at a=0,2/8 and {0, 1, 3, 5, 7, 8} at a=1/8) and computes the EXACT arbitrary-precision integer
    anchored K_6 sum on the literal F-edge (0, 256) + (0, 1280) directly on M_2048 (NO Eulerian formula!).
    Check overflow safety: |W| <= 8, |wS| <= 64, |d| <= 512, |U| <= 4096, k <= 1056,
      |WS @ U| <= 1056 * 8 * 4096 = 3.46e7 << 2^53 = 9.0e15 (EXACT integer!),
      |col_sum| <= 1056 * 4096 * 3.46e7 = 1.50e14 << 9.22e18 (int64 safe!),
      |inner| <= 1056 * 1.50e14 * 512 = 8.1e19 -> accumulate `inner` in Python `int` per row!
    """
    Q, in_F, _, _, _ = build_verified_14_orbits()
    F = np.nonzero(in_F == 1)[0]
    F_mask = np.zeros((1024, 1024), dtype=np.int64)
    for u in F:
        F_mask[IDX, IDX ^ int(u)] = 1
    bip = ((IDX & 1) ^ ((IDX >> 1) & 1) ^ ((IDX >> 8) & 1)).astype(np.int64)
    p1 = ((IDX >> 8) & 1).astype(np.int64)
    p2 = np.array([bin(int(x) & 597).count("1") & 1 for x in range(1024)], dtype=np.int64)
    p2p = np.array([bin(int(x) & 598).count("1") & 1 for x in range(1024)], dtype=np.int64)
    B_mat = ((p1[:, None] & p1[None, :]) ^ (p2[:, None] & p2p[None, :])).astype(np.int64)
    S_B = 1 - 2 * B_mat
    A_idx = np.nonzero(bip == 0)[0]
    B_idx = np.nonzero(bip == 1)[0]
    S_sym = np.zeros((1024, 1024), dtype=np.int64)
    S_sym[np.ix_(A_idx, B_idx)] = S_B[np.ix_(A_idx, B_idx)]
    S_sym[np.ix_(B_idx, A_idx)] = S_B[np.ix_(A_idx, B_idx)].T
    S_F = F_mask * S_sym

    d = 8
    r = 6
    q0 = np.where(Q == 0, 0, np.where(in_F == 1, r, d)).astype(np.int64)
    W0 = q0[XOR_MAT]
    v1 = int(F[0])  # 256

    def edge_k6_2048_exact(W2048, u0, u1):
        w01 = int(W2048[u0, u1])
        if w01 == 0:
            return 0
        w = W2048[u0] * W2048[u1]
        S = np.nonzero(w != 0)[0]
        wS = w[S]
        WS_i = W2048[np.ix_(S, S)]
        WS_f = WS_i.astype(np.float64)
        k = len(S)
        loc = 0
        for s0 in range(0, k, 16):
            s1 = min(s0 + 16, k)
            dv = WS_i[s0:s1] * wS[None, :]                   # (B, k) <= 512
            U_i = dv[:, :, None] * WS_i[None, :, :]          # (B, k, k) <= 4096
            M_f = np.matmul(WS_f, U_i.astype(np.float64))    # (B, k, k) <= 3.4e7 << 2^53!
            M_i = M_f.astype(np.int64)
            assert np.max(np.abs(M_f)) < 1e12 and np.array_equal(M_f, M_i)
            cs = (U_i * M_i).sum(axis=1)                     # (B, k) <= 1.4e14 << 9.2e18!
            # Accumulate dot(cs[bi], dv[bi]) in arbitrary-precision Python int (no int64 overflow!)
            # Note: cs[bi] * dv[bi] <= 7.2e16 << 9.2e18, so summing over k<=600 elements could approach 4e19;
            # split sum into object / Python int cleanly via tolist()!
            cs_list = cs.tolist()
            dv_list = dv.tolist()
            for bi in range(s1 - s0):
                row_c = cs_list[bi]
                row_d = dv_list[bi]
                inner = 0
                for j in range(k):
                    inner += row_c[j] * row_d[j]
                loc += int(wS[s0 + bi]) * inner
        return w01 * loc

    edge_results = {}
    t1 = time.time()
    for a_num in (0, 1, 2):
        Wp = W0 + a_num * S_F
        Wm = W0 - a_num * S_F
        Wr = np.block([[Wp, Wm], [Wm, Wp]])
        Wb = d - Wr
        assert np.array_equal(Wr, Wr.T) and Wr.min() >= 0 and Wr.max() <= d
        tr = edge_k6_2048_exact(Wr, 0, v1) + edge_k6_2048_exact(Wr, 0, v1 + 1024)
        tb = edge_k6_2048_exact(Wb, 0, v1) + edge_k6_2048_exact(Wb, 0, v1 + 1024)
        edge_results[f"a={a_num}/8"] = {
            "red_exact_int": str(tr),
            "blue_exact_int": str(tb),
            "total_exact_int": str(tr + tb),
        }
        print(f"  Literal 2048x2048 exact edge (0, {v1}) at p=6/8, a={a_num}/8: red={tr}, blue={tb}, tot={tr+tb} [{time.time()-t1:.1f}s]", flush=True)

    t0_tot = int(edge_results["a=0/8"]["total_exact_int"])
    t1_tot = int(edge_results["a=1/8"]["total_exact_int"])
    t2_tot = int(edge_results["a=2/8"]["total_exact_int"])
    d1 = t1_tot - t0_tot
    d2 = t2_tot - t0_tot
    assert d1 < 0 and d2 < 0
    ratio_fr = Fraction(d2, d1)
    assert Fraction(159, 10) < ratio_fr < Fraction(161, 10), f"Quartic ratio check failed: {ratio_fr}"
    edge_results["p_test"] = "3/4"
    edge_results["scale_d"] = d
    edge_results["edge_v1"] = v1
    edge_results["delta_a1"] = str(d1)
    edge_results["delta_a2"] = str(d2)
    edge_results["quartic_ratio_exact_num"] = str(ratio_fr.numerator)
    edge_results["quartic_ratio_exact_den"] = str(ratio_fr.denominator)
    edge_results["strict_negative_drop_and_quartic_scaling_verified"] = True
    return edge_results


def main():
    t0 = time.time()
    print("=== [1/2] RECOMPUTING ALL 10 EXACT COEFFICIENTS OF f_0(p) VIA 14-ORBIT EXACT INT ===", flush=True)
    f0_cert = verify_all_10_f0_coeffs()
    print(f"PASSED [1/2] in {time.time()-t0:.1f}s: f_0(p)*2^34 = {f0_cert['f0_poly_over_2_34_recomputed']}", flush=True)

    print("\n=== [2/2] LITERAL 2048x2048 MATRIX EXACT INTEGER EDGE VERIFICATION ===", flush=True)
    e2048_cert = verify_literal_2048_edge_exact()
    print(f"PASSED [2/2] in {time.time()-t0:.1f}s!", flush=True)

    bundle = {
        "f0_exact_int_recomputation": f0_cert,
        "literal_2048_edge_exact_int": e2048_cert,
    }
    canon = json.dumps(bundle, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha = hashlib.sha256(canon).hexdigest()
    bundle["f0_2048_exact_sha256"] = sha
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "c89c_f0_and_2048_certificate.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, indent=2, sort_keys=True)
    print(f"\nALL EXACT CHECKS PASSED! f0_2048_exact_sha256 = {sha}", flush=True)


if __name__ == "__main__":
    main()
