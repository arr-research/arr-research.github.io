#!/usr/bin/env python3
"""
Layer 2: AST-Audited Zero-Float Exact Symbolic Verification Suite for Cycle #21:
  Universal Non-Abelian Operator Plaquette Formula, Sum-of-Squares Floor 2 - d,
  Cocycle Rigidity of Z_2 Frustration Graphs, and Macroscopic Clifford Half-Flux
  Curvature Separation on Hypercubes Q_d.

ZERO floating-point literals, ZERO float() calls, ZERO numpy/scipy imports.
All computations run over exact Q, Q[i], and symbolic rings in SymPy.
"""

import ast
import pathlib
import sympy as sp
from sympy import I, Matrix, Rational, Symbol, expand, eye, factor, simplify, sqrt, zeros


def dagger(M):
    return M.H


def check_zero_float_ast(filepath=None):
    """AST-audit this verification script for absolute zero floating-point usage."""
    if filepath is None:
        filepath = pathlib.Path(__file__)
    else:
        filepath = pathlib.Path(filepath)
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in {"numpy", "np", "scipy"}:
            raise AssertionError(f"Forbidden numeric identifier {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in {"numpy", "scipy", "mpmath"}:
                    raise AssertionError(f"Forbidden numeric import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in {"numpy", "scipy", "mpmath"}:
                raise AssertionError(f"Forbidden numeric import-from {node.module!r} at line {node.lineno}")
    return "ZERO_FLOAT_AST_CLEAN"


def build_M_nonab(d, H_dict, r):
    """Exact symbolic/rational non-abelian block plaquette matrix 2 I_{dr} + 2 W - B S_W^{-1} B^*."""
    Ir = eye(r)
    W = zeros(d * r, d * r)
    SW = zeros(r, r)
    for (i, j), H in H_dict.items():
        Wij = Rational(1, 2) * (Ir - H)
        Wji = Rational(1, 2) * (Ir - dagger(H))
        W[i * r : (i + 1) * r, j * r : (j + 1) * r] = Wij
        W[j * r : (j + 1) * r, i * r : (i + 1) * r] = Wji
        SW += dagger(Wij) * Wij
    ones_blk = zeros(d * r, r)
    for i in range(d):
        ones_blk[i * r : (i + 1) * r, :] = Ir
    B = W * ones_blk
    SW = SW.applyfunc(expand)
    M = (2 * eye(d * r) + 2 * W - B * SW.inv() * dagger(B)).applyfunc(expand)
    return M, W, B, SW


def verify_theorem1_nonab_master_and_ym():
    """
    Theorem 1:
      (1a) Direct 7-vertex (14x14) B_2(0) non-abelian SU(2) connection Laplacian elimination on Q_3
           with three genuinely non-commuting rational Pythagorean SU(2) plaquette holonomies
           matches M(Q_3, H) = 2 I_6 + 2 W - B S_W^{-1} B^* with ZERO residual.
      (1b) Non-abelian Yang-Mills SU(2) isotropic infinitesimal field F=(sx, sy, sz):
           exact C_F = 3 I_2, D_F^* D_F = 6 I_2, 2 I_6 - D_F C_F^{-1} D_F^* has exact 0 eigenspace
           of dimension 2, and exact O(eps) commutator Rayleigh quotient = -1 * I_2 (slope -eps).
    """
    sx = Matrix([[0, 1], [1, 0]])
    sy = Matrix([[0, -I], [I, 0]])
    sz = Matrix([[1, 0], [0, -1]])
    I2 = eye(2)

    # Three genuinely non-commuting rational SU(2) unitaries (Pythagorean triples: 3-4-5, 5-12-13, 8-15-17)
    H01 = Rational(3, 5) * I2 + Rational(4, 5) * I * sx
    H02 = Rational(5, 13) * I2 + Rational(12, 13) * I * sy
    H12 = Rational(8, 17) * I2 + Rational(15, 17) * I * sz
    for H in (H01, H02, H12):
        assert (dagger(H) * H).applyfunc(expand) == I2
    assert (H01 * H02 - H02 * H01).applyfunc(expand) != zeros(2, 2)

    # Build exact 14x14 Gamma(0..3) and L on B_2(0) = {0, e0, e1, e2, e01, e02, e12}
    edges = {
        0: [(1, I2), (2, I2), (3, I2)],
        1: [(0, I2), (4, H01), (5, H02)],
        2: [(0, I2), (4, I2), (6, H12)],
        3: [(0, I2), (5, I2), (6, I2)],
    }
    G = {}
    L = zeros(14, 14)
    for x, nbs in edges.items():
        Gx = zeros(14, 14)
        for y, S in nbs:
            R = zeros(2, 14)
            R[:, 2 * y : 2 * (y + 1)] = S
            R[:, 2 * x : 2 * (x + 1)] = -I2
            Gx += Rational(1, 2) * (dagger(R) * R)
            L[2 * x : 2 * (x + 1), 2 * y : 2 * (y + 1)] += S
            L[2 * x : 2 * (x + 1), 2 * x : 2 * (x + 1)] -= I2
        G[x] = Gx.applyfunc(expand)

    G2 = (Rational(1, 2) * (G[1] + G[2] + G[3] - 3 * G[0])
          - Rational(1, 2) * (G[0] * L + dagger(L) * G[0])).applyfunc(expand)

    # Basis change: c = f_0, u_i = f_{e_i} - c, w_{ij} = f_{e_ij}
    T = eye(14)
    for i in range(3):
        T[2 * (1 + i) : 2 * (2 + i), 0:2] = I2
    G0_b = (dagger(T) * G[0] * T).applyfunc(expand)
    assert G0_b == Matrix.diag(0, 0, Rational(1, 2), Rational(1, 2), Rational(1, 2), Rational(1, 2),
                               Rational(1, 2), Rational(1, 2), 0, 0, 0, 0, 0, 0)
    G2_b = (dagger(T) * G2 * T).applyfunc(expand)
    assert G2_b[8:14, 8:14] == Rational(1, 2) * eye(6)

    # Eliminate w (indices 8..13) -> 8x8 matrix on (c, u0, u1, u2)
    Cw = G2_b[8:14, 0:8]
    M8_dir = (G2_b[0:8, 0:8] - 2 * dagger(Cw) * Cw).applyfunc(expand)

    # Eliminate c (indices 0..1) and multiply by 2
    Kc = M8_dir[0:2, 0:2]
    Cc = M8_dir[0:2, 2:8]
    Au = M8_dir[2:8, 2:8]
    M6_dir = (2 * (Au - dagger(Cc) * Kc.inv() * Cc)).applyfunc(expand)

    M6_pred, W, B, SW = build_M_nonab(3, {(0, 1): H01, (0, 2): H02, (1, 2): H12}, 2)
    assert (M8_dir[0:2, 0:2] - SW / 2).applyfunc(expand) == zeros(2, 2)
    assert (M8_dir[2:8, 0:2] - B / 2).applyfunc(expand) == zeros(6, 2)
    assert (M8_dir[2:8, 2:8] - (eye(6) + W)).applyfunc(expand) == zeros(6, 6)
    assert (M6_dir - M6_pred).applyfunc(expand) == zeros(6, 6)

    # (1b) Non-abelian Yang-Mills SU(2) isotropic field F = (sx, sy, sz)
    D1, D2, D3 = sx + sy, sz - sx, -sy - sz
    D_blk = Matrix.vstack(D1, D2, D3)
    C_F = (sx * sx + sy * sy + sz * sz).applyfunc(expand)
    assert C_F == 3 * I2
    M_ym = (2 * eye(6) - D_blk * C_F.inv() * dagger(D_blk)).applyfunc(expand)
    assert (M_ym * D_blk).applyfunc(expand) == zeros(6, 2)
    assert (dagger(D_blk) * D_blk).applyfunc(expand) == 6 * I2

    # First-order perturbation 2W^{(1)} = -i * F_blk on zero eigenspace spanned by D_blk / sqrt(6)
    F_blk = zeros(6, 6)
    F_blk[0:2, 2:4] = sx; F_blk[2:4, 0:2] = -sx
    F_blk[0:2, 4:6] = sy; F_blk[4:6, 0:2] = -sy
    F_blk[2:4, 4:6] = sz; F_blk[4:6, 2:4] = -sz
    W1 = (-I * F_blk).applyfunc(expand)
    Rayleigh_1 = (Rational(1, 6) * dagger(D_blk) * W1 * D_blk).applyfunc(expand)
    assert Rayleigh_1 == -I2, f"Expected exact -1 * I_2 linear slope, got {Rayleigh_1}"

    # (1c) Exact ALL-eps 6x6 spectrum of SU(2) isotropic field (e^{i eps sx}, e^{i eps sy}, e^{i eps sz}) on Q_3:
    # Exact spectrum is {-sin(eps) (mult 2), 2 (mult 2), 1 + cos(eps) + sin(eps) (mult 2)}!
    c_sym, s_sym = sp.symbols("c s", real=True)
    x_sym = Symbol("x")
    H01_e = c_sym * I2 + I * s_sym * sx
    H02_e = c_sym * I2 + I * s_sym * sy
    H12_e = c_sym * I2 + I * s_sym * sz
    W_e = zeros(6, 6)
    for (i, j), He in [((0, 1), H01_e), ((0, 2), H02_e), ((1, 2), H12_e)]:
        W_e[2 * i : 2 * i + 2, 2 * j : 2 * j + 2] = Rational(1, 2) * (I2 - He)
        W_e[2 * j : 2 * j + 2, 2 * i : 2 * i + 2] = Rational(1, 2) * (I2 - dagger(He))
    ones_e = Matrix.vstack(I2, I2, I2)
    B_e = W_e * ones_e
    M_e = (2 * eye(6) + 2 * W_e - (B_e * dagger(B_e)) / (Rational(3, 2) * (1 - c_sym))).applyfunc(
        lambda q: simplify(expand(q).subs(s_sym ** 2, 1 - c_sym ** 2))
    )
    def mod_trig(expr):
        e = expand(expr)
        for p in (6, 5, 4, 3, 2):
            e = expand(e.subs(s_sym ** p, s_sym ** (p - 2) * (1 - c_sym ** 2)))
        return expand(e)
    cp_e = mod_trig(M_e.charpoly(x_sym).as_expr())
    cp_pred = mod_trig((x_sym - 2) ** 2 * (x_sym + s_sym) ** 2 * (x_sym - (1 + c_sym + s_sym)) ** 2)
    assert expand(cp_e - cp_pred) == 0, f"Exact SU(2) isotropic -sin(eps) spectrum mismatch!"

    print("[PASS] Theorem 1: Non-abelian SU(2) 14x14 Q_3 master formula & exact all-eps spectrum {-sin eps, 2, 1+cos+sin}")


def verify_theorem2_sos_floor_and_cocycle():
    """
    Theorem 2:
      (2a) Exact operator sum-of-squares factorization on Q_3 for genuinely non-commuting
           rational SU(2) holonomies:
             [[S_W, B^*], [B, 3 I_6 + 2 W]] == L_sos^* L_sos (exact 8x8 matrix identity!).
      (2b) Exact multiplicity formula dim ker(M - (2-d) I) = dim F - dim F_0 across 4 test cases.
    """
    sx = Matrix([[0, 1], [1, 0]])
    sy = Matrix([[0, -I], [I, 0]])
    sz = Matrix([[1, 0], [0, -1]])
    I2 = eye(2)

    H01 = Rational(3, 5) * I2 + Rational(4, 5) * I * sx
    H02 = Rational(5, 13) * I2 + Rational(12, 13) * I * sy
    H12 = Rational(8, 17) * I2 + Rational(15, 17) * I * sz
    _, W, B, SW = build_M_nonab(3, {(0, 1): H01, (0, 2): H02, (1, 2): H12}, 2)

    # Full 8x8 shifted matrix for 2*min_w Gamma_2 - (2-d)||u||^2 (here d=3 -> 3 I_6 + 2 W)
    M_shift = zeros(8, 8)
    M_shift[0:2, 0:2] = SW
    M_shift[0:2, 2:8] = dagger(B)
    M_shift[2:8, 0:2] = B
    M_shift[2:8, 2:8] = 3 * eye(6) + 2 * W

    # Build exact 8x8 SOS operator L_sos mapping (c, u0, u1, u2) to:
    #   row 0: u0 + u1 + u2
    #   row 1: W01 c + u0 - H01 u1
    #   row 2: W02 c + u0 - H02 u2
    #   row 3: W12 c + u1 - H12 u2
    L_sos = zeros(8, 8)
    L_sos[0:2, 2:4] = I2; L_sos[0:2, 4:6] = I2; L_sos[0:2, 6:8] = I2
    L_sos[2:4, 0:2] = Rational(1, 2) * (I2 - H01); L_sos[2:4, 2:4] = I2; L_sos[2:4, 4:6] = -H01
    L_sos[4:6, 0:2] = Rational(1, 2) * (I2 - H02); L_sos[4:6, 2:4] = I2; L_sos[4:6, 6:8] = -H02
    L_sos[6:8, 0:2] = Rational(1, 2) * (I2 - H12); L_sos[6:8, 4:6] = I2; L_sos[6:8, 6:8] = -H12

    assert (M_shift - dagger(L_sos) * L_sos).applyfunc(expand) == zeros(8, 8)

    # (2b) Explicitly compute dim F, dim F_0 = dim ker(S_W), and exact floor nullity across 5 test cases
    # (including both subtle cases where {v : H_{i1}v = v} != ker S_W!):
    def check_floor_mult(Hd, r, label):
        Ir = eye(r)
        # Build full H[(i,j)] for 0<=i,j<3
        Hfull = {(i, i): Ir for i in range(3)}
        for (i, j), H in Hd.items():
            Hfull[(i, j)] = H
            Hfull[(j, i)] = dagger(H)
        # F = {v1 in C^r : (H_{0i} H_{ij} H_{j0} - I_r) v1 = 0 for all i, j}
        F_blocks = []
        for i in range(3):
            for j in range(3):
                F_blocks.append((Hfull[(0, i)] * Hfull[(i, j)] * Hfull[(j, 0)] - Ir).applyfunc(expand))
        F_mat = Matrix.vstack(*F_blocks)
        dim_F = len(F_mat.nullspace())
        # F_0 = {v1 in C^r : (H_{ij} - I_r) v1 = 0 for all i, j} = ker S_W
        F0_blocks = [(Hfull[(i, j)] - Ir).applyfunc(expand) for i in range(3) for j in range(3)]
        dim_F0 = len(Matrix.vstack(*F0_blocks).nullspace())
        # Compute M using exact Moore-Penrose pseudoinverse on Ran(S_W) (or direct inv if full rank)
        W_loc = zeros(3 * r, 3 * r)
        SW_loc = zeros(r, r)
        for (i, j), H in Hd.items():
            Wij = Rational(1, 2) * (Ir - H)
            Wji = Rational(1, 2) * (Ir - dagger(H))
            W_loc[i * r : (i + 1) * r, j * r : (j + 1) * r] = Wij
            W_loc[j * r : (j + 1) * r, i * r : (i + 1) * r] = Wji
            SW_loc += dagger(Wij) * Wij
        SW_loc = SW_loc.applyfunc(expand)
        assert len(SW_loc.nullspace()) == dim_F0, f"{label}: dim ker(S_W) != dim F_0"
        ones_loc = Matrix.vstack(Ir, Ir, Ir)
        B_loc = (W_loc * ones_loc).applyfunc(expand)
        if SW_loc == zeros(r, r):
            M_loc = 2 * eye(3 * r)
        elif SW_loc.det() != 0:
            M_loc = (2 * eye(3 * r) + 2 * W_loc - B_loc * SW_loc.inv() * dagger(B_loc)).applyfunc(expand)
        else:
            # Diagonal / block Moore-Penrose pseudoinverse for exact diagonal S_W
            SW_pinv = zeros(r, r)
            for idx in range(r):
                if SW_loc[idx, idx] != 0:
                    SW_pinv[idx, idx] = Rational(1) / SW_loc[idx, idx]
            assert (SW_loc * SW_pinv * SW_loc - SW_loc).applyfunc(expand) == zeros(r, r)
            M_loc = (2 * eye(3 * r) + 2 * W_loc - B_loc * SW_pinv * dagger(B_loc)).applyfunc(expand)
        nullity = len((M_loc + eye(3 * r)).nullspace())
        assert nullity == dim_F - dim_F0, f"{label}: nullity={nullity} != dim_F({dim_F}) - dim_F0({dim_F0})"
        return dim_F, dim_F0, nullity

    # Case 1: Trivial U(2) (dim F=2, dim F0=2 -> 0)
    assert check_floor_mult({(0, 1): I2, (0, 2): I2, (1, 2): I2}, 2, "trivial") == (2, 2, 0)
    # Case 2: Stress case H01=H02=1, H12=-1 (r=1: dim F=0, dim F0=0 -> 0)
    assert check_floor_mult({(0, 1): Matrix([[1]]), (0, 2): Matrix([[1]]), (1, 2): Matrix([[-1]])}, 1, "stress_r1") == (0, 0, 0)
    # Case 3: Stress case H01=H02=diag(1,-1), H12=diag(-1,1) (r=2: dim F=1, dim F0=0 -> 1)
    assert check_floor_mult(
        {(0, 1): Matrix.diag(1, -1), (0, 2): Matrix.diag(1, -1), (1, 2): Matrix.diag(-1, 1)}, 2, "stress_r2"
    ) == (1, 0, 1)
    # Case 4: Full Clifford Q_3 (r=2: dim F=2, dim F0=0 -> 2)
    assert check_floor_mult({(0, 1): I * sx, (0, 2): I * sy, (1, 2): I * sz}, 2, "clifford_q3") == (2, 0, 2)
    # Case 5: Non-cocycle Pythagorean SU(2) (r=2: dim F=0, dim F0=0 -> 0)
    assert check_floor_mult({(0, 1): H01, (0, 2): H02, (1, 2): H12}, 2, "non_cocycle") == (0, 0, 0)

    print("[PASS] Theorem 2: Exact non-abelian 8x8 SOS matrix factorization & 5-case dim F - dim F_0 audit")


def verify_theorem3_z2_uniqueness_and_u1_coboundary():
    """
    Theorem 3:
      (3a) Exhaustive exact rational check over ALL 2^6 - 1 = 63 nonempty simple graphs H_F on d=4:
           M(H_F) + 2 I_4 is PSD for all 63 graphs, and det(M(H_F) + 2 I_4) == 0 iff H_F is
           complete bipartite (4 labeled K_{1,3} + 3 labeled K_{2,2} = exactly 7 graphs!).
      (3b) Non-Z_2 U(1) exact 1-coboundary phi_{ij} = alpha_i - alpha_j with alpha=(0, 2pi/3, 4pi/3)
           on Q_3 saturates -1 identically.
    """
    edges4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    floor_hit_masks = []
    for mask in range(1, 1 << 6):
        A = zeros(4, 4)
        e_list = []
        for idx, (i, j) in enumerate(edges4):
            if (mask >> idx) & 1:
                A[i, j] = 1
                A[j, i] = 1
                e_list.append((i, j))
        deg = A * Matrix([1, 1, 1, 1])
        mF = len(e_list)
        M_shift = 4 * eye(4) + 2 * A - Rational(1, mF) * (deg * deg.T)
        # Check PSD via exact Sylvester / charpoly Descartes rule or rational leading minors on shifted matrix:
        # Easier & 100% exact: check det(M_shift) >= 0 and all principal minors >= 0, or check exact eigenvalues!
        # Even faster: all coefficients of charpoly(x) = det(x I - M_shift) alternate in sign (since M_shift is real symmetric!)
        x = Symbol("x")
        cp = sp.Poly(M_shift.charpoly(x).as_expr(), x)
        coeffs = cp.all_coeffs()
        # For real symmetric matrix, all eigenvalues >= 0 iff (-1)^k c_k >= 0 for k=0..4!
        for k, ck in enumerate(coeffs):
            assert ((-1) ** k) * ck >= 0, f"Mask {mask} violated PSD floor -2! coeffs={coeffs}"
        is_floor = (coeffs[-1] == 0)
        # Check independently if graph is complete bipartite on all 4 vertices
        is_comp_bip = False
        for part in range(1, 15):  # nonempty proper subsets A of {0,1,2,3}
            A_set = {v for v in range(4) if (part >> v) & 1}
            B_set = set(range(4)) - A_set
            ok = True
            for i in range(4):
                for j in range(i + 1, 4):
                    want = (i in A_set and j in B_set) or (j in A_set and i in B_set)
                    if (A[i, j] == 1) != want:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                is_comp_bip = True
                break
        assert is_floor == is_comp_bip, f"Mismatch on mask {mask}: is_floor={is_floor}, is_comp_bip={is_comp_bip}"
        if is_floor:
            floor_hit_masks.append(mask)
    assert len(floor_hit_masks) == 7, f"Expected 7 complete bipartite graphs on 4 vertices, got {len(floor_hit_masks)}"

    # (3b) Non-Z_2 U(1) exact 1-coboundary on Q_3: alpha = (0, 2pi/3, 4pi/3), omega = -1/2 + i*sqrt(3)/2
    om = Rational(-1, 2) + I * sqrt(3) / 2
    omb = Rational(-1, 2) - I * sqrt(3) / 2
    # H_{01} = e^{i(alpha0 - alpha1)} = omb, H_{02} = om, H_{12} = omb
    M_cb, _, _, _ = build_M_nonab(3, {(0, 1): Matrix([[omb]]), (0, 2): Matrix([[om]]), (1, 2): Matrix([[omb]])}, 1)
    assert expand((M_cb + eye(3)).det()) == 0

    print("[PASS] Theorem 3: Exhaustive 63-graph Z_2 uniqueness on Q_4 (7/63 = K_{1,3} U K_{2,2}) & U(1) coboundary")


def verify_theorem4_clifford_separation_and_global_cube():
    """
    Theorem 4:
      (4a) Exact symbolic identity M(Q_d, H_Clif) == 2 I_{dr} - d V_2 V_2^* for d = 3, 4, 5!
      (4b) Exact global all-half-flux SU(2) cube on Q_3: all 6 faces H_f^2 = -I_2, Tr(H_f) = 0,
           and exact characteristic polynomials at all 8 vertices (2x -1, 4x -2/3, 2x (1-sqrt(7))/3).
      (4c) Exact abelian U(1) half-flux floor on Q_3 over both tournament isomorphism classes:
           cyclic -> 1 - sqrt(3), transitive -> (1 - sqrt(7))/3 (both strictly > -1!).
    """
    sx = Matrix([[0, 1], [1, 0]])
    sy = Matrix([[0, -I], [I, 0]])
    sz = Matrix([[1, 0], [0, -1]])
    I2 = eye(2)

    def kron(A, B):
        return sp.kronecker_product(A, B)

    g1 = kron(sx, I2)
    g2 = kron(sy, I2)
    g3 = kron(sz, sx)
    g4 = kron(sz, sy)
    g5 = kron(sz, sz)

    for d, gs in [(3, [sx, sy, sz]), (4, [g1, g2, g3, g4]), (5, [g1, g2, g3, g4, g5])]:
        r = gs[0].rows
        Ir = eye(r)
        # Verify Clifford relations
        for i in range(d):
            assert dagger(gs[i]) == gs[i]
            assert (gs[i] * gs[i]).applyfunc(expand) == Ir
            for j in range(i + 1, d):
                assert (gs[i] * gs[j] + gs[j] * gs[i]).applyfunc(expand) == zeros(r, r)
        Hd = {(i, j): (gs[i] * gs[j]).applyfunc(expand) for i in range(d) for j in range(i + 1, d)}
        M_dir, _, _, _ = build_M_nonab(d, Hd, r)
        # Build exact rank-r projection P2 = V2 V2^* without radicals:
        # V2 = (sqrt(d) E Q - U) / sqrt(d - 1), where E Q = (1/d) [e_i Sigma]_i, U = (1/sqrt(d)) [I_r]_i
        # So d * V2 * V2^* = (1 / (d - 1)) * [e_i Sigma - I_r]_i * [e_j Sigma - I_r]_j^*  (pure Q[i]!)
        Sigma = zeros(r, r)
        for g in gs:
            Sigma += g
        A_blk = zeros(d * r, r)
        for i in range(d):
            A_blk[i * r : (i + 1) * r, :] = (gs[i] * Sigma - Ir).applyfunc(expand)
        # Check A_blk^* A_blk = d * (d - 1) * I_r (so V2 = A_blk / sqrt(d*(d-1)) is exact isometry!)
        assert (dagger(A_blk) * A_blk).applyfunc(expand) == d * (d - 1) * Ir
        M_pred = (2 * eye(d * r) - Rational(1, d - 1) * (A_blk * dagger(A_blk))).applyfunc(expand)
        assert (M_dir - M_pred).applyfunc(expand) == zeros(d * r, d * r), f"Clifford d={d} mismatch!"

    # (4b) Global all-half-flux SU(2) cube on Q_3: exact spectra at ALL 8 vertices
    sig = {}
    def set_e(u, v, U):
        sig[(u, v)] = U
        sig[(v, u)] = dagger(U)
    for u, v in [(0, 1), (0, 2), (0, 4), (2, 3), (4, 5), (4, 6), (3, 7)]:
        set_e(u, v, I2)
    set_e(1, 3, I * sx)
    set_e(1, 5, I * sy)
    set_e(2, 6, I * sz)
    set_e(5, 7, I * sx)
    set_e(6, 7, -I * sy)

    x = Symbol("x")
    cp_typeA = expand((x + 1) ** 2 * (x - 2) ** 4)
    cp_typeB = expand((x + Rational(2, 3)) ** 2 * (x - 2) ** 4)
    cp_typeC = expand((x ** 2 - Rational(2, 3) * x - Rational(2, 3)) ** 2 * (x - 2) ** 2)
    # Track exact vertex tuples (v1, v2, v3) where bit i = v_{i+1}!
    orbits = {"A": set(), "B": set(), "C": set()}
    for v in range(8):
        v_tuple = f"{(v >> 0) & 1}{(v >> 1) & 1}{(v >> 2) & 1}"
        Hd = {}
        for i in range(3):
            for j in range(i + 1, 3):
                v1 = v ^ (1 << i)
                v2 = v1 ^ (1 << j)
                v3 = v ^ (1 << j)
                H = (sig[(v, v1)] * sig[(v1, v2)] * sig[(v2, v3)] * sig[(v3, v)]).applyfunc(expand)
                assert (H * H).applyfunc(expand) == -I2
                assert H.trace() == 0
                Hd[(i, j)] = H
        Mv, _, _, _ = build_M_nonab(3, Hd, 2)
        cp_v = expand(Mv.charpoly(x).as_expr())
        if cp_v == cp_typeA:
            orbits["A"].add(v_tuple)
        elif cp_v == cp_typeB:
            orbits["B"].add(v_tuple)
        elif cp_v == cp_typeC:
            orbits["C"].add(v_tuple)
        else:
            raise AssertionError(f"Unexpected vertex {v_tuple} charpoly: {cp_v}")
    assert orbits["A"] == {"000", "111"}, f"Orbit A mismatch: {orbits['A']}"
    assert orbits["B"] == {"010", "110", "001", "011"}, f"Orbit B mismatch: {orbits['B']}"
    assert orbits["C"] == {"100", "101"}, f"Orbit C mismatch: {orbits['C']}"

    # (4c) Abelian U(1) half-flux on Q_3: exact cyclic (1 - sqrt(3)) and transitive ((1 - sqrt(7))/3) charpolys
    M_cyc, _, _, _ = build_M_nonab(3, {(0, 1): Matrix([[I]]), (0, 2): Matrix([[-I]]), (1, 2): Matrix([[I]])}, 1)
    assert expand(M_cyc.charpoly(x).as_expr() - (x - 2) * (x ** 2 - 2 * x - 2)) == 0
    M_tr, _, _, _ = build_M_nonab(3, {(0, 1): Matrix([[I]]), (0, 2): Matrix([[I]]), (1, 2): Matrix([[I]])}, 1)
    assert expand(M_tr.charpoly(x).as_expr() - (x - 2) * (3 * x ** 2 - 2 * x - 2) / 3) == 0

    print("[PASS] Theorem 4: Exact Clifford M = 2I - d V2 V2* (d=3,4,5), global SU(2) cube (2/4/2 orbits), & abelian Q_3 floor")


def main():
    ast_status = check_zero_float_ast()
    print(f"[PASS] AST audit: {ast_status}")
    verify_theorem1_nonab_master_and_ym()
    verify_theorem2_sos_floor_and_cocycle()
    verify_theorem3_z2_uniqueness_and_u1_coboundary()
    verify_theorem4_clifford_separation_and_global_cube()
    print("ALL 4 THEOREMS + ZERO-FLOAT AST AUDIT PASSED!")


if __name__ == "__main__":
    main()
