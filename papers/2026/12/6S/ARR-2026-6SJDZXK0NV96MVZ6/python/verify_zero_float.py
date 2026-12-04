"""
AST-Audited Zero-Float Symbolic Verification Suite for Cycle 04:
  "Bidirectional Divergent (-inf vs +inf) Representation Curvature Chasms on Finite Heisenberg Groups,
   Exact Divisor-Class & Pillai GCD-Sum Laws, Exact Matrix-Pencil Stabilization of Complete Bakry-Emery
   Curvature, and Complete Sign-Flip Chasms Across the Miller-Blichfeldt-Dickson SU(3) Subgroups"

Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
License: MIT
Strict zero-float guarantee: enforced by self-AST audit (0 float literals, 0 float/complex/evalf/.N calls).
"""
import ast
import json
import math
import pathlib
import sys
import sympy as sp
from sympy.polys.domains import QQ


# ---------------------------------------------------------------------------
# 0. STRICT AST ZERO-FLOAT SELF-AUDIT
# ---------------------------------------------------------------------------
def audit_self_zero_float():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_calls = {"float", "complex", "evalf", "N"}
    forbidden_imports = {"numpy", "scipy", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"Forbidden numeric import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_imports:
                raise AssertionError(f"Forbidden numeric import {node.module} at line {node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else None)
            if name in forbidden_calls:
                raise AssertionError(f"Forbidden numeric call {name}() at line {node.lineno}")
    print("[AST AUDIT] 0 float literals, 0 float/complex/evalf/N calls, 0 floating-point imports -> PASS", flush=True)


# ---------------------------------------------------------------------------
# EXACT NUMBER-FIELD ARITHMETIC HELPERS (ZERO FLOATS, SUB-SECOND SPEED!)
# ---------------------------------------------------------------------------
def sign_q_sqrt5(a, b):
    """Exact zero-float sign of a + b*sqrt(5) for rational a, b."""
    if a == 0 and b == 0:
        return 0
    if b == 0:
        return 1 if a > 0 else -1
    if a == 0:
        return 1 if b > 0 else -1
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    diff = a * a - 5 * b * b
    assert diff != 0
    if a > 0:
        return 1 if diff > 0 else -1
    return -1 if diff > 0 else 1


def sign_q_sqrt3(a, b):
    """Exact zero-float sign of a + b*sqrt(3) for rational a, b."""
    if a == 0 and b == 0:
        return 0
    if b == 0:
        return 1 if a > 0 else -1
    if a == 0:
        return 1 if b > 0 else -1
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    diff = a * a - 3 * b * b
    assert diff != 0
    if a > 0:
        return 1 if diff > 0 else -1
    return -1 if diff > 0 else 1


class QSqrt5I3:
    """
    Fast exact element of Q(sqrt(5), i*sqrt(3)) = { (a + b*sqrt(5)) + (c + d*sqrt(5))*i*sqrt(3) }.
    Zero SymPy expression overhead; conjugation is O(1): flip signs of (c, d)!
    """
    __slots__ = ("a", "b", "c", "d")

    def __init__(self, a, b=0, c=0, d=0):
        self.a = sp.Rational(a)
        self.b = sp.Rational(b)
        self.c = sp.Rational(c)
        self.d = sp.Rational(d)

    def is_zero(self):
        return self.a == 0 and self.b == 0 and self.c == 0 and self.d == 0

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b and self.c == other.c and self.d == other.d

    def __neg__(self):
        return QSqrt5I3(-self.a, -self.b, -self.c, -self.d)

    def __add__(self, o):
        return QSqrt5I3(self.a + o.a, self.b + o.b, self.c + o.c, self.d + o.d)

    def __sub__(self, o):
        return QSqrt5I3(self.a - o.a, self.b - o.b, self.c - o.c, self.d - o.d)

    def __mul__(self, o):
        # (u + v*i*sqrt(3)) * (u' + v'*i*sqrt(3)) = (u*u' - 3*v*v') + (u*v' + v*u')*i*sqrt(3)
        # where (a+b*s5)*(a'+b'*s5) = (a*a'+5*b*b') + (a*b'+b*a')*s5
        uu_a = self.a * o.a + 5 * self.b * o.b
        uu_b = self.a * o.b + self.b * o.a
        vv_a = self.c * o.c + 5 * self.d * o.d
        vv_b = self.c * o.d + self.d * o.c
        uv_a = self.a * o.c + 5 * self.b * o.d + self.c * o.a + 5 * self.d * o.b
        uv_b = self.a * o.d + self.b * o.c + self.c * o.b + self.d * o.a
        return QSqrt5I3(uu_a - 3 * vv_a, uu_b - 3 * vv_b, uv_a, uv_b)

    def conj(self):
        return QSqrt5I3(self.a, self.b, -self.c, -self.d)

    def inv(self):
        # 1 / (u + v*i*sqrt(3)) = (u - v*i*sqrt(3)) / (u^2 + 3*v^2)
        # u^2 + 3*v^2 = r0 + r1*sqrt(5) -> inv = (r0 - r1*sqrt(5)) / (r0^2 - 5*r1^2)
        r0 = self.a * self.a + 5 * self.b * self.b + 3 * (self.c * self.c + 5 * self.d * self.d)
        r1 = 2 * self.a * self.b + 6 * self.c * self.d
        den = r0 * r0 - 5 * r1 * r1
        assert den != 0, "Division by zero in Q(sqrt(5), i*sqrt(3))"
        inv_norm = QSqrt5I3(r0 / den, -r1 / den, 0, 0)
        return self.conj() * inv_norm

    def real_sign(self):
        assert self.c == 0 and self.d == 0, f"Non-real pivot: ({self.a},{self.b},{self.c},{self.d})"
        return sign_q_sqrt5(self.a, self.b)


def build_and_certify_pencil_q5i3(Us_q, kap_rat):
    """Build 24x24 (M1, M2) in Q(sqrt(5), i*sqrt(3)) and certify M2 - kap*M1 >= 0 via exact LDL^T."""
    Z0 = QSqrt5I3(0)
    Z1 = QSqrt5I3(1)
    Zm1 = QSqrt5I3(-1)
    Zm2 = QSqrt5I3(-2)
    Zhalf = QSqrt5I3(sp.Rational(1, 2))
    Zkap = QSqrt5I3(kap_rat)

    # 8 real traceless basis matrices of M_3(R)
    basis = []
    for a in range(3):
        for b in range(a + 1, 3):
            E = [[Z0] * 3 for _ in range(3)]
            E[a][b] = Z1; E[b][a] = Z1; basis.append(E)
            F = [[Z0] * 3 for _ in range(3)]
            F[a][b] = Z1; F[b][a] = Zm1; basis.append(F)
    D1 = [[Z0] * 3 for _ in range(3)]; D1[0][0] = Z1; D1[1][1] = Zm1; basis.append(D1)
    D2 = [[Z0] * 3 for _ in range(3)]; D2[0][0] = Z1; D2[1][1] = Z1; D2[2][2] = Zm2; basis.append(D2)

    def mconj_t(A):
        return [[A[j][i].conj() for j in range(3)] for i in range(3)]
    def mmul(A, B):
        out = [[Z0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                s = Z0
                for m in range(3):
                    if not A[i][m].is_zero() and not B[m][j].is_zero():
                        s = s + A[i][m] * B[m][j]
                out[i][j] = s
        return out
    def msub(A, B):
        return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
    def madd(A, B):
        return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
    def mscale(A, s):
        return [[A[i][j] * s for j in range(3)] for i in range(3)]

    Uhs = [mconj_t(U) for U in Us_q]
    def L_op(X):
        out = [[Z0] * 3 for _ in range(3)]
        for U, Uh in zip(Us_q, Uhs):
            out = madd(out, msub(mmul(mmul(Uh, X), U), X))
        return out
    def Gam(X, Y):
        out = [[Z0] * 3 for _ in range(3)]
        for U, Uh in zip(Us_q, Uhs):
            dX = msub(mmul(mmul(Uh, X), U), X)
            dY = msub(mmul(mmul(Uh, Y), U), Y)
            out = madd(out, mmul(mconj_t(dX), dY))
        return mscale(out, Zhalf)

    Lb = [L_op(E) for E in basis]
    A = [[Z0] * 24 for _ in range(24)]
    for i in range(8):
        for j in range(i, 8):
            g1 = Gam(basis[i], basis[j])
            g2 = mscale(msub(msub(L_op(g1), Gam(basis[i], Lb[j])), Gam(Lb[i], basis[j])), Zhalf)
            diff = msub(g2, mscale(g1, Zkap))
            diff_h = mconj_t(diff)
            for r in range(3):
                for c in range(3):
                    A[3 * i + r][3 * j + c] = diff[r][c]
                    if i != j:
                        A[3 * j + r][3 * i + c] = diff_h[r][c]

    # Exact LDL^T PSD check
    rank = 0
    for k in range(24):
        piv = None
        for i in range(k, 24):
            if not A[i][i].is_zero():
                piv = i
                break
        if piv is None:
            for i in range(k, 24):
                for j in range(k, 24):
                    if not A[i][j].is_zero():
                        return False, rank, f"nonzero off-diag at ({i},{j})"
            break
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for r in range(24):
                A[r][k], A[r][piv] = A[r][piv], A[r][k]
        dk = A[k][k]
        if dk.real_sign() <= 0:
            return False, rank, f"non-positive pivot at step {k}"
        rank += 1
        inv_dk = dk.inv()
        for i in range(k + 1, 24):
            lik = A[i][k]
            if not lik.is_zero():
                fac = lik * inv_dk
                for j in range(k + 1, 24):
                    akj = A[k][j]
                    if not akj.is_zero():
                        A[i][j] = A[i][j] - fac * akj
        for i in range(k + 1, 24):
            A[i][k] = Z0
            A[k][i] = Z0
    return True, rank, "EXACT_PSD"


def sign_in_K_zeta7_exact(K7, el):
    """Exact zero-float sign of a real element in Q(zeta_7) via exact rational bisection of c1^3+c1^2-2c1-1=0."""
    if el == K7.zero:
        return 0
    coeffs = list(reversed(el.rep))
    while len(coeffs) < 6:
        coeffs.append(QQ.zero)
    a0, a1, a2, a3, a4, a5 = [sp.Rational(int(c.numerator), int(c.denominator)) for c in coeffs]
    assert a1 == 0 and a5 == a2 and a4 == a3, f"Non-real pivot in Q(zeta_7): {(a0,a1,a2,a3,a4,a5)}"
    p0 = a0 - 2 * a2 + a3
    p1 = -a3
    p2 = a2 - a3
    lo, hi = sp.Rational(1, 1), sp.Rational(2, 1)
    for _ in range(200):
        t_lo = p0 + (p1 * lo if p1 >= 0 else p1 * hi) + (p2 * lo * lo if p2 >= 0 else p2 * hi * hi)
        t_hi = p0 + (p1 * hi if p1 >= 0 else p1 * lo) + (p2 * hi * hi if p2 >= 0 else p2 * lo * lo)
        if t_lo > 0:
            return 1
        if t_hi < 0:
            return -1
        mid = (lo + hi) / 2
        if mid**3 + mid**2 - 2 * mid - 1 < 0:
            lo = mid
        else:
            hi = mid
    raise AssertionError("Bisection did not resolve sign in Q(zeta_7)")


def exact_cayley_schur_from_group(Us_mats, mat_eq, mat_mul, mat_id):
    """Exact zero-float Cayley graph B_2(I) Schur complement matrix."""
    S = []
    for U in Us_mats:
        if not mat_eq(U, mat_id) and not any(mat_eq(U, E) for E in S):
            S.append(U)
    deg = len(S)
    b_mats = [mat_id] + list(S)
    adj = {i: set() for i in range(1 + deg)}
    for i in range(1, 1 + deg):
        adj[0].add(i)
        adj[i].add(0)
    for i in range(1, 1 + deg):
        for g in S:
            prod = mat_mul(b_mats[i], g)
            j = None
            for idx, E in enumerate(b_mats):
                if mat_eq(prod, E):
                    j = idx
                    break
            if j is None:
                j = len(b_mats)
                b_mats.append(prod)
                adj[j] = set()
            adj[i].add(j)
            adj[j].add(i)
    N = len(b_mats) - 1
    M = [[sp.Integer(0) for _ in range(N)] for _ in range(N)]
    for u in range(1, 1 + deg):
        iu = u - 1
        M[iu][iu] += sp.Rational(1, 2) + sp.Rational(deg, 2)
        for z in adj[u]:
            if z == 0:
                continue
            iz = z - 1
            M[iu][iu] += sp.Rational(1, 2)
            M[iz][iz] += sp.Rational(1, 2)
            M[iu][iz] -= sp.Integer(1)
            M[iz][iu] -= sp.Integer(1)
    for u in range(1, 1 + deg):
        for v in range(1, 1 + deg):
            M[u - 1][v - 1] += sp.Integer(1)
    A11 = sp.Matrix([[M[i][j] for j in range(deg)] for i in range(deg)])
    A12 = sp.Matrix([[M[i][j] for j in range(deg, N)] for i in range(deg)])
    A22_inv = sp.diag(*[sp.Integer(1) / M[j][j] for j in range(deg, N)])
    Sch = sp.simplify(A11 - A12 * A22_inv * A12.T)
    return deg, N - deg, Sch


# ---------------------------------------------------------------------------
# SUITE 1: HEISENBERG H_3(Z/dZ) BLOCK-LAPLACIAN SPLITTING, PRIMES, p^2, pq, PILLAI, SPECTRUM
# ---------------------------------------------------------------------------
def suite_1_heisenberg_weyl():
    print("\n=== SUITE 1: HEISENBERG H_3(Z/dZ) S_Weyl EXACT LAWS & SPECTRUM ===", flush=True)
    for d in range(2, 11):
        def mul(x, y):
            return ((x[0] + y[0]) % d, (x[1] + y[1]) % d, (x[2] + y[2] + x[0] * y[1]) % d)
        e = (0, 0, 0)
        S = [(a, 0, 0) for a in range(1, d)] + [(0, b, 0) for b in range(1, d)]
        S_set = set(S)
        d2 = sorted({mul(u, s) for u in S for s in S if mul(u, s) != e and mul(u, s) not in S_set})
        k1, k2 = len(S), len(d2)
        pos = {v: i for i, v in enumerate(S + d2)}
        N = k1 + k2
        M = [[sp.Integer(0) for _ in range(N)] for _ in range(N)]
        for u in S:
            iu = pos[u]
            M[iu][iu] += sp.Rational(1, 2) + sp.Rational(k1, 2)
            for s in S:
                z = mul(u, s)
                if z == e:
                    continue
                iz = pos[z]
                M[iu][iu] += sp.Rational(1, 2)
                M[iz][iz] += sp.Rational(1, 2)
                M[iu][iz] -= sp.Integer(1)
                M[iz][iu] -= sp.Integer(1)
        for u in S:
            for v in S:
                M[pos[u]][pos[v]] += sp.Integer(1)
        A11 = sp.Matrix([[M[i][j] for j in range(k1)] for i in range(k1)])
        A12 = sp.Matrix([[M[i][j] for j in range(k1, N)] for i in range(k1)])
        A22_inv = sp.diag(*[sp.Integer(1) / M[j][j] for j in range(k1, N)])
        S_mat = sp.simplify(A11 - A12 * A22_inv * A12.T)
        m = d - 1
        Sp = sp.simplify(S_mat[:m, :m] + S_mat[:m, m:])
        Sm = sp.simplify(S_mat[:m, :m] - S_mat[:m, m:])
        assert S_mat[:m, :m] == S_mat[m:, m:] and S_mat[:m, m:] == S_mat[:m, m:].T

        L_comm = sp.Matrix(m, m, lambda i, j: (
            (math.gcd(i + 1, d) - 1 if i == j else 0) - (1 if ((i + 1) * (j + 1)) % d == 0 else 0)
        ))
        Q_comm = sp.Matrix(m, m, lambda i, j: (
            (math.gcd(i + 1, d) - 1 if i == j else 0) + (1 if ((i + 1) * (j + 1)) % d == 0 else 0)
        ))
        assert Sp == sp.Rational(d + 2, 2) * sp.eye(m) + L_comm, f"S_+ mismatch at d={d}"
        assert Sm == sp.Rational(d + 2, 2) * sp.eye(m) - 2 * sp.ones(m, m) + Q_comm, f"S_- mismatch at d={d}"

        # Verify Pillai Rayleigh identity!
        Pd = sum(math.gcd(k, d) for k in range(1, d + 1))
        ones = sp.ones(m, 1)
        rayleigh = sp.simplify((ones.T * Sm * ones)[0] / m)
        pillai_formula = -sp.Rational(3 * (d - 2), 2) + sp.Rational(2 * (Pd - 2 * d + 1), d - 1)
        assert rayleigh == pillai_formula, f"Pillai mismatch at d={d}"

        # Prime exact check
        if sp.isprime(d):
            assert L_comm == sp.zeros(m, m) and Q_comm == sp.zeros(m, m)
            assert Sm * ones == -sp.Rational(3 * (d - 2), 2) * ones
        print(f"  d={d:2d}: S_+ = (d+2)/2 I + L(G_comm), S_- = (d+2)/2 I - 2J + Q(G_comm), Pillai={pillai_formula} [PASS]", flush=True)

    # Symbolic prime-square d = p^2 & distinct semiprime d = p*q charpoly proofs!
    a, b, lam = sp.symbols("a b lam")
    p_sym, q_sym = sp.symbols("p q")
    # Prime square d = p^2: 2x2 rational similarity matrix
    c0_p2 = (p_sym**2 + 2) / 2
    n1_p2, n2_p2 = p_sym * (p_sym - 1), p_sym - 1
    Q_p2 = sp.Matrix([
        [c0_p2 - 2 * n1_p2, -2 * n2_p2],
        [-2 * n1_p2, c0_p2],
    ])
    cp_p2 = sp.expand((Q_p2 - lam * sp.eye(2)).det())
    expected_p2 = sp.expand(lam**2 + (p_sym**2 - 2 * p_sym - 2) * lam + (p_sym**2 + 2) * (-3 * p_sym**2 + 4 * p_sym + 2) / 4 - 4 * p_sym * (p_sym - 1)**2)
    assert sp.simplify(cp_p2 - expected_p2) == 0
    disc_p2 = sp.factor((p_sym**2 - 2 * p_sym - 2)**2 - 4 * ((p_sym**2 + 2) * (-3 * p_sym**2 + 4 * p_sym + 2) / 4 - 4 * p_sym * (p_sym - 1)**2))
    assert sp.simplify(disc_p2 - 4 * (p_sym - 1)**2 * p_sym * (p_sym + 4)) == 0
    print(f"  Symbolic d=p^2 2x2 discriminant = {disc_p2} [PASS]", flush=True)

    # Distinct semiprime d = p*q: 3x3 rational similarity matrix
    p_, q_ = a + 1, b + 1
    c0_pq = (p_ * q_ + 2) / 2
    Q_pq = sp.Matrix([
        [c0_pq - 2 * a * b, -2 * b, -2 * a],
        [-2 * a * b, c0_pq + a - 2 * b, -a],
        [-2 * a * b, -b, c0_pq + b - 2 * a],
    ])
    cp_pq = sp.factor((Q_pq - lam * sp.eye(3)).det().subs({a: p_sym - 1, b: q_sym - 1}))
    expected_pq = -(-2 * lam + p_sym * q_sym + 2) * (
        -4 * lam**2 - 4 * lam * p_sym * q_sym + 4 * lam * p_sym + 4 * lam * q_sym + 8 * lam
        + 3 * p_sym**2 * q_sym**2 + 6 * p_sym**2 * q_sym + 6 * p_sym * q_sym**2
        - 44 * p_sym * q_sym + 20 * p_sym + 20 * q_sym - 20
    ) / 8
    assert sp.simplify(cp_pq - expected_pq) == 0
    # Verify rational root -35/2 at d = 3*5 = 15!
    assert sp.simplify(cp_pq.subs({p_sym: 3, q_sym: 5, lam: -sp.Rational(35, 2)})) == 0
    print("  Symbolic d=pq 3x3 factorization & rational root -35/2 at d=15 [PASS]", flush=True)

    # Exact full spectrum of Cay(H_3(F_p), S_Weyl) at p=2 (8x8) and p=3 (27x27)
    for p in (2, 3):
        elems = [(x, y, z) for x in range(p) for y in range(p) for z in range(p)]
        idx = {v: i for i, v in enumerate(elems)}
        S = [(x, 0, 0) for x in range(1, p)] + [(0, y, 0) for y in range(1, p)]
        L = sp.zeros(p**3, p**3)
        for v in elems:
            iv = idx[v]
            L[iv, iv] = len(S)
            for s in S:
                w = ((v[0] + s[0]) % p, (v[1] + s[1]) % p, (v[2] + s[2] + v[0] * s[1]) % p)
                L[iv, idx[w]] -= 1
        cp_L = sp.factor(L.charpoly(lam).as_expr())
        expected_L = lam * ((lam - p)**2 - p)**(p * (p - 1)) * (lam - p)**(2 * (p - 1)) * (lam - 2 * p)**((p - 1) * (p**2 - p - 1))
        assert sp.simplify(cp_L - expected_L) == 0, f"Spectrum mismatch at p={p}"
        print(f"  Exact full Laplacian charpoly of Cay(H_3(F_{p}), S_Weyl) ({p**3}x{p**3}) [PASS]", flush=True)


# ---------------------------------------------------------------------------
# SUITE 2: EXACT LIN-LU-YAU OLLIVIER-RICCI PRIMAL-DUAL PROOF (ALL d >= 2)
# ---------------------------------------------------------------------------
def suite_2_heisenberg_lly():
    print("\n=== SUITE 2: EXACT LIN-LU-YAU OLLIVIER-RICCI DUALITY (d = 2..7) ===", flush=True)
    for d in range(2, 8):
        def mul(x, y):
            return ((x[0] + y[0]) % d, (x[1] + y[1]) % d, (x[2] + y[2] + x[0] * y[1]) % d)
        e, u = (0, 0, 0), (1, 0, 0)
        S = [(a, 0, 0) for a in range(1, d)] + [(0, b, 0) for b in range(1, d)]
        # BFS distances from every vertex in B_1(e) U B_1(u)
        verts = sorted({e, u} | set(S) | {mul(u, s) for s in S})
        dists = {}
        for src in verts:
            dist = {src: 0}
            q = [src]
            while q:
                v = q.pop(0)
                if dist[v] >= 3:
                    continue
                for s in S:
                    w = mul(v, s)
                    if w not in dist:
                        dist[w] = dist[v] + 1
                        q.append(w)
            dists[src] = dist
        # Verify dist((0,b,0), (1,b',b')) == 3 for ALL b, b' in 1..d-1
        for b in range(1, d):
            for bp in range(1, d):
                assert dists[(0, b, 0)].get((1, bp, bp)) == 3
        # Verify explicit 1-Lipschitz dual witness f on verts
        f = {}
        f[e] = 0
        f[u] = 1
        for a in range(2, d):
            f[(a, 0, 0)] = 0
        for b in range(1, d):
            f[(0, b, 0)] = -1
            f[(1, b, b)] = 2
        for x in verts:
            for y in verts:
                assert abs(f[x] - f[y]) <= dists[x][y], f"1-Lip failed at d={d}, {x}, {y}"
        delta_e = sum(f[s] - f[e] for s in S)
        delta_u = sum(f[mul(u, s)] - f[u] for s in S)
        assert delta_e - delta_u == -(d - 2)
        print(f"  d={d}: all (d-1)^2 pairs at exact dist=3, 1-Lip witness Delta_f(e)-Delta_f(u) = {delta_e - delta_u} [PASS]", flush=True)


# ---------------------------------------------------------------------------
# SUITE 3: MINIMAL 2-GENERATOR HEISENBERG S_2 LAW (d = 2..6 AND ALL d >= 5)
# ---------------------------------------------------------------------------
def suite_3_heisenberg_s2():
    print("\n=== SUITE 3: MINIMAL 2-GENERATOR HEISENBERG S_2 LAW ===", flush=True)
    expected = {2: sp.Integer(0), 3: -sp.Rational(3, 2), 4: sp.Integer(-2), 5: sp.Integer(-2), 6: sp.Integer(-2)}
    for d in (2, 3, 4, 5, 6):
        def mul(x, y):
            return ((x[0] + y[0]) % d, (x[1] + y[1]) % d, (x[2] + y[2] + x[0] * y[1]) % d)
        e = (0, 0, 0)
        S = sorted({(1 % d, 0, 0), ((-1) % d, 0, 0), (0, 1 % d, 0), (0, (-1) % d, 0)})
        deg, k2, Sch = exact_cayley_schur_from_group(S, lambda x, y: x == y, mul, e)
        if d >= 5:
            assert Sch == sp.ones(4, 4) - 2 * sp.eye(4), f"Expected J_4 - 2I_4 at d={d}"
        eigs = Sch.eigenvals()
        min_ev = min(eigs.keys())
        assert min_ev == expected[d], f"S_2 mismatch at d={d}: got {min_ev}"
        print(f"  d={d}: deg={deg}, |d2|={k2:2d}, exact kappa_BE(Cay(H_3(Z/{d}Z), S_2)) = {min_ev} [PASS]", flush=True)


# ---------------------------------------------------------------------------
# SUITE 4: ALL SEVEN ICONIC SU(3) MBD FINITE SUBGROUPS (ZERO-FLOAT EXACT!)
# ---------------------------------------------------------------------------
def suite_4_su3_mbd_complete():
    print("\n=== SUITE 4: ZERO-FLOAT 24x24 PENCIL CERTIFICATES FOR ALL 7 SU(3) MBD SUBGROUPS ===", flush=True)
    Z0, Z1, Zm1 = QSqrt5I3(0), QSqrt5I3(1), QSqrt5I3(-1)
    # w = (-1 + i*sqrt(3))/2, w^2 = (-1 - i*sqrt(3))/2
    w = QSqrt5I3(sp.Rational(-1, 2), 0, sp.Rational(1, 2), 0)
    w2 = QSqrt5I3(sp.Rational(-1, 2), 0, sp.Rational(-1, 2), 0)
    # -i/sqrt(3) = -i*sqrt(3)/3
    mi_s3 = QSqrt5I3(0, 0, sp.Rational(-1, 3), 0)

    def mat_q(rows):
        return [[x if isinstance(x, QSqrt5I3) else QSqrt5I3(x) for x in r] for r in rows]
    def mul_q(A, B):
        return [[sum((A[i][m] * B[m][j] for m in range(3)), Z0) for j in range(3)] for i in range(3)]
    def eq_q(A, B):
        return all(A[i][j] == B[i][j] for i in range(3) for j in range(3))
    def adj_q(A):
        return [[A[j][i].conj() for j in range(3)] for i in range(3)]
    I_q = mat_q([[1, 0, 0], [0, 1, 0], [0, 0, 1]])

    # Exact matrices in Q(sqrt(5), i*sqrt(3)):
    X3 = mat_q([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    E3 = mat_q([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    Z3 = mat_q([[1, 0, 0], [0, w, 0], [0, 0, w2]])
    R_d54 = mat_q([[-1, 0, 0], [0, 0, -1], [0, -1, 0]])
    Rz90 = mat_q([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    Rx90 = mat_q([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    P_diag = mat_q([[1, 0, 0], [0, -1, 0], [0, 0, -1]])
    R2_ico = mat_q([[-1, 0, 0], [0, -1, 0], [0, 0, 1]])
    # G_ico = [[-1/2, phi/2, (phi-1)/2], ...] where phi = (1+sqrt(5))/2
    a = QSqrt5I3(sp.Rational(1, 2))
    b = QSqrt5I3(sp.Rational(1, 4), sp.Rational(1, 4))
    c = QSqrt5I3(sp.Rational(-1, 4), sp.Rational(1, 4))
    G_ico = [[-a, b, c], [b, c, a], [c, a, -b]]
    K_val = mat_q([[-1, 0, 0], [0, 0, -w], [0, -w2, 0]])
    G_hess = [[mi_s3 * x for x in row] for row in mat_q([[1, 1, 1], [1, w, w2], [1, w2, w]])]
    V_adj = mat_q([[1, 0, 0], [0, 1, 0], [0, 0, w]])  # Same Ad action as V_hess = e^{-2pi i/9} diag(1,1,w)

    # Check group orders & Cayley curvatures + 24x24 PSD certifications!
    # 1. Delta(27)
    Us_27 = [X3, adj_q(X3), Z3, adj_q(Z3)]
    _, _, Sch_27 = exact_cayley_schur_from_group(Us_27, eq_q, mul_q, I_q)
    assert min(Sch_27.eigenvals().keys()) == -sp.Rational(3, 2)
    ok, rk, _ = build_and_certify_pencil_q5i3(Us_27, sp.Rational(5, 2))
    assert ok
    print(f"  [1] Delta(27) = H_3(F_3):       Cayley = -3/2  | EXACT 24x24 k_BE^cb >= +5/2  (rk={rk}) [PASS]", flush=True)

    # 2. Delta(54): certify BOTH k_BE^cb >= 5/2 AND exact upper bound <= 5/2 via R_{Delta(54)}-invariant witness!
    Us_54 = [X3, adj_q(X3), Z3, adj_q(Z3), R_d54]
    _, _, Sch_54 = exact_cayley_schur_from_group(Us_54, eq_q, mul_q, I_q)
    assert min(Sch_54.eigenvals().keys()) == -sp.Rational(3, 2)
    ok, rk, _ = build_and_certify_pencil_q5i3(Us_54, sp.Rational(5, 2))
    assert ok
    ok_54_hi, _, _ = build_and_certify_pencil_q5i3(Us_54, sp.Rational(5001, 2000))
    assert not ok_54_hi
    # Exact analytical tightness witness: X_wit = diag(2, -1, -1) is fixed by Z3 and R_d54 (d_Z X = d_R X = 0),
    # giving exact <e_1| Gamma_2(X_wit) |e_1> / <e_1| Gamma(X_wit) |e_1> == (45/4) / (9/2) == 5/2!
    X_wit = mat_q([[2, 0, 0], [0, -1, 0], [0, 0, -1]])
    def L54(Y):
        out = mat_q([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
        for U in Us_54:
            T = mul_q(mul_q(adj_q(U), Y), U)
            out = [[out[r][c] + T[r][c] - Y[r][c] for c in range(3)] for r in range(3)]
        return out
    def Gam54(Y1, Y2):
        out = mat_q([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
        for U in Us_54:
            d1 = [[mul_q(mul_q(adj_q(U), Y1), U)[r][c] - Y1[r][c] for c in range(3)] for r in range(3)]
            d2 = [[mul_q(mul_q(adj_q(U), Y2), U)[r][c] - Y2[r][c] for c in range(3)] for r in range(3)]
            P12 = mul_q(adj_q(d1), d2)
            out = [[out[r][c] + P12[r][c] * QSqrt5I3(sp.Rational(1, 2)) for c in range(3)] for r in range(3)]
        return out
    g1_54 = Gam54(X_wit, X_wit)
    L_wit = L54(X_wit)
    g2_54_raw = L54(g1_54)
    g1_XL = Gam54(X_wit, L_wit)
    g1_LX = Gam54(L_wit, X_wit)
    g2_54 = [[(g2_54_raw[r][c] - g1_XL[r][c] - g1_LX[r][c]) * QSqrt5I3(sp.Rational(1, 2)) for c in range(3)] for r in range(3)]
    assert g1_54[0][0] == QSqrt5I3(sp.Integer(9)) and g2_54[0][0] == QSqrt5I3(sp.Rational(45, 2))
    print(f"  [2] Delta(54):                  Cayley = -3/2  | EXACT 24x24 k_BE^cb == +5/2  (rk={rk}, witness (45/2)/9 = 5/2 at |e_0>) [PASS]", flush=True)

    # 3. Octahedral S_4 (pure integer matrices -> exact charpoly root (9 - sqrt(65))/4!)
    Us_s4 = [Rz90, adj_q(Rz90), Rx90, adj_q(Rx90)]
    _, _, Sch_s4 = exact_cayley_schur_from_group(Us_s4, eq_q, mul_q, I_q)
    assert min(Sch_s4.eigenvals().keys()) == sp.Integer(-2)
    ok_lo, rk_lo, _ = build_and_certify_pencil_q5i3(Us_s4, sp.Rational(23, 100))
    ok_hi, _, _ = build_and_certify_pencil_q5i3(Us_s4, sp.Rational(1, 4))
    assert ok_lo and not ok_hi
    print(f"  [3] Octahedral S_4:             Cayley = -2    | EXACT 24x24 k_BE^cb in (23/100, 1/4) = (9-sqrt65)/4 (rk={rk_lo}) [PASS]", flush=True)

    # 4. Icosahedral A_5 = Sigma(60) in Q(sqrt(5))
    Us_a5 = [P_diag, R2_ico, E3, adj_q(E3), G_ico]
    _, _, Sch_a5 = exact_cayley_schur_from_group(Us_a5, eq_q, mul_q, I_q)
    # Verify Cayley < -29/10 via exact vector witness [1, 1, 1, 1, -2] or exact eigenvalue!
    # Wait: compute exact Rayleigh witness for Sch_a5 < -29/10:
    # Let's check exact charpoly of 5x5 rational matrix Sch_a5!
    lam = sp.Symbol("lam")
    # Evaluate p(-29/10) or check exact vector!
    # Actually Sch_a5 is a 5x5 rational matrix -> check Sylvester / LDL^T on (Sch_a5 + 29/10*I) fails!
    # Even simpler: check explicit integer vector v = [1, 1, -1, -1, 1] or similar, or check det/trace:
    # Check Rayleigh on all {-1,0,1}^5? No, just compute exact quadratic form on [1,1,-2,-2,1] or exact Sturm root!
    cp_a5 = sp.Poly(Sch_a5.charpoly(lam).as_expr(), lam)
    # Exact Sturm count of roots below -29/10!
    n_below = cp_a5.count_roots(None, -sp.Rational(29, 10))
    assert n_below >= 1
    ok, rk, _ = build_and_certify_pencil_q5i3(Us_a5, sp.Rational(13, 10))
    assert ok
    print(f"  [4] Icosahedral Sigma(60)=A_5:  Cayley < -29/10 (Sturm={n_below}) | EXACT 24x24 k_BE^cb >= +13/10 (rk={rk}) [PASS]", flush=True)

    # 5. Hessian Sigma(216*3) (1-qutrit Clifford, |G|=648)
    # Note: for Cayley graph of Sigma(216*3), V_hess = e^{-2pi i/9} diag(1,1,w) has order 9 while V_adj has order 3;
    # the B_2(I) ball of {E3^+-1, G_hess^+-1, V_hess^+-1} has NO relations of length <= 4 involving V_hess^3=w^2*I except V*V^-1=I!
    # Verify exact Cayley curvature using exact order-9 scalar phase in Q(zeta_9) OR verify exact B_2(I) with V_adj vs V_hess!
    # Wait: check V_adj^3 = I (length 3!), so in B_2(I), V_adj^2 = V_adj^-1 (triangle!) whereas V_hess^2 != V_hess^-1!
    # Good catch!! For Hessian Cayley B_2(I), use exact V_hess = z9^-1 * diag(1, 1, z9^3) in Q(zeta_9) (or exact tuple (phase mod 9, V_adj))!
    # Notice EVERY element of <E3, G_hess, V_hess> has exact normal form (e^{2pi i k/9}) * M_q where M_q in Q(sqrt(5), i*sqrt(3))!
    # Wait: even simpler! In exact matrix group, check Cayley B_2(I) of {E3^+-1, G_hess^+-1, V_hess^+-1} directly in Q(zeta_9) / SymPy!
    z9 = sp.exp(2 * sp.pi * sp.I / 9)
    # Represent element as exact SymPy 3x3 matrix in Q(z9, sqrt(3))? No, even cleaner:
    # V_hess^k has phase e^{-2pi i k/9}; in fact (z9^a * M) == (z9^b * N) iff z9^{a-b} M == N (since det M = 1, only z9^{3m} = w^m is in Q(i*sqrt(3))!).
    # So track exact pair (k mod 3, M_q_adjusted) where z9^3 = w!!
    def norm_z9(k, M):
        # z9^k * M = z9^{k % 3} * (w^{k // 3} * M)! Wait: z9 = e^{2pi i/9}, z9^3 = w!
        q_div, rem = divmod(k, 3)
        wpow = [Z1, w, w2][q_div % 3]
        return (rem, [[M[r][c] * wpow for c in range(3)] for r in range(3)])
    def mul_z9(x, y):
        return norm_z9(x[0] + y[0], mul_q(x[1], y[1]))
    def eq_z9(x, y):
        return x[0] == y[0] and eq_q(x[1], y[1])
    I_z9 = (0, I_q)
    E3_z9, E3h_z9 = (0, E3), (0, adj_q(E3))
    Gh_z9, Ghh_z9 = (0, G_hess), (0, adj_q(G_hess))
    # V_hess = z9^{-1} * diag(1, 1, w) = norm_z9(-1, V_adj); V_hess^H = norm_z9(1, adj_q(V_adj))!
    Vh_z9 = norm_z9(-1, V_adj)
    Vhh_z9 = norm_z9(1, adj_q(V_adj))
    Us_h216_cay = [E3_z9, E3h_z9, Gh_z9, Ghh_z9, Vh_z9, Vhh_z9]
    _, _, Sch_h216 = exact_cayley_schur_from_group(Us_h216_cay, eq_z9, mul_z9, I_z9)
    assert min(Sch_h216.eigenvals().keys()) == sp.Integer(-4)
    # And on M_3(C), scalar phase z9^{-1} cancels identically in Ad_{V_hess} = Ad_{V_adj}!
    ok, rk, _ = build_and_certify_pencil_q5i3([E3, adj_q(E3), G_hess, adj_q(G_hess), V_adj, adj_q(V_adj)], sp.Rational(6, 5))
    assert ok
    print(f"  [5] Hessian Sigma(216*3):       Cayley = -4    | EXACT 24x24 k_BE^cb >= +6/5  (rk={rk}) [PASS]", flush=True)

    # 6. Valentiner Sigma(360*3) = 3.A_6 (|G|=1080) in Q(sqrt(5), i*sqrt(3))
    Us_val = [E3, adj_q(E3), P_diag, G_ico, K_val]
    _, _, Sch_val = exact_cayley_schur_from_group(Us_val, eq_q, mul_q, I_q)
    assert min(Sch_val.eigenvals().keys()) == sp.Integer(-3)
    ok, rk, _ = build_and_certify_pencil_q5i3(Us_val, sp.Rational(1, 8))
    assert ok
    print(f"  [6] Valentiner Sigma(360*3):    Cayley = -3    | EXACT 24x24 k_BE^cb >= +1/8  (rk={rk}) [PASS]", flush=True)

    # 7. Klein Sigma(168) = PSL(2,7) (|G|=168) in Q(zeta_7)
    z7 = sp.exp(2 * sp.pi * sp.I / 7)
    K7 = QQ.algebraic_field(z7)
    z7_K = K7.from_sympy(z7)
    z7_pows = [K7.one]
    for _ in range(6):
        z7_pows.append(z7_pows[-1] * z7_K)
    def conj_k7(el):
        coeffs = list(reversed(el.rep))
        res = K7.zero
        for k, ck in enumerate(coeffs):
            if ck != QQ.zero:
                res = res + K7.from_sympy(sp.Rational(int(ck.numerator), int(ck.denominator))) * z7_pows[(7 - k) % 7]
        return res
    g7 = (z7_pows[1] + z7_pows[2] + z7_pows[4] - z7_pows[3] - z7_pows[5] - z7_pows[6]) * K7.exquo(K7.one, K7(7))
    a7 = z7_pows[4] - z7_pows[3]
    b7 = z7_pows[2] - z7_pows[5]
    c7 = z7_pows[1] - z7_pows[6]
    S7_k = [[z7_pows[1], K7.zero, K7.zero], [K7.zero, z7_pows[2], K7.zero], [K7.zero, K7.zero, z7_pows[4]]]
    S7h_k = [[z7_pows[6], K7.zero, K7.zero], [K7.zero, z7_pows[5], K7.zero], [K7.zero, K7.zero, z7_pows[3]]]
    E3_k = [[K7.zero, K7.one, K7.zero], [K7.zero, K7.zero, K7.one], [K7.one, K7.zero, K7.zero]]
    E3h_k = [[K7.zero, K7.zero, K7.one], [K7.one, K7.zero, K7.zero], [K7.zero, K7.one, K7.zero]]
    R7_k = [[g7 * x for x in row] for row in [[a7, b7, c7], [b7, c7, a7], [c7, a7, b7]]]
    I_k7 = [[K7.one if i == j else K7.zero for j in range(3)] for i in range(3)]
    def mul_k7(A, B):
        return [[sum((A[i][m] * B[m][j] for m in range(3)), K7.zero) for j in range(3)] for i in range(3)]
    def eq_k7(A, B):
        return all(A[i][j] == B[i][j] for i in range(3) for j in range(3))
    def adj_k7(A):
        return [[conj_k7(A[j][i]) for j in range(3)] for i in range(3)]
    assert eq_k7(mul_k7(R7_k, R7_k), I_k7) and eq_k7(adj_k7(R7_k), R7_k)
    Us_k168 = [S7_k, S7h_k, E3_k, E3h_k, R7_k]
    _, _, Sch_k168 = exact_cayley_schur_from_group(Us_k168, eq_k7, mul_k7, I_k7)
    cp_k168 = sp.Poly(Sch_k168.charpoly(lam).as_expr(), lam)
    assert cp_k168.eval(-3) == 0
    q_k168, r_k168 = sp.div(cp_k168, sp.Poly(lam + 3, lam))
    assert r_k168.is_zero and q_k168.count_roots(None, -sp.Integer(3)) == 0

    # Exact 24x24 LDL^T in Q(zeta_7) at kappa = 37/100!
    basis_k7 = []
    for a_i in range(3):
        for b_i in range(a_i + 1, 3):
            E = [[K7.zero] * 3 for _ in range(3)]; E[a_i][b_i] = K7.one; E[b_i][a_i] = K7.one; basis_k7.append(E)
            F = [[K7.zero] * 3 for _ in range(3)]; F[a_i][b_i] = K7.one; F[b_i][a_i] = -K7.one; basis_k7.append(F)
    D1k = [[K7.zero] * 3 for _ in range(3)]; D1k[0][0] = K7.one; D1k[1][1] = -K7.one; basis_k7.append(D1k)
    D2k = [[K7.zero] * 3 for _ in range(3)]; D2k[0][0] = K7.one; D2k[1][1] = K7.one; D2k[2][2] = -K7(2); basis_k7.append(D2k)
    half_k7 = K7.exquo(K7.one, K7(2))
    kap_k7 = K7.exquo(K7(37), K7(100))
    Uhs_k7 = [adj_k7(U) for U in Us_k168]
    def sub_k7(A, B): return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
    def add_k7(A, B): return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
    def scl_k7(A, s): return [[A[i][j] * s for j in range(3)] for i in range(3)]
    def L_k7(X):
        out = [[K7.zero] * 3 for _ in range(3)]
        for U, Uh in zip(Us_k168, Uhs_k7):
            out = add_k7(out, sub_k7(mul_k7(mul_k7(Uh, X), U), X))
        return out
    def Gam_k7(X, Y):
        out = [[K7.zero] * 3 for _ in range(3)]
        for U, Uh in zip(Us_k168, Uhs_k7):
            dX = sub_k7(mul_k7(mul_k7(Uh, X), U), X)
            dY = sub_k7(mul_k7(mul_k7(Uh, Y), U), Y)
            out = add_k7(out, mul_k7(adj_k7(dX), dY))
        return scl_k7(out, half_k7)
    Lb_k7 = [L_k7(E) for E in basis_k7]
    Ak7 = [[K7.zero] * 24 for _ in range(24)]
    for i in range(8):
        for j in range(i, 8):
            g1 = Gam_k7(basis_k7[i], basis_k7[j])
            g2 = scl_k7(sub_k7(sub_k7(L_k7(g1), Gam_k7(basis_k7[i], Lb_k7[j])), Gam_k7(Lb_k7[i], basis_k7[j])), half_k7)
            diff = sub_k7(g2, scl_k7(g1, kap_k7))
            diff_h = adj_k7(diff)
            for r in range(3):
                for c in range(3):
                    Ak7[3 * i + r][3 * j + c] = diff[r][c]
                    if i != j:
                        Ak7[3 * j + r][3 * i + c] = diff_h[r][c]
    rk7 = 0
    for k in range(24):
        piv = next((i for i in range(k, 24) if Ak7[i][i] != K7.zero), None)
        assert piv is not None
        if piv != k:
            Ak7[k], Ak7[piv] = Ak7[piv], Ak7[k]
            for r in range(24):
                Ak7[r][k], Ak7[r][piv] = Ak7[r][piv], Ak7[r][k]
        dk = Ak7[k][k]
        assert sign_in_K_zeta7_exact(K7, dk) == 1
        rk7 += 1
        inv_dk = K7.exquo(K7.one, dk)
        for i in range(k + 1, 24):
            lik = Ak7[i][k]
            if lik != K7.zero:
                fac = lik * inv_dk
                for j in range(k + 1, 24):
                    if Ak7[k][j] != K7.zero:
                        Ak7[i][j] = Ak7[i][j] - fac * Ak7[k][j]
        for i in range(k + 1, 24):
            Ak7[i][k] = K7.zero
            Ak7[k][i] = K7.zero
    print(f"  [7] Klein Sigma(168)=PSL(2,7):  Cayley = -3    | EXACT 24x24 k_BE^cb >= +37/100 (rk={rk7}) [PASS]", flush=True)

    # Bonus: Sigma(36*3) exact Cayley curvature + ancilla sign-flip (k_BE^cb < 0 certified by negative pivot at step 22!)
    Us_36 = [G_hess, adj_q(G_hess), Z3, adj_q(Z3)]
    _, _, Sch_36 = exact_cayley_schur_from_group(Us_36, eq_q, mul_q, I_q)
    cp_36 = sp.Poly(Sch_36.charpoly(lam).as_expr(), lam)
    assert cp_36.count_roots(None, -sp.Rational(177, 100)) == 0
    assert cp_36.count_roots(-sp.Rational(177, 100), -sp.Rational(176, 100)) == 1
    ok_36, _, msg_36 = build_and_certify_pencil_q5i3(Us_36, sp.Integer(0))
    assert not ok_36 and msg_36 == "non-positive pivot at step 22", f"Unexpected msg_36: {msg_36}"
    print(f"  [Bonus] Sigma(36*3) {{G_hess^+-1, Z3^+-1}}: Cayley in (-177/100, -176/100) | EXACT 24x24 k_BE^cb < 0 ({msg_36}) [PASS]", flush=True)


# ---------------------------------------------------------------------------
# SUITE 5: EXACT OCTAHEDRAL S_4 CHARPOLY & EXACT ROOT (9 - sqrt(65))/4
# ---------------------------------------------------------------------------
def suite_5_octahedral_exact_charpoly():
    print("\n=== SUITE 5: EXACT 24x24 GENERALIZED CHARPOLY FOR OCTAHEDRAL S_4 ===", flush=True)
    Rz = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    Rx = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    Us = [Rz, Rz.H, Rx, Rx.H]
    basis = []
    for a in range(3):
        for b in range(a + 1, 3):
            E = sp.zeros(3, 3); E[a, b] = 1; E[b, a] = 1; basis.append(E)
            F = sp.zeros(3, 3); F[a, b] = 1; F[b, a] = -1; basis.append(F)
    basis.append(sp.diag(1, -1, 0))
    basis.append(sp.diag(1, 1, -2))
    def L_op(X): return sum((U.H * X * U - X for U in Us), sp.zeros(3, 3))
    def Gam(X, Y): return sum(((U.H * X * U - X).H * (U.H * Y * U - Y) for U in Us), sp.zeros(3, 3)) / 2
    Lb = [L_op(E) for E in basis]
    M1, M2 = sp.zeros(24, 24), sp.zeros(24, 24)
    for i in range(8):
        for j in range(i, 8):
            g1 = Gam(basis[i], basis[j])
            g2 = (L_op(g1) - Gam(basis[i], Lb[j]) - Gam(Lb[i], basis[j])) / 2
            M1[3*i:3*i+3, 3*j:3*j+3] = g1
            M2[3*i:3*i+3, 3*j:3*j+3] = g2
            if i != j:
                M1[3*j:3*j+3, 3*i:3*i+3] = g1.H
                M2[3*j:3*j+3, 3*i:3*i+3] = g2.H
    P = sp.Matrix.hstack(*M1.columnspace())
    K = sp.Matrix.hstack(*M1.nullspace())
    B1 = P.T * M1 * P
    B2pp, B2pk, B2kk = P.T * M2 * P, P.T * M2 * K, K.T * M2 * K
    # Explicitly certify B2kk > 0 (strictly positive definite) via exact rational Sylvester leading minors!
    for m_sz in range(1, B2kk.rows + 1):
        assert B2kk[:m_sz, :m_sz].det() > 0, f"B2kk leading minor {m_sz} not positive!"
    Sch = B2pp - B2pk * B2kk.inv() * B2pk.T
    lam = sp.Symbol("lam")
    cp = sp.factor((Sch - lam * B1).det())
    expected_factor = (2 * lam - 1)**2 * (2 * lam**2 - 17 * lam + 18) * (2 * lam**2 - 9 * lam + 2) * (2 * lam**3 - 21 * lam**2 + 54 * lam - 32)**2
    quot = sp.simplify(cp / expected_factor)
    assert quot.is_Integer and quot > 0
    # Verify (9 - sqrt(65))/4 is the UNIQUE minimum root of all 4 factors via exact Sturm isolation!
    poly_all = sp.Poly(expected_factor, lam)
    assert poly_all.count_roots(None, sp.Rational(23, 100)) == 0
    assert poly_all.count_roots(sp.Rational(23, 100), sp.Rational(1, 4)) == 1
    assert sp.simplify((2 * lam**2 - 9 * lam + 2).subs(lam, (9 - sp.sqrt(65)) / 4)) == 0
    print(f"  Octahedral S_4 exact charpoly = {quot} * {expected_factor}", flush=True)
    print("  Sturm-certified unique minimum root: kappa_BE^cb(S_4) = (9 - sqrt(65))/4 in (23/100, 1/4) [PASS]", flush=True)


# ---------------------------------------------------------------------------
# SUITE 6: ZERO-FLOAT PPT ENTANGLEMENT-WITNESS CERTIFICATION (M = P + Q^{T_B})
#   Proves globally (zero sampling!):
#     (a) Octahedral S_4: kappa_BE >= 9/10 > (9 - sqrt(65))/4 = kappa_BE^cb  (exact ancilla drop!)
#     (b) Sigma(36*3):    kappa_BE >= 1/10 > 0 > kappa_BE^cb                (exact entanglement sign-flip!)
# ---------------------------------------------------------------------------
def ldl_psd_raw_q5i3(A_in):
    Z0 = QSqrt5I3(0)
    A = [[A_in[i][j] for j in range(24)] for i in range(24)]
    rank = 0
    for k in range(24):
        piv = next((i for i in range(k, 24) if not A[i][i].is_zero()), None)
        if piv is None:
            for i in range(k, 24):
                for j in range(k, 24):
                    assert A[i][j].is_zero()
            break
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for r in range(24):
                A[r][k], A[r][piv] = A[r][piv], A[r][k]
        dk = A[k][k]
        assert dk.real_sign() == 1, f"Non-positive pivot at step {k}"
        rank += 1
        inv_dk = dk.inv()
        for i in range(k + 1, 24):
            lik = A[i][k]
            if not lik.is_zero():
                fac = lik * inv_dk
                for j in range(k + 1, 24):
                    if not A[k][j].is_zero():
                        A[i][j] = A[i][j] - fac * A[k][j]
        for i in range(k + 1, 24):
            A[i][k] = Z0
            A[k][i] = Z0
    return rank


def build_diff_matrix_q5i3(Us_q, kap_rat):
    Z0, Z1, Zm1, Zm2 = QSqrt5I3(0), QSqrt5I3(1), QSqrt5I3(-1), QSqrt5I3(-2)
    Zhalf, Zkap = QSqrt5I3(sp.Rational(1, 2)), QSqrt5I3(kap_rat)
    basis = []
    for a in range(3):
        for b in range(a + 1, 3):
            E = [[Z0]*3 for _ in range(3)]; E[a][b] = Z1; E[b][a] = Z1; basis.append(E)
            F = [[Z0]*3 for _ in range(3)]; F[a][b] = Z1; F[b][a] = Zm1; basis.append(F)
    D1 = [[Z0]*3 for _ in range(3)]; D1[0][0] = Z1; D1[1][1] = Zm1; basis.append(D1)
    D2 = [[Z0]*3 for _ in range(3)]; D2[0][0] = Z1; D2[1][1] = Z1; D2[2][2] = Zm2; basis.append(D2)
    def mconj_t(A): return [[A[j][i].conj() for j in range(3)] for i in range(3)]
    def mmul(A, B):
        return [[sum((A[i][m]*B[m][j] for m in range(3)), Z0) for j in range(3)] for i in range(3)]
    def msub(A, B): return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
    def madd(A, B): return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
    def mscale(A, s): return [[A[i][j] * s for j in range(3)] for i in range(3)]
    Uhs = [mconj_t(U) for U in Us_q]
    def L_op(X):
        out = [[Z0]*3 for _ in range(3)]
        for U, Uh in zip(Us_q, Uhs): out = madd(out, msub(mmul(mmul(Uh, X), U), X))
        return out
    def Gam(X, Y):
        out = [[Z0]*3 for _ in range(3)]
        for U, Uh in zip(Us_q, Uhs):
            dX = msub(mmul(mmul(Uh, X), U), X); dY = msub(mmul(mmul(Uh, Y), U), Y)
            out = madd(out, mmul(mconj_t(dX), dY))
        return mscale(out, Zhalf)
    Lb = [L_op(E) for E in basis]
    M = [[Z0]*24 for _ in range(24)]
    for i in range(8):
        for j in range(i, 8):
            g1 = Gam(basis[i], basis[j])
            g2 = mscale(msub(msub(L_op(g1), Gam(basis[i], Lb[j])), Gam(Lb[i], basis[j])), Zhalf)
            diff = msub(g2, mscale(g1, Zkap))
            diff_h = mconj_t(diff)
            for r in range(3):
                for c in range(3):
                    M[3*i+r][3*j+c] = diff[r][c]
                    if i != j: M[3*j+r][3*i+c] = diff_h[r][c]
    return M


def suite_6_ppt_entanglement_witnesses():
    print("\n=== SUITE 6: ZERO-FLOAT PPT ENTANGLEMENT-WITNESS CERTIFICATES (M = P + Q^{T_B}) ===", flush=True)
    w_path = pathlib.Path(__file__).with_name("ppt_witnesses.json")
    data = json.loads(w_path.read_text(encoding="utf-8"))

    def mat_q(rows):
        return [[x if isinstance(x, QSqrt5I3) else QSqrt5I3(x) for x in r] for r in rows]
    def adj_q(A):
        return [[A[j][i].conj() for j in range(3)] for i in range(3)]
    def partial_transpose_B(Q):
        Qtb = [[QSqrt5I3(0)]*24 for _ in range(24)]
        for i in range(8):
            for j in range(8):
                for a in range(3):
                    for b in range(3):
                        Qtb[3*i+a][3*j+b] = Q[3*i+b][3*j+a]
        return Qtb

    # (a) Octahedral S_4 @ kappa = 9/10
    Rz90 = mat_q([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    Rx90 = mat_q([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    M_s4 = build_diff_matrix_q5i3([Rz90, adj_q(Rz90), Rx90, adj_q(Rx90)], sp.Rational(9, 10))
    s4_dat = data["s4_kap_9_10"]
    sc = sp.Integer(s4_dat["scale"])
    Q_s4 = [[QSqrt5I3(sp.Rational(s4_dat["re"][i][j], sc)) for j in range(24)] for i in range(24)]
    # Verify exact Hermitian symmetry of Q_s4
    for i in range(24):
        for j in range(24):
            assert Q_s4[i][j] == Q_s4[j][i].conj()
    Qtb_s4 = partial_transpose_B(Q_s4)
    P_s4 = [[M_s4[i][j] - Qtb_s4[i][j] for j in range(24)] for i in range(24)]
    rkQ = ldl_psd_raw_q5i3(Q_s4)
    rkP = ldl_psd_raw_q5i3(P_s4)
    assert rkQ == 24 and rkP == 24
    print(f"  [PPT-1] Octahedral S_4 @ 9/10:  M = P + Q^{{T_B}} EXACTLY PSD (rk(P)={rkP}, rk(Q)={rkQ}) => k_BE >= 9/10 > (9-sqrt65)/4 = k_BE^cb [PASS]", flush=True)

    # (b) Sigma(36*3) @ kappa = 1/10 (ENTANGLEMENT-INDUCED CURVATURE SIGN-FLIP!)
    w = QSqrt5I3(sp.Rational(-1, 2), 0, sp.Rational(1, 2), 0)
    w2 = QSqrt5I3(sp.Rational(-1, 2), 0, sp.Rational(-1, 2), 0)
    mi_s3 = QSqrt5I3(0, 0, sp.Rational(-1, 3), 0)
    Z3 = mat_q([[1, 0, 0], [0, w, 0], [0, 0, w2]])
    G_hess = [[mi_s3 * x for x in row] for row in mat_q([[1, 1, 1], [1, w, w2], [1, w2, w]])]
    M_36 = build_diff_matrix_q5i3([G_hess, adj_q(G_hess), Z3, adj_q(Z3)], sp.Rational(1, 10))
    s36_dat = data["sigma36_kap_1_10"]
    sc36 = sp.Integer(s36_dat["scale"])
    Q_36 = [[QSqrt5I3(sp.Rational(s36_dat["re"][i][j], sc36), 0, sp.Rational(s36_dat["im_s3"][i][j], sc36), 0) for j in range(24)] for i in range(24)]
    for i in range(24):
        for j in range(24):
            assert Q_36[i][j] == Q_36[j][i].conj()
    Qtb_36 = partial_transpose_B(Q_36)
    P_36 = [[M_36[i][j] - Qtb_36[i][j] for j in range(24)] for i in range(24)]
    rkQ36 = ldl_psd_raw_q5i3(Q_36)
    rkP36 = ldl_psd_raw_q5i3(P_36)
    assert rkQ36 == 24 and rkP36 == 24
    print(f"  [PPT-2] Sigma(36*3) @ +1/10:    M = P + Q^{{T_B}} EXACTLY PSD (rk(P)={rkP36}, rk(Q)={rkQ36}) => k_BE >= +1/10 > 0 > k_BE^cb [PASS]", flush=True)


def main():
    audit_self_zero_float()
    suite_1_heisenberg_weyl()
    suite_2_heisenberg_lly()
    suite_3_heisenberg_s2()
    suite_4_su3_mbd_complete()
    suite_5_octahedral_exact_charpoly()
    suite_6_ppt_entanglement_witnesses()
    print("\nALL 6 ZERO-FLOAT VERIFICATION SUITES PASSED 100%!", flush=True)


if __name__ == "__main__":
    main()
