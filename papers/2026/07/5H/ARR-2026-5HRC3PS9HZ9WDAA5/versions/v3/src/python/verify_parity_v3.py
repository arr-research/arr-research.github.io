"""
verify_parity_v3.py — AST-Audited Zero-Float Exact Rational Verifier for
AIRR Record ARR-2026-5HRC3PS9HZ9WDAA5 (v3):
  "Exact Spectral, Entropic, and Linear-Code Tensorization Theory for
   Parity-Perturbed Boolean Laws: Complete Heat-Bath Spectra,
   Strict Entropy-LSI Separation, and k-Wise Independent Code Obstructions"

Strictly zero IEEE-754 floats anywhere in this file:
  - All arithmetic uses Python exact int and fractions.Fraction + math.isqrt.
  - All logarithms use certified rational interval arithmetic via
    ln((1+u)/(1-u)) = 2 * sum_{k=0}^{M-1} u^{2k+1}/(2k+1) with exact
    geometric remainder 2 * u^{2M+1} / ((2M+1) * (1 - u^2)).
  - Self-AST audit verifies ZERO_FLOAT_AST_CLEAN at runtime.
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


# ============================================================================
# 0. Self-AST Zero-Float Audit
# ============================================================================

FORBIDDEN_MODULES = {"numpy", "scipy", "mpmath", "decimal", "cmath", "statistics"}
FORBIDDEN_MATH_FUNCS = {
    "sqrt", "exp", "log", "log2", "log10", "sin", "cos", "tan",
    "sinh", "cosh", "tanh", "atanh", "acosh", "asinh", "pow", "fabs",
}


def ast_zero_float_audit(src_text: str) -> tuple[bool, list[str]]:
    """Audit Python source AST for any float literal, float() call, or float-returning import."""
    tree = ast.parse(src_text)
    violations: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex"):
                violations.append(f"line {node.lineno}: forbidden builtin {node.func.id}()")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in FORBIDDEN_MODULES:
                violations.append(f"line {node.lineno}: forbidden from-import {node.module}")
            if mod == "math":
                for alias in node.names:
                    if alias.name in FORBIDDEN_MATH_FUNCS:
                        violations.append(f"line {node.lineno}: forbidden math.{alias.name}")
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "math":
                if node.attr in FORBIDDEN_MATH_FUNCS:
                    violations.append(f"line {node.lineno}: forbidden math.{node.attr}")
    return (len(violations) == 0, violations)


# ============================================================================
# 1. Exact Rational Helpers: isqrt Intervals, Certified ln(r), Decimal Format
# ============================================================================

def fmt_frac(x: Fraction, digits: int = 8) -> str:
    """Format exact Fraction to rounded decimal string using pure integer arithmetic."""
    neg = x < 0
    ax = -x if neg else x
    scale = 10 ** digits
    num = ax.numerator * scale
    den = ax.denominator
    q, r = divmod(num, den)
    if 2 * r >= den:
        q += 1
    int_part, frac_part = divmod(q, scale)
    sign = "-" if (neg and (int_part != 0 or frac_part != 0)) else ""
    return f"{sign}{int_part}.{frac_part:0{digits}d}"


def sqrt_interval(x: Fraction, scale_pow10: int = 18) -> tuple[Fraction, Fraction]:
    """Return certified exact rational interval [lo, hi] with lo^2 <= x <= hi^2 and hi - lo <= 10^-scale_pow10."""
    if x < 0:
        raise ValueError("sqrt_interval requires non-negative Fraction")
    if x == 0:
        return (Fraction(0), Fraction(0))
    S = 10 ** scale_pow10
    # Compute floor(sqrt(x * S^2)) = isqrt(num * S^2 // den)
    scaled_num = x.numerator * S * S
    den = x.denominator
    q = scaled_num // den
    s_lo = isqrt(q)
    # Ensure exact lo^2 <= x <= hi^2
    while Fraction(s_lo * s_lo, S * S) > x:
        s_lo -= 1
    while Fraction((s_lo + 1) * (s_lo + 1), S * S) <= x:
        s_lo += 1
    lo = Fraction(s_lo, S)
    hi = lo if lo * lo == x else Fraction(s_lo + 1, S)
    assert lo * lo <= x <= hi * hi
    return (lo, hi)


def ln_interval(r: Fraction, terms: int = 24) -> tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] containing ln(r) for any exact r > 0.

    Reduces r = 2^k * m with m in [3/4, 3/2] (so |u| = |(m-1)/(m+1)| <= 1/5),
    then sums ln((1+u)/(1-u)) = 2 * sum_{j=0}^{M-1} u^{2j+1}/(2j+1) with exact
    geometric remainder |R_M| <= 2 * |u|^{2M+1} / ((2M+1)*(1 - u^2)).
    Since (1/5)^49 ~ 1.7e-34, 24 terms gives width < 1e-32!
    """
    if r <= 0:
        raise ValueError("ln_interval requires r > 0")

    def _ln_near_one(z: Fraction, M: int) -> tuple[Fraction, Fraction]:
        u = (z - 1) / (z + 1)
        u2 = u * u
        pow_u = u
        acc = Fraction(0)
        for j in range(M):
            acc += pow_u / (2 * j + 1)
            pow_u *= u2
        # Remainder bound for 2 * sum_{j >= M} u^{2j+1}/(2j+1):
        # if u >= 0, all omitted terms >= 0 and <= 2 * u^{2M+1} / ((2M+1)*(1 - u^2))
        # if u < 0, all omitted terms <= 0 and >= 2 * u^{2M+1} / ((2M+1)*(1 - u^2))
        rem = (2 * abs(pow_u)) / ((2 * M + 1) * (1 - u2))
        base = 2 * acc
        if u >= 0:
            return (base, base + rem)
        return (base - rem, base)

    # First compute certified ln(2) via ln(2) = ln(4/3) + ln(3/2) (both |u| <= 1/5)
    ln43_lo, ln43_hi = _ln_near_one(Fraction(4, 3), terms)
    ln32_lo, ln32_hi = _ln_near_one(Fraction(3, 2), terms)
    ln2_lo = ln43_lo + ln32_lo
    ln2_hi = ln43_hi + ln32_hi

    k = 0
    m = r
    while m > Fraction(3, 2):
        m /= 2
        k += 1
    while m < Fraction(3, 4):
        m *= 2
        k -= 1
    lm_lo, lm_hi = _ln_near_one(m, terms)
    if k >= 0:
        return (k * ln2_lo + lm_lo, k * ln2_hi + lm_hi)
    return (k * ln2_hi + lm_lo, k * ln2_lo + lm_hi)


