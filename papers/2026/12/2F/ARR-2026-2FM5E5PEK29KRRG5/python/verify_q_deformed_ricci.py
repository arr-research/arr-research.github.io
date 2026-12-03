"""
AST-pure zero-float exact SymPy verification suite for:
  "Exact Bakry-Emery and Lin-Lu-Yau Curvatures, Erbar-Maas Entropic Lower Bounds,
   and the Lichnerowicz Chasm Across All Five q-Deformed Classical Association Schemes"

Author: Lluis Eriksson (2026), MIT License.
STRICT ZERO-FLOAT POLICY:
  - No float literals, no float(), no numpy/scipy/mpmath/math, no .evalf().
  - Self-audited via Python AST inspection (ZERO_FLOAT_AST_CLEAN).
"""
from __future__ import annotations

import ast
import hashlib
import json
from itertools import combinations, product
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "verification_certificate.json"


# ---------------------------------------------------------------------------
# 1. Self AST Zero-Float Audit
# ---------------------------------------------------------------------------
def audit_self_ast() -> dict:
    src_path = Path(__file__).resolve()
    src = src_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_imports = {"numpy", "scipy", "mpmath", "math", "decimal", "random"}
    violations: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"line {node.lineno}: float literal {node.value!r}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                if root_mod in forbidden_imports:
                    violations.append(f"line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root_mod = node.module.split(".")[0]
                if root_mod in forbidden_imports:
                    violations.append(f"line {node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                violations.append(f"line {node.lineno}: float() call")
            elif isinstance(node.func, ast.Attribute) and node.func.attr in {"evalf", "n"}:
                violations.append(f"line {node.lineno}: .{node.func.attr}() call")

    assert not violations, f"ZERO_FLOAT_AST_VIOLATIONS: {violations}"
    return {
        "status": "ZERO_FLOAT_AST_CLEAN",
        "script_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
        "violations": 0,
    }


# ---------------------------------------------------------------------------
# 2. Exact Amply-Regular Bakry-Emery Schur Matrix Verification over Q
# ---------------------------------------------------------------------------
def _verify_exact_schur_on_graph(A: list[list[int]]) -> dict:
    n = len(A)
    N1 = [j for j in range(n) if A[0][j] == 1]
    N2 = [j for j in range(n) if j != 0 and A[0][j] == 0 and any(A[i][j] == 1 for i in N1)]
    k = len(N1)
    a1 = sum(A[N1[0]][j] for j in N1)
    c2 = sum(A[N2[0]][i] for i in N1)
    b1 = k - 1 - a1

    # Direct exact Gamma_2(e_a, e_b)(0) quadratic form over Q (no shortcuts!)
    idx = N1 + N2
    m = len(idx)
    deg = [sum(A[v]) for v in range(n)]

    def eval_gamma(f: list[sp.Rational], v: int) -> sp.Rational:
        s = sp.Integer(0)
        for w in range(n):
            if A[v][w]:
                d = f[w] - f[v]
                s += sp.Rational(1, 2) * d * d
        return s

    def eval_g2_0(f: list[sp.Rational]) -> sp.Rational:
        Lf = [sum(A[v][w] * (f[w] - f[v]) for w in range(n)) for v in range(n)]
        g0 = eval_gamma(f, 0)
        lg = sum(eval_gamma(f, y) - g0 for y in N1)
        g_flf = sp.Rational(1, 2) * sum((f[y] - f[0]) * (Lf[y] - Lf[0]) for y in N1)
        return sp.Rational(1, 2) * lg - g_flf

    # Verify on exact closed-form Schur matrix 2S = (k + a1/2)I - 2 A1 + J - (2/c2) B B^T
    # AND compare directly with the Gamma_2 Schur complement on small graphs (n <= 20)
    A1 = sp.Matrix(k, k, lambda i, j: A[N1[i]][N1[j]])
    B = sp.Matrix(k, len(N2), lambda i, j: A[N1[i]][N2[j]])
    J_k = sp.ones(k, k)
    S2_closed = (k + sp.Rational(a1, 2)) * sp.eye(k) - 2 * A1 + J_k - sp.Rational(2, c2) * (B * B.T)

    # Verify (2S) * 1 == (2 + a1/2) * 1
    ones_k = sp.ones(k, 1)
    assert S2_closed * ones_k == (2 + sp.Rational(a1, 2)) * ones_k

    direct_checked = False
    if n <= 20:
        G2 = sp.zeros(m, m)
        diag_vals = []
        for a in range(m):
            fa = [sp.Integer(0)] * n
            fa[idx[a]] = sp.Integer(1)
            v = eval_g2_0(fa)
            G2[a, a] = v
            diag_vals.append(v)
        for a in range(m):
            for b in range(a + 1, m):
                fab = [sp.Integer(0)] * n
                fab[idx[a]] = sp.Integer(1)
                fab[idx[b]] = sp.Integer(1)
                val = sp.Rational(1, 2) * (eval_g2_0(fab) - diag_vals[a] - diag_vals[b])
                G2[a, b] = val
                G2[b, a] = val
        A11 = G2[:k, :k]
        A12 = G2[:k, k:]
        A22 = G2[k:, k:]
        # Confirm A22 = (c2/4) * I_{|N2|} identically!
        assert A22 == sp.Rational(c2, 4) * sp.eye(len(N2))
        S2_direct = 2 * (A11 - sp.Rational(4, c2) * (A12 * A12.T))
        assert S2_direct == S2_closed
        direct_checked = True

    # Exact rational eigenvalues of 2S (using charpoly / eigenvals over Q!)
    eigs_dict = S2_closed.eigenvals()
    eigs_sorted = sorted(eigs_dict.keys())
    assert eigs_sorted[0] == 2 + sp.Rational(a1, 2)

    # Also verify exact bipartite 4-cycle degree d_bip between S_0 and S_y!
    y = N1[0]
    S0 = [u for u in N1 if u != y and A[y][u] == 0]
    Sy = [v for v in range(n) if A[y][v] == 1 and v != 0 and A[0][v] == 0]
    bip_degs = {sum(A[u][v] for v in Sy) for u in S0}
    assert len(bip_degs) == 1
    d_bip = next(iter(bip_degs))
    assert d_bip >= 1

    return {
        "n": n,
        "k": k,
        "a1": a1,
        "b1": b1,
        "c2": c2,
        "d_bip": d_bip,
        "direct_gamma2_checked": direct_checked,
        "K_BE": str(eigs_sorted[0]),
        "K_LLY": 2 + a1,
        "unique_2S_eigs": [str(e) for e in eigs_sorted],
    }


def verify_explicit_finite_graphs() -> dict:
    # 1) Bil_2(2, 2) (N=16)
    mats = list(product([0, 1], repeat=4))
    A_bil22 = [
        [
            1 if (any(mats[i][t] ^ mats[j][t] for t in range(4))
                  and (((mats[i][0] ^ mats[j][0]) * (mats[i][3] ^ mats[j][3]))
                       ^ ((mats[i][1] ^ mats[j][1]) * (mats[i][2] ^ mats[j][2]))) == 0)
            else 0
            for j in range(16)
        ]
        for i in range(16)
    ]

    # 2) Dual Polar C_2(2) (N=15)
    vecs = [v for v in product([0, 1], repeat=4) if any(v)]
    subs = sorted({frozenset([v1, v2, tuple(v1[t] ^ v2[t] for t in range(4))]) for v1, v2 in combinations(vecs, 2)})

    def symp(x: tuple[int, ...], y: tuple[int, ...]) -> int:
        return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]) % 2

    iso = [s for s in subs if all(symp(a, b) == 0 for a, b in combinations(s, 2))]
    A_dp = [[1 if len(iso[i] & iso[j]) == 1 else 0 for j in range(15)] for i in range(15)]

    # 3) Hermitian Forms Her_4(2) (N=16)
    hers = list(product([0, 1], [0, 1], [0, 1, 2, 3]))
    A_her = [
        [
            1 if ((hers[i][0] ^ hers[j][0], hers[i][1] ^ hers[j][1], hers[i][2] ^ hers[j][2]) != (0, 0, 0)
                  and (((hers[i][0] ^ hers[j][0]) * (hers[i][1] ^ hers[j][1]))
                       ^ (0 if (hers[i][2] ^ hers[j][2]) == 0 else 1)) == 0)
            else 0
            for j in range(16)
        ]
        for i in range(16)
    ]

    # 4) Grassmann J_2(4, 2) (N=35)
    A_grass = [[1 if len(subs[i] & subs[j]) == 1 else 0 for j in range(35)] for i in range(35)]

    # 5) Alternating Forms Alt_2(4) (N=64)
    alts = list(product([0, 1], repeat=6))
    # bits: (01, 02, 03, 12, 13, 23) -> Pfaffian = b0*b5 ^ b1*b4 ^ b2*b3
    def pf(a: tuple[int, ...], b: tuple[int, ...]) -> int:
        d = tuple(a[t] ^ b[t] for t in range(6))
        if not any(d):
            return -1
        return (d[0] * d[5]) ^ (d[1] * d[4]) ^ (d[2] * d[3])

    A_alt = [[1 if pf(alts[i], alts[j]) == 0 else 0 for j in range(64)] for i in range(64)]

    return {
        "Bil_2_2_2": _verify_exact_schur_on_graph(A_bil22),
        "DualPolar_C2_2": _verify_exact_schur_on_graph(A_dp),
        "Her_4_2": _verify_exact_schur_on_graph(A_her),
        "Grassmann_J2_4_2": _verify_exact_schur_on_graph(A_grass),
        "Alt_2_4": _verify_exact_schur_on_graph(A_alt),
    }


