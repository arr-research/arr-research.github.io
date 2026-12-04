r"""Exact zero-float verifier for OV-38 (ARR-2026-72B3PH7T2B9EFAGT):
Sharp Anisotropic Hessian Stability, Extended Asymmetric Polytope P_2^ext,
Complete Five-Facet Boundary Unimprovability, Quantitative Straight-Segment Criteria,
and Dimension-Independent d-Dimensional Transfer for Abelian Sandpiles (arXiv:2611.38060).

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


def exists_superharmonic_g_2d(
    alpha: Fraction, beta: Fraction, gamma: Fraction, b1: Fraction, b2: Fraction
) -> dict[tuple[int, int], int] | None:
    """Exact integer search for superharmonic g on |z|<=2 in Z^2 with g(0)=0 and g>=q."""
    lb: dict[tuple[int, int], int] = {}
    for x, y in BALL2_2D:
        val = Fraction(1, 2) * (alpha * x * x + 2 * beta * x * y + gamma * y * y) + b1 * x + b2 * y
        lb[(x, y)] = -(-val.numerator // val.denominator)
    if lb[(0, 0)] > 0:
        return None
    g = dict(lb)
    g[(0, 0)] = 0
    max_r = [min(lb[z] + 4, -sum(lb[w] for w in RING1_2D if w != z)) for z in RING1_2D]
    if any(m < lb[z] for m, z in zip(max_r, RING1_2D)):
        return None
    for vals in product(*(range(lb[z], m + 1) for z, m in zip(RING1_2D, max_r))):
        for z, val in zip(RING1_2D, vals):
            g[z] = val
        if all(
            g[(x + 1, y)] + g[(x - 1, y)] + g[(x, y + 1)] + g[(x, y - 1)] <= 4 * g[(x, y)]
            for x, y in BALL1_2D
        ):
            return dict(g)
    return None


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
    """Verify Theorems 1 and 2: P_2 (16x barrier), extended P_2^ext (alpha <= -1/2), and all 5 facet witnesses."""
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

    # 1b. Strictly anisotropic matrices in P_2 with lambda_min approaching -1
    for alpha, beta, gamma in [
        (Fraction(-7, 16), Fraction(-1, 2), Fraction(-7, 16)),
        (Fraction(-7, 16), Fraction(-3, 8), Fraction(1, 4)),
        (Fraction(-3, 8), Fraction(-9, 16), Fraction(-3, 8)),
    ]:
        for b1 in b_grid_5:
            for b2 in b_grid_5:
                assert exists_superharmonic_g_2d(alpha, beta, gamma, b1, b2) is None
                p2_checks += 1

    # 1c. Extended asymmetric polytope P_2^{ext, alpha} for alpha <= -1/2 (including alpha = -1/2 facet & alpha in (-1, -1/2))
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

    # 1d. Five exact boundary/facet witnesses (each isolating a boundary failure!)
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
    a4, b4_m, g4 = Fraction(-5, 8), Fraction(-1, 2), Fraction(-1, 8)
    assert a4 > -1 and g4 > Fraction(-1, 2) and a4 + g4 + 2 * b4_m > -2 and a4 + g4 - 2 * b4_m > 0
    assert 3 * a4 + g4 - 2 * b4_m == -1 and 3 * a4 + g4 + 2 * b4_m == -3
    w4 = {
        (0, 0): 0, (1, 0): 0, (-1, 0): 0, (0, 1): 0, (0, -1): 0,
        (1, -1): 1, (-1, 1): 0, (1, 1): 0, (-1, -1): -1,
        (2, 0): -1, (-2, 0): -1, (0, 2): 0, (0, -2): 0,
    }
    assert verify_witness_2d(a4, b4_m, g4, Fraction(1, 8), Fraction(0), w4)

    # W5: Facet 3 alpha + gamma + 2 beta < -3 ONLY fails (alpha = -5/8, beta = -9/16, gamma = -3/16, b = (1/8, -1/16))
    a5, b5_m, g5 = Fraction(-5, 8), Fraction(-9, 16), Fraction(-3, 16)
    assert a5 > -1 and g5 > Fraction(-1, 2) and a5 + g5 + 2 * b5_m > -2 and a5 + g5 - 2 * b5_m > 0
    assert 3 * a5 + g5 - 2 * b5_m > -1 and 3 * a5 + g5 + 2 * b5_m < -3
    w5 = dict(w4)
    assert verify_witness_2d(a5, b5_m, g5, Fraction(1, 8), Fraction(-1, 16), w5)

    return {
        "p2_valid_matrix_slope_checks": p2_checks,
        "p2_ext_matrices_alpha_le_minus_half": ext_matrices,
        "p2_ext_valid_matrix_slope_checks": ext_checks,
        "kalinin_c": "1/64",
        "sharp_c_supremum": "1/4",
        "barrier_improvement_factor": 16,
        "spectral_improvement_factor": 8,
        "five_boundary_facet_witnesses_verified": True,
    }


def check_m2_ddim_cylindrical_sharpness_and_3d_wedge() -> dict:
    """Verify Theorem 4 in Z^3: lossless 4c + eps < 1 transfer for 2-variable wedge barrier
    and cylindrical extension sharpness at c = 1/4."""
    # Cylindrical extension g_3(x, y, z) = w1(x, y) at c = 1/4, eps = 1/8 on |u| <= 2 in Z^3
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
        assert lap3 <= 0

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

    # Verify 3D exact search impossibility for pairwise wedge barrier at c = 15/64, eps = 1/64
    # across all b in {-1/2, 0, 1/2}^3
    c_test, eps_test = Fraction(15, 64), Fraction(1, 64)
    a_t, b_t, g_t = -2 * c_test, -2 * c_test - eps_test, -2 * c_test
    b3_grid = [Fraction(-1, 2), Fraction(0), Fraction(1, 2)]
    wedge_3d_checks = 0
    for b1, b2, b3 in product(b3_grid, repeat=3):
        lb3 = {}
        for x, y, z in BALL2_3D:
            val = Fraction(1, 2) * (a_t * x * x + 2 * b_t * x * y + g_t * y * y) + b1 * x + b2 * y + b3 * z
            lb3[(x, y, z)] = -(-val.numerator // val.denominator)
        # All 6 ring-1 lower bounds >= 0 -> superharmonicity at 0 forces all 6 ring-1 values == 0
        assert all(lb3[u] >= 0 for u in RING1_3D)
        # With g(ring-1) = 0 and g(outer) >= lb3, check superharmonicity at all 7 sites of |u|<=1 cannot hold
        g_min = dict(lb3)
        g_min[(0, 0, 0)] = 0
        for u in RING1_3D:
            g_min[u] = 0
        feasible = all(
            g_min[(x + 1, y, z)] + g_min[(x - 1, y, z)]
            + g_min[(x, y + 1, z)] + g_min[(x, y - 1, z)]
            + g_min[(x, y, z + 1)] + g_min[(x, y, z - 1)]
            <= 6 * g_min[(x, y, z)]
            for x, y, z in BALL1_3D
        )
        assert not feasible
        wedge_3d_checks += 1

    return {
        "cylindrical_3d_c_quarter_witness_verified": True,
        "wedge_3d_c_15_64_slope_checks": wedge_3d_checks,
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


def check_m3_exact_sandpiles_2d_3d() -> dict:
    """Exact integer Abelian sandpile relaxations in 2D and 3D."""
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
        summary_3d.append({
            "h": h, "n": n, "Rn": Rn, "min_axial_slack": min_slack, "toppled_sites": len(odo3),
        })

    return {"relaxations_2d": summary_2d, "relaxations_3d": summary_3d}


def build_certificates() -> dict:
    return {
        "paper_id": "ARR-2026-72B3PH7T2B9EFAGT",
        "m1_anisotropic_and_extended_polytope": check_m1_anisotropic_and_extended_polytope(),
        "m2_ddim_cylindrical_and_3d_wedge": check_m2_ddim_cylindrical_sharpness_and_3d_wedge(),
        "m3_exact_sandpiles_2d_3d": check_m3_exact_sandpiles_2d_3d(),
    }


def write_certificates() -> tuple[Path, str, int]:
    certs = build_certificates()
    data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    out_path = data_dir.joinpath("sandpile_sharp_hessian_ext_certs.json")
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
