"""AST-pure zero-float exact verification suite for:
  Exact Entropic Stability Exponents, Catalan-Clausen Circular Rearrangement,
  Paley-Seidel Equiangular Frame Separation, and Grassmannian Plucker-Ptolemy Obstructions
  for Real Phase Retrieval (Balan-Wang Conjecture 20 & Bandeira Open Problem 21).

Zero floating-point arithmetic (no float(), no float literals, no math/numpy/scipy imports).
All verifications use exact Python int and fractions.Fraction arithmetic exclusively.
"""

import ast
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def ast_audit_zero_floats(source_path: Path) -> dict:
    """Certify zero float literals, zero float() calls, and zero float-module imports."""
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    float_literals = 0
    float_calls = 0
    forbidden_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "cmath", "numpy", "scipy", "mpmath"):
                    forbidden_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("math", "cmath", "numpy", "scipy", "mpmath"):
                forbidden_imports.append(node.module)
    assert float_literals == 0
    assert float_calls == 0
    assert not forbidden_imports
    return {
        "file": source_path.name,
        "float_literals": 0,
        "float_calls": 0,
        "forbidden_imports": [],
        "status": "ZERO_FLOAT_AST_CLEAN",
    }


def bareiss_leading_minors_positive(mat: list[list[int]]) -> bool:
    """Exact integer Bareiss algorithm checking Sylvester's criterion (all leading principal minors > 0)."""
    n = len(mat)
    A = [row[:] for row in mat]
    prev_pivot = 1
    for k in range(n):
        pivot = A[k][k]
        if pivot <= 0:
            return False
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                assert num % prev_pivot == 0
                A[i][j] = num // prev_pivot
        prev_pivot = pivot
    return True


def bareiss_det(mat: list[list[int]]) -> int:
    """Exact integer determinant via Bareiss fraction-free elimination."""
    n = len(mat)
    A = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n):
        if A[k][k] == 0:
            swap_row = None
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap_row = r
                    break
            if swap_row is None:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
        prev = pivot
    return sign * A[n - 1][n - 1]


def build_paley_prime_seidel(q: int) -> tuple[list[list[int]], list[int]]:
    """Build exact integer Seidel adjacency matrix C_q for prime q = 1 (mod 4)."""
    qr = sorted({(x * x) % q for x in range(1, q)})
    qr_set = set(qr)
    C = [[0] * q for _ in range(q)]
    for i in range(q):
        for j in range(q):
            if i != j:
                C[i][j] = 1 if ((i - j) % q) in qr_set else -1
    # Verify conference identity C_q^2 = q*I - J
    for i in range(q):
        for j in range(q):
            dot = sum(C[i][k] * C[k][j] for k in range(q))
            expected = q - 1 if i == j else -1
            assert dot == expected, f"Conference identity failed at q={q}, ({i},{j}): {dot} != {expected}"
    return C, qr


def canonical_agl1_orbits(q: int, m: int, qr: list[int]) -> tuple[list[tuple[int, ...]], int]:
    """Enumerate ALL C(q, m) m-subsets and verify exact partition into AGL_1(F_q) orbits."""
    seen = set()
    reps = []
    total_subsets = 0
    for S in combinations(range(q), m):
        total_subsets += 1
        best = S
        for b in S:
            shifted = [(x - b) % q for x in S]
            for a in qr:
                cand = tuple(sorted((a * y) % q for y in shifted))
                if cand < best:
                    best = cand
        if best not in seen:
            seen.add(best)
            reps.append(best)
    return reps, total_subsets