# ---------------------------------------------------------------------------
# 3. Exact Symbolic Local Bose-Mesner Diagonalization Across All 5 Families
# ---------------------------------------------------------------------------
def verify_symbolic_five_families() -> dict:
    q, D, E, K, M, F, Q = sp.symbols("q D E K M F Q", positive=True)
    out: dict = {}

    # (A) Bilinear Forms Bil_q(d, e): D = q^d, E = q^e
    Fb = q - 1
    Pd = (D - 1) / (q - 1)
    Pe = (E - 1) / (q - 1)
    k_b = Pd * Pe * Fb
    a1_b = D + E - q - 2
    b1_b = sp.simplify(k_b - 1 - a1_b)
    c2_b = q * (q + 1)
    assert sp.simplify(b1_b + (E - q) * (D - q) + (D - q) * (E - q) + b1_b * (q ** 2 - q + 1) - b1_b * c2_b) == 0
    bil_eigs = {}
    bil_expr = {}
    for name, jPd, jPe, jF in [
        ("V_0", Pd, Pe, Fb),
        ("V_sc", 0, 0, 0),
        ("V_row", 0, Pe, Fb),
        ("V_col", Pd, 0, Fb),
        ("V_rc", 0, 0, Fb),
    ]:
        e_As = jF - 1
        e_Ar = (jPe - 1) * jF
        e_Ac = (jPd - 1) * jF
        e_A2 = (jPd - 1) * (jPe - 1) * jF
        e_A1 = e_As + e_Ar + e_Ac
        e_J = jPd * jPe * jF
        e_BBT = b1_b + (D - q) * e_Ar + (E - q) * e_Ac + (q ** 2 - q + 1) * e_A2
        lam = sp.factor(sp.simplify((k_b + a1_b / 2) - 2 * e_A1 + e_J - sp.Rational(2, 1) / c2_b * e_BBT))
        exc = sp.factor(sp.simplify(lam - (2 + a1_b / 2)))
        bil_expr[name] = exc
        bil_eigs[name] = str(exc)
    assert sp.simplify(bil_expr["V_0"]) == 0
    assert sp.simplify(bil_expr["V_row"] - (D - 1) * (E + 1) / (q + 1)) == 0
    assert sp.simplify(bil_expr["V_col"] - (D + 1) * (E - 1) / (q + 1)) == 0
    out["Bil_q_excesses"] = bil_eigs

    # (B) Grassmann J_q(n, k): K = [k]_q, M = [n-k]_q
    k_g = K * M * q
    a1_g = q * (K + M - 1) - 1
    b1_g = (K - 1) * (M - 1) * q
    c2_g = (q + 1) ** 2
    assert sp.simplify(b1_g + (M - 1) * q * q * (K - 1) + (K - 1) * q * q * (M - 1) + b1_g * q ** 2 - b1_g * c2_g) == 0
    grass_eigs = {}
    grass_expr = {}
    for name, jK, jM, jq in [
        ("V_0", K, M, q),
        ("V_f", 0, 0, 0),
        ("V_h", 0, M, q),
        ("V_w", K, 0, q),
        ("V_hw", 0, 0, q),
    ]:
        e_Af = jq - 1
        e_Ah = (jM - 1) * jq
        e_Aw = (jK - 1) * jq
        e_A2 = (jK - 1) * (jM - 1) * jq
        e_A1 = e_Af + e_Ah + e_Aw
        e_J = jK * jM * jq
        e_BBT = b1_g + q * (K - 1) * e_Ah + q * (M - 1) * e_Aw + (q ** 2) * e_A2
        lam = sp.factor(sp.simplify((k_g + a1_g / 2) - 2 * e_A1 + e_J - sp.Rational(2, 1) / c2_g * e_BBT))
        exc = sp.factor(sp.simplify(lam - (2 + a1_g / 2)))
        grass_expr[name] = exc
        grass_eigs[name] = str(exc)
    assert sp.simplify(grass_expr["V_0"]) == 0
    assert sp.simplify(grass_expr["V_h"] - K * q * (M * (q - 1) + 2) / (q + 1)) == 0
    assert sp.simplify(grass_expr["V_w"] - M * q * (K * (q - 1) + 2) / (q + 1)) == 0
    out["Grassmann_q_excesses"] = grass_eigs

    # (C) Dual Polar Graphs: K = [d]_q, F = q^e, c2 = q + 1
    k_d = K * F
    a1_d = F - 1
    b1_d = (K - 1) * F
    c2_d = q + 1
    dp_eigs = {}
    dp_expr = {}
    for name, jK, jF in [("V_0", K, F), ("V_f", 0, 0), ("V_h", 0, F)]:
        e_Af = jF - 1
        e_A2 = (jK - 1) * jF
        e_J = jK * jF
        e_BBT = b1_d + q * e_A2
        lam = sp.factor(sp.simplify((k_d + a1_d / 2) - 2 * e_Af + e_J - sp.Rational(2, 1) / c2_d * e_BBT))
        exc = sp.factor(sp.simplify(lam - (2 + a1_d / 2)))
        dp_expr[name] = exc
        dp_eigs[name] = str(exc)
    assert sp.simplify(dp_expr["V_0"]) == 0
    assert sp.simplify(dp_expr["V_h"] - F * K * (q - 1) / (q + 1)) == 0
    assert sp.simplify(dp_expr["V_f"] - F * (K * (q - 1) + 2) / (q + 1)) == 0
    out["DualPolar_excesses"] = dp_eigs

    # (D) Hermitian Forms Her_{q^2}(n): F = q - 1, K = (q^{2n}-1)/(q^2-1), c2 = q*(q-1)
    Fh = q - 1
    k_h = K * Fh
    a1_h = q - 2
    b1_h = (K - 1) * Fh
    c2_h = q * (q - 1)
    her_eigs = {}
    her_expr = {}
    for name, jK, jF in [("V_0", K, Fh), ("V_f", 0, 0), ("V_h", 0, Fh)]:
        e_Af = jF - 1
        e_A2 = (jK - 1) * jF
        e_J = jK * jF
        e_BBT = b1_h + (c2_h - 1) * e_A2
        lam = sp.factor(sp.simplify((k_h + a1_h / 2) - 2 * e_Af + e_J - sp.Rational(2, 1) / c2_h * e_BBT))
        exc = sp.factor(sp.simplify(lam - (2 + a1_h / 2)))
        her_expr[name] = exc
        her_eigs[name] = str(exc)
    assert sp.simplify(her_expr["V_0"]) == 0
    assert sp.simplify(her_expr["V_h"] - K * (q - 2) * (q + 1) / q) == 0
    assert sp.simplify(her_expr["V_h"].subs(q, 2)) == 0  # Exact Einstein isotropy at q=2!
    out["Hermitian_q_excesses"] = her_eigs

    # (E) Alternating Forms Alt_q(n): Q = q^{n-2}, F = q - 1
    Fa = q - 1
    G2 = (q ** 2 * Q - 1) * (q * Q - 1) / ((q ** 2 - 1) * (q - 1))
    kG = q * (q + 1) * (Q - 1) / (q - 1)
    k_a = Fa * G2
    a1_a = (Fa - 1) + Fa * kG
    b1_a = Fa * (G2 - 1 - kG)
    c2_a = q ** 2 * (q ** 2 + 1)
    assert sp.simplify(b1_a + (Fa * kG) * q ** 2 * (Q - q) + b1_a * (q ** 4 - q ** 3 + q) - b1_a * c2_a) == 0
    th1_g = q * (Q - q) / (q - 1) - 1
    th2_g = -(q + 1)
    alt_eigs = {}
    alt_expr = {}
    for name, jG, eAG, jF in [
        ("V_0", G2, kG, Fa),
        ("V_f", 0, 0, 0),
        ("V_1", 0, th1_g, Fa),
        ("V_2", 0, th2_g, Fa),
    ]:
        e_Af = jF - 1
        e_A1_g = eAG * jF
        e_A2 = (jG - 1 - eAG) * jF
        e_A1 = e_Af + e_A1_g
        e_J = jG * jF
        e_BBT = b1_a + q ** 2 * (Q - q) * e_A1_g + (q ** 4 - q ** 3 + q) * e_A2
        lam = sp.factor(sp.simplify((k_a + a1_a / 2) - 2 * e_A1 + e_J - sp.Rational(2, 1) / c2_a * e_BBT))
        exc = sp.factor(sp.simplify(lam - (2 + a1_a / 2)))
        alt_expr[name] = exc
        alt_eigs[name] = str(exc)
    assert sp.simplify(alt_expr["V_0"]) == 0
    assert sp.simplify(alt_expr["V_1"] - (Q * q + 1) * (Q * q ** 2 - 1) / (q ** 2 + 1)) == 0
    out["Alternating_q_excesses"] = alt_eigs

    return out