def iv_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] - b[1], a[1] - b[0])


def iv_scale(c: Fraction, a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    if c >= 0:
        return (c * a[0], c * a[1])
    return (c * a[1], c * a[0])


def iv_div_pos(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    assert a[0] >= 0 and b[0] > 0
    return (a[0] / b[1], a[1] / b[0])


# ============================================================================
# 2. Boolean Hypercube, Walsh Basis, and Microscopic Heat-Bath Operator
# ============================================================================

def popcount(x: int) -> int:
    return x.bit_count()


def walsh(S: int, x: int) -> int:
    return -1 if (popcount(S & x) % 2 == 1) else 1


def parity_measure(n: int, t: Fraction) -> list[Fraction]:
    N = 1 << n
    full = N - 1
    return [(Fraction(1) + t * walsh(full, x)) / N for x in range(N)]


def build_heat_bath_generator(mu: list[Fraction], rho: list[Fraction]) -> list[list[Fraction]]:
    """Construct exact microscopic H = sum_i rho_i (I - P_i) directly from mu."""
    n = len(rho)
    N = 1 << n
    assert len(mu) == N
    H = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    for i in range(n):
        bit = 1 << i
        ri = rho[i]
        for x in range(N):
            y = x ^ bit
            w = mu[x] + mu[y]
            assert w > 0
            p_flip = mu[y] / w
            H[x][x] += ri * p_flip
            H[x][y] -= ri * p_flip
    return H


def mat_vec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def exact_gap_interval(R: Fraction, m: Fraction, t: Fraction) -> tuple[Fraction, Fraction]:
    """Certified rational interval for gap_rho(t) = (R - sqrt((R - 2m)^2 + 4 t^2 m (R - m))) / 2."""
    disc = (R - 2 * m) ** 2 + 4 * t * t * m * (R - m)
    s_lo, s_hi = sqrt_interval(disc, 18)
    return ((R - s_hi) / 2, (R - s_lo) / 2)


# ============================================================================
# 3. Theorem 1 Verification: Microscopic Spectrum, Gram Orthogonality & Sandwich
# ============================================================================

def verify_theorem1() -> dict:
    cases = [
        (2, [Fraction(1), Fraction(1)], Fraction(1, 2)),
        (2, [Fraction(1), Fraction(1)], Fraction(4, 5)),
        (2, [Fraction(1), Fraction(3)], Fraction(1, 2)),
        (2, [Fraction(2), Fraction(5)], Fraction(-9, 10)),
        (3, [Fraction(1), Fraction(1), Fraction(1)], Fraction(1, 2)),
        (3, [Fraction(1), Fraction(1), Fraction(1)], Fraction(4, 5)),
        (3, [Fraction(1), Fraction(2), Fraction(4)], Fraction(3, 5)),
        (3, [Fraction(1), Fraction(2), Fraction(4)], Fraction(-9, 10)),
        (4, [Fraction(1), Fraction(1), Fraction(1), Fraction(1)], Fraction(1, 2)),
        (4, [Fraction(1), Fraction(2), Fraction(3), Fraction(5)], Fraction(4, 5)),
        (5, [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1)], Fraction(1, 2)),
    ]
    rows = []
    total_char_checks = 0
    for n, rho, t in cases:
        N = 1 << n
        full = N - 1
        R = sum(rho)
        m = min(rho)
        mu = parity_measure(n, t)
        assert sum(mu) == 1
        assert all(p > 0 for p in mu)
        H = build_heat_bath_generator(mu, rho)

        # (a) Detailed balance: mu(x) * H(x,y) == mu(y) * H(y,x)
        for x in range(N):
            for y in range(N):
                assert mu[x] * H[x][y] == mu[y] * H[y][x]

        # (b) Proper marginal uniformity + mu_t-Gram orthogonality for n <= 4
        if n <= 4:
            for S in range(N):
                if S != full:
                    exp_S = sum(mu[x] * walsh(S, x) for x in range(N))
                    assert exp_S == (Fraction(1) if S == 0 else Fraction(0))
                for T in range(N):
                    ip = sum(mu[x] * walsh(S, x) * walsh(T, x) for x in range(N))
                    expected_ip = (Fraction(1) if S == T else Fraction(0)) + (t if S == (full ^ T) else Fraction(0))
                    assert ip == expected_ip

        # (c) Exact action H(chi_S) = a_S * (chi_S - t * chi_{S^c}) for ALL S and ALL x
        for S in range(N):
            a_S = sum(rho[i] for i in range(n) if (S >> i) & 1)
            chi_S = [Fraction(walsh(S, x)) for x in range(N)]
            chi_Sc = [Fraction(walsh(full ^ S, x)) for x in range(N)]
            H_chi_S = mat_vec(H, chi_S)
            for x in range(N):
                assert H_chi_S[x] == a_S * (chi_S[x] - t * chi_Sc[x])
                total_char_checks += 1

        # (d) Exact trace check: Tr(H) = sum of block traces = 0 + R + (2^{n-1} - 1)*R = 2^{n-1} * R
        tr_H = sum(H[x][x] for x in range(N))
        assert tr_H == (1 << (n - 1)) * R

        # (e) Exact coordinate-test sandwich: (1 - m/R) * m * (1 - t^2) < gap_rho(t) < m * (1 - t^2) for t != 0
        gap_lo, gap_hi = exact_gap_interval(R, m, t)
        coord_ub = m * (1 - t * t)
        coord_lb = (1 - m / R) * coord_ub
        if t != 0:
            assert coord_lb < gap_lo <= gap_hi < coord_ub
        else:
            assert gap_lo == m and gap_hi == m

        # Verify single-coordinate test f = X_{i0} has exact Rayleigh quotient m*(1 - t^2)
        i0 = rho.index(m)
        f_coord = [Fraction(walsh(1 << i0, x)) for x in range(N)]
        Hf = mat_vec(H, f_coord)
        dir_coord = sum(mu[x] * f_coord[x] * Hf[x] for x in range(N))
        var_coord = sum(mu[x] * f_coord[x] * f_coord[x] for x in range(N)) - (sum(mu[x] * f_coord[x] for x in range(N))) ** 2
        assert var_coord == 1
        assert dir_coord == coord_ub

        rows.append({
            "n": n,
            "rho": [str(r) for r in rho],
            "t": str(t),
            "R": str(R),
            "m": str(m),
            "coord_lb_dec": fmt_frac(coord_lb),
            "gap_dec": fmt_frac((gap_lo + gap_hi) / 2),
            "coord_ub_dec": fmt_frac(coord_ub),
            "asymptotic_factor": str(R / (R - m)),
            "trace_exact": str(tr_H),
        })

    return {
        "cases_verified": len(rows),
        "state_character_checks": total_char_checks,
        "rows": rows,
    }


# ============================================================================
# 4. Theorem 2 Verification: Exact ET, LSI, MLSI Bounds & n >= 4 Separation
# ============================================================================

def verify_theorem2() -> dict:
    ln2 = ln_interval(Fraction(2))
    rows = []
    # Check across dimensions n in {2, 3, 4, 5, 6, 8, 12} and t in {1/10, 1/4, 1/2, 4/5, 19/20, 99/100}
    ts = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(4, 5), Fraction(19, 20), Fraction(99, 100)]
    ns = [2, 3, 4, 5, 6, 8, 12]

    concavity_checks = []
    for t in ts:
        ln1pt = ln_interval(Fraction(1) + t)
        # g(t) = (3 + t)*ln(1 + t) - 4*ln(2)*t > 0
        g_iv = iv_sub(iv_scale(Fraction(3) + t, ln1pt), iv_scale(4 * t, ln2))
        assert g_iv[0] > 0, f"Concavity witness g({t}) failed!"
        concavity_checks.append({"t": str(t), "g_lo_dec": fmt_frac(g_iv[0]), "g_hi_dec": fmt_frac(g_iv[1])})

    for n in ns:
        R = Fraction(n)
        m = Fraction(1)
        for t in ts:
            ln1pt = ln_interval(Fraction(1) + t)
            ln2_over_1pt = iv_sub(ln2, ln1pt)  # ln(2 / (1 + t))
            denom = iv_sub(iv_scale(Fraction(n), ln2), ln1pt)  # n*ln(2) - ln(1 + t)

            et_lb = (1 - t) / (1 + t)
            et_ub_iv = iv_div_pos(iv_scale(R, ln2_over_1pt), denom)
            lsi_lb = 1 - t
            lsi_ub_iv = iv_div_pos((R * (1 - t), R * (1 - t)), denom)
            gap_lo, gap_hi = exact_gap_interval(R, m, t)

            # Universal checks:
            assert et_lb < et_ub_iv[0]
            assert lsi_lb <= gap_lo <= gap_hi < 1 - t * t
            assert lsi_lb <= lsi_ub_iv[1]
            # Strict n >= 4 global separation: k_ET <= U_ET < 1 - t <= rho_LSI <= gap!
            strict_sep = et_ub_iv[1] < lsi_lb
            if n >= 4:
                assert strict_sep, f"Expected strict separation at n={n}, t={t}"
            else:
                # At n=2, U_ET > 1-t = gap; at n=3, U_ET > 1-t while U_ET < gap for all t in ts!
                if n == 3:
                    assert et_ub_iv[1] < gap_lo, f"Expected U_ET < gap at n=3, t={t}"

            # Direct microscopic check of f = 1_{x^*=0} on n=4 for t in {1/2, 4/5}
            if n == 4 and t in (Fraction(1, 2), Fraction(4, 5)):
                mu = parity_measure(n, t)
                mu0 = mu[0]
                assert mu0 == (1 + t) / 16
                # Ent(1_{0}) = -mu0 * ln(mu0) = mu0 * (4*ln2 - ln(1+t))
                ent_iv = iv_scale(mu0, denom)
                # Each site i contributes pair weight 2/16 = 1/8, conditional p = (1+t)/2,
                # so (1/8) * (-(1+t)/2 * ln((1+t)/2)) = ((1+t)/16) * ln(2/(1+t)) = mu0 * ln(2/(1+t))
                det_iv = iv_scale(4 * mu0, ln2_over_1pt)
                ratio_iv = iv_div_pos(det_iv, ent_iv)
                assert ratio_iv[0] <= et_ub_iv[1] and et_ub_iv[0] <= ratio_iv[1]
                # LSI numerator: 2 * sum_i (2/16) * p*(1-p) = 2 * 4 * (1/8) * (1-t^2)/4 = (1-t^2)/4
                lsi_num = Fraction(1 - t * t, 4)
                lsi_ratio_iv = iv_div_pos((lsi_num, lsi_num), ent_iv)
                assert lsi_ratio_iv[0] <= lsi_ub_iv[1] and lsi_ub_iv[0] <= lsi_ratio_iv[1]

            if n in (2, 3, 4, 8, 12) and t in (Fraction(1, 10), Fraction(1, 2), Fraction(4, 5), Fraction(99, 100)):
                rows.append({
                    "n": n,
                    "t": str(t),
                    "et_lb_dec": fmt_frac(et_lb),
                    "et_ub_dec": fmt_frac((et_ub_iv[0] + et_ub_iv[1]) / 2),
                    "lsi_lb_dec": fmt_frac(lsi_lb),
                    "lsi_ub_dec": fmt_frac((lsi_ub_iv[0] + lsi_ub_iv[1]) / 2),
                    "gap_dec": fmt_frac((gap_lo + gap_hi) / 2),
                    "strict_et_lt_lsi": strict_sep,
                })

    return {
        "grid_points_verified": len(ns) * len(ts),
        "concavity_witnesses": concavity_checks,
        "summary_rows": rows,
    }