def verify_paley_prime_certificates() -> dict:
    """Zero-float exact certificates for Paley conference ETFs at q=5 (M=3), q=13 (M=7), q=17 (M=9)."""
    # 1. Paley(5), M=3: all 10 3-subsets split into 5 P_3 (charpoly (x-1)^2(x+2), lmin=-2)
    #    and 5 complement-P_3 (charpoly (x+1)^2(x-2), lmin=-1)!
    C5, qr5 = build_paley_prime_seidel(5)
    p3_count = 0
    comp_p3_count = 0
    for S in combinations(range(5), 3):
        sub = [[C5[i][j] for j in S] for i in S]
        vals = [bareiss_det([[(x if r == c else 0) - sub[r][c] for c in range(3)] for r in range(3)]) for x in (-2, 0, 1, 2)]
        if vals == [0, 2, 0, 4]:  # x^3 - 3x + 2 = (x - 1)^2 (x + 2)
            p3_count += 1
        elif vals == [-4, -2, -4, 0]:  # x^3 - 3x - 2 = (x + 1)^2 (x - 2)
            comp_p3_count += 1
        else:
            raise AssertionError(f"Unexpected Paley(5) 3x3 charpoly values at {S}: {vals}")
    assert p3_count == 5 and comp_p3_count == 5
    # Exact omega(A_Paley^(5))^2 = 1 - 2/sqrt(5). Verify 324919/1000000 < omega < 324920/1000000:
    # 1 - 2/sqrt(5) > w^2 <=> 2/sqrt(5) < 1 - w^2 <=> 4 < 5*(1 - w^2)^2 (with w^2 < 1)
    w5_lo = Fraction(324919, 1000000)
    w5_hi = Fraction(324920, 1000000)
    assert 4 < 5 * (1 - w5_lo * w5_lo) ** 2
    assert 4 > 5 * (1 - w5_hi * w5_hi) ** 2

    # 2. Paley(13), M=7: exhaustive all C(13,7) = 1716 subsets via AGL_1(F_13) orbits!
    C13, qr13 = build_paley_prime_seidel(13)
    reps13, tot13 = canonical_agl1_orbits(13, 7, qr13)
    assert tot13 == 1716
    # Verify exact Sylvester positivity of 3595011*I_7 + 1000000*C13[S] across ALL orbits!
    num13_hi, den13 = 3595011, 1000000
    num13_lo = 3595010
    for S in reps13:
        mat_hi = [[(num13_hi if r == c else 0) + den13 * C13[S[r]][S[c]] for c in range(7)] for r in range(7)]
        assert bareiss_leading_minors_positive(mat_hi), f"Sylvester upper bound failed on {S}"
    # Verify extremal S* = (0,1,5,8,10,11,12) violates Sylvester at r = 3595010/1000000 and matches exact factored charpoly!
    S13_star = (0, 1, 5, 8, 10, 11, 12)
    mat13_lo = [[(num13_lo if r == c else 0) + den13 * C13[S13_star[r]][S13_star[c]] for c in range(7)] for r in range(7)]
    assert not bareiss_leading_minors_positive(mat13_lo)
    # Check exact charpoly (x^3 - x^2 - 9x + 1)*(x^4 + x^3 - 11x^2 - x + 18) at 8 points x in {-4..3}:
    for x in range(-4, 4):
        mat_x = [[(x if r == c else 0) - C13[S13_star[r]][S13_star[c]] for c in range(7)] for r in range(7)]
        expected = (x**3 - x**2 - 9 * x + 1) * (x**4 + x**3 - 11 * x**2 - x + 18)
        assert bareiss_det(mat_x) == expected
    # Certify exact rational interval for omega(A_Paley^(13)) = sqrt(1 + lmin / sqrt(13)):
    # Since lmin > -3595011/1000000, omega^2 > 1 - (3595011/1000000)/sqrt(13).
    # Show 1 - r/sqrt(13) > w^2 <=> r^2 < 13 * (1 - w^2)^2!
    r13_hi = Fraction(num13_hi, den13)
    r13_lo = Fraction(num13_lo, den13)
    w13_lo = Fraction(5406, 100000)
    w13_hi = Fraction(5408, 100000)
    assert r13_hi * r13_hi < 13 * (1 - w13_lo * w13_lo) ** 2
    assert r13_lo * r13_lo > 13 * (1 - w13_hi * w13_hi) ** 2

    # 3. Paley(17), M=9: exhaustive all C(17,9) = 24,310 subsets via 190 AGL_1(F_17) orbits!
    C17, qr17 = build_paley_prime_seidel(17)
    reps17, tot17 = canonical_agl1_orbits(17, 9, qr17)
    assert tot17 == 24310 and len(reps17) == 190
    num17_hi, den17 = 4122354, 1000000
    num17_lo = 4122353
    extremal_found = None
    for S in reps17:
        mat_hi = [[(num17_hi if r == c else 0) + den17 * C17[S[r]][S[c]] for c in range(9)] for r in range(9)]
        assert bareiss_leading_minors_positive(mat_hi), f"Paley(17) Sylvester failed on {S}"
        mat_lo = [[(num17_lo if r == c else 0) + den17 * C17[S[r]][S[c]] for c in range(9)] for r in range(9)]
        if not bareiss_leading_minors_positive(mat_lo):
            extremal_found = S
    assert extremal_found is not None
    r17_hi = Fraction(num17_hi, den17)
    r17_lo = Fraction(num17_lo, den17)
    w17_lo = Fraction(1350, 100000)
    w17_hi = Fraction(1352, 100000)
    assert r17_hi * r17_hi < 17 * (1 - w17_lo * w17_lo) ** 2
    assert r17_lo * r17_lo > 17 * (1 - w17_hi * w17_hi) ** 2

    return {
        "paley5": {
            "subsets_verified": 10,
            "exact_lmin": -2,
            "omega_interval": [str(w5_lo), str(w5_hi)],
        },
        "paley13": {
            "subsets_verified": tot13,
            "agl1_orbits": len(reps13),
            "extremal_subset": list(S13_star),
            "sylvester_bounds": [str(r13_lo), str(r13_hi)],
            "omega_interval": [str(w13_lo), str(w13_hi)],
        },
        "paley17": {
            "subsets_verified": tot17,
            "agl1_orbits": len(reps17),
            "extremal_subset": list(extremal_found),
            "sylvester_bounds": [str(r17_lo), str(r17_hi)],
            "omega_interval": [str(w17_lo), str(w17_hi)],
        },
    }