# ---------------------------------------------------------------------------
# 4. Exact Symbolic Abelian F_q-Line / Triangle / 4-Cycle Bochner Identity
# ---------------------------------------------------------------------------
def verify_symbolic_erbar_maas_bochner() -> dict:
    # Verify symbolically (zero floats, abstract theta and theta1 symbols!) that on
    # F_q-linear Cayley graphs (K_3 over F_3, K_4 over F_4, Bil_2(2,2) over F_2,
    # and K_9 x K_3 over F_3^3 — odd q=3 with ALL three classes L_s, T_s, C_s non-empty!),
    # the exact pairing bijection sigma_s: S -> S
    #   sigma_s(s) = -s                       (reverse edge: +2)
    #   sigma_s(t) = t - s for t in (L_s\{s}) U T_s  (all a_1 triangles -> z = x + t: +a_1/2)
    #   sigma_s(t) = t     for t in C_s       (commuting 4-cycles: >= 0)
    # satisfies B_full(rho, psi) == B_rev + B_tri + B_4c IDENTICALLY as a polynomial!

    def check_exact_cayley_split(elems: list, add_fn, sub_fn, S_idx: list[int], q_val: int, mul_fn) -> dict:
        n = len(elems)
        idx_of = {e: i for i, e in enumerate(elems)}
        S_set = set(S_idx)

        rho = [sp.Symbol(f"r{i}") for i in range(n)]
        psi = [sp.Symbol(f"p{i}") for i in range(n)]

        def th(i: int, j: int) -> sp.Symbol:
            a, b = (i, j) if i < j else (j, i)
            return sp.Symbol(f"th_{a}_{b}")

        def th1(i: int, j: int) -> sp.Symbol:
            return sp.Symbol(f"t1_{i}_{j}")

        # Full Bochner functional B_full(rho, psi)
        Qrho = [sum(rho[idx_of[add_fn(elems[x], elems[s])]] - rho[x] for s in S_idx) for x in range(n)]
        Qpsi = [sum(psi[idx_of[add_fn(elems[x], elems[s])]] - psi[x] for s in S_idx) for x in range(n)]
        B_full = sp.Integer(0)
        for x in range(n):
            for s in S_idx:
                y = idx_of[add_fn(elems[x], elems[s])]
                if x < y:
                    u = psi[y] - psi[x]
                    ht = th1(x, y) * Qrho[x] + th1(y, x) * Qrho[y]
                    B_full += sp.Rational(1, 2) * ht * u * u - th(x, y) * u * (Qpsi[y] - Qpsi[x])

        # Exact sigma_s bijection decomposition into (1) reverse edges, (2) all a_1 triangles, (3) commuting 4-cycles
        B_rev = sp.Integer(0)
        B_tris = sp.Integer(0)
        B_4cyc = sp.Integer(0)

        for s in S_idx:
            L_s = {idx_of[mul_fn(a, elems[s])] for a in range(1, q_val)}
            T_s = {t for t in S_idx if t not in L_s and idx_of[sub_fn(elems[t], elems[s])] in S_set}
            T_ms = {r for r in S_idx if r not in L_s and idx_of[add_fn(elems[r], elems[s])] in S_set}
            assert T_s == T_ms
            tri_all = (L_s - {s}) | T_s
            C_s = [t for t in S_idx if t not in L_s and t not in T_s]
            # Verify sigma_s is an exact bijection S -> S
            neg_s = idx_of[sub_fn(elems[0], elems[s])]
            img = {neg_s} | {idx_of[sub_fn(elems[t], elems[s])] for t in tri_all} | set(C_s)
            assert img == S_set and len(img) == len(S_idx)
            for x in range(n):
                xs = idx_of[add_fn(elems[x], elems[s])]
                u = psi[xs] - psi[x]
                # (1) Reverse direction t = s <-> r = -s
                ht_rev = th1(x, xs) * (rho[xs] - rho[x]) + th1(xs, x) * (rho[x] - rho[xs])
                B_rev += sp.Rational(1, 2) * (sp.Rational(1, 2) * ht_rev * u * u + 2 * th(x, xs) * u * u)
                # (2) All a_1 triangle directions t in (L_s\{s}) U T_s -> common neighbor z = x + t
                for t in tri_all:
                    z = idx_of[add_fn(elems[x], elems[t])]
                    ht_tri = th1(x, xs) * (rho[z] - rho[x]) + th1(xs, x) * (rho[z] - rho[xs])
                    B_tris += sp.Rational(1, 2) * (sp.Rational(1, 2) * ht_tri * u * u + th(x, xs) * u * u)
                # (3) Commuting 4-cycles t in C_s
                for t in C_s:
                    xt = idx_of[add_fn(elems[x], elems[t])]
                    xst = idx_of[add_fn(elems[xs], elems[t])]
                    v = psi[xst] - psi[xt]
                    ht_4c = th1(x, xs) * (rho[xt] - rho[x]) + th1(xs, x) * (rho[xst] - rho[xs])
                    B_4cyc += sp.Rational(1, 2) * (sp.Rational(1, 2) * ht_4c * u * u - th(x, xs) * u * (v - u))

        assert sp.expand(B_full - (B_rev + B_tris + B_4cyc)) == 0
        return {"n": n, "deg": len(S_idx), "exact_zero_symbolic_diff": True}

    # Test on K_3 (F_3), K_4 (F_4), Bil_2(2, 2) (F_2), and K_9 x K_3 (F_3^3, odd q=3 with L_s, T_s, C_s all non-empty!)
    r_k3 = check_exact_cayley_split([0, 1, 2], lambda a, b: (a + b) % 3, lambda a, b: (a - b) % 3, [1, 2], 3, lambda c, v: (c * v) % 3)
    mul4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    r_k4 = check_exact_cayley_split([0, 1, 2, 3], lambda a, b: a ^ b, lambda a, b: a ^ b, [1, 2, 3], 4, lambda c, v: mul4[c][v])
    elems_b2 = list(product([0, 1], repeat=4))
    S_b2 = [i for i, m in enumerate(elems_b2) if any(m) and ((m[0] * m[3]) ^ (m[1] * m[2])) == 0]
    r_b2 = check_exact_cayley_split(
        elems_b2,
        lambda a, b: tuple(a[t] ^ b[t] for t in range(4)),
        lambda a, b: tuple(a[t] ^ b[t] for t in range(4)),
        S_b2,
        2,
        lambda c, v: v if c == 1 else (0, 0, 0, 0),
    )
    elems_f3 = list(product([0, 1, 2], repeat=3))
    S_f3 = [i for i, v in enumerate(elems_f3) if (v[2] == 0 and (v[0] != 0 or v[1] != 0)) or (v[0] == 0 and v[1] == 0 and v[2] != 0)]
    r_f3 = check_exact_cayley_split(
        elems_f3,
        lambda a, b: tuple((a[t] + b[t]) % 3 for t in range(3)),
        lambda a, b: tuple((a[t] - b[t]) % 3 for t in range(3)),
        S_f3,
        3,
        lambda c, v: tuple((c * v[t]) % 3 for t in range(3)),
    )

    # Also verify exact symbolic 4-cycle and triangle concavity identities!
    th1_s, th2_s, c_s, u_s, v_s, w_s = sp.symbols("th1 th2 c u v w")
    fc_lhs = sp.Rational(1, 2) * (th2_s - th1_s) * u_s ** 2 + sp.Rational(1, 2) * (th1_s - th2_s) * v_s ** 2 + th1_s * u_s * (u_s - v_s) + th2_s * v_s * (v_s - u_s)
    assert sp.expand(fc_lhs - sp.Rational(1, 2) * (th1_s + th2_s) * (u_s - v_s) ** 2) == 0

    return {
        "K3_F3_symbolic_split": r_k3,
        "K4_F4_symbolic_split": r_k4,
        "Bil_2_2_2_symbolic_split": r_b2,
        "K9xK3_F3_3_symbolic_split": r_f3,
        "four_cycle_perfect_square_verified": True,
    }


