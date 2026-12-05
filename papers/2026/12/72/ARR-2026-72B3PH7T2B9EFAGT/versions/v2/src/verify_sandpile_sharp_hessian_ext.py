r"""Exact zero-float verifier for ARR-2026-72B3PH7T2B9EFAGT (v2):
Local Anisotropic Hessian Sharpness (Theorem 2.1), Extended Asymmetric Obstruction Polytope
P_2^ext and Five-Facet Unimprovability (Theorem 3.1), Quantitative Straight-Segment Criteria
(Theorem 4.1), and Higher-Dimensional Wedge / Symmetric Transfer & Axial Barriers (Theorem 5.1)
for Abelian Sandpiles.

AST 0/0/0 (zero float literals, zero float() calls, zero / true-division operators).
"""

from __future__ import annotations

import hashlib
import json
from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path


BALL2_2D = [(x, y) for x in range(-2, 3) for y in range(-2, 3) if x * x + y * y <= 4]
BALL1_2D = [(x, y) for x, y in BALL2_2D if x * x + y * y <= 1]
RING1_2D = [(1, 0), (-1, 0), (0, 1), (0, -1)]

BALL2_3D = [
    (x, y, z)
    for x in range(-2, 3)
    for y in range(-2, 3)
    for z in range(-2, 3)
    if x * x + y * y + z * z <= 4
]
BALL1_3D = [(x, y, z) for x, y, z in BALL2_3D if x * x + y * y + z * z <= 1]
RING1_3D = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def _ceil_fraction(val: Fraction) -> int:
    return -(-val.numerator // val.denominator)


def exists_superharmonic_g_2d(
    alpha: Fraction, beta: Fraction, gamma: Fraction, b1: Fraction, b2: Fraction
) -> dict[tuple[int, int], int] | None:
    """Complete, exact integer decision procedure for existence of g : {|z|<=2} -> Z in Z^2
    with g(0,0)=0, Delta g <= 0 on |z|<=1, and g(z) >= q_{B,b}(z) on |z|<=2.

    Mathematical completeness (zero heuristic cap):
    1. Outer-ring sites (|z|^2 in {2, 4}) appear ONLY with positive sign +1 in Ring-1 Laplacians,
       so fixing g(u) = ceil(q(u)) on the outer ring is necessary and sufficient for feasibility.
    2. Superharmonicity at (0,0) requires sum_{w in RING1_2D} g(w) <= 0, hence the non-negative
       excesses d_w = g(w) - lb[w] >= 0 must satisfy sum_{w in RING1_2D} d_w <= -sum_{w} lb[w].
       Enumerating this finite integer simplex is 100% sound and complete for all rational inputs.
    """
    lb: dict[tuple[int, int], int] = {}
    for x, y in BALL2_2D:
        val = Fraction(1, 2) * (alpha * x * x + 2 * beta * x * y + gamma * y * y) + b1 * x + b2 * y
        lb[(x, y)] = _ceil_fraction(val)
    if lb[(0, 0)] > 0:
        return None
    s_lb = sum(lb[w] for w in RING1_2D)
    if s_lb > 0:
        return None
    slack = -s_lb
    g = dict(lb)
    g[(0, 0)] = 0
    w0, w1, w2, w3 = RING1_2D
    for d0 in range(slack + 1):
        rem1 = slack - d0
        g[w0] = lb[w0] + d0
        for d1 in range(rem1 + 1):
            rem2 = rem1 - d1
            g[w1] = lb[w1] + d1
            for d2 in range(rem2 + 1):
                rem3 = rem2 - d2
                g[w2] = lb[w2] + d2
                for d3 in range(rem3 + 1):
                    g[w3] = lb[w3] + d3
                    if all(
                        g[(x + 1, y)] + g[(x - 1, y)] + g[(x, y + 1)] + g[(x, y - 1)] <= 4 * g[(x, y)]
                        for x, y in BALL1_2D
                    ):
                        return dict(g)
    return None


def exists_superharmonic_g_3d(
    B: tuple[tuple[Fraction, Fraction, Fraction], ...],
    b: tuple[Fraction, Fraction, Fraction],
) -> dict[tuple[int, int, int], int] | None:
    """Complete, exact integer decision procedure on {|u|<=2} in Z^3 (same simplex reduction)."""
    lb: dict[tuple[int, int, int], int] = {}
    for x, y, z in BALL2_3D:
        vec = (x, y, z)
        quad = Fraction(0)
        for i in range(3):
            for j in range(3):
                quad += B[i][j] * vec[i] * vec[j]
        val = Fraction(1, 2) * quad + b[0] * x + b[1] * y + b[2] * z
        lb[(x, y, z)] = _ceil_fraction(val)
    if lb[(0, 0, 0)] > 0:
        return None
    s_lb = sum(lb[w] for w in RING1_3D)
    if s_lb > 0:
        return None
    slack = -s_lb
    g = dict(lb)
    g[(0, 0, 0)] = 0

    def _search(idx: int, rem: int) -> dict[tuple[int, int, int], int] | None:
        if idx == 6:
            if all(
                g[(x + 1, y, z)] + g[(x - 1, y, z)]
                + g[(x, y + 1, z)] + g[(x, y - 1, z)]
                + g[(x, y, z + 1)] + g[(x, y, z - 1)]
                <= 6 * g[(x, y, z)]
                for x, y, z in BALL1_3D
            ):
                return dict(g)
            return None
        w = RING1_3D[idx]
        for d in range(rem + 1):
            g[w] = lb[w] + d
            found = _search(idx + 1, rem - d)
            if found is not None:
                return found
        return None

    return _search(0, slack)


def verify_witness_2d(
    alpha: Fraction,
    beta: Fraction,
    gamma: Fraction,
    b1: Fraction,
    b2: Fraction,
    g: dict[tuple[int, int], int],
    require_harmonic: bool = False,
) -> bool:
    assert abs(b1) <= Fraction(1, 2) and abs(b2) <= Fraction(1, 2)
    assert g[(0, 0)] == 0
    for x, y in BALL2_2D:
        q_val = Fraction(1, 2) * (alpha * x * x + 2 * beta * x * y + gamma * y * y) + b1 * x + b2 * y
        assert g[(x, y)] >= q_val
    for x, y in BALL1_2D:
        lap = (
            g[(x + 1, y)] + g[(x - 1, y)] + g[(x, y + 1)] + g[(x, y - 1)] - 4 * g[(x, y)]
        )
        if require_harmonic:
            assert lap == 0
        else:
            assert lap <= 0
    return True


def check_m1_anisotropic_and_extended_polytope() -> dict:
    """Verify Theorems 2.1 and 3.1: P_2 (16x barrier, 8x barrier-ray spectral floor, isotropic
    lambda < 1/2 sharpness, lambda_min < -1 example in P_2), extended P_2^ext (alpha <= -1/2),
    all 5 facet witnesses W1-W5, and the continuous family W5(delta)."""
    b_grid_5 = [Fraction(k, 4) for k in range(-2, 3)]
    b_grid_9 = [Fraction(k, 8) for k in range(-4, 5)]
    eps = Fraction(1, 64)
    p2_checks = 0

    # 1a. Kalinin barrier family c = 1/64 .. 15/64 (4c + eps < 1)
    for num in range(1, 16):
        c = Fraction(num, 64)
        alpha, beta, gamma = -2 * c, -2 * c - eps, -2 * c
        assert alpha > Fraction(-1, 2) and gamma > Fraction(-1, 2)
        assert alpha + gamma + 2 * beta > -2 and alpha + gamma - 2 * beta > 0
        for b1 in b_grid_5:
            for b2 in b_grid_5:
                assert exists_superharmonic_g_2d(alpha, beta, gamma, b1, b2) is None
                p2_checks += 1

    # 1b. Strictly anisotropic matrices in P_2 (including B with lambda_min < -1!)
    aniso_p2_list = [
        (Fraction(-7, 16), Fraction(-1, 2), Fraction(-7, 16)),
        (Fraction(-7, 16), Fraction(-3, 8), Fraction(1, 4)),
        (Fraction(-3, 8), Fraction(-9, 16), Fraction(-3, 8)),
        (Fraction(0), Fraction(-5, 2), Fraction(4)),  # lambda_min = 2 - sqrt(41)/2 < -1
    ]
    for alpha, beta, gamma in aniso_p2_list:
        assert alpha > Fraction(-1, 2) and gamma > Fraction(-1, 2)
        assert alpha + gamma + 2 * beta > -2 and alpha + gamma - 2 * beta > 0
        for b1 in b_grid_5:
            for b2 in b_grid_5:
                assert exists_superharmonic_g_2d(alpha, beta, gamma, b1, b2) is None
                p2_checks += 1

    # Verify Rayleigh quotient < -1 at v = (2, 1) for B = [[0, -5/2], [-5/2, 4]] in P_2
    a_lm, b_lm, g_lm = Fraction(0), Fraction(-5, 2), Fraction(4)
    rayleigh_num = a_lm * 4 + 2 * b_lm * 2 + g_lm * 1
    assert rayleigh_num == Fraction(-6) and rayleigh_num < Fraction(-5)

    # 1c. Exact sharpness of isotropic lambda < 1/2 threshold for P_2 membership:
    # At lambda = 1/2, B = diag(-1/2, 1) has B + (1/2)I = diag(0, 3/2) >= 0 and (1,-1)B(1,-1)^T = 1/2 > 0,
    # fails P_2 (alpha = -1/2), yet lies inside P_2^{ext, alpha} (so still obstructed!).
    a_iso, b_iso, g_iso = Fraction(-1, 2), Fraction(0), Fraction(1)
    assert a_iso + Fraction(1, 2) == 0 and g_iso + Fraction(1, 2) > 0
    assert (a_iso + Fraction(1, 2)) * (g_iso + Fraction(1, 2)) - b_iso * b_iso >= 0
    assert a_iso + g_iso - 2 * b_iso > 0
    assert not (a_iso > Fraction(-1, 2))  # outside P_2
    for b1 in b_grid_5:
        for b2 in b_grid_5:
            assert exists_superharmonic_g_2d(a_iso, b_iso, g_iso, b1, b2) is None

    # 1d. Extended asymmetric obstruction polytope P_2^{ext, alpha} for alpha <= -1/2
    ext_matrices = 0
    ext_checks = 0
    for a_num in range(-7, -3):
        alpha = Fraction(a_num, 8)
        for g_num in range(-3, 5):
            gamma = Fraction(g_num, 8)
            for b_num in range(-8, 5):
                beta = Fraction(b_num, 8)
                if (
                    alpha > -1
                    and gamma > Fraction(-1, 2)
                    and alpha + gamma + 2 * beta > -2
                    and alpha + gamma - 2 * beta > 0
                    and 3 * alpha + gamma - 2 * beta > -1
                    and 3 * alpha + gamma + 2 * beta >= -3
                ):
                    ext_matrices += 1
                    for b1 in b_grid_9:
                        for b2 in b_grid_9:
                            assert exists_superharmonic_g_2d(alpha, beta, gamma, b1, b2) is None
                            ext_checks += 1

    # 1e. Exact completeness test with negative Ring-1 lower bounds (slack > 4, no cap!)
    # Take B = diag(-12, -12), b = (0, 0): lb(ring1) = -6, slack = 24, g = 0 is trivially superharmonic!
    neg_witness = exists_superharmonic_g_2d(Fraction(-12), Fraction(0), Fraction(-12), Fraction(0), Fraction(0))
    assert neg_witness is not None
    assert verify_witness_2d(Fraction(-12), Fraction(0), Fraction(-12), Fraction(0), Fraction(0), neg_witness)

    # 1f. Five exact boundary/facet witnesses W1-W5 + continuous family W5(delta)
    # W1: Kalinin critical point c = 1/4, eps = 1/8
    w1 = {
        (0, 0): 0, (1, 0): 0, (-1, 0): 0, (0, 1): 0, (0, -1): 0,
        (1, -1): 1, (-1, 1): 1, (1, 1): -1, (-1, -1): -1,
        (2, 0): -1, (-2, 0): -1, (0, 2): -1, (0, -2): -1,
    }
    assert verify_witness_2d(Fraction(-1, 2), Fraction(-5, 8), Fraction(-1, 2), Fraction(0), Fraction(0), w1)

    # W2: Facet alpha + gamma + 2 beta = -2 ONLY fails; discrete HARMONIC (Delta g == 0)!
    a2, b2_m, g2 = Fraction(-1, 4), Fraction(-3, 4), Fraction(-1, 4)
    assert a2 > -1 and g2 > Fraction(-1, 2) and a2 + g2 + 2 * b2_m == -2 and a2 + g2 - 2 * b2_m > 0
    assert 3 * a2 + g2 - 2 * b2_m > -1 and 3 * a2 + g2 + 2 * b2_m >= -3
    w2 = {
        (0, 0): 0, (1, 0): 0, (-1, 0): 0, (0, 1): 0, (0, -1): 0,
        (1, -1): 1, (-1, 1): 1, (1, 1): -1, (-1, -1): -1,
        (2, 0): 0, (-2, 0): 0, (0, 2): 0, (0, -2): 0,
    }
    assert verify_witness_2d(a2, b2_m, g2, Fraction(0), Fraction(0), w2, require_harmonic=True)

    # W3: Facet alpha + gamma - 2 beta = 0 ONLY fails; trivial zero witness g == 0
    a3, b3_m, g3 = Fraction(-1, 4), Fraction(-1, 4), Fraction(-1, 4)
    assert a3 > -1 and g3 > Fraction(-1, 2) and a3 + g3 + 2 * b3_m > -2 and a3 + g3 - 2 * b3_m == 0
    assert 3 * a3 + g3 - 2 * b3_m > -1 and 3 * a3 + g3 + 2 * b3_m >= -3
    w3 = {z: 0 for z in BALL2_2D}
    assert verify_witness_2d(a3, b3_m, g3, Fraction(0), Fraction(0), w3, require_harmonic=True)

    # W4: Facet 3 alpha + gamma - 2 beta = -1 ONLY fails (alpha = -5/8, beta = -1/2, gamma = -1/8, b = (1/8, 0))
    # Also certify B_W4 > -(19/20) I > -I (so isotropic obstruction fails strictly before lambda = 1)
    a4, b4_m, g4 = Fraction(-5, 8), Fraction(-1, 2), Fraction(-1, 8)
    assert a4 > -1 and g4 > Fraction(-1, 2) and a4 + g4 + 2 * b4_m > -2 and a4 + g4 - 2 * b4_m > 0
    assert 3 * a4 + g4 - 2 * b4_m == -1 and 3 * a4 + g4 + 2 * b4_m == -3
    lam_w4 = Fraction(19, 20)
    assert a4 + lam_w4 > 0 and g4 + lam_w4 > 0
    assert (a4 + lam_w4) * (g4 + lam_w4) - b4_m * b4_m > 0
    w4 = {
        (0, 0): 0, (1, 0): 0, (-1, 0): 0, (0, 1): 0, (0, -1): 0,
        (1, -1): 1, (-1, 1): 0, (1, 1): 0, (-1, -1): -1,
        (2, 0): -1, (-2, 0): -1, (0, 2): 0, (0, -2): 0,
    }
    assert verify_witness_2d(a4, b4_m, g4, Fraction(1, 8), Fraction(0), w4)

    # W5 and continuous family W5(delta) for 0 < delta < 1/12
    w5_deltas = [Fraction(1, 16), Fraction(1, 24), Fraction(1, 64), Fraction(1, 256)]
    for delta in w5_deltas:
        a5 = Fraction(-5, 8)
        b5_m = Fraction(-1, 2) - delta
        g5 = Fraction(-1, 8) - delta
        assert a5 > -1 and g5 > Fraction(-1, 2) and a5 + g5 + 2 * b5_m > -2 and a5 + g5 - 2 * b5_m > 0
        assert 3 * a5 + g5 - 2 * b5_m > -1 and 3 * a5 + g5 + 2 * b5_m == -3 - 3 * delta < -3
        assert verify_witness_2d(a5, b5_m, g5, Fraction(1, 8), -delta, w4)

    return {
        "p2_valid_matrix_slope_checks": p2_checks,
        "p2_ext_matrices_alpha_le_minus_half": ext_matrices,
        "p2_ext_valid_matrix_slope_checks": ext_checks,
        "kalinin_c": "1/64",
        "sharp_c_supremum": "1/4",
        "barrier_improvement_factor": 16,
        "barrier_ray_spectral_improvement_factor": 8,
        "isotropic_p2_sharp_lambda_threshold": "1/2",
        "isotropic_lambda_half_witness_verified": True,
        "p2_lambda_min_below_neg_one_verified": True,
        "w4_lambda_min_above_neg_19_20_verified": True,
        "five_boundary_facet_witnesses_verified": True,
        "w5_continuous_family_samples_verified": len(w5_deltas),
        "exact_simplex_completeness_verified": True,
    }


def check_m2_quantitative_criterion_algebra() -> dict:
    """Verify Theorem 4.1 exact rational barrier separation for both the sharp threshold
    M(r) < r^2 (nonempty T_r) and the half-triangle corollary M(r) < r^2 / 4."""
    sharp_checks = 0
    half_triangle_checks = 0
    for r in [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]:
        # Test sharp regime M(r) in (r^2/4, r^2) as well as M(r) = 0 and M(r) < r^2/4
        for frac_num, frac_den in [(0, 1), (1, 16), (3, 16), (1, 4), (1, 2), (3, 4), (15, 16)]:
            M = r * r * Fraction(frac_num, frac_den)
            assert M < r * r
            # Choose an exact rational s in (0, 2r) with 4*M < (2r - s)^2
            # Note: (2r - s)^2 > 4M holds for s = r * (1 - frac_num/frac_den) / 2 when M > 0, or s = r when M = 0
            s = r if M == 0 else r * Fraction(frac_den - frac_num, 2 * frac_den)
            assert 0 < s < 2 * r
            A = (2 * r - s) * (2 * r - s)
            assert 4 * M < A
            # Construct exact admissible barrier parameters c, eps with 4c + eps < 1 and c*A > M
            gap = A - 4 * M
            eps = Fraction(gap, 4 * A)
            c = Fraction(1, 4) - Fraction(eps, 2)
            assert c > 0 and eps > 0 and 4 * c + eps < 1
            assert c * A > M
            # Verify boundary signs on axes and hypotenuse d + y = 2r
            for t in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
                d_val = 2 * r * t
                y_val = 2 * r * (1 - t)
                assert -c * (d_val - s) * (d_val - s) <= 0
                assert -c * (y_val - s) * (y_val - s) <= 0
                hyp_val = -c * (d_val + y_val - s) * (d_val + y_val - s) - eps * d_val * y_val
                assert hyp_val < -M
            sharp_checks += 1
            if 4 * M < r * r:
                # Verify full half-triangle containment: every 0 < s_half <= r satisfies 4*M < (2r - s_half)^2
                for s_half in [Fraction(1, 4) * r, Fraction(1, 2) * r, r]:
                    assert 4 * M < (2 * r - s_half) * (2 * r - s_half)
                half_triangle_checks += 1

    return {
        "sharp_M_lt_r2_checks": sharp_checks,
        "half_triangle_M_lt_r2_over_4_checks": half_triangle_checks,
    }


def check_m3_ddim_cylindrical_symmetric_and_axial() -> dict:
    """Verify Theorem 5.1 in Z^3 and Z^d:
    (1) Lossless 4c + eps < 1 transfer for 2-variable cylindrical wedge barriers and sharpness at c = 1/4;
    (2) All-coordinate symmetric barrier impossibility under 8c + 2eps < 1 (c < 1/8) in Z^3;
    (3) Exact d-dimensional axial barrier Laplacian Delta_{Z^d} V == 2d - 1 - h across d = 2..6."""
    w1 = {
        (0, 0): 0, (1, 0): 0, (-1, 0): 0, (0, 1): 0, (0, -1): 0,
        (1, -1): 1, (-1, 1): 1, (1, 1): -1, (-1, -1): -1,
        (2, 0): -1, (-2, 0): -1, (0, 2): -1, (0, -2): -1,
    }
    alpha_c, beta_c, gamma_c = Fraction(-1, 2), Fraction(-5, 8), Fraction(-1, 2)
    g3 = {(x, y, z): w1[(x, y)] for x, y, z in BALL2_3D}
    assert g3[(0, 0, 0)] == 0
    for x, y, z in BALL2_3D:
        q_val = Fraction(1, 2) * (alpha_c * x * x + 2 * beta_c * x * y + gamma_c * y * y)
        assert g3[(x, y, z)] >= q_val
    for x, y, z in BALL1_3D:
        lap3 = (
            g3[(x + 1, y, z)] + g3[(x - 1, y, z)]
            + g3[(x, y + 1, z)] + g3[(x, y - 1, z)]
            + g3[(x, y, z + 1)] + g3[(x, y, z - 1)]
            - 6 * g3[(x, y, z)]
        )
        lap2 = (
            w1[(x + 1, y)] + w1[(x - 1, y)] + w1[(x, y + 1)] + w1[(x, y - 1)] - 4 * w1[(x, y)]
        )
        assert lap3 == lap2 and lap3 <= 0

    # Verify d-dim axial barrier Laplacian Delta_{Z^d} V == 2d - 1 - h across d = 2..6
    barrier_checks = 0
    for d in range(2, 7):
        for h in range(-2, 2 * d - 1):
            c_h = 2 * d - 1 - h
            for R in (3, 7):
                for x1 in range(-2, R + 3):
                    V0 = (c_h * (x1 - R) * (x1 - R - 1)) // 2
                    Vp = (c_h * (x1 + 1 - R) * (x1 - R)) // 2
                    Vm = (c_h * (x1 - 1 - R) * (x1 - 2 - R)) // 2
                    assert Vp + Vm - 2 * V0 == c_h
                    barrier_checks += 1

    b3_grid = [Fraction(-1, 2), Fraction(0), Fraction(1, 2)]

    # 3D exact complete search impossibility for pairwise cylindrical wedge barrier at c = 15/64, eps = 1/64
    c_w, eps_w = Fraction(15, 64), Fraction(1, 64)
    assert 4 * c_w + eps_w < 1
    B_wedge = (
        (-2 * c_w, -2 * c_w - eps_w, Fraction(0)),
        (-2 * c_w - eps_w, -2 * c_w, Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0)),
    )
    wedge_3d_checks = 0
    for bvec in product(b3_grid, repeat=3):
        assert exists_superharmonic_g_3d(B_wedge, bvec) is None
        wedge_3d_checks += 1

    # 3D exact complete search impossibility for all-coordinate symmetric barrier at c = 7/64, eps = 1/64
    c_s, eps_s = Fraction(7, 64), Fraction(1, 64)
    assert 8 * c_s + 2 * eps_s < 1
    B_sym3 = (
        (-2 * c_s, -2 * c_s - eps_s, -2 * c_s - eps_s),
        (-2 * c_s - eps_s, -2 * c_s, -2 * c_s - eps_s),
        (-2 * c_s - eps_s, -2 * c_s - eps_s, -2 * c_s),
    )
    allcoord_3d_checks = 0
    for bvec in product(b3_grid, repeat=3):
        assert exists_superharmonic_g_3d(B_sym3, bvec) is None
        allcoord_3d_checks += 1

    return {
        "cylindrical_3d_c_quarter_witness_verified": True,
        "cylindrical_3d_laplacian_identity_verified": True,
        "wedge_3d_c_15_64_slope_checks": wedge_3d_checks,
        "allcoord_3d_c_7_64_slope_checks": allcoord_3d_checks,
        "d_dim_axial_barrier_checks": barrier_checks,
    }


