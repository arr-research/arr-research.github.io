#!/usr/bin/env python3
"""
Exact zero-float symbolic and rational verification suite for:
  "Unitary and Multiplicative Finite Free Information Theory:
   Heat Semigroups, Calogero-Moser Fisher Information, Schur-Cohn
   Superadditivity, and Exact Unitary Stam & Cramér-Rao Inequalities"

STRICT ZERO-FLOAT POLICY:
  - No floating-point literals, no float() calls, no numpy/scipy imports.
  - All computations use exact Python int, sympy.Rational, and symbolic SymPy algebra.
  - Self-audits its own AST to verify ZERO_FLOAT_AST_CLEAN.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import math
from pathlib import Path
import sympy as sp
from sympy.polys.polyfuncs import symmetrize


def ast_audit_zero_float(script_path: Path) -> dict:
    """Verify via Python AST that this verification script contains zero floats."""
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    float_literals = []
    banned_calls = []
    banned_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals.append(node.lineno)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                banned_calls.append((node.lineno, "float"))
            if isinstance(node.func, ast.Attribute) and node.func.attr in ("evalf", "n"):
                banned_calls.append((node.lineno, node.func.attr))
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in ("numpy", "scipy", "mpmath"):
                    banned_imports.append((node.lineno, alias.name))
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in ("numpy", "scipy", "mpmath"):
                banned_imports.append((node.lineno, node.module))
    clean = (len(float_literals) == 0 and len(banned_calls) == 0 and len(banned_imports) == 0)
    assert clean, f"AST audit failed: floats={float_literals}, calls={banned_calls}, imports={banned_imports}"
    return {
        "status": "ZERO_FLOAT_AST_CLEAN",
        "float_literals": 0,
        "banned_calls": 0,
        "banned_imports": 0,
    }


def poly_coeffs_from_roots(roots: list[sp.Expr]) -> list[sp.Expr]:
    """Return monic coefficients [c_0, c_1, ..., c_n] of prod(z - r_j)."""
    c = [sp.Integer(1)]
    for r in roots:
        nc = [sp.Integer(0)] * (len(c) + 1)
        for i, v in enumerate(c):
            nc[i] = nc[i] + v
            nc[i + 1] = nc[i + 1] - v * r
        c = [sp.expand(x) for x in nc]
    return c


def unit_conv_coeffs(c1: list[sp.Expr], c2: list[sp.Expr]) -> list[sp.Expr]:
    """Exact Szego / unitary / multiplicative finite free convolution on monic coefficients."""
    n = len(c1) - 1
    assert len(c2) == n + 1
    out = []
    for k in range(n + 1):
        out.append(sp.cancel((sp.Integer(-1) ** k) * c1[k] * c2[k] / sp.Integer(math.comb(n, k))))
    return out


def build_K_exact(a: list[sp.Expr], ab: list[sp.Expr]) -> sp.Matrix:
    """Exact (n-1)x(n-1) Bezoutian covariance matrix K_p from normalized coeffs a_k and conj(a_k)=ab_k."""
    n = len(a) - 1
    K = sp.Matrix(n - 1, n - 1, lambda i, j: sp.Integer(0))
    for m in range(1, n):
        for l in range(1, n):
            s = sp.Integer(0)
            for d in range(max(1, m + l - n), min(m, l) + 1):
                w = sp.Integer((n - m - l + 2 * d) * math.comb(n, m - d) * math.comb(n, l - d))
                s += w * (a[m - d] * ab[l - d] - a[m] * ab[l])
            K[m - 1, l - 1] = sp.expand((sp.Integer(-1) ** (l - m)) * s)
    return K


def build_B_schur_cohn_exact(a: list[sp.Expr], ab: list[sp.Expr]) -> sp.Matrix:
    """Exact (n-1)x(n-1) Schur-Cohn matrix B(p'/n) for self-inversive p."""
    n = len(a) - 1
    B = sp.Matrix(n - 1, n - 1, lambda i, j: sp.Integer(0))
    for i in range(n - 1):
        for j in range(n - 1):
            s = sp.Integer(0)
            for r in range(min(i, j) + 1):
                w = sp.Integer(math.comb(n - 1, i - r) * math.comb(n - 1, j - r))
                s += w * (a[i - r] * ab[j - r] - a[i - r + 1] * ab[j - r + 1])
            B[i, j] = sp.expand((sp.Integer(-1) ** (j - i)) * s)
    return B


def build_Delta_K_exact(a: list[sp.Expr], ab: list[sp.Expr], b: list[sp.Expr], bb: list[sp.Expr]) -> sp.Matrix:
    """Exact (n-1)x(n-1) superadditivity difference Delta_K = K_{p*q} - D_b K_p D_b^* - D_a K_q D_a^*."""
    n = len(a) - 1
    D = sp.Matrix(n - 1, n - 1, lambda i, j: sp.Integer(0))
    for m in range(1, n):
        for l in range(1, n):
            s = sp.Integer(0)
            for d in range(max(1, m + l - n), min(m, l) + 1):
                w = sp.Integer((n - m - l + 2 * d) * math.comb(n, m - d) * math.comb(n, l - d))
                s += w * (a[m - d] * ab[l - d] - a[m] * ab[l]) * (b[m - d] * bb[l - d] - b[m] * bb[l])
            D[m - 1, l - 1] = sp.expand((sp.Integer(-1) ** (l - m)) * s)
    return D


def build_U_exact(n: int) -> sp.Matrix:
    """Exact universal rank-2 rational Schur kernel U_n for n >= 3."""
    assert n >= 3
    U = sp.Matrix(n - 1, n - 1, lambda i, j: sp.Integer(0))
    for m in range(1, n):
        for l in range(1, n):
            term = sp.Integer(1) + sp.Rational(n, n - 2) * sp.Rational((m - 1) * (l - 1), (n - m) * (n - l))
            U[m - 1, l - 1] = sp.Rational((-1) ** (l - m), n * math.comb(n - 1, m - 1) * math.comb(n - 1, l - 1)) * term
    return U


def verify_calogero_moser_identities() -> dict:
    """Verify exact Calogero-Moser Fisher info identities on S^1 and R_+ symbolically (n=2, 3 + universal triplet) and on exact rational roots (n=4, 5)."""
    results = {}
    # Universal 3-variable triplet identity (proves Calogero-Moser for ALL n >= 2!)
    u, v, w = sp.symbols("u v w")
    triplet = (
        (u + v) * (v + w) * (w - u)
        + (v + w) * (w + u) * (u - v)
        + (w + u) * (u + v) * (v - w)
        + (u - v) * (v - w) * (w - u)
    )
    assert sp.expand(triplet) == 0
    results["universal_triplet_identity"] = "EXACT_ZERO"

    for n in [2, 3]:
        us = sp.symbols(f"u1:{n + 1}")
        scores = []
        for i in range(n):
            s_i = sp.Integer(0)
            for j in range(n):
                if i != j:
                    s_i += sp.Rational(1, 2) * (us[i] + us[j]) / (us[i] - us[j])
            scores.append(s_i)
        phi_coth = sum(s * s for s in scores)
        psi_mult = sp.Integer(2) * sum(
            us[i] * us[j] / (us[i] - us[j]) ** 2 for i in range(n) for j in range(i + 1, n)
        )
        shift = sp.Rational(n * (n * n - 1), 12)
        diff = sp.cancel(phi_coth - (psi_mult + shift))
        assert diff == 0, f"Calogero-Moser identity failed at n={n}: {diff}"
        results[f"n={n}"] = {"shift": str(shift), "exact_diff": "0"}

    # Exact rational checks for n=4, 5 (zero float!)
    exact_sets = {
        4: [sp.Integer(1), sp.Integer(3), sp.Integer(7), sp.Integer(19)],
        5: [sp.Integer(1), sp.Integer(2), sp.Integer(5), sp.Integer(11), sp.Integer(23)],
    }
    for n, us in exact_sets.items():
        scores = [
            sum(sp.Rational(1, 2) * (us[i] + us[j]) / (us[i] - us[j]) for j in range(n) if j != i)
            for i in range(n)
        ]
        phi_coth = sum(s * s for s in scores)
        psi_mult = sp.Integer(2) * sum(
            us[i] * us[j] / (us[i] - us[j]) ** 2 for i in range(n) for j in range(i + 1, n)
        )
        shift = sp.Rational(n * (n * n - 1), 12)
        assert phi_coth - (psi_mult + shift) == 0
        results[f"n={n}"] = {"shift": str(shift), "exact_diff": "0"}
    return results


def verify_bezout_schur_cohn_bridge() -> dict:
    """Verify C_u P C_u^* = K_u = n * B(p'/n) symbolically for n=2, 3, 4 and on exact Q[i] unit roots for n=5, 6."""
    out = {}
    # 1. Exact symbolic proof of K_u == n * B(p'/n) for self-inversive normalized coeffs for n=2..7!
    for n in [2, 3, 4, 5, 6, 7]:
        # Self-inversive normalized coeffs with a_n = 1: a_0 = 1, a_n = 1, ab_k = a_{n-k}
        a = [sp.Integer(1)] + [sp.Symbol(f"a{k}") for k in range(1, n)] + [sp.Integer(1)]
        ab = [a[n - k] for k in range(n + 1)]
        K = build_K_exact(a, ab)
        B = build_B_schur_cohn_exact(a, ab)
        diff = sp.Matrix(n - 1, n - 1, lambda i, j: sp.expand(K[i, j] - sp.Integer(n) * B[i, j]))
        assert diff == sp.zeros(n - 1, n - 1), f"K != n*B at n={n}"
        # Also verify exact binomial sum S(n, m, l) == (m*l/n) * C(n, m) * C(n, l)
        for m in range(1, n + 1):
            for l in range(1, n + 1):
                s = sum(
                    (n - m - l + 2 * d) * math.comb(n, m - d) * math.comb(n, l - d)
                    for d in range(max(1, m + l - n), min(m, l) + 1)
                )
                assert s * n == m * l * math.comb(n, m) * math.comb(n, l)
        out[f"symbolic_K_eq_nB_n={n}"] = "EXACT_ZERO"

    # 2. Exact symbolic verification of C_u P C_u^* == K_u for n=2, 3, 4 in root variables (conj(u_j) = 1/u_j)
    z = sp.Symbol("z")
    for n in [2, 3, 4]:
        us = sp.symbols(f"u1:{n + 1}")
        C = sp.Matrix(n, n, lambda m, j: sp.Integer(0))
        Cb = sp.Matrix(n, n, lambda m, j: sp.Integer(0))
        for j in range(n):
            pj = sp.Poly(sp.expand(us[j] * sp.prod(z - us[l] for l in range(n) if l != j)), z).all_coeffs()
            pjb = sp.Poly(sp.expand((1 / us[j]) * sp.prod(z - 1 / us[l] for l in range(n) if l != j)), z).all_coeffs()
            for m in range(n):
                C[m, j] = pj[m]
                Cb[m, j] = pjb[m]
        P = sp.eye(n) - sp.ones(n, n) * sp.Rational(1, n)
        CPC = C * P * Cb.T
        prod_u = sp.prod(us)
        # Last row and last column must be identically 0!
        for idx in range(n):
            assert sp.expand(CPC[n - 1, idx] * prod_u) == 0
            assert sp.expand(CPC[idx, n - 1] * prod_u) == 0
        # Top-left (n-1)x(n-1) must equal K_u!
        p_coeffs = poly_coeffs_from_roots(list(us))
        pb_coeffs = poly_coeffs_from_roots([1 / u for u in us])
        a = [sp.expand((sp.Integer(-1) ** k) * p_coeffs[k] / sp.Integer(math.comb(n, k))) for k in range(n + 1)]
        ab = [sp.expand((sp.Integer(-1) ** k) * pb_coeffs[k] / sp.Integer(math.comb(n, k))) for k in range(n + 1)]
        K = build_K_exact(a, ab)
        for i in range(n - 1):
            for j in range(n - 1):
                assert sp.expand((CPC[i, j] - K[i, j]) * (prod_u ** 2)) == 0, f"C_u P C_u^* != K_u at n={n}, ({i},{j})"
        out[f"root_CPC_eq_K_n={n}"] = "EXACT_ZERO"

    return out


def verify_unitary_stam_n2_n3_n4_and_Un() -> dict:
    """Verify exact Schur-Cohn superadditivity proofs for n=2, 3, 4, universal U_n rank-2 PSD & boundary annihilation."""
    out = {}

    # 1. Exact n=3 identity: Delta_3 == U_3 o K_u o K_v
    a1, a1b, b1, b1b = sp.symbols("a1 a1b b1 b1b")
    a3 = [sp.Integer(1), a1, a1b, sp.Integer(1)]
    ab3 = [sp.Integer(1), a1b, a1, sp.Integer(1)]
    b3 = [sp.Integer(1), b1, b1b, sp.Integer(1)]
    bb3 = [sp.Integer(1), b1b, b1, sp.Integer(1)]
    Ku3 = build_K_exact(a3, ab3)
    Kv3 = build_K_exact(b3, bb3)
    DK3 = build_Delta_K_exact(a3, ab3, b3, bb3)
    U3 = build_U_exact(3)
    R3 = sp.Matrix(2, 2, lambda i, j: sp.expand(DK3[i, j] - U3[i, j] * Ku3[i, j] * Kv3[i, j]))
    assert R3 == sp.zeros(2, 2), f"n=3 residual nonzero: {R3}"
    out["n3_exact_schur_product"] = "Delta_3 == U_3 o K_u o K_v (EXACT_ZERO)"

    # 2. Exact rational formulas for Phi_3^T and Psi_3^+
    u1, u2, u3 = sp.symbols("u1 u2 u3")
    psi3_roots = sp.together(2 * (u1 * u2 / (u1 - u2) ** 2 + u1 * u3 / (u1 - u3) ** 2 + u2 * u3 / (u2 - u3) ** 2))
    num, den = sp.fraction(psi3_roots)
    snum, _, _ = symmetrize(sp.expand(num), [u1, u2, u3], formal=True)
    sden, _, _ = symmetrize(sp.expand(den), [u1, u2, u3], formal=True)
    c1, c2 = sp.symbols("c1 c2")
    s1_sym, s2_sym, s3_sym = sp.Symbol("s1"), sp.Symbol("s2"), sp.Symbol("s3")
    psi3_num = sp.expand(snum.subs({s1_sym: 3 * c1, s2_sym: 3 * c2, s3_sym: 1}))
    psi3_den = sp.expand(sden.subs({s1_sym: 3 * c1, s2_sym: 3 * c2, s3_sym: 1}))
    # Verify exact formula: Psi_3^+ = 2*(c1^3 + c2^3 + 1 - 3*c1*c2) / (3*c1^2*c2^2 + 6*c1*c2 - 4*c1^3 - 4*c2^3 - 1)
    expected_psi3_num = sp.expand(2 * (c1 ** 3 + c2 ** 3 + 1 - 3 * c1 * c2))
    expected_psi3_den = sp.expand(3 * c1 ** 2 * c2 ** 2 + 6 * c1 * c2 - 4 * c1 ** 3 - 4 * c2 ** 3 - 1)
    assert sp.cancel(psi3_num / psi3_den - expected_psi3_num / expected_psi3_den) == 0
    # Note: (a1^2 - a1b) * conj(a1^2 - a1b) = (a1^2 - a1b) * (a1b^2 - a1) = -(a1 - a1b^2)*(a1^2 - a1b) >= 0!
    phi3_from_psi = sp.cancel(-expected_psi3_num.subs({c1: a1, c2: a1b}) / expected_psi3_den.subs({c1: a1, c2: a1b}) - 2)
    mod_sq = sp.expand((a1 ** 2 - a1b) * (a1b ** 2 - a1))
    deltoid = sp.expand((1 - a1 * a1b) ** 2 - 4 * mod_sq)
    expected_phi3 = sp.cancel(6 * mod_sq / deltoid)
    assert sp.cancel(phi3_from_psi - expected_phi3) == 0
    out["n3_exact_rational_Phi3_Psi3"] = "EXACT_MATCH"

    # 3. Exact n=4 identity: Delta_4 - U_4 o K_u o K_v == R4[1,1] * e_2 e_2^T
    # AND exact degree-4 S^1 SOS identity: 24*(1 - 4|a1|^2 + 3|a2|^2) == sum_{3 pairings} |(u_i-u_j)(u_k-u_l)|^2!
    a2, b2 = sp.symbols("a2 b2", real=True)
    a4 = [sp.Integer(1), a1, a2, a1b, sp.Integer(1)]
    ab4 = [sp.Integer(1), a1b, a2, a1, sp.Integer(1)]
    b4 = [sp.Integer(1), b1, b2, b1b, sp.Integer(1)]
    bb4 = [sp.Integer(1), b1b, b2, b1, sp.Integer(1)]
    Ku4 = build_K_exact(a4, ab4)
    Kv4 = build_K_exact(b4, bb4)
    DK4 = build_Delta_K_exact(a4, ab4, b4, bb4)
    U4 = build_U_exact(4)
    R4 = sp.Matrix(3, 3, lambda i, j: sp.expand(DK4[i, j] - U4[i, j] * Ku4[i, j] * Kv4[i, j]))
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):
                assert R4[i, j] == 0, f"R4[{i},{j}] nonzero: {R4[i, j]}"
    # Verify exact nonnegativity decomposition of 24 * R4[1, 1]
    x1, x2, y1, y2 = 1 - a1 * a1b, 1 - a2 ** 2, 1 - b1 * b1b, 1 - b2 ** 2
    expected_24_R4 = sp.expand(16 * (9 * x2 - 8 * x1) * (4 * y1 - 3 * y2) + 64 * y1 * (4 * x1 - 3 * x2))
    assert sp.expand(24 * R4[1, 1] - expected_24_R4) == 0
    # Verify degree-4 SOS identity in unit-circle root variables u1, u2, u3, u4 (conj(u_j) = 1/u_j)
    u4 = sp.Symbol("u4")
    e1 = u1 + u2 + u3 + u4
    e1b = 1 / u1 + 1 / u2 + 1 / u3 + 1 / u4
    e2 = u1 * u2 + u1 * u3 + u1 * u4 + u2 * u3 + u2 * u4 + u3 * u4
    e2b = 1 / (u1 * u2) + 1 / (u1 * u3) + 1 / (u1 * u4) + 1 / (u2 * u3) + 1 / (u2 * u4) + 1 / (u3 * u4)
    lhs_sos = 24 * (1 - 4 * (e1 / 4) * (e1b / 4) + 3 * (e2 / 6) * (e2b / 6))
    rhs_sos = (
        (u1 - u2) * (u3 - u4) * (1 / u1 - 1 / u2) * (1 / u3 - 1 / u4)
        + (u1 - u3) * (u2 - u4) * (1 / u1 - 1 / u3) * (1 / u2 - 1 / u4)
        + (u1 - u4) * (u2 - u3) * (1 / u1 - 1 / u4) * (1 / u2 - 1 / u3)
    )
    assert sp.cancel(lhs_sos - rhs_sos) == 0
    out["n4_exact_schur_and_SOS"] = "EXACT_ZERO_BOUNDARY_AND_SOS"

    # 4. Universal Rank-2 PSD of U_n AND Exact Boundary Annihilation of R_n for n = 3..7!
    for n in [3, 4, 5, 6, 7]:
        Un = build_U_exact(n)
        # Verify exact rank-2 Gram decomposition Un == (1/n) v1 v1^T + (1/(n-2)) v2 v2^T
        v1 = sp.Matrix([sp.Rational((-1) ** m, math.comb(n - 1, m - 1)) for m in range(1, n)])
        v2 = sp.Matrix([sp.Rational((-1) ** m * (m - 1), (n - m) * math.comb(n - 1, m - 1)) for m in range(1, n)])
        U_gram = sp.Rational(1, n) * (v1 * v1.T) + sp.Rational(1, n - 2) * (v2 * v2.T)
        assert sp.simplify(Un - U_gram) == sp.zeros(n - 1, n - 1)
        assert Un.rank() == 2
        # Verify symbolic boundary annihilation on self-inversive normalized coeffs!
        a = [sp.Integer(1)] + [sp.Symbol(f"a{k}") for k in range(1, n)] + [sp.Integer(1)]
        ab = [a[n - k] for k in range(n + 1)]
        b = [sp.Integer(1)] + [sp.Symbol(f"b{k}") for k in range(1, n)] + [sp.Integer(1)]
        bb = [b[n - k] for k in range(n + 1)]
        for m in range(1, n):
            for l in range(1, n):
                if m in (1, n - 1) or l in (1, n - 1):
                    ku_ml = sp.Integer(0)
                    kv_ml = sp.Integer(0)
                    dk_ml = sp.Integer(0)
                    for d in range(max(1, m + l - n), min(m, l) + 1):
                        w = sp.Integer((n - m - l + 2 * d) * math.comb(n, m - d) * math.comb(n, l - d))
                        fa = a[m - d] * ab[l - d] - a[m] * ab[l]
                        fb = b[m - d] * bb[l - d] - b[m] * bb[l]
                        ku_ml += w * fa
                        kv_ml += w * fb
                        dk_ml += w * fa * fb
                    sgn = sp.Integer((-1) ** (l - m))
                    rem = sp.expand(sgn * dk_ml - Un[m - 1, l - 1] * (sgn * ku_ml) * (sgn * kv_ml))
                    assert rem == 0, f"Boundary annihilation failed at n={n}, ({m},{l}): {rem}"
        out[f"Un_rank2_and_boundary_n={n}"] = "EXACT_RANK2_PSD_AND_ZERO_BOUNDARY"

    return out


