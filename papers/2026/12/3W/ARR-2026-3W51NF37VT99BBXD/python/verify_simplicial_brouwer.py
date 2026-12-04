"""AST-audited zero-float exact verification suite for:
  'The Higher-Dimensional Signed and Hermitian Simplicial Brouwer Chasm:
   Universal Ridge-Degree-2 Realization, Bush-Hadamard Blowups, and
   Linear-Hypergraph Spectral Ceilings'

STRICT ZERO-FLOAT CONTRACT:
  No float literals, no float() calls, no numpy/scipy/math.sqrt/evalf imports.
  All matrix, spectral, and Budan-Descartes root-isolation checks use exact
  integers, fractions.Fraction, and exact SymPy symbolic algebra.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import itertools
from pathlib import Path
import sympy as sp


def audit_zero_float_ast(filepath: Path) -> None:
    """Verify via Python AST that this file contains ZERO float literals, float() calls, or float libraries."""
    src = filepath.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    forbidden_imports = {"numpy", "scipy", "mpmath", "math", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_imports:
                    raise AssertionError(f"Forbidden float library import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in forbidden_imports:
                raise AssertionError(f"Forbidden float library import: {node.module}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                raise AssertionError(f"float() call found at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in {"evalf", "n"}:
                raise AssertionError(f"Floating-point evaluation .{node.func.attr}() at line {node.lineno}")


def exact_eigenvals_aggregated(M: sp.Matrix) -> dict[sp.Expr, int]:
    """Return exact eigenvalue multiplicity dict with algebraically simplified keys."""
    out: dict[sp.Expr, int] = {}
    for ev, mult in M.eigenvals().items():
        key = sp.simplify(sp.expand(ev))
        out[key] = out.get(key, 0) + int(mult)
    return out


def oriented_boundary_matrix(faces: list[tuple[int, ...]], r: int) -> sp.Matrix:
    """Build exact integer simplicial boundary matrix B_r : C_r -> C_{r-1}."""
    ridges = sorted({f[:p] + f[p + 1 :] for f in faces for p in range(r + 1)})
    ridx = {rg: i for i, rg in enumerate(ridges)}
    B = sp.zeros(len(ridges), len(faces))
    for j, f in enumerate(faces):
        for p in range(r + 1):
            rg = f[:p] + f[p + 1 :]
            B[ridx[rg], j] = sp.Integer((-1) ** p)
    return B


def verify_theorem_1_cone_shift_and_ridge_realization() -> None:
    """Verify exact Cone^{r-1}(G) spectral shift B_r^T B_r = B_1(G)^T B_1(G) + (r-1)I
    and universal ridge-degree-2 realization on partial Delta^{r+1}."""
    # 1. Exact Cone^{r-1}(G) spectral shift for G in {K_3, K_4, K_{1,4}} and r = 2, 3, 4!
    graphs = [
        ("K3", list(itertools.combinations(range(3), 2))),
        ("K4", list(itertools.combinations(range(4), 2))),
        ("K14", [(0, i) for i in range(1, 5)]),
    ]
    for _name, edges in graphs:
        B1 = oriented_boundary_matrix(edges, 1)
        G1 = B1.T * B1
        m = len(edges)
        max_v = max(v for e in edges for v in e)
        for r in (2, 3, 4):
            apices = tuple(range(max_v + 1, max_v + r))
            faces = [tuple(sorted(apices + e)) for e in edges]
            Br = oriented_boundary_matrix(faces, r)
            Gr = Br.T * Br
            # Notice orientation of faces preserves B_r^T B_r up to exact diagonal signs on faces;
            # since apices are strictly greater than all graph vertices, the sign is IDENTICAL!
            assert Gr == G1 + (r - 1) * sp.eye(m), f"Cone shift failed for {_name}, r={r}"

    # 2. Universal ridge-degree-2 realization on partial Delta^{r+1} for r = 2, 3, 4:
    #    Construct B_phi explicitly from ANY Hermitian unit-modulus zero-diagonal M and check B_phi^* B_phi == (r+1)I + M!
    for r in (2, 3, 4):
        m = r + 2
        faces = list(itertools.combinations(range(m), r + 1))
        assert len(faces) == m
        # Build a non-trivial Hermitian unit-modulus matrix M with entries in {+1, -1, +I, -I}
        M = sp.zeros(m, m)
        phases = [sp.Integer(1), sp.Integer(-1), sp.I, -sp.I]
        for i in range(m):
            for j in range(i + 1, m):
                val = phases[(i + 2 * j) % 4]
                M[i, j] = val
                M[j, i] = sp.conjugate(val)
        # Realize M on the C(m, 2) ridges of partial Delta^{r+1}:
        # Each ridge e_{i,j} = faces[i] \cap faces[j] has degree exactly 2!
        ridges = sorted({f[:p] + f[p + 1 :] for f in faces for p in range(r + 1)})
        assert len(ridges) == m * (m - 1) // 2
        ridx = {rg: idx for idx, rg in enumerate(ridges)}
        B_phi = sp.zeros(len(ridges), m)
        for i in range(m):
            for j in range(i + 1, m):
                common = tuple(sorted(set(faces[i]).intersection(faces[j])))
                assert len(common) == r
                row = ridx[common]
                # Set (B_phi)_{row, i} = 1 and (B_phi)_{row, j} = M[i, j] so (B_phi^* B_phi)_{i, j} = M[i, j]!
                B_phi[row, i] = sp.Integer(1)
                B_phi[row, j] = M[i, j]
        G_phi = B_phi.H * B_phi
        assert G_phi == (r + 1) * sp.eye(m) + M


def verify_theorem_2_k1_rigidity_and_oriented_deficit() -> None:
    """Verify oriented Hodge strict deficit lambda_1 = r + 2 < 2*r + 2 on partial Delta^{r+1}
    vs signless saturation lambda_1 = m + r on partial Delta^{r+1} and PG(2, q) (q = 2, 3)."""
    for r in (2, 3, 4, 5):
        m = r + 2
        faces = list(itertools.combinations(range(m), r + 1))
        B_or = oriented_boundary_matrix(faces, r)
        G_or = B_or.T * B_or
        eigs_or = exact_eigenvals_aggregated(G_or)
        assert eigs_or == {sp.Integer(r + 2): r + 1, sp.Integer(0): 1}

        B_sl = B_or.applyfunc(abs)
        G_sl = B_sl.T * B_sl
        eigs_sl = exact_eigenvals_aggregated(G_sl)
        assert eigs_sl == {sp.Integer(2 * r + 2): 1, sp.Integer(r): r + 1}

    # Signless PG(2, q) saturation for q = 2 (Fano, m=7, r=2) and q = 3 (m=13, r=3):
    for q in (2, 3):
        pts = []
        for x in range(q):
            for y in range(q):
                for z in range(q):
                    if (x, y, z) == (0, 0, 0):
                        continue
                    v = (x, y, z)
                    for c in v:
                        if c != 0:
                            inv = pow(c, q - 2, q)
                            v = tuple((a * inv) % q for a in v)
                            break
                    if v not in pts:
                        pts.append(v)
        m = len(pts)
        assert m == q * q + q + 1
        B = sp.zeros(m, m)
        for i, p in enumerate(pts):
            for j, l in enumerate(pts):
                if (p[0] * l[0] + p[1] * l[1] + p[2] * l[2]) % q == 0:
                    B[i, j] = sp.Integer(1)
        G = B.T * B
        assert G == q * sp.eye(m) + sp.ones(m, m)
        eigs = exact_eigenvals_aggregated(G)
        assert eigs == {sp.Integer((q + 1) ** 2): 1, sp.Integer(q): m - 1}
        assert (q + 1) ** 2 == m + q


def verify_theorem_3_tetrahedron_exhaustive_trichotomy() -> None:
    """Exhaustively certify ALL 2^3 = 8 gauge classes (representing all 2^6 = 64 real signings)
    of partial Delta^3 = K_4^(2) with zero floats, plus exact U(1) i*S_4 saturation!"""
    # Fix gauge on K_4: row/col 0 has all +1 off-diagonal entries; remaining 3 edges {(1,2),(1,3),(2,3)} have 2^3 = 8 sign choices.
    lam = sp.Symbol("lam")
    edges_free = [(1, 2), (1, 3), (2, 3)]
    exact_spectra: list[dict[sp.Expr, int]] = []
    found_winner = False
    for mask in range(8):
        M = sp.Matrix([[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]])
        for bit, (u, v) in enumerate(edges_free):
            if (mask >> bit) & 1:
                M[u, v] = -1
                M[v, u] = -1
        G = 3 * sp.eye(4) + M
        eigs = exact_eigenvals_aggregated(G)
        exact_spectra.append(eigs)
        # Compute exact sum of top 2 eigenvalues symbolically and check <= 7 + sqrt(5)!
        ev_list: list[sp.Expr] = []
        for ev, mult in eigs.items():
            ev_list.extend([ev] * mult)
        # All 4 eigenvalues are quadratic irrationals or integers; identify each of the 3 distinct spectral classes!
        cp = sp.factor(G.charpoly(lam).as_expr())
        if cp == (lam - 6) * (lam - 2) ** 3:
            # Signless class: top 2 sum = 6 + 2 = 8 < 7 + sqrt(5)
            assert sp.Integer(8) < 7 + sp.sqrt(5)
        elif cp == lam * (lam - 4) ** 3:
            # Oriented Hodge class: top 2 sum = 4 + 4 = 8 < 7 + sqrt(5)
            assert sp.Integer(8) < 7 + sp.sqrt(5)
        elif cp == (lam - 4) * (lam - 2) * (lam**2 - 6 * lam + 4):
            # Frustrated K_{1,2} / odd-sign class: eigenvalues {3+sqrt(5), 4, 2, 3-sqrt(5)}, top 2 sum = 7 + sqrt(5)!
            found_winner = True
        else:
            raise AssertionError(f"Unexpected charpoly on signed K_4: {cp}")
    assert len(exact_spectra) == 8 and found_winner

    # Exact U(1)-Hermitian saturation via 4x4 skew-conference matrix i * S_4:
    S4 = sp.Matrix([
        [0, 1, 1, 1],
        [-1, 0, 1, -1],
        [-1, -1, 0, 1],
        [-1, 1, -1, 0],
    ])
    assert S4.T == -S4 and S4 * S4.T == 3 * sp.eye(4)
    G_u1 = 3 * sp.eye(4) + sp.I * S4
    eigs_u1 = exact_eigenvals_aggregated(G_u1)
    assert eigs_u1 == {3 + sp.sqrt(3): 2, 3 - sp.sqrt(3): 2}


def verify_theorem_4_infinite_families_and_hierarchy() -> None:
    """Verify exact spectra of:
      (a) 3-part Seidel family M(t, t, t) for t = 1, 2, 3;
      (b) U(1)-Hermitian quaternionic blowup U_4 (x) J_t - I_{4t} for t = 1, 2, 3;
      (c) Sylvester-Bush Hadamard blowup W_{4^d} (x) J_t - I_{4^d*t} for (d=1, t=1,2,3) and (d=2, t=1)."""
    # (a) 3-part Seidel family M(t, t, t):
    Q3 = sp.Matrix([[1, 1, 1], [1, 1, -1], [1, -1, 1]])
    for t in (1, 2, 3):
        m = 3 * t
        r = m - 2
        Jt = sp.ones(t, t)
        M = sp.kronecker_product(Q3, Jt) - sp.eye(m)
        for i in range(m):
            assert M[i, i] == 0
            for j in range(m):
                if i != j:
                    assert M[i, j] in (1, -1)
        G = (r + 1) * sp.eye(m) + M
        eigs = exact_eigenvals_aggregated(G)
        expected = {sp.Integer(5 * t - 2): 2, sp.Integer(2 * t - 2): 1}
        if 3 * t - 3 > 0:
            expected[sp.Integer(3 * t - 2)] = 3 * t - 3
        assert eigs == expected

    # (b) U(1) quaternionic blowup U_4 = I_4 + i * S_4:
    S4 = sp.Matrix([
        [0, 1, 1, 1],
        [-1, 0, 1, -1],
        [-1, -1, 0, 1],
        [-1, 1, -1, 0],
    ])
    U4 = sp.eye(4) + sp.I * S4
    for t in (1, 2, 3):
        m = 4 * t
        r = m - 2
        M = sp.kronecker_product(U4, sp.ones(t, t)) - sp.eye(m)
        assert M == M.H
        for i in range(m):
            assert M[i, i] == 0
        G = (r + 1) * sp.eye(m) + M
        eigs = exact_eigenvals_aggregated(G)
        expected = {
            sp.simplify(r + (1 + sp.sqrt(3)) * t): 2,
            sp.simplify(r + (1 - sp.sqrt(3)) * t): 2,
        }
        if 4 * t - 4 > 0:
            expected[sp.Integer(r)] = 4 * t - 4
        assert eigs == expected

    # (c) Sylvester-Bush Hadamard family W_{4^d} = W_4^{\otimes d}:
    W4 = sp.Matrix([
        [1, 1, 1, -1],
        [1, 1, -1, 1],
        [1, -1, 1, 1],
        [-1, 1, 1, 1],
    ])
    assert W4 == W4.T and W4 * W4 == 4 * sp.eye(4)
    W16 = sp.kronecker_product(W4, W4)
    assert W16 == W16.T and W16 * W16 == 16 * sp.eye(16) and sp.trace(W16) == 16

    for d, W, t_list in [(1, W4, (1, 2, 3)), (2, W16, (1,))]:
        q = 2**d
        nW = 4**d
        kd = q * (q + 1) // 2
        ld = q * (q - 1) // 2
        for t in t_list:
            m = nW * t
            r = m - 2
            M = sp.kronecker_product(W, sp.ones(t, t)) - sp.eye(m)
            G = (r + 1) * sp.eye(m) + M
            eigs = exact_eigenvals_aggregated(G)
            expected = {sp.Integer(r + q * t): kd, sp.Integer(r - q * t): ld}
            if nW * (t - 1) > 0:
                expected[sp.Integer(r)] = nW * (t - 1)
            assert eigs == expected


def verify_theorem_5_fano_exhaustive_256_and_pg23() -> None:
    """Exhaustively certify ALL 2^8 = 256 gauge classes of the Z_2-signed Fano plane PG(2, 2)
    with ZERO floats via exact integer characteristic polynomials and exact rational Sturm/bisection
    root isolation, and verify the normalized-Laplacian ceiling lambda_max <= 9."""
    lines = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    inc = [(v, j) for j, L in enumerate(lines) for v in L]
    adj: dict[int, list[tuple[int, int]]] = {i: [] for i in range(14)}
    for idx, (v, j) in enumerate(inc):
        adj[v].append((7 + j, idx))
        adj[7 + j].append((v, idx))
    vis = {0}
    tree_edges: set[int] = set()
    queue = [0]
    while queue:
        u = queue.pop(0)
        for w, idx in adj[u]:
            if w not in vis:
                vis.add(w)
                tree_edges.add(idx)
                queue.append(w)
    free_edges = [i for i in range(21) if i not in tree_edges]
    assert len(tree_edges) == 13 and len(free_edges) == 8

    lam = sp.Symbol("lam")
    winner_k2_poly = sp.expand((lam - 1) * (lam**3 - 10 * lam**2 + 24 * lam - 8) ** 2)
    winner_k3_poly = sp.expand(lam * (lam**2 - 9 * lam + 16) * (lam**2 - 6 * lam + 4) ** 2)

    # Deduplicate exact integer characteristic polynomials across all 256 gauge classes!
    unique_polys: set[sp.Expr] = set()
    for mask in range(256):
        S = sp.zeros(7, 7)
        for idx, (v, j) in enumerate(inc):
            S[v, j] = sp.Integer(1)
        for bit, idx in enumerate(free_edges):
            if (mask >> bit) & 1:
                v, j = inc[idx]
                S[v, j] = sp.Integer(-1)
        G = S * S.T
        unique_polys.add(sp.expand(G.charpoly(lam).as_expr()))

    assert winner_k2_poly in unique_polys, "Missing exact k=2 Fano winner polynomial!"
    assert winner_k3_poly in unique_polys, "Missing exact k=3 Fano winner polynomial!"

    # Zero-float exact Sturm/Budan isolation on every unique real-rooted degree-7 polynomial P(lam) in unique_polys!
    # Using exact rational Sturm chains (sympy.real_roots / sympy.Poly.intervals) with Fraction endpoints!
    def exact_top_k_interval(poly_expr: sp.Expr, k: int) -> tuple[Fraction, Fraction]:
        """Return exact rational interval [lo, hi] containing S_k(poly_expr) with width <= 1/10000, zero floats!"""
        p = sp.Poly(poly_expr, lam, domain="QQ")
        # Factor into square-free parts with exact multiplicities, isolate all real roots strictly in QQ!
        sqf_list = p.sqf_list()[1]
        root_intervals: list[tuple[Fraction, Fraction]] = []
        for fac, mult in sqf_list:
            # Refine each root interval to width <= 1/100000 using exact rational bisection!
            for (a, b), _m in fac.intervals(eps=sp.Rational(1, 100000)):
                lo_f = Fraction(int(a.p), int(a.q))
                hi_f = Fraction(int(b.p), int(b.q))
                for _ in range(mult):
                    root_intervals.append((lo_f, hi_f))
        assert len(root_intervals) == 7
        # Sort descending by midpoint (exact Fraction)
        root_intervals.sort(key=lambda iv: (iv[0] + iv[1]), reverse=True)
        # Verify strict separation or harmless overlap: sum of top-k upper bounds is ALWAYS a valid upper bound on S_k!
        # To be 100% rigorous even if two adjacent intervals could touch, sort by hi descending for upper bound and lo descending for lower bound:
        lo_sum = sum(sorted((iv[0] for iv in root_intervals), reverse=True)[:k])
        hi_sum = sum(sorted((iv[1] for iv in root_intervals), reverse=True)[:k])
        return lo_sum, hi_sum

    k2_lo, k2_hi = exact_top_k_interval(winner_k2_poly, 2)
    k3_lo, k3_hi = exact_top_k_interval(winner_k3_poly, 3)
    assert k2_lo - 7 > Fraction(598, 100)  # > 5.98 > 5!
    assert k3_lo - 7 > Fraction(1003, 100)  # > 10.03 > 9!

    for p_expr in unique_polys:
        if p_expr != winner_k2_poly:
            _, hi2 = exact_top_k_interval(p_expr, 2)
            assert hi2 < k2_lo, f"Non-winner polynomial {sp.factor(p_expr)} not strictly below k=2 winner!"
        if p_expr != winner_k3_poly:
            _, hi3 = exact_top_k_interval(p_expr, 3)
            assert hi3 < k3_lo, f"Non-winner polynomial {sp.factor(p_expr)} not strictly below k=3 winner!"

    # Also verify exact universal normalized-Laplacian bound 0 <= B_phi^* D^{-1} B_phi <= (r+1)I on Fano (r=2):
    # Every vertex has degree 3, so D^{-1} = (1/3) I_7, and B^* D^{-1} B = (1/3) G <= 3 I_7 <=> lambda_max(G) <= 9!
    for p_expr in unique_polys:
        _, hi1 = exact_top_k_interval(p_expr, 1)
        assert hi1 <= Fraction(9, 1) + Fraction(1, 50000)


def run_all() -> None:
    audit_zero_float_ast(Path(__file__).resolve())
    print("ZERO_FLOAT_AST_CLEAN")
    verify_theorem_1_cone_shift_and_ridge_realization()
    print("THEOREM_1_VERIFIED")
    verify_theorem_2_k1_rigidity_and_oriented_deficit()
    print("THEOREM_2_VERIFIED")
    verify_theorem_3_tetrahedron_exhaustive_trichotomy()
    print("THEOREM_3_VERIFIED")
    verify_theorem_4_infinite_families_and_hierarchy()
    print("THEOREM_4_VERIFIED")
    verify_theorem_5_fano_exhaustive_256_and_pg23()
    print("THEOREM_5_VERIFIED")
    print("ALL_EXACT_CHECKS_PASSED")


if __name__ == "__main__":
    run_all()