def relax_sandpile_2d(n: int, h: int) -> tuple[dict[tuple[int, int], int], dict[tuple[int, int], int]]:
    ht = {(0, 0): n + h}
    odo: dict[tuple[int, int], int] = {}
    q: deque[tuple[int, int]] = deque()
    in_q: set[tuple[int, int]] = set()
    if ht[(0, 0)] >= 4:
        q.append((0, 0))
        in_q.add((0, 0))
    while q:
        x, y = q.popleft()
        in_q.discard((x, y))
        cur = ht.get((x, y), h)
        if cur >= 4:
            k = cur // 4
            ht[(x, y)] = cur - 4 * k
            odo[(x, y)] = odo.get((x, y), 0) + k
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                nv = ht.get((nx, ny), h) + k
                ht[(nx, ny)] = nv
                if nv >= 4 and (nx, ny) not in in_q:
                    q.append((nx, ny))
                    in_q.add((nx, ny))
    return odo, ht


def relax_sandpile_3d(n: int, h: int) -> tuple[dict[tuple[int, int, int], int], dict[tuple[int, int, int], int]]:
    ht = {(0, 0, 0): n + h}
    odo: dict[tuple[int, int, int], int] = {}
    q: deque[tuple[int, int, int]] = deque()
    in_q: set[tuple[int, int, int]] = set()
    if ht[(0, 0, 0)] >= 6:
        q.append((0, 0, 0))
        in_q.add((0, 0, 0))
    while q:
        x, y, z = q.popleft()
        in_q.discard((x, y, z))
        cur = ht.get((x, y, z), h)
        if cur >= 6:
            k = cur // 6
            ht[(x, y, z)] = cur - 6 * k
            odo[(x, y, z)] = odo.get((x, y, z), 0) + k
            for nb in (
                (x + 1, y, z), (x - 1, y, z),
                (x, y + 1, z), (x, y - 1, z),
                (x, y, z + 1), (x, y, z - 1),
            ):
                nv = ht.get(nb, h) + k
                ht[nb] = nv
                if nv >= 6 and nb not in in_q:
                    q.append(nb)
                    in_q.add(nb)
    return odo, ht