def verify_square_prime_power_collapse() -> dict:
    """Certify exact (-sqrt(q))-eigenvectors on 2*sqrt(q)-2 <= (q+1)/2 vertices for q = 9, 25, 49,
    plus the exact affine-line character sum sum_{t in F_s} chi(gamma - t) = -1 for all gamma not in F_s."""
    # Irreducible quadratic x^2 - d over F_p: d=2 for p=3 (2 is NQR mod 3), d=2 for p=5, d=3 for p=7.
    cases = [(3, 2), (5, 2), (7, 3)]
    out = {}
    for s, d in cases:
        q = s * s
        M = (q + 1) // 2
        elems = [(a, b) for a in range(s) for b in range(s)]
        idx = {e: i for i, e in enumerate(elems)}

        def mul(x, y):
            return ((x[0] * y[0] + d * x[1] * y[1]) % s, (x[0] * y[1] + x[1] * y[0]) % s)

        def sub(x, y):
            return ((x[0] - y[0]) % s, (x[1] - y[1]) % s)

        qr = {mul(x, x) for x in elems if x != (0, 0)}
        assert len(qr) == (q - 1) // 2
        # Verify F_s* subset of QR_{s^2}
        for t in range(1, s):
            assert (t, 0) in qr

        # Verify exact affine-line character sum = -1 for ALL gamma in F_{s^2} \ F_s!
        for gamma in elems:
            if gamma[1] != 0:
                csum = sum(1 if sub(gamma, (t, 0)) in qr else -1 for t in range(s))
                assert csum == -1

        # Build exact integer Seidel matrix C_q
        C = [[0] * q for _ in range(q)]
        for i in range(q):
            for j in range(q):
                if i != j:
                    C[i][j] = 1 if sub(elems[i], elems[j]) in qr else -1
        # Verify conference identity C^2 = q*I - J
        for i in range(q):
            for j in range(q):
                dot = sum(C[i][k] * C[k][j] for k in range(q))
                assert dot == (q - 1 if i == j else -1)

        # Find two distinct NQR lines L_a = a*F_s, L_b = b*F_s and verify C v = -s * v!
        nqr_lines = []
        seen_nqr = set()
        for e in elems:
            if e != (0, 0) and e not in qr and e not in seen_nqr:
                line = frozenset(mul(e, (t, 0)) for t in range(1, s))
                nqr_lines.append(line)
                seen_nqr.update(line)
        assert len(nqr_lines) == (s + 1) // 2
        L1, L2 = nqr_lines[0], nqr_lines[1]
        v = [0] * q
        for e in L1:
            v[idx[e]] = 1
        for e in L2:
            v[idx[e]] = -1
        supp_size = sum(1 for x in v if x != 0)
        assert supp_size == 2 * s - 2 and supp_size <= M
        for i in range(q):
            cv_i = sum(C[i][j] * v[j] for j in range(q))
            assert cv_i == -s * v[i], f"Eigenvector check failed at q={q}, i={i}"
        out[f"q={q}"] = {
            "s": s,
            "M": M,
            "support_size": supp_size,
            "nqr_lines_count": len(nqr_lines),
            "exact_minus_s_eigenvector_verified": True,
            "affine_line_char_sum_all_gamma_verified": True,
        }
    return out