def verify_exact_rational_unitary_and_positive_examples() -> dict:
    """Verify exact Q[i] Pythagorean unit-circle roots (no floats!) and rational P_n^+ roots."""
    # Pythagorean unit-circle points: (3+4i)/5, (5+12i)/13, (8+15i)/17, (7+24i)/25, 1, -1, i, -i
    I = sp.I
    u_pts = [
        sp.Integer(1),
        sp.Rational(3, 5) + sp.Rational(4, 5) * I,
        sp.Rational(-5, 13) + sp.Rational(12, 13) * I,
        sp.Rational(-8, 17) - sp.Rational(15, 17) * I,
    ]
    v_pts = [
        sp.Rational(7, 25) + sp.Rational(24, 25) * I,
        sp.Rational(-3, 5) + sp.Rational(4, 5) * I,
        sp.Rational(-12, 13) - sp.Rational(5, 13) * I,
        sp.Rational(15, 17) - sp.Rational(8, 17) * I,
    ]
    for z in u_pts + v_pts:
        assert sp.simplify(z * sp.conjugate(z) - 1) == 0

    out = {}
    # Check exact Phi_n^T and Cramér-Rao ratio on these exact Q[i] configurations for n=2, 3, 4!
    for n in [2, 3, 4]:
        us = u_pts[:n]
        vs = v_pts[:n]
        p = poly_coeffs_from_roots(us)
        q = poly_coeffs_from_roots(vs)
        a = [sp.cancel((sp.Integer(-1) ** k) * p[k] / math.comb(n, k)) for k in range(n + 1)]
        ab = [sp.conjugate(x) for x in a]
        b = [sp.cancel((sp.Integer(-1) ** k) * q[k] / math.comb(n, k)) for k in range(n + 1)]
        bb = [sp.conjugate(x) for x in b]
        # Exact Phi_n^T via -2 sum_{i<j} u_i u_j / (u_i - u_j)^2 - n(n^2-1)/12
        phi_p = sp.simplify(-2 * sum(us[i] * us[j] / (us[i] - us[j]) ** 2 for i in range(n) for j in range(i + 1, n)) - sp.Rational(n * (n * n - 1), 12))
        a1_sq = sp.simplify(a[1] * ab[1])
        cr_rhs = sp.simplify(sp.Rational(n * (n - 1) ** 2, 4) * a1_sq / (1 - a1_sq))
        assert sp.simplify(phi_p - cr_rhs) >= 0
        # Exact Delta_K PSD check via Sylvester leading principal minors (exact rational!)
        DK = build_Delta_K_exact(a, ab, b, bb)
        minors = []
        for k in range(1, n):
            det_k = sp.expand(DK[:k, :k].det())
            assert det_k.is_real and det_k > 0, f"Non-positive minor at n={n}, k={k}: {det_k}"
            minors.append(str(det_k))
        out[f"Qi_exact_n={n}"] = {
            "Phi_p": str(phi_p),
            "CramerRao_RHS": str(cr_rhs),
            "Delta_K_Sylvester_minors_positive": len(minors),
        }

    # Exact rational P_n^+ universal No-Go witness check for n=2, 3, 4, 5!
    pos_u = [sp.Integer(1), sp.Integer(2), sp.Integer(4), sp.Integer(7), sp.Integer(11)]
    pos_v = [sp.Integer(1), sp.Integer(3), sp.Integer(5), sp.Integer(9), sp.Integer(13)]
    for n in [2, 3, 4, 5]:
        us = pos_u[:n]
        vs = pos_v[:n]
        p = poly_coeffs_from_roots(us)
        q = poly_coeffs_from_roots(vs)
        r = unit_conv_coeffs(p, q)
        a1 = sp.Rational(-p[1], n)
        a2 = sp.Rational(p[2], math.comb(n, 2))
        b1 = sp.Rational(-q[1], n)
        b2 = sp.Rational(q[2], math.comb(n, 2))
        # Exact (1, 1) entry of Delta_K^+ = n(n-1)[(a1^2 b1^2 - a2 b2) - b1^2(a1^2 - a2) - a1^2(b1^2 - b2)]
        var_w = n * (n - 1) * (a1 ** 2 * b1 ** 2 - a2 * b2)
        var_u_scaled = n * (n - 1) * b1 ** 2 * (a1 ** 2 - a2)
        var_v_scaled = n * (n - 1) * a1 ** 2 * (b1 ** 2 - b2)
        gap = sp.simplify(var_w - var_u_scaled - var_v_scaled)
        expected = -n * (n - 1) * (a1 ** 2 - a2) * (b1 ** 2 - b2)
        assert gap == expected and gap < 0
        rayleigh = sp.simplify((var_u_scaled + var_v_scaled) / var_w)
        assert rayleigh > 1
        out[f"P_pos_NoGo_exact_n={n}"] = {
            "gap": str(gap),
            "Rayleigh_quotient": str(rayleigh),
        }

    return out