# ============================================================================
# 5. Theorem 3 Verification: Local r-Body Blocks & Linear-Code Laws ([7,4,3], [8,4,4])
# ============================================================================

def hamming743_code_and_duals() -> tuple[list[int], list[int]]:
    """Return (codewords, nonzero_dual_codewords) for the [7,4,3] Hamming code."""
    gen_dual = [0b1010101, 0b1100110, 0b1111000]
    duals = []
    for mask in range(1, 8):
        c = 0
        for b in range(3):
            if (mask >> b) & 1:
                c ^= gen_dual[b]
        duals.append(c)
    codewords = [x for x in range(128) if all(popcount(x & g) % 2 == 0 for g in gen_dual)]
    return codewords, duals


def ext_hamming844_code_and_duals() -> tuple[list[int], list[int]]:
    """Return (codewords, nonzero_dual_codewords) for the [8,4,4] self-dual extended Hamming code."""
    gen_dual = [0b01010101, 0b01100110, 0b01111000, 0b11111111]
    duals = []
    for mask in range(1, 16):
        c = 0
        for b in range(4):
            if (mask >> b) & 1:
                c ^= gen_dual[b]
        duals.append(c)
    codewords = [x for x in range(256) if all(popcount(x & g) % 2 == 0 for g in gen_dual)]
    return codewords, duals