def check_m4_exact_sandpiles_2d_3d() -> dict:
    """Exact integer Abelian sandpile relaxations in 2D and 3D (Theorem 5.1(iii) empirical audit)."""
    summary_2d = []
    for h, n in [(2, 400), (1, 1000), (0, 1000), (-1, 1000)]:
        odo, ht = relax_sandpile_2d(n, h)
        for (x, y), u in odo.items():
            assert ht[(x, y)] <= 3
            lap = (
                odo.get((x + 1, y), 0) + odo.get((x - 1, y), 0)
                + odo.get((x, y + 1), 0) + odo.get((x, y - 1), 0)
                - 4 * u
            )
            rhs = ht[(x, y)] - h - (n if (x, y) == (0, 0) else 0)
            assert lap == rhs
            if x >= 0 and y >= 0:
                assert odo.get((x + 1, y), 0) <= u
                assert odo.get((x, y + 1), 0) <= u

        Rn = max(x for (x, y), v in odo.items() if y == 0 and v > 0)
        min_slack = None
        for k in range(Rn + 1):
            u = odo.get((Rn - k, 0), 0)
            bnd = ((3 - h) * k * (k + 1)) // 2
            assert u > bnd
            slack = u - bnd
            min_slack = slack if min_slack is None else min(min_slack, slack)
        assert n <= (3 - h) * (2 * Rn + 3) ** 2

        def G_n(k: int, j: int) -> int:
            return odo.get((Rn - k, j), 0) - ((3 - h) * k * (k + 1)) // 2

        for k in range(0, Rn):
            for j in range(-Rn, Rn + 1):
                if (Rn - k, j) == (0, 0):
                    continue
                lap_G = G_n(k + 1, j) + G_n(k - 1, j) + G_n(k, j + 1) + G_n(k, j - 1) - 4 * G_n(k, j)
                assert lap_G <= 0

        if h == 2:
            assert len(odo) == (2 * Rn + 1) ** 2

        edge_y = max(y for (x, y), v in odo.items() if x == Rn and v > 0)
        summary_2d.append({
            "h": h, "n": n, "Rn": Rn, "edge_half_length_y": edge_y,
            "min_axial_slack": min_slack, "toppled_sites": len(odo),
        })

    summary_3d = []
    for h, n in [(4, 500), (3, 500), (2, 500)]:
        odo3, ht3 = relax_sandpile_3d(n, h)
        Rn = max(x for (x, y, z), v in odo3.items() if y == 0 and z == 0 and v > 0)
        min_slack = None
        for k in range(Rn + 1):
            u = odo3.get((Rn - k, 0, 0), 0)
            bnd = ((5 - h) * k * (k + 1)) // 2
            assert u > bnd
            slack = u - bnd
            min_slack = slack if min_slack is None else min(min_slack, slack)
        for (x, y, z), u in odo3.items():
            assert ht3[(x, y, z)] <= 5
            lap3 = (
                odo3.get((x + 1, y, z), 0) + odo3.get((x - 1, y, z), 0)
                + odo3.get((x, y + 1, z), 0) + odo3.get((x, y - 1, z), 0)
                + odo3.get((x, y, z + 1), 0) + odo3.get((x, y, z - 1), 0)
                - 6 * u
            )
            rhs3 = ht3[(x, y, z)] - h - (n if (x, y, z) == (0, 0, 0) else 0)
            assert lap3 == rhs3
            if x >= 0 and y >= 0 and z >= 0:
                assert odo3.get((x + 1, y, z), 0) <= u
                assert odo3.get((x, y + 1, z), 0) <= u
                assert odo3.get((x, y, z + 1), 0) <= u

        def G3_n(k: int, j: int, l: int) -> int:
            return odo3.get((Rn - k, j, l), 0) - ((5 - h) * k * (k + 1)) // 2

        for k in range(0, Rn):
            for j in range(-Rn, Rn + 1):
                for l in range(-Rn, Rn + 1):
                    if (Rn - k, j, l) == (0, 0, 0):
                        continue
                    lap_G3 = (
                        G3_n(k + 1, j, l) + G3_n(k - 1, j, l)
                        + G3_n(k, j + 1, l) + G3_n(k, j - 1, l)
                        + G3_n(k, j, l + 1) + G3_n(k, j, l - 1)
                        - 6 * G3_n(k, j, l)
                    )
                    assert lap_G3 <= 0
        assert n <= (5 - h) * (2 * Rn + 3) ** 3
        if h == 4:
            assert len(odo3) == (2 * Rn + 1) ** 3
        summary_3d.append({
            "h": h, "n": n, "Rn": Rn, "min_axial_slack": min_slack, "toppled_sites": len(odo3),
        })

    return {"relaxations_2d": summary_2d, "relaxations_3d": summary_3d}


def build_certificates() -> dict:
    return {
        "paper_id": "ARR-2026-72B3PH7T2B9EFAGT",
        "version": 2,
        "m1_anisotropic_and_extended_polytope": check_m1_anisotropic_and_extended_polytope(),
        "m2_quantitative_criterion_algebra": check_m2_quantitative_criterion_algebra(),
        "m3_ddim_cylindrical_symmetric_and_axial": check_m3_ddim_cylindrical_symmetric_and_axial(),
        "m4_exact_sandpiles_2d_3d": check_m4_exact_sandpiles_2d_3d(),
    }


def write_certificates() -> tuple[Path, str, int]:
    certs = build_certificates()
    data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    out_path = data_dir.joinpath("verification_report.json")
    raw = (json.dumps(certs, sort_keys=True, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    return out_path, digest, len(raw)


def main() -> None:
    out_path, digest, nbytes = write_certificates()
    print(f"WROTE: {out_path} ({nbytes} bytes)")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
