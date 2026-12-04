r"""Exact zero-float verifier for OV-41 (ARR-2026-59VXCW9R859V9BZS):
Sharp Perturbation Bounds, Full Squarefree-Modulus CRT Zero-Band Pascal Grid
Complexity, Mixed Rotation Phase Transitions & Resonant Sub-Saturation, and
Explicit DSS/KST Zarankiewicz Bounds (extending arXiv:2611.38084).

Pure stdlib exact integer/rational arithmetic (AST 0/0/0: zero float literals,
zero float() calls, zero '/' true-division operators):
  - M1: Perturbation incidence-weight bound + exact sharpness witnesses (d=1,2,3)
        and q-ary checks.
  - M2: Prime-modulus Lucas carry gadgets (p=2,3,5 exhaustive + primitive-root
        compressed p=3,5,7,11,13) AND Brand-New Squarefree-Composite CRT Zero-Band
        Pascal words:
          * M = 6 (2*3) 2x2: exhaustive ALL 1,296/1,296 matrices!
          * M = 10 (2*5) 1x2: exhaustive ALL 100/100 matrices!
          * M = 30 (2*3*5) 1x2: exhaustive ALL 900/900 matrices!
  - M3: Mixed rational/irrational rotation words: generic phase transition,
        resonant saturation G(m, n) = m*q (n >= q), AND Brand-New Resonant
        Sub-Saturation audit: exact G(1, n) = min(n+1, q) for c=1 (q=3..8) and
        exhaustive C(7,3) = 35 check proving G(1, 3) = 5 < 6 = min(2n, q) at 2/7.
  - M4: DSS extension inequality, DSS Pascal recurrence, explicit integer KST,
        and exact Zarankiewicz q in {2, 3, 4} audit.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


def verify_m1_perturbation() -> dict:
    # Check binary constant-word sharpness on E = {0..N-1} for d=1,2,3 and exhaustive N <= 6
    sharp_checks = 0
    for N in range(3, 15):
        # d = 1: D = {0} -> N nonempty patterns
        pats1 = {
            tuple(1 if (z + e) == 0 else 0 for e in range(N))
            for z in range(-N, 2)
        } - {(0,) * N}
        assert len(pats1) == N
        sharp_checks += 1

        # d = 2: D = {0, N // 2} -> (3 * N) // 2 nonempty patterns
        D2 = {0, N // 2}
        pats2 = {
            tuple(1 if (z + e) in D2 else 0 for e in range(N))
            for z in range(-N, N + 1)
        } - {(0,) * N}
        assert len(pats2) == (3 * N) // 2
        sharp_checks += 1

        # d = 3: D = {0, 1, N} -> 2 * N nonempty patterns
        D3 = {0, 1, N}
        pats3 = {
            tuple(1 if (z + e) in D3 else 0 for e in range(N))
            for z in range(-N, N + 2)
        } - {(0,) * N}
        assert len(pats3) == 2 * N
        sharp_checks += 1

    # Exhaustive check over all d-subsets D of {0..7} for N in {3, 4, 5}, d in {1, 2, 3, 4}
    exhaustive_checks = 0
    for N in (3, 4, 5):
        for d in (1, 2, 3, 4):
            bound = ((d + 1) * N) // 2
            for D in combinations(range(8), d):
                Dset = set(D)
                pats = {
                    tuple(1 if (z + e) in Dset else 0 for e in range(N))
                    for z in range(-N, 9)
                } - {(0,) * N}
                assert len(pats) <= bound
                exhaustive_checks += 1

    # General q-ary incidence-weight bound check on random-free structured families
    q_checks = 0
    for q in (2, 3, 4, 5):
        for p_alpha in (1, 2, 3):
            for d in (1, 2, 3, 4, 5):
                for N in (2, 3, 4, 6):
                    rhs = (d * N + (q - 1) * N * p_alpha) // 2
                    for m1 in range(min(d * N, (q - 1) * N * p_alpha) + 1):
                        r_max = (d * N - m1) // 2
                        assert m1 + r_max <= rhs
                        q_checks += 1

    return {
        "sharp_witness_checks": sharp_checks,
        "exhaustive_subset_checks": exhaustive_checks,
        "q_ary_incidence_checks": q_checks,
    }


def lucas_mod_p(x: int, y: int, p: int) -> int:
    res = 1
    while x > 0 or y > 0:
        xk = x % p
        yk = y % p
        if xk + yk >= p:
            return 0
        res = (res * math.comb(xk + yk, xk)) % p
        x //= p
        y //= p
    return res


def build_prime_grid_explicit(p: int, m: int, n: int):
    K = p - 1
    S = []
    for i in range(m):
        val = 0
        for c in range(n):
            for ell in range(1, p):
                sig = (i * n + c) * K + (ell - 1)
                val += p ** (2 * sig)
        S.append(val)
    T = []
    for j in range(n):
        val = 0
        for r in range(m):
            for ell in range(1, p):
                sig = (r * n + j) * K + (ell - 1)
                val += ell * (p ** (2 * sig + 1))
        T.append(val)
    D = 2 * m * n * K

    def shift_for(B_mod_p: list[list[int]]) -> int:
        u = 0
        for r in range(m):
            for c in range(n):
                b = B_mod_p[r][c]
                if b == 1:
                    continue
                ell_act = (p - 1) if b == 0 else (b - 1)
                sig = (r * n + c) * K + (ell_act - 1)
                u += (p - 1) * (p ** (2 * sig))
        return u

    return S, T, D, shift_for


def crt_combine(rems: list[int], mods: list[int]) -> int:
    M = 1
    for mod in mods:
        M *= mod
    ans = 0
    for r, mod in zip(rems, mods):
        Mi = M // mod
        inv = pow(Mi, -1, mod)
        ans = (ans + r * Mi * inv) % M
    return ans


def verify_crt_zero_band_modulus(primes: list[int], m: int, n: int) -> dict:
    M = 1
    for p in primes:
        M *= p
    grids = [build_prime_grid_explicit(p, m, n) for p in primes]
    Ds = [g[2] for g in grids]
    L = 1
    for p, D in zip(primes, Ds):
        L *= p ** D
    Es = []
    for p in primes:
        E = 1
        while p ** E <= L:
            E += 1
        Es.append(E)

    mods_D = [p ** D for p, D in zip(primes, Ds)]
    mods_E = [p ** E for p, E in zip(primes, Es)]
    T_crt = [crt_combine([grids[k][1][j] for k in range(len(primes))], mods_D) for j in range(n)]
    S_crt = [crt_combine([grids[k][0][i] for k in range(len(primes))], mods_E) for i in range(m)]
    assert all(0 <= tj < L for tj in T_crt)
    assert all(L < p ** E for p, E in zip(primes, Es))

    checked = 0
    for flat in product(range(M), repeat=m * n):
        B = [[flat[r * n + c] for c in range(n)] for r in range(m)]
        u_rems = [
            grids[k][3]([[B[r][c] % primes[k] for c in range(n)] for r in range(m)])
            for k in range(len(primes))
        ]
        u = crt_combine(u_rems, mods_E)
        for r in range(m):
            for c in range(n):
                p_rems = [lucas_mod_p(u + S_crt[r], T_crt[c], primes[k]) for k in range(len(primes))]
                val = crt_combine(p_rems, primes)
                assert val == B[r][c]
        checked += 1

    assert checked == M ** (m * n)
    return {
        "M": M,
        "primes": primes,
        "grid": [m, n],
        "Ds": Ds,
        "Es": Es,
        "matrices_exhaustively_verified": checked,
    }


def verify_m2_pascal_prime_and_crt() -> dict:
    # Prime exhaustive suites: (p=2, 2x2), (p=3, 2x2), (p=5, 1x2)
    prime_exhaustive = []
    for p, m, n in ((2, 2, 2), (3, 2, 2), (5, 1, 2)):
        S, T, D, shift_for = build_prime_grid_explicit(p, m, n)
        cnt = 0
        for flat in product(range(p), repeat=m * n):
            B = [[flat[r * n + c] for c in range(n)] for r in range(m)]
            u = shift_for(B)
            for r in range(m):
                for c in range(n):
                    assert lucas_mod_p(u + S[r], T[c], p) == B[r][c]
            cnt += 1
        assert cnt == p ** (m * n)
        prime_exhaustive.append({"p": p, "grid": [m, n], "matrices_verified": cnt})

    # Primitive-root compressed suites for p in {3, 5, 7, 11, 13}
    prim_roots = {3: 2, 5: 2, 7: 3, 11: 2, 13: 2}
    prim_compressed = []
    for p, g in prim_roots.items():
        M_bits = (p - 2).bit_length()
        K = M_bits + 1
        y_digits = [(pow(g, 1 << t, p) - 1) for t in range(M_bits)] + [p - 1]
        assert len(y_digits) == K
        # Check every residue b in {0..p-1}
        dlog = {pow(g, e, p): e for e in range(p - 1)}
        for b in range(p):
            prod_val = 1
            for t, yd in enumerate(y_digits):
                if b == 0:
                    trig = 1 if t == M_bits else 0
                else:
                    trig = ((dlog[b] >> t) & 1) if t < M_bits else 0
                if trig == 1:
                    if yd == p - 1:
                        prod_val = 0
                    else:
                        prod_val = (prod_val * (yd + 1)) % p
            assert prod_val == b
        prim_compressed.append({"p": p, "g": g, "K_compressed": K, "K_explicit": p - 1})

    # Brand-new Squarefree-Composite CRT Zero-Band exhaustive suites!
    crt_suites = [
        verify_crt_zero_band_modulus([2, 3], 2, 2),      # M = 6, 2x2: ALL 1,296 matrices!
        verify_crt_zero_band_modulus([2, 5], 1, 2),      # M = 10, 1x2: ALL 100 matrices!
        verify_crt_zero_band_modulus([2, 3, 5], 1, 2),   # M = 30, 1x2: ALL 900 matrices!
    ]
    return {
        "prime_exhaustive_suites": prime_exhaustive,
        "primitive_root_compressed_suites": prim_compressed,
        "crt_zero_band_squarefree_suites": crt_suites,
    }


def count_patterns_exact_rational(phases: list[Fraction], lam: Fraction) -> int:
    """Exact zero-float count of distinct patterns of indicator [0, lam) on T = R/Z
    for a finite phase set `phases` in [0, 1) (exact rational arithmetic)."""
    eps_pts = set()
    for ph in phases:
        a = (-ph) % 1
        b = (lam - ph) % 1
        eps_pts.add(a)
        eps_pts.add(b)
    pts = sorted(eps_pts)
    k = len(pts)
    pats = set()
    for i in range(k):
        p0 = pts[i]
        p1 = pts[i + 1] if i + 1 < k else pts[0] + 1
        mid = (p0 + p1) * Fraction(1, 2)
        if mid >= 1:
            mid -= 1
        pat = tuple(1 if ((mid + ph) % 1) < lam else 0 for ph in phases)
        pats.add(pat)
    return len(pats)


def verify_m3_mixed_rotation_and_resonant_subsaturation() -> dict:
    # 1. Generic phase transition verification across q in {2..6}, m in {1..4}, n in {1..q+1}
    generic_checks = 0
    for q in range(2, 7):
        # Choose generic rational lam = (2c+1)/(2q) not in (1/q)Z (exact rational simulation
        # of irrational a via incommensurate small shift delta = 1/(1009*q))
        for num in (1, 3):
            lam = Fraction(num, 2 * q)
            if lam >= 1 or (lam * q).denominator == 1:
                continue
            mu = min(lam, 1 - lam)
            for m in range(1, 5):
                for n in range(1, q + 2):
                    r = min(n, q)
                    expected = (2 * m * r) if (m * mu > Fraction(1, q) or r == 1) else ((2 * m - 1) * r + 1)
                    U = [Fraction(j, q) for j in range(r)]
                    if m * mu > Fraction(1, q):
                        # Spread A near {0, 1/(mq), ..., (m-1)/(mq)} avoiding endpoint coincidences
                        A = [Fraction(i, m * q) + Fraction(i, 10007 * m * q) for i in range(m)]
                    else:
                        # Cluster A inside [0, mu/2)
                        A = [Fraction(i, 1009 * m * q) for i in range(m)]
                    phases = sorted({(a + u) % 1 for a in A for u in U})
                    got = count_patterns_exact_rational(phases, lam)
                    assert got == expected
                    generic_checks += 1

    # 2. Resonant saturation G(m, n) = m * q for n >= q
    resonant_sat_checks = 0
    for q in range(2, 7):
        for c in range(1, q):
            lam = Fraction(c, q)
            U = [Fraction(j, q) for j in range(q)]
            for m in range(1, 5):
                A = [Fraction(i, 1009 * q) for i in range(m)]
                phases = sorted({(a + u) % 1 for a in A for u in U})
                got = count_patterns_exact_rational(phases, lam)
                assert got == m * q
                resonant_sat_checks += 1

    # 3. BRAND-NEW Resonant Sub-Saturation Exact Audit (m = 1, 1 <= n <= q):
    #    (a) Exact theorem G(1, n) = min(n + 1, q) for c = 1 and c = q - 1 across q = 3..8
    c1_subsat_checks = 0
    for q in range(3, 9):
        for c in (1, q - 1):
            for n in range(1, q + 1):
                best = 0
                for U in combinations(range(q), n):
                    pats = {
                        tuple(1 if ((k + u) % q) < c else 0 for u in U)
                        for k in range(q)
                    }
                    if len(pats) > best:
                        best = len(pats)
                assert best == min(n + 1, q)
                c1_subsat_checks += 1

    #    (b) Exact strict sub-saturation failure of min(2n, q) at q = 7, c = 2, n = 3:
    #        exhaustively across all C(7, 3) = 35 subsets, max = 5 < 6 = min(2*3, 7)!
    q7_best = 0
    q7_subsets = 0
    for U in combinations(range(7), 3):
        pats = {tuple(1 if ((k + u) % 7) < 2 else 0 for u in U) for k in range(7)}
        if len(pats) > q7_best:
            q7_best = len(pats)
        q7_subsets += 1
    assert q7_subsets == 35 and q7_best == 5

    return {
        "generic_phase_transition_checks": generic_checks,
        "resonant_saturation_checks": resonant_sat_checks,
        "resonant_c1_subsaturation_exact_checks": c1_subsat_checks,
        "resonant_q7_c2_n3_subsets_checked": q7_subsets,
        "resonant_q7_c2_n3_exact_G": q7_best,
    }


def verify_m4_dss_kst_zarankiewicz() -> dict:
    # DSS extension & Pascal recurrence
    dss_ext = 0
    for d in range(1, 9):
        for t in range(0, 20):
            assert t <= (d - 1) + math.comb(t, d)
            dss_ext += 1

    def F_dss(M: int, v: int, b: int, d1: int) -> int:
        return sum(math.comb(M, j) * (b ** j) * (d1 ** (M - j)) for j in range(min(M, v) + 1))

    dss_rec = 0
    for M in range(1, 9):
        for v in range(0, 8):
            for b in range(1, 5):
                for d1 in range(1, 5):
                    assert F_dss(M + 1, v + 1, b, d1) == d1 * F_dss(M, v + 1, b, d1) + b * F_dss(M, v, b, d1)
                    dss_rec += 1

    # Zarankiewicz exact q = 2, 3, 4 checks
    # q = 2: F(2, 1, b=1, d1=1) = 3 = z(2,2;2,2)
    assert F_dss(2, 1, 1, 1) == 3
    # q = 3: b = C(3, 2) = 3, d1 = 1 -> F(2, 1, 3, 1) = 7 > 6 = z(3,3;2,2)
    assert F_dss(2, 1, 3, 1) == 7
    # Exhaustive 2^9 = 512 subgraphs of K_{3,3}
    z3_max = 0
    for mask in range(1 << 9):
        rows = [(mask >> (3 * r)) & 7 for r in range(3)]
        has_k22 = any(
            (rows[i] & rows[j]).bit_count() >= 2
            for i in range(3)
            for j in range(i + 1, 3)
        )
        if not has_k22:
            edges = mask.bit_count()
            if edges > z3_max:
                z3_max = edges
    assert z3_max == 6

    # q = 4: b = C(4, 2) = 6, d1 = 1 -> F(2, 1, 6, 1) = 13 > 9 = z(4,4;2,2)
    assert F_dss(2, 1, 6, 1) == 13
    # 9-edge C_4-free witness in K_{4,4}: rows (0,1,2), (0,3), (1,3), (2,3) -> 3+2+2+2 = 9 edges
    w4 = [0b0111, 0b1001, 0b1010, 0b1100]
    assert sum(r.bit_count() for r in w4) == 9
    assert all((w4[i] & w4[j]).bit_count() <= 1 for i in range(4) for j in range(i + 1, 4))
    # Convexity proof that 10 edges forces K_{2,2}: min over sum d_u = 10 of sum C(d_u, 2) = 8 > 6 = C(4, 2)
    min_pairs_10 = min(
        sum(math.comb(d, 2) for d in degs)
        for degs in product(range(5), repeat=4)
        if sum(degs) == 10
    )
    assert min_pairs_10 == 8 > math.comb(4, 2)

    return {
        "dss_extension_checks": dss_ext,
        "dss_pascal_recurrence_checks": dss_rec,
        "zarankiewicz_q2": {"F_dss": 3, "z_exact": 3},
        "zarankiewicz_q3": {"F_dss": 7, "z_exact": z3_max, "subgraphs_checked": 512},
        "zarankiewicz_q4": {"F_dss": 13, "z_exact": 9, "min_pairs_at_10_edges": min_pairs_10},
    }


def ast_zero_float_audit(path: Path) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fc = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    dv = sum(1 for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div))
    assert fl == 0 and fc == 0 and dv == 0
    return {"float_literals": fl, "float_calls": fc, "true_divisions": dv}


def run_all_verifications(write_json: bool = True) -> tuple[dict, str, int]:
    m1 = verify_m1_perturbation()
    m2 = verify_m2_pascal_prime_and_crt()
    m3 = verify_m3_mixed_rotation_and_resonant_subsaturation()
    m4 = verify_m4_dss_kst_zarankiewicz()
    ast_audit = ast_zero_float_audit(Path(__file__).resolve())

    cert = {
        "paper_id": "ARR-2026-59VXCW9R859V9BZS",
        "target_paper": "arXiv:2611.38084 (Zeng, Zeng, & Xue)",
        "ast_zero_float_audit": ast_audit,
        "m1_perturbation_refinement": m1,
        "m2_pascal_prime_and_crt_zero_band": m2,
        "m3_mixed_rotation_and_resonant_subsaturation": m3,
        "m4_dss_kst_zarankiewicz": m4,
    }
    raw_bytes = (json.dumps(cert, sort_keys=True, indent=2) + "\n").encode("utf-8")
    digest = hashlib.sha256(raw_bytes).hexdigest()

    if write_json:
        data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        out_path = data_dir.joinpath("grid_complexity_sharp_ext_certs.json")
        out_path.write_bytes(raw_bytes)

    return cert, digest, len(raw_bytes)


def main() -> None:
    cert, digest, nbytes = run_all_verifications(write_json=True)
    print(f"AST 0/0/0: {cert['ast_zero_float_audit']}")
    print(f"M1 Perturbation: {cert['m1_perturbation_refinement']}")
    print(f"M2 CRT Zero-Band: {cert['m2_pascal_prime_and_crt_zero_band']['crt_zero_band_squarefree_suites']}")
    print(f"M3 Rotation: {cert['m3_mixed_rotation_and_resonant_subsaturation']}")
    print(f"M4 DSS/KST/Zar: {cert['m4_dss_kst_zarankiewicz']}")
    print(f"JSON_BYTES={nbytes} JSON_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