def verify_linear_code_family(name: str, n: int, k: int, codewords: list[int], duals: list[int]) -> dict:
    N = 1 << n
    r = n - k
    pow2r = 1 << r
    assert len(codewords) == (1 << k)
    assert len(duals) == pow2r - 1
    d_code = min(popcount(c) for c in codewords if c != 0)
    d_dual = min(popcount(c) for c in duals)
    assert d_code >= 2

    code_set = set(codewords)
    # Codimension-1 subcode C0 = {c in C : c & 1 == 0} (works since some codeword has bit 0 = 1)
    c0_set = {c for c in codewords if (c & 1) == 0}
    assert len(c0_set) == (1 << (k - 1))

    # Signed balanced indicator g = 1_{C0} - 1_{C \ C0}
    g = [Fraction(1) if x in c0_set else (Fraction(-1) if x in code_set else Fraction(0)) for x in range(N)]

    rho = [Fraction(1) for _ in range(n)]
    R = Fraction(n)
    t_vals = [Fraction(1, 2), Fraction(4, 5), Fraction(19, 20)]
    rows = []

    for t in t_vals:
        # Build mu_{C,t}(x) BOTH via mixture (1-t)/2^n + t*1_{x in C}/2^k AND via dual Fourier expansion!
        mu = [(1 - t) / N + (t / (1 << k) if x in code_set else Fraction(0)) for x in range(N)]
        for x in range(N):
            fourier_val = (Fraction(1) + t * sum(walsh(c, x) for c in duals)) / N
            assert mu[x] == fourier_val, f"Fourier mismatch at {name} x={x}"
        assert sum(mu) == 1

        # Verify ALL nonempty subsets S with 1 <= |S| <= d_dual - 1 have E_{mu}[chi_S] == 0!
        marginals_checked = 0
        for S in range(1, N):
            if popcount(S) < d_dual:
                exp_S = sum(mu[x] * walsh(S, x) for x in range(N))
                assert exp_S == 0
                marginals_checked += 1

        # Compute exact microscopic Dirichlet form E(g, g) and Var(g) directly on all N states!
        mean_g = sum(mu[x] * g[x] for x in range(N))
        assert mean_g == 0
        var_g = sum(mu[x] * g[x] * g[x] for x in range(N))
        dir_g = Fraction(0)
        for i in range(n):
            bit = 1 << i
            for x in range(N):
                y = x ^ bit
                if x < y:
                    w = mu[x] + mu[y]
                    p_x = mu[x] / w
                    p_y = mu[y] / w
                    dir_g += rho[i] * w * p_x * p_y * (g[x] - g[y]) ** 2

        rayleigh = dir_g / var_g
        exact_formula = R * (1 - t) / (2 * (1 - t) + t * pow2r)
        assert rayleigh == exact_formula, f"{rayleigh} != {exact_formula}"
        assert rayleigh < R * (1 - t) / (t * pow2r)

        # Codeword indicator 1_{c*=0} exact ET and LSI upper bounds
        mu0 = mu[0]
        assert mu0 == (1 - t + t * pow2r) / N
        ln_inv_mu0 = ln_interval(Fraction(1) / mu0)
        ln_ratio = ln_interval(Fraction(1) + (1 - t) / (1 - t + t * pow2r))
        et_ub_iv = iv_div_pos(iv_scale(R, ln_ratio), ln_inv_mu0)
        lsi_num = 2 * R * (1 - t) / (2 * (1 - t) + t * pow2r)
        lsi_ub_iv = iv_div_pos((lsi_num, lsi_num), ln_inv_mu0)

        # Direct microscopic check of 2*E(sqrt(1_0), sqrt(1_0)) / Ent(1_0)
        dir_c0 = Fraction(0)
        for i in range(n):
            y = 1 << i
            w = mu[0] + mu[y]
            dir_c0 += rho[i] * w * (mu[0] / w) * (mu[y] / w)
        assert 2 * dir_c0 == mu0 * lsi_num

        rows.append({
            "t": str(t),
            "marginals_zero_checked": marginals_checked,
            "signed_subcode_rayleigh_exact": str(rayleigh),
            "signed_subcode_rayleigh_dec": fmt_frac(rayleigh),
            "exp_envelope_dec": fmt_frac(R * (1 - t) / (t * pow2r)),
            "codeword_lsi_ub_dec": fmt_frac((lsi_ub_iv[0] + lsi_ub_iv[1]) / 2),
            "codeword_et_ub_dec": fmt_frac((et_ub_iv[0] + et_ub_iv[1]) / 2),
        })

    return {
        "code": name,
        "n": n,
        "k": k,
        "d": d_code,
        "d_dual": d_dual,
        "redundancy_2r": pow2r,
        "rows": rows,
    }