def verify_catalan_entropic_and_ptolemy_bounds() -> dict:
    """Zero-float rational verification of Catalan's constant G, exp(-4G/pi) > 3115/10000 > 1/4,
    exact Gaussian entropic bases (alpha-1)^(alpha-1)/alpha^alpha, and golden-ratio Plucker-Ptolemy bound."""
    # 1. Rational bounds on Catalan's constant G = sum_{k=0}^inf (-1)^k / (2k+1)^2 using Euler acceleration:
    #    G = (1/2) * sum_{k=0}^inf 2^k * (k!)^2 / ((2k+1)!)  (strictly positive rapidly converging series!)
    #    Wait: verify via the classic alternating series tail with Euler transform or direct positive series:
    #    Ramanujan/Euler identity: G = (1/2) * sum_{k=0}^inf (k!)^2 * 4^k / ((2k+1)! * ...)?
    #    Even simpler and 100% elementary (zero external formula needed!):
    #    Pair adjacent terms of the alternating series G = sum_{k=0}^inf (-1)^k / (2k+1)^2:
    #    Using N = 1000 paired blocks (2*N = 2000 terms): S_{2N-1} < G < S_{2N} with error < 1/(4N+1)^2 = 1/4001^2 < 7e-8!
    N = 1000
    s_lo = Fraction(0)
    for k in range(2 * N):
        term = Fraction(1, (2 * k + 1) ** 2)
        s_lo = s_lo + term if (k % 2 == 0) else s_lo - term
    s_hi = s_lo + Fraction(1, (4 * N + 1) ** 2)
    assert Fraction(915965, 1000000) < s_lo < s_hi < Fraction(915966, 1000000)

    # 2. Rational bounds on pi via Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    def arctan_bounds(inv_x: int, terms: int) -> tuple[Fraction, Fraction]:
        # Alternating series: odd number of terms gives upper bound, even gives lower bound
        s = Fraction(0)
        p = inv_x
        inv_x2 = inv_x * inv_x
        for k in range(2 * terms):
            term = Fraction(1, (2 * k + 1) * p)
            s = s + term if (k % 2 == 0) else s - term
            p *= inv_x2
        lo = s
        hi = s + Fraction(1, (4 * terms + 1) * p)
        return lo, hi

    a5_lo, a5_hi = arctan_bounds(5, 6)
    a239_lo, a239_hi = arctan_bounds(239, 3)
    pi_lo = 4 * (4 * a5_lo - a239_hi)
    pi_hi = 4 * (4 * a5_hi - a239_lo)
    assert Fraction(31415926, 10000000) < pi_lo < pi_hi < Fraction(31415927, 10000000)

    # 3. Rational bounds on 4*G/pi and exp(-4*G/pi) = 1 / exp(4*G/pi)!
    u_lo = 4 * s_lo / pi_hi
    u_hi = 4 * s_hi / pi_lo
    assert Fraction(116624, 100000) < u_lo < u_hi < Fraction(116625, 100000)
    # exp(u) for 0 < u < 2: partial sum up to k=14 gives lower bound; + u^15/15! * 2 gives upper bound
    def exp_bounds(u: Fraction, K: int = 16) -> tuple[Fraction, Fraction]:
        s = Fraction(1)
        term = Fraction(1)
        for k in range(1, K + 1):
            term = term * u / k
            s += term
        rem = term * u / (K + 1) * Fraction(2, 1)  # since u/(K+2) < 1/2
        return s, s + rem

    e_lo, _ = exp_bounds(u_lo)
    _, e_hi = exp_bounds(u_hi)
    beta_harm_lo = Fraction(1, 1) / e_hi
    beta_harm_hi = Fraction(1, 1) / e_lo
    assert Fraction(31153, 100000) < beta_harm_lo < beta_harm_hi < Fraction(31154, 100000)
    assert beta_harm_lo > Fraction(1, 4)  # Strictly beats Gaussian beta = 1/4!

    # 4. Exact Gaussian entropic bases at alpha in {2, 3, 4}: (alpha-1)^(alpha-1)/alpha^alpha
    gauss_bases = {
        "alpha=2": str(Fraction(1**1, 2**2)),
        "alpha=3": str(Fraction(2**2, 3**3)),
        "alpha=4": str(Fraction(3**3, 4**4)),
    }
    assert gauss_bases == {"alpha=2": "1/4", "alpha=3": "4/27", "alpha=4": "27/256"}

    # 5. Exact Plucker-Ptolemy golden ratio phi^{-1} = (sqrt(5) - 1)/2:
    #    Verify 618033/1000000 < phi^{-1} < 618034/1000000 via x^2 + x < 1 vs x^2 + x > 1!
    p_lo = Fraction(618033, 1000000)
    p_hi = Fraction(618034, 1000000)
    assert p_lo * p_lo + p_lo < 1 and p_hi * p_hi + p_hi > 1

    return {
        "catalan_G_interval": ["915965/1000000", "915966/1000000"],
        "four_G_over_pi_interval": ["116624/100000", "116625/100000"],
        "beta_harm_alpha2_interval": ["31153/100000", "31154/100000"],
        "beta_harm_strictly_exceeds_gaussian_quarter": True,
        "gaussian_entropic_bases": gauss_bases,
        "plucker_ptolemy_phi_inv_interval": [str(p_lo), str(p_hi)],
    }


def main():
    here = Path(__file__).resolve()
    res = {
        "ast_audit": ast_audit_zero_floats(here),
        "paley_prime_certificates": verify_paley_prime_certificates(),
        "square_prime_power_collapse": verify_square_prime_power_collapse(),
        "catalan_entropic_ptolemy": verify_catalan_entropic_and_ptolemy_bounds(),
    }
    canon = json.dumps(res, sort_keys=True, separators=(",", ":")).encode("utf-8")
    res["master_sha256"] = hashlib.sha256(canon).hexdigest()
    out_dir = here.parent.parent / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "phase_retrieval_stability_certificates.json"
    out_path.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