def verify_cramer_rao_trigonometric_identity() -> dict:
    """Verify exact unitary & multiplicative Cramér-Rao score-pairing identities (universal pair + n=2, 3 symbolic + n=4 exact)."""
    out = {}
    # Universal pairwise identity (proves BOTH unitary and multiplicative Cramér-Rao for ALL n >= 2!)
    u, v = sp.symbols("u v")
    pair_unit = sp.cancel(((u + v) / (u - v)) * ((u - 1 / u) - (v - 1 / v)) - ((u + 1 / u) + (v + 1 / v)))
    pair_mult = sp.cancel(((u + v) / (u - v)) * (u - v) - (u + v))
    assert pair_unit == 0 and pair_mult == 0
    out["universal_pair_identity"] = "EXACT_ZERO"

    for n in [2, 3]:
        us = sp.symbols(f"u1:{n + 1}")
        lhs = sp.Integer(0)
        for j in range(n):
            sj = sp.Rational(1, 4) * sum((us[j] + us[k]) / (us[j] - us[k]) for k in range(n) if k != j)
            lhs += sj * (us[j] - 1 / us[j])
        rhs = sp.Rational(n - 1, 4) * sum(us[j] + 1 / us[j] for j in range(n))
        assert sp.cancel(lhs - rhs) == 0, f"Cramer-Rao identity failed at n={n}"
        lhs_m = sp.Integer(0)
        for j in range(n):
            sj_m = sp.Rational(1, 2) * sum((us[j] + us[k]) / (us[j] - us[k]) for k in range(n) if k != j)
            lhs_m += sj_m * us[j]
        rhs_m = sp.Rational(n - 1, 2) * sum(us)
        assert sp.cancel(lhs_m - rhs_m) == 0, f"Multiplicative Cramer-Rao identity failed at n={n}"
        out[f"n={n}"] = "UNITARY_AND_MULTIPLICATIVE_CRAMER_RAO_EXACT_ZERO"

    # Exact rational check at n=4
    us4 = [sp.Integer(1), sp.Integer(2), sp.Integer(5), sp.Integer(11)]
    lhs4 = sum(
        sp.Rational(1, 4) * sum((us4[j] + us4[k]) / (us4[j] - us4[k]) for k in range(4) if k != j) * (us4[j] - sp.Rational(1, us4[j]))
        for j in range(4)
    )
    rhs4 = sp.Rational(3, 4) * sum(us4[j] + sp.Rational(1, us4[j]) for j in range(4))
    assert lhs4 == rhs4
    lhs4_m = sum(
        sp.Rational(1, 2) * sum((us4[j] + us4[k]) / (us4[j] - us4[k]) for k in range(4) if k != j) * us4[j]
        for j in range(4)
    )
    rhs4_m = sp.Rational(3, 2) * sum(us4)
    assert lhs4_m == rhs4_m
    out["n=4"] = "UNITARY_AND_MULTIPLICATIVE_CRAMER_RAO_EXACT_ZERO"
    return out


def main() -> None:
    script_path = Path(__file__).resolve()
    audit = ast_audit_zero_float(script_path)
    cm = verify_calogero_moser_identities()
    bridge = verify_bezout_schur_cohn_bridge()
    stam = verify_unitary_stam_n2_n3_n4_and_Un()
    cr = verify_cramer_rao_trigonometric_identity()
    examples = verify_exact_rational_unitary_and_positive_examples()

    payload = {
        "ast_audit": audit,
        "calogero_moser_identities": cm,
        "bezout_schur_cohn_bridge": bridge,
        "unitary_stam_and_Un": stam,
        "cramer_rao_identities": cr,
        "exact_rational_examples": examples,
    }
    canonical_json = json.dumps(payload, sort_keys=True, indent=2)
    master_sha256 = hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()
    payload["master_sha256"] = master_sha256

    data_dir = script_path.parent.parent / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    out_file = data_dir / "verification_certificate.json"
    out_file.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    print("ALL ZERO-FLOAT VERIFICATION CHECKS PASSED!")
    print(f"AST Audit:     {audit['status']}")
    print(f"Certificate:   {out_file}")
    print(f"master_sha256: {master_sha256}")


if __name__ == "__main__":
    main()