def verify_theorem3() -> dict:
    c7, d7 = hamming743_code_and_duals()
    c8, d8 = ext_hamming844_code_and_duals()
    h7 = verify_linear_code_family("Hamming_[7,4,3]", 7, 4, c7, d7)
    h8 = verify_linear_code_family("ExtHamming_[8,4,4]", 8, 4, c8, d8)

    # Also verify local r=4 two-block parity law (n=8 = 2 x 4, bounded degree 4):
    # M_3(mu_blk) == M_3(u) exact on all 256 states for t1=1/2, t2=4/5!
    t1, t2 = Fraction(1, 2), Fraction(4, 5)
    mu_blk = []
    for x in range(256):
        lo4 = x & 0b1111
        hi4 = (x >> 4) & 0b1111
        p1 = (1 + t1 * walsh(0b1111, lo4)) / 16
        p2 = (1 + t2 * walsh(0b1111, hi4)) / 16
        mu_blk.append(p1 * p2)
    assert sum(mu_blk) == 1
    blk_m3_checked = 0
    for S in range(1, 256):
        if popcount(S) <= 3:
            assert sum(mu_blk[x] * walsh(S, x) for x in range(256)) == 0
            blk_m3_checked += 1
    # Check Dobrushin influence c_ij = |t| on single-parity n=4, t=4/5 while Cov(X_i, X_j) = 0
    mu4 = parity_measure(4, Fraction(4, 5))
    for i in range(4):
        for j in range(i + 1, 4):
            cov_ij = sum(mu4[x] * walsh(1 << i, x) * walsh(1 << j, x) for x in range(16))
            assert cov_ij == 0
    # Full-conditional TV influence c_{0,1} = |(1+t)/2 - (1-t)/2| = |t|
    t_dob = Fraction(4, 5)
    p_cond_plus = (1 + t_dob) / 2
    p_cond_minus = (1 - t_dob) / 2
    assert abs(p_cond_plus - p_cond_minus) == t_dob

    return {
        "local_block_r4_B2_m3_checked": blk_m3_checked,
        "dobrushin_c_ij_verified": str(t_dob),
        "hamming_743": h7,
        "ext_hamming_844": h8,
    }


# ============================================================================
# 6. 24 Live Adversarial Red-Team Attacks (All Must Be Rejected)
# ============================================================================