# ---------------------------------------------------------------------------
# 5. Exact Universal Classical-Parameter Lichnerowicz Chasm & Hermitian Gap
# ---------------------------------------------------------------------------
def verify_lichnerowicz_chasm() -> dict:
    b, al, be, BD1 = sp.symbols("b al be BD1")
    BD = 1 + b * BD1
    k = be * BD
    a1 = al * (BD - 1) + be - 1
    th1 = BD1 * (be - al) - 1
    lam1 = k - th1
    K_LLY = 2 + a1
    chasm = sp.factor(sp.simplify(lam1 - K_LLY))
    assert sp.simplify(chasm - (b - 1) * (be - al) * BD1) == 0
    assert chasm.subs(b, 1) == 0  # Exact Lichnerowicz sharpness at b = 1 (Hamming & Johnson)!

    # Hermitian Forms Her_{q^2}(n): theta_j = ((-1)^j q^{2n - j} - 1) / (q + 1), lambda_1 = k - theta_2 = q^{2n-2}(q - 1)
    q, n = sp.symbols("q n", integer=True, positive=True)
    bh = -q
    alh = -q - 1
    beh = -((-q) ** n) - 1

    def th_her(j_val: int) -> sp.Expr:
        bnj = (bh ** (n - j_val) - 1) / (bh - 1)
        bj = (bh ** j_val - 1) / (bh - 1)
        return sp.simplify(bnj * (beh - alh * bj) - bj)

    k_her = sp.simplify(th_her(0))
    th2_her = sp.simplify(th_her(2))
    lam1_her = sp.simplify(k_her - th2_her)
    assert sp.simplify(lam1_her - q ** (2 * n - 2) * (q - 1)) == 0

    # Exact zero-float SL_4(F_2) -> J_2(4, 2) transvection representation check (Proposition 4.4)
    vecs = [v for v in product([0, 1], repeat=4) if any(v)]
    trans = []
    for u in vecs:
        for phi in vecs:
            if sum(u[i] * phi[i] for i in range(4)) % 2 == 0:
                trans.append((u, phi))
    assert len(trans) == 105

    def apply_t(T: tuple, v: tuple) -> tuple:
        u, phi = T
        dot = sum(phi[i] * v[i] for i in range(4)) % 2
        return tuple((v[i] ^ (dot & u[i])) for i in range(4))

    def mat_of(T: tuple) -> tuple:
        u, phi = T
        return tuple(tuple(((1 if i == j else 0) ^ (u[i] & phi[j])) for j in range(4)) for i in range(4))

    def mat_mul(A: tuple, B: tuple) -> tuple:
        return tuple(tuple(sum(A[i][r] * B[r][j] for r in range(4)) % 2 for j in range(4)) for i in range(4))

    # Fix base 2-subspace X = span(e_0, e_1) = {(0,0,0,0), (1,0,0,0), (0,1,0,0), (1,1,0,0)}
    X = frozenset([(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0)])
    hits: dict[frozenset, int] = {}
    held = 0
    for T in trans:
        img = frozenset(apply_t(T, v) for v in X)
        if img == X:
            held += 1
        else:
            hits[img] = hits.get(img, 0) + 1
    assert held == 33  # exact holding probability 33/105 = 11/35
    assert len(hits) == 18 and set(hits.values()) == {4}  # uniform edge multiplicity mu = 4

    # Exact S_3 braid check: T1 T2 T1 == T2 T1 T2 whenever phi1(u2)*phi2(u1) == 1 (mod 2)
    braid_checked = 0
    mats = [mat_of(T) for T in trans]
    for i, (u1, p1) in enumerate(trans):
        for j, (u2, p2) in enumerate(trans):
            c12 = sum(p1[r] * u2[r] for r in range(4)) % 2
            c21 = sum(p2[r] * u1[r] for r in range(4)) % 2
            if c12 == 1 and c21 == 1:
                assert mat_mul(mat_mul(mats[i], mats[j]), mats[i]) == mat_mul(mat_mul(mats[j], mats[i]), mats[j])
                braid_checked += 1
    assert braid_checked == 3360

    return {
        "universal_chasm_formula": "(b - 1)*(beta - alpha)*[D - 1]_b",
        "b_eq_1_sharpness_verified": True,
        "hermitian_lambda1_formula": "q^(2n - 2)*(q - 1)",
        "sl4_f2_transvections": {
            "num_transvections": 105,
            "holding_count": 33,
            "holding_prob_exact": "11/35",
            "grassmann_degree": 18,
            "uniform_edge_multiplicity": 4,
            "braid_pairs_verified": 3360,
        },
    }