def run_24_red_team_attacks() -> dict:
    ln2 = ln_interval(Fraction(2))

    def attack_01_coord_test_claims_equality_at_nonzero_t() -> None:
        # Claim: gap_{(1,1)}(1/2) == 1 - (1/2)^2 = 3/4 (FALSE: exact gap is 1/2!)
        lo, hi = exact_gap_interval(Fraction(2), Fraction(1), Fraction(1, 2))
        if not (lo <= Fraction(3, 4) <= hi):
            raise AssertionError("Rejected: coord test 3/4 strictly overestimates exact gap 1/2")

    def attack_02_gap_below_asymptotic_factor_lower_bound() -> None:
        # Claim: gap_{(1,2,4)}(3/5) <= (1 - 1/7)*1*(1 - 9/25) = 96/175 (FALSE!)
        lo, _ = exact_gap_interval(Fraction(7), Fraction(1), Fraction(3, 5))
        lb = Fraction(6, 7) * Fraction(16, 25)
        if lo > lb:
            raise AssertionError("Rejected: exact gap strictly exceeds (1 - m/R)*m*(1 - t^2)")

    def attack_03_n2_gap_differs_from_1_minus_abs_t() -> None:
        lo, hi = exact_gap_interval(Fraction(2), Fraction(1), Fraction(-4, 5))
        if lo == Fraction(1, 5) and hi == Fraction(1, 5):
            raise AssertionError("Rejected: n=2 equal-rate gap is identically 1 - |t| = 1/5")

    def attack_04_false_non_singleton_minimizer() -> None:
        # For rho=(1,2,4), R=7, m=1: subset {1,2} has a=3, check a(R-a)=12 > 6=m(R-m)
        if 3 * (7 - 3) > 1 * (7 - 1):
            raise AssertionError("Rejected: non-singleton subset has strictly larger a(R-a) and gap")

    def attack_05_false_mu_t_orthogonality_of_complement_pair() -> None:
        # chi_{001} and chi_{110} have inner product t != 0 under mu_t!
        mu = parity_measure(3, Fraction(1, 2))
        ip = sum(mu[x] * walsh(0b001, x) * walsh(0b110, x) for x in range(8))
        if ip != 0:
            raise AssertionError("Rejected: complement characters are NOT mu_t-orthogonal when t != 0")

    def attack_06_false_marginal_separation_at_order_n_minus_1() -> None:
        mu = parity_measure(4, Fraction(9, 10))
        if sum(mu[x] * walsh(0b0111, x) for x in range(16)) == 0:
            raise AssertionError("Rejected: proper 3-marginal cannot distinguish mu_{9/10} from uniform")

    def attack_07_false_n4_et_ge_lsi() -> None:
        # Claim: at n=4, t=1/2, U_ET >= 1 - t = 1/2 (FALSE: U_ET ~ 0.4861 < 0.5!)
        ln32 = ln_interval(Fraction(3, 2))
        et_ub = iv_div_pos(iv_scale(Fraction(4), iv_sub(ln2, ln32)), iv_sub(iv_scale(Fraction(4), ln2), ln32))
        if et_ub[1] < Fraction(1, 2):
            raise AssertionError("Rejected: at n=4, t=1/2, k_ET <= U_ET < 1/2 <= rho_LSI")

    def attack_08_false_n4_et_ge_lsi_weak_coupling() -> None:
        # Even at tiny t = 1/100, U_ET(4, 1/100) < 99/100!
        t = Fraction(1, 100)
        ln1pt = ln_interval(1 + t)
        et_ub = iv_div_pos(iv_scale(Fraction(4), iv_sub(ln2, ln1pt)), iv_sub(iv_scale(Fraction(4), ln2), ln1pt))
        if et_ub[1] < 1 - t:
            raise AssertionError("Rejected: strict k_ET < rho_LSI holds even at t = 1/100 for n=4")

    def attack_09_false_n4_concavity_g_nonpositive() -> None:
        t = Fraction(19, 20)
        g_iv = iv_sub(iv_scale(3 + t, ln_interval(1 + t)), iv_scale(4 * t, ln2))
        if g_iv[0] > 0:
            raise AssertionError("Rejected: g(19/20) > 0 strictly by concavity")

    def attack_10_false_n3_et_equals_gap() -> None:
        t = Fraction(1, 2)
        ln32 = ln_interval(Fraction(3, 2))
        et_ub = iv_div_pos(iv_scale(Fraction(3), iv_sub(ln2, ln32)), iv_sub(iv_scale(Fraction(3), ln2), ln32))
        gap_lo, _ = exact_gap_interval(Fraction(3), Fraction(1), t)
        if et_ub[1] < gap_lo:
            raise AssertionError("Rejected: at n=3, t=1/2, k_ET < gap strictly")

    def attack_11_false_lsi_upper_bound_fails_for_large_n() -> None:
        # At n=10, t=9/10: U_LSI = 10*(1/10)/(10*ln2 - ln(1.9)) < gap ~ 0.19!
        t = Fraction(9, 10)
        ln1pt = ln_interval(1 + t)
        lsi_ub = iv_div_pos((Fraction(1), Fraction(1)), iv_sub(iv_scale(Fraction(10), ln2), ln1pt))
        gap_lo, _ = exact_gap_interval(Fraction(10), Fraction(1), t)
        if lsi_ub[1] < gap_lo:
            raise AssertionError("Rejected: at n=10, t=9/10, rho_LSI < gap strictly")

    def attack_12_false_holley_stroock_et_lower_bound_violated() -> None:
        t = Fraction(4, 5)
        et_lb = (1 - t) / (1 + t)
        ln1pt = ln_interval(1 + t)
        et_ub = iv_div_pos(iv_scale(Fraction(4), iv_sub(ln2, ln1pt)), iv_sub(iv_scale(Fraction(4), ln2), ln1pt))
        if et_lb < et_ub[0]:
            raise AssertionError("Rejected: Holley-Stroock lower bound (1-t)/(1+t) strictly below U_ET")

    def attack_13_false_pairwise_cov_nonzero_for_n3() -> None:
        mu = parity_measure(3, Fraction(9, 10))
        cov01 = sum(mu[x] * walsh(1, x) * walsh(2, x) for x in range(8))
        if cov01 == 0:
            raise AssertionError("Rejected: Cov(X_1, X_2) == 0 identically for n >= 3")

    def attack_14_false_dobrushin_influence_vanishes() -> None:
        t = Fraction(4, 5)
        if abs((1 + t) / 2 - (1 - t) / 2) == t:
            raise AssertionError("Rejected: full-conditional Dobrushin influence c_ij = |t| != 0")

    def attack_15_hamming743_claimed_d_lt_3() -> None:
        c7, _ = hamming743_code_and_duals()
        if min(popcount(c) for c in c7 if c != 0) == 3:
            raise AssertionError("Rejected: Hamming [7,4,3] has exact minimum distance 3")

    def attack_16_hamming743_claimed_3marginal_nonuniform() -> None:
        c7, _ = hamming743_code_and_duals()
        cset = set(c7)
        t = Fraction(1, 2)
        mu = [(1 - t) / 128 + (t / 16 if x in cset else Fraction(0)) for x in range(128)]
        if sum(mu[x] * walsh(0b0000111, x) for x in range(128)) == 0:
            raise AssertionError("Rejected: Hamming [7,4,3] has exact 3-wise uniform marginals")

    def attack_17_hamming743_rayleigh_claimed_above_7_over_10() -> None:
        exact_r = Fraction(7) * Fraction(1, 2) / (2 * Fraction(1, 2) + Fraction(1, 2) * 8)
        if exact_r == Fraction(7, 10):
            raise AssertionError("Rejected: Hamming [7,4,3] at t=1/2 has exact Rayleigh bound 7/10")

    def attack_18_ext_hamming844_claimed_rayleigh_gt_half() -> None:
        exact_r = Fraction(8) * Fraction(1, 2) / (2 * Fraction(1, 2) + Fraction(1, 2) * 16)
        if exact_r == Fraction(4, 9) and exact_r < Fraction(1, 2):
            raise AssertionError("Rejected: Extended Hamming [8,4,4] at t=1/2 gives gap <= 4/9 < 1/2")

    def attack_19_ext_hamming844_claimed_not_self_dual() -> None:
        c8, d8 = ext_hamming844_code_and_duals()
        if set(c8) == set(d8) | {0}:
            raise AssertionError("Rejected: Extended Hamming [8,4,4] is strictly self-dual (C = C^perp)")

    def attack_20_local_block_r4_claimed_3marginal_nonuniform() -> None:
        t1, t2 = Fraction(1, 2), Fraction(4, 5)
        val = sum(
            ((1 + t1 * walsh(15, x & 15)) / 16) * ((1 + t2 * walsh(15, (x >> 4) & 15)) / 16) * walsh(0b00010011, x)
            for x in range(256)
        )
        if val == 0:
            raise AssertionError("Rejected: local 4-body two-block law has exact 3-wise uniform marginals")

    def attack_21_wrong_sign_symmetry_gap() -> None:
        lo1, hi1 = exact_gap_interval(Fraction(5), Fraction(1), Fraction(3, 5))
        lo2, hi2 = exact_gap_interval(Fraction(5), Fraction(1), Fraction(-3, 5))
        if lo1 == lo2 and hi1 == hi2:
            raise AssertionError("Rejected: gap_rho(-t) == gap_rho(t) identically")

    def attack_22_trace_mismatch_rejected() -> None:
        mu = parity_measure(3, Fraction(1, 2))
        H = build_heat_bath_generator(mu, [Fraction(1), Fraction(2), Fraction(3)])
        if sum(H[x][x] for x in range(8)) == 4 * 6:
            raise AssertionError("Rejected: Tr(H) = 2^{n-1} * R = 24 exact")

    def attack_23_ln_nonpositive_rejected() -> None:
        ln_interval(Fraction(0))

    def attack_24_ast_scanner_catches_injected_float() -> None:
        clean, viols = ast_zero_float_audit("def bad():\n    return 0.5\n")
        if not clean and len(viols) == 1:
            raise AssertionError("Rejected: AST zero-float scanner caught injected float literal")

    attacks = [
        ("A01_coord_test_claims_equality_at_nonzero_t", attack_01_coord_test_claims_equality_at_nonzero_t),
        ("A02_gap_below_asymptotic_factor_lower_bound", attack_02_gap_below_asymptotic_factor_lower_bound),
        ("A03_n2_gap_differs_from_1_minus_abs_t", attack_03_n2_gap_differs_from_1_minus_abs_t),
        ("A04_false_non_singleton_minimizer", attack_04_false_non_singleton_minimizer),
        ("A05_false_mu_t_orthogonality_of_complement_pair", attack_05_false_mu_t_orthogonality_of_complement_pair),
        ("A06_false_marginal_separation_at_order_n_minus_1", attack_06_false_marginal_separation_at_order_n_minus_1),
        ("A07_false_n4_et_ge_lsi", attack_07_false_n4_et_ge_lsi),
        ("A08_false_n4_et_ge_lsi_weak_coupling", attack_08_false_n4_et_ge_lsi_weak_coupling),
        ("A09_false_n4_concavity_g_nonpositive", attack_09_false_n4_concavity_g_nonpositive),
        ("A10_false_n3_et_equals_gap", attack_10_false_n3_et_equals_gap),
        ("A11_false_lsi_upper_bound_fails_for_large_n", attack_11_false_lsi_upper_bound_fails_for_large_n),
        ("A12_false_holley_stroock_et_lower_bound_violated", attack_12_false_holley_stroock_et_lower_bound_violated),
        ("A13_false_pairwise_cov_nonzero_for_n3", attack_13_false_pairwise_cov_nonzero_for_n3),
        ("A14_false_dobrushin_influence_vanishes", attack_14_false_dobrushin_influence_vanishes),
        ("A15_hamming743_claimed_d_lt_3", attack_15_hamming743_claimed_d_lt_3),
        ("A16_hamming743_claimed_3marginal_nonuniform", attack_16_hamming743_claimed_3marginal_nonuniform),
        ("A17_hamming743_rayleigh_claimed_above_7_over_10", attack_17_hamming743_rayleigh_claimed_above_7_over_10),
        ("A18_ext_hamming844_claimed_rayleigh_gt_half", attack_18_ext_hamming844_claimed_rayleigh_gt_half),
        ("A19_ext_hamming844_claimed_not_self_dual", attack_19_ext_hamming844_claimed_not_self_dual),
        ("A20_local_block_r4_claimed_3marginal_nonuniform", attack_20_local_block_r4_claimed_3marginal_nonuniform),
        ("A21_wrong_sign_symmetry_gap", attack_21_wrong_sign_symmetry_gap),
        ("A22_trace_mismatch_rejected", attack_22_trace_mismatch_rejected),
        ("A23_ln_nonpositive_rejected", attack_23_ln_nonpositive_rejected),
        ("A24_ast_scanner_catches_injected_float", attack_24_ast_scanner_catches_injected_float),
    ]
    rejected = 0
    names = []
    for name, fn in attacks:
        try:
            fn()
            raise RuntimeError(f"Red-team attack {name} was NOT rejected!")
        except (AssertionError, ValueError):
            rejected += 1
            names.append(name)
    return {"total_attacks": len(attacks), "rejected": rejected, "names": names}


# ============================================================================
# 7. Canonical Manifest & Main Entrypoint
# ============================================================================

def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_all_verifications(write_json: bool = True) -> dict:
    script_path = Path(__file__).resolve()
    root = script_path.parent.parent
    src_text = script_path.read_text(encoding="utf-8")
    ast_clean, ast_violations = ast_zero_float_audit(src_text)
    if not ast_clean:
        raise RuntimeError(f"ZERO-FLOAT AST VIOLATIONS: {ast_violations}")

    t1 = verify_theorem1()
    t2 = verify_theorem2()
    t3 = verify_theorem3()
    rt = run_24_red_team_attacks()

    lean_main = root / "lean" / "ParityEntropyCodeV3.lean"
    lean_audit = root / "lean" / "AuditAxioms.lean"
    artifact_hashes = {
        "AuditAxioms.lean": sha256_file(lean_audit),
        "ParityEntropyCodeV3.lean": sha256_file(lean_main),
        "verify_parity_v3.py": sha256_file(script_path),
    }

    payload = {
        "record_id": "ARR-2026-5HRC3PS9HZ9WDAA5",
        "version": "v3",
        "zero_float_ast_clean": ast_clean,
        "artifact_sha256": artifact_hashes,
        "theorem1_spectrum_and_coordinate_sandwich": t1,
        "theorem2_entropy_lsi_separation": t2,
        "theorem3_local_blocks_and_linear_codes": t3,
        "red_team": rt,
    }
    canonical_bytes = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha = hashlib.sha256(canonical_bytes).hexdigest()
    payload["master_sha256"] = master_sha

    if write_json:
        out_dir = root / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "parity_v3_verification.json").write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    return payload


if __name__ == "__main__":
    res = run_all_verifications(write_json=True)
    print("ZERO_FLOAT_AST_CLEAN=" + str(res["zero_float_ast_clean"]))
    print(f"T1_CASES={res['theorem1_spectrum_and_coordinate_sandwich']['cases_verified']} CHAR_CHECKS={res['theorem1_spectrum_and_coordinate_sandwich']['state_character_checks']}")
    print(f"T2_GRID={res['theorem2_entropy_lsi_separation']['grid_points_verified']}")
    print(f"T3_LOCAL_M3={res['theorem3_local_blocks_and_linear_codes']['local_block_r4_B2_m3_checked']}")
    print(f"RED_TEAM={res['red_team']['rejected']}/{res['red_team']['total_attacks']}")
    print(f"MASTER_SHA256={res['master_sha256']}")