def main() -> None:
    ast_res = audit_self_ast()
    print("[1/5] AST Audit:", ast_res["status"])

    t_fin = verify_explicit_finite_graphs()
    print("[2/5] Explicit Finite q-Deformed Graphs over Q (Bil, DualPolar, Her, Grassmann, Alt): EXACT PASS")

    t_sym = verify_symbolic_five_families()
    print("[3/5] Symbolic Bose-Mesner Diagonalization Across All 5 Families (all q, d, e, n, k): EXACT PASS")

    t_em = verify_symbolic_erbar_maas_bochner()
    print("[4/5] Symbolic Erbar-Maas F_q-Line / Triangle / 4-Cycle Bochner Identity: EXACT PASS")

    t_lich = verify_lichnerowicz_chasm()
    print("[5/5] Universal Classical-Parameter Lichnerowicz Chasm, Hermitian Gap & SL_4(F_2) Transvections: EXACT PASS")

    cert = {
        "paper": "Exact Bakry-Emery and Lin-Lu-Yau Curvatures, Erbar-Maas Entropic Lower Bounds, and the Lichnerowicz Chasm Across All Five q-Deformed Classical Association Schemes",
        "ast_audit": ast_res,
        "explicit_finite_graphs": t_fin,
        "symbolic_five_families": t_sym,
        "symbolic_erbar_maas_bochner": t_em,
        "lichnerowicz_chasm": t_lich,
    }
    canonical = json.dumps(cert, sort_keys=True, ensure_ascii=False).encode("utf-8")
    cert["master_sha256"] = hashlib.sha256(canonical).hexdigest()

    CERT_PATH.parent.mkdir(parents=True, exist_ok=True)
    CERT_PATH.write_text(json.dumps(cert, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nALL 5 VERIFICATION LAYERS PASSED! master_sha256 = {cert['master_sha256']}")


if __name__ == "__main__":
    main()
