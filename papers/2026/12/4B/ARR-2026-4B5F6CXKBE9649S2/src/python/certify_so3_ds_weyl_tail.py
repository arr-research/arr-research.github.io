"""
Zero-float exact rational (Fraction) + 140-digit mpmath.iv certifier for YM-148:
  - Theorem 2.1: Exact SO(3)-equivariant 3-channel Riemannian gradient, swap involution,
                 and Gegenbauer l=1 radial eigenbasis on SU(2)^2 = S^3 x S^3.
  - Theorem 3.1: Universal multi-link Dobrushin-Shlosman conservation-defect identity
                 on 4D D4 and exact resolvent contraction ladder (k = 1, 2, 4, 16).
  - Theorem 4.1: Exact two-sided Cartan-Casimir bracket, harmonic Weyl-dimension
                 constant M_N = N (H_{2 floor(N/2)} - H_{floor(N/2)}), and 2*t_shift
                 Bakry-Emery hypercontractive heat-kernel tail convergence.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import hashlib
import json
import math
import pathlib
from mpmath import mp, iv

mp.dps = 140
iv.dps = 140


def frac_outward_dec(q: Fraction, digits: int = 12) -> tuple[str, str]:
    """Exact integer outward-rounded decimal interval [lo, hi] for rational q."""
    scale = 10 ** digits
    n = q.numerator * scale
    d = q.denominator
    lo_int = n // d
    hi_int = (n + d - 1) // d if n >= 0 else -((-n) // d)
    if q < 0:
        # Exact floor and ceil for negative rationals
        lo_int = -((-n + d - 1) // d)
        hi_int = -((-n) // d)

    def fmt(val: int) -> str:
        sgn = "-" if val < 0 else ""
        av = abs(val)
        ip = av // scale
        fp = av % scale
        return f"{sgn}{ip}.{fp:0{digits}d}"

    lo_s, hi_s = fmt(lo_int), fmt(hi_int)
    assert Fraction(lo_int, scale) <= q <= Fraction(hi_int, scale)
    return lo_s, hi_s


def iv_outward_dec(x: iv.mpf, digits: int = 12) -> tuple[str, str]:
    """Strict outward-rounded decimal strings [lo, hi] from 140-digit iv.mpf."""
    scale = mp.mpf(10) ** digits
    lo_int = int(mp.floor(mp.mpf(x.a) * scale))
    hi_int = int(mp.ceil(mp.mpf(x.b) * scale))
    assert mp.mpf(lo_int) / scale <= mp.mpf(x.a)
    assert mp.mpf(hi_int) / scale >= mp.mpf(x.b)

    def fmt(val: int) -> str:
        sgn = "-" if val < 0 else ""
        av = abs(val)
        ip = av // (10 ** digits)
        fp = av % (10 ** digits)
        return f"{sgn}{ip}.{fp:0{digits}d}"

    return fmt(lo_int), fmt(hi_int)


def iv_outward_sci(x: iv.mpf, sig: int = 10) -> tuple[str, str]:
    """Strict outward-rounded scientific notation [lo, hi] for positive tiny iv.mpf."""
    a = mp.mpf(x.a)
    b = mp.mpf(x.b)
    assert a >= 0 and b > 0
    if a == 0:
        lo_s = "0"
    else:
        ea = int(mp.floor(mp.log10(a)))
        ma = int(mp.floor(a * (mp.mpf(10) ** (sig - 1 - ea))))
        lo_s = f"{ma / mp.mpf(10 ** (sig - 1))}e{ea:+d}"
        # Build exact decimal string without float
        s_ma = str(ma).rjust(sig, "0")
        lo_s = f"{s_ma[0]}.{s_ma[1:]}e{ea:+d}"
        assert mp.mpf(lo_s) <= a
    eb = int(mp.floor(mp.log10(b)))
    mb = int(mp.ceil(b * (mp.mpf(10) ** (sig - 1 - eb))))
    if mb == 10 ** sig:
        mb //= 10
        eb += 1
    s_mb = str(mb).rjust(sig, "0")
    hi_s = f"{s_mb[0]}.{s_mb[1:]}e{eb:+d}"
    assert mp.mpf(hi_s) >= b
    return lo_s, hi_s


# ==============================================================================
# PART 1: EXACT TRIG / LEGENDRE / GEGENBAUER INTEGRALS ON SU(2)^2 = S^3 x S^3
# ==============================================================================

def trig_s3_moment(p_cos: int, p_sin: int) -> Fraction:
    """
    Exact S^3 radial expectation E_{S^3}[cos^{p_cos}(psi) sin^{p_sin}(psi)]
    with density (2/pi) sin^2(psi) dpsi on [0, pi].
    For even p_cos = 2a and even p_sin = 2b:
      (2/pi) int_0^pi cos^{2a} sin^{2b+2} dpsi = (2a-1)!! (2b+1)!! / (2(a+b+1))!! * 2
    Wait: Wallis exact formula:
      (2/pi) int_0^pi cos^{2a} sin^{2m} dpsi = 2 * ((2a)! (2m)!) / (4^{a+m} a! m! (a+m)!)
    where m = b + 1! Check a=0, b=0 (m=1): 2 * (1 * 2) / (4 * 1 * 1 * 1) = 1. Exact!
    """
    if p_cos % 2 == 1:
        return Fraction(0)
    assert p_sin % 2 == 0 and p_cos >= 0 and p_sin >= 0
    a = p_cos // 2
    m = p_sin // 2 + 1
    num = 2 * math.factorial(2 * a) * math.factorial(2 * m)
    den = (4 ** (a + m)) * math.factorial(a) * math.factorial(m) * math.factorial(a + m)
    return Fraction(num, den)


def mu_moment(p_mu: int) -> Fraction:
    """Exact uniform expectation (1/2) int_{-1}^1 mu^{p_mu} dmu."""
    if p_mu % 2 == 1:
        return Fraction(0)
    return Fraction(1, p_mu + 1)


def gegenbauer_c2_poly(k: int) -> list[Fraction]:
    """Exact polynomial coefficients of C_k^{(2)}(x) = sum_j coeff[j] x^j."""
    if k == 0:
        return [Fraction(1)]
    if k == 1:
        return [Fraction(0), Fraction(4)]
    c_prev2 = [Fraction(1)]
    c_prev1 = [Fraction(0), Fraction(4)]
    for m in range(2, k + 1):
        cur = [Fraction(0)] * (m + 1)
        for j, v in enumerate(c_prev1):
            cur[j + 1] += Fraction(2 * (m + 1), m) * v
        for j, v in enumerate(c_prev2):
            cur[j] -= Fraction(m + 2, m) * v
        c_prev2, c_prev1 = c_prev1, cur
    return c_prev1


def eval_gegenbauer_l2_and_dirichlet(k: int) -> tuple[Fraction, Fraction]:
    """
    Exact S^3 radial L^2 norm and l=1 Dirichlet energy of phi_k^{(1)}(psi) = sin(psi) C_k^{(2)}(cos psi):
      ||phi_k^{(1)}||_{L^2(S^3)}^2 = E_{S^3}[sin^2(psi) C_k^{(2)}(cos psi)^2]
      E_{rad+ang}(phi_k^{(1)}) = E_{S^3}[ (1/2)(d/dpsi (sin psi C_k^{(2)}))^2 + (1/sin^2 psi) * sin^2 psi C_k^{(2)2} ]
      Wait: l(l+1)/(2 sin^2 psi) at l=1 is 2/(2 sin^2 psi) = 1/sin^2 psi!
      Check: d/dpsi [sin psi C_k(cos psi)] = cos psi C_k(cos psi) - sin^2 psi C_k'(cos psi).
    """
    poly = gegenbauer_c2_poly(k)
    dpoly = [Fraction(j) * poly[j] for j in range(1, len(poly))]

    # L^2 norm: E[sin^2 * poly(cos)^2]
    l2 = Fraction(0)
    for i, ci in enumerate(poly):
        for j, cj in enumerate(poly):
            l2 += ci * cj * trig_s3_moment(i + j, 2)

    # Derivative polynomial in (cos, sin^2): D = cos * poly(cos) - sin^2 * dpoly(cos)
    # Write D^2 = cos^2 poly^2 - 2 cos sin^2 poly dpoly + sin^4 dpoly^2
    rad = Fraction(0)
    for i, ci in enumerate(poly):
        for j, cj in enumerate(poly):
            rad += ci * cj * trig_s3_moment(i + j + 2, 0)
    for i, ci in enumerate(poly):
        for j, dj in enumerate(dpoly):
            rad -= 2 * ci * dj * trig_s3_moment(i + j + 1, 2)
    for i, di in enumerate(dpoly):
        for j, dj in enumerate(dpoly):
            rad += di * dj * trig_s3_moment(i + j, 4)

    # Angular term: (1/sin^2) * (sin^2 * poly^2) = poly(cos)^2!
    ang = Fraction(0)
    for i, ci in enumerate(poly):
        for j, cj in enumerate(poly):
            ang += ci * cj * trig_s3_moment(i + j, 0)

    energy = Fraction(1, 2) * rad + ang
    return l2, energy


def verify_theorem_2_1() -> dict:
    # 1. Single-link fundamental mode V^{(1)} = sin(psi_1) n_1 (A = sin psi_1, B = C = 0)
    # E_{SO(3)}[V_z^2] = (1/3) sin^2(psi_1)
    v1_l2 = Fraction(1, 3) * trig_s3_moment(0, 2)
    # grad_1: rad = (1/sqrt(2)) cos(psi_1), th = (1/sqrt(2)) * 1, ph = (1/sqrt(2)) * 1
    # E_{SO(3)}[|grad_1 V_z|^2] = (1/3) * (1/2) * (cos^2(psi_1) + 2)
    v1_e1 = Fraction(1, 6) * (trig_s3_moment(2, 0) + 2)
    assert v1_l2 == Fraction(1, 4)
    assert v1_e1 == Fraction(3, 8)
    assert v1_e1 / v1_l2 == Fraction(3, 2)

    # 2. Non-Abelian group-product mode V^{(12)} = (u_1 u_2)_vec:
    #    A = c2 s1, B = c1 s2, C = s1 s2
    #    Check exact pointwise collapse on 12 rational test triples (c1, s1, c2, s2, mu) using Pythagorean triples!
    pyth = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(-8, 17), Fraction(15, 17))]
    mus = [Fraction(0), Fraction(3, 5), Fraction(-7, 25)]
    for c1, s1 in pyth:
        for c2, s2 in pyth:
            for mu in mus:
                s_th_sq = 1 - mu * mu
                A = c2 * s1
                B = c1 * s2
                C = s1 * s2
                Ap1 = c2 * c1
                Bp1 = -s1 * s2
                Cp1 = c1 * s2
                # |grad_1^{rad} V|^2 = (1/2)[ (Ap1 + mu Bp1)^2 + s_th^2 Bp1^2 + s_th^2 Cp1^2 ]
                n_rad = Fraction(1, 2) * ((Ap1 + mu * Bp1) ** 2 + s_th_sq * (Bp1 ** 2 + Cp1 ** 2))
                # |grad_1^{th} V|^2 = (1/(2 s1^2))[ 0 + A^2 + (-mu C)^2 ]
                n_th = Fraction(1, 2) * ((A / s1) ** 2 + (mu * C / s1) ** 2)
                # |grad_1^{ph} V|^2 = (1/(2 s1^2))[ s_th^2 C^2 + mu^2 C^2 + A^2 ]
                n_ph = Fraction(1, 2) * (s_th_sq * (C / s1) ** 2 + (mu * C / s1) ** 2 + (A / s1) ** 2)
                cos_p12 = c1 * c2 - mu * s1 * s2
                assert n_rad + n_th + n_ph == Fraction(1, 2) * (cos_p12 ** 2 + 2)
                # Check exact involution grad_2 (swap 1<->2, A<->B, C->-C):
                Bp2 = c1 * c2
                Ap2 = -s1 * s2
                Cp2 = -s1 * c2
                n2_rad = Fraction(1, 2) * ((Bp2 + mu * Ap2) ** 2 + s_th_sq * (Ap2 ** 2 + Cp2 ** 2))
                n2_th = Fraction(1, 2) * ((B / s2) ** 2 + (mu * C / s2) ** 2)
                n2_ph = Fraction(1, 2) * (s_th_sq * (C / s2) ** 2 + (mu * C / s2) ** 2 + (B / s2) ** 2)
                assert n2_rad + n2_th + n2_ph == Fraction(1, 2) * (cos_p12 ** 2 + 2)

    # Exact Haar moments of V^{(12)}:
    # ||V_z^{(12)}||_2^2 = (1/3) E[ c2^2 s1^2 + c1^2 s2^2 + 2 mu c1 s1 c2 s2 + (1-mu^2) s1^2 s2^2 ]
    v12_l2 = Fraction(1, 3) * (
        trig_s3_moment(0, 2) * trig_s3_moment(2, 0)
        + trig_s3_moment(2, 0) * trig_s3_moment(0, 2)
        + (1 - mu_moment(2)) * trig_s3_moment(0, 2) * trig_s3_moment(0, 2)
    )
    # E_1(V_z^{(12)}) = (1/6) E[ (c1 c2 - mu s1 s2)^2 + 2 ]
    v12_e1 = Fraction(1, 6) * (
        trig_s3_moment(2, 0) * trig_s3_moment(2, 0)
        + mu_moment(2) * trig_s3_moment(0, 2) * trig_s3_moment(0, 2)
        + 2
    )
    v12_e2 = v12_e1
    assert v12_l2 == Fraction(1, 4)
    assert v12_e1 == Fraction(3, 8)
    assert (v12_e1 + v12_e2) / v12_l2 == Fraction(3, 1)

    # 3. Pure cross-channel curl mode V^{(x)} = sin(psi_1) sin(psi_2) (n_1 x n_2) (A=B=0, C=s1 s2)
    vx_l2 = Fraction(1, 3) * (1 - mu_moment(2)) * trig_s3_moment(0, 2) * trig_s3_moment(0, 2)
    # grad_1: rad -> s_th^2 c1^2 s2^2; th -> mu^2 s2^2; ph -> (s_th^2 + mu^2) s2^2 = s2^2
    vx_e1 = Fraction(1, 6) * (
        (1 - mu_moment(2)) * trig_s3_moment(2, 0) * trig_s3_moment(0, 2)
        + mu_moment(2) * trig_s3_moment(0, 2)
        + trig_s3_moment(0, 2)
    )
    vx_e2 = vx_e1
    assert vx_l2 == Fraction(1, 8)
    assert vx_e1 == Fraction(3, 16)
    assert (vx_e1 + vx_e2) / vx_l2 == Fraction(3, 1)

    # 4. Gegenbauer l=1 radial eigenbasis phi_k^{(1)} for k = 0..5:
    geg = {}
    for k in range(6):
        l2, en = eval_gegenbauer_l2_and_dirichlet(k)
        expected_l2 = Fraction((k + 1) * (k + 3), 4)
        expected_lam = Fraction((k + 1) * (k + 3), 2)
        assert l2 == expected_l2
        assert en / l2 == expected_lam
        assert expected_lam / expected_l2 == Fraction(2, 1)
        geg[k] = {"l2": l2, "energy": en, "lam": expected_lam}

    return {
        "v1_l2": v1_l2,
        "v1_ratio": v1_e1 / v1_l2,
        "v12_e1": v12_e1,
        "v12_ratio": (v12_e1 + v12_e2) / v12_l2,
        "vx_l2": vx_l2,
        "vx_ratio": (vx_e1 + vx_e2) / vx_l2,
        "geg": geg,
    }


# ==============================================================================
# PART 2: EXACT 4D D4 MULTI-LINK DOBRUSHIN-SHLOSMAN CONSERVATION DEFECT
# ==============================================================================

def verify_theorem_3_1() -> dict:
    # Build 4D D4 torus L = 4 (|V| = 128, 4096 triangles, 512 Color-0 stars)
    L = 4
    pos_dirs = []
    for i in range(4):
        for j in range(i + 1, 4):
            for sgn in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = sgn
                pos_dirs.append(tuple(v))
    all_dirs = set(pos_dirs) | {tuple(-c for c in d) for d in pos_dirs}
    c0_dirs = [d for d in pos_dirs if (d[0] != 0 and d[1] != 0) or (d[2] != 0 and d[3] != 0)]
    assert len(pos_dirs) == 12 and len(c0_dirs) == 4

    def add(x, d):
        return tuple((x[i] + d[i]) % L for i in range(4))

    def canon_link(x, y):
        for d in pos_dirs:
            if add(x, d) == y:
                return (x, d)
            if add(y, d) == x:
                return (y, d)
        raise ValueError("Not a D4 edge")

    def star_staples(e0):
        x, d0 = e0
        y = add(x, d0)
        st = []
        for d1 in all_dirs:
            d2 = tuple(d0[i] - d1[i] for i in range(4))
            if d2 in all_dirs:
                z = add(x, d1)
                st.append(tuple(sorted((canon_link(x, z), canon_link(z, y)))))
        uniq = sorted(set(st))
        assert len(uniq) == 8
        return uniq

    verts = [
        (a, b, c, d)
        for a in range(L)
        for b in range(L)
        for c in range(L)
        for d in range(L)
        if (a + b + c + d) % 2 == 0
    ]
    star_map = {(x, d0): star_staples((x, d0)) for x in verts for d0 in c0_dirs}
    assert len(star_map) == 512

    e0_root = ((0, 0, 0, 0), (1, 1, 0, 0))
    st_root = star_map[e0_root]

    def audit_block(B_set):
        B_set = set(B_set)
        k = len(B_set)
        hist = {}
        s_int_num = 0
        s_ext1_num = 0
        s_extb_num = 0
        delta_num = 0
        for e0, st in star_map.items():
            k_in = sum((l1 in B_set) + (l2 in B_set) for l1, l2 in st)
            if k_in == 0:
                continue
            n_full = sum((l1 in B_set) and (l2 in B_set) for l1, l2 in st)
            k_half = k_in - 2 * n_full
            n_ext = 16 - k_in
            hist[(k_in, n_full)] = hist.get((k_in, n_full), 0) + 1
            # Direct link-by-link single-link counts
            int_star = 0
            ext1_star = 0
            for l1, l2 in st:
                for e, partner in ((l1, l2), (l2, l1)):
                    if e in B_set:
                        if partner in B_set:
                            int_star += 7 + (k_in - 2)
                            ext1_star += n_ext
                        else:
                            int_star += k_in - 1
                            ext1_star += 7 + (n_ext - 1)
            # Verify closed-form star formulas!
            assert int_star == 2 * n_full * (k_in + 5) + k_half * (k_in - 1)
            assert ext1_star == 6 * k_half + k_in * n_ext
            assert int_star + ext1_star == 21 * k_in
            extb_star = 7 * k_half + (n_ext - k_half) * (n_full + k_half)
            d_star = n_full * n_ext + k_half * (n_full + k_half - 1)
            assert ext1_star - extb_star == d_star
            assert d_star >= 0
            s_int_num += int_star
            s_ext1_num += ext1_star
            s_extb_num += extb_star
            delta_num += d_star
        assert s_int_num + s_ext1_num == 168 * k
        assert s_int_num + s_extb_num == 168 * k - delta_num
        s_int = Fraction(s_int_num, k)
        s_extb = Fraction(s_extb_num, k)
        delta = Fraction(delta_num, k)
        s_eff = s_int + s_extb
        gain = Fraction(168, 1) / s_eff
        return {
            "k": k,
            "hist": sorted(hist.items()),
            "S_int": s_int,
            "S_ext_block": s_extb,
            "Delta_DS": delta,
            "S_eff": s_eff,
            "gain": gain,
        }

    B1 = {st_root[0][0]}
    B2 = set(st_root[0])
    B16 = set(l for st in st_root for l in st)

    # Classify all C(8,2)=28 2-staple blocks inside Star(e0_root)
    b4_classes = {}
    for i in range(8):
        for j in range(i + 1, 8):
            res = audit_block(set(st_root[i]) | set(st_root[j]))
            key = (res["S_ext_block"], res["S_int"], res["Delta_DS"])
            b4_classes[key] = b4_classes.get(key, 0) + 1
            if res["S_ext_block"] == Fraction(130):
                B4_edge = res
            elif res["S_ext_block"] == Fraction(145):
                B4_face = res
            elif res["S_ext_block"] == Fraction(147):
                B4_body = res

    assert len(b4_classes) == 3
    assert sum(b4_classes.values()) == 28
    # Verify exact Q_3 classification: 12 edge-adjacent, 12 face-diagonal, 4 body-diagonal
    assert b4_classes[(Fraction(130), Fraction(22), Fraction(16))] == 12
    assert b4_classes[(Fraction(145), Fraction(13), Fraction(10))] == 12
    assert b4_classes[(Fraction(147), Fraction(12), Fraction(9))] == 4

    r1 = audit_block(B1)
    r2 = audit_block(B2)
    r16 = audit_block(B16)

    assert r1["S_int"] == 0 and r1["S_eff"] == 168
    assert r2["S_int"] == 10 and r2["Delta_DS"] == 10 and r2["S_eff"] == 158 and r2["gain"] == Fraction(84, 79)
    assert B4_edge["S_int"] == 22 and B4_edge["Delta_DS"] == 16 and B4_edge["S_eff"] == 152 and B4_edge["gain"] == Fraction(21, 19)
    assert B4_face["S_int"] == 13 and B4_face["Delta_DS"] == 10 and B4_face["S_eff"] == 158
    assert B4_body["S_int"] == 12 and B4_body["Delta_DS"] == 9 and B4_body["S_eff"] == 159
    assert r16["S_int"] == 57 and r16["Delta_DS"] == 27 and r16["S_eff"] == 141 and r16["gain"] == Fraction(56, 47)

    return {
        "B1": r1,
        "B2": r2,
        "B4_edge": B4_edge,
        "B4_face": B4_face,
        "B4_body": B4_body,
        "B16": r16,
    }


# ==============================================================================
# PART 3: EXACT ALL-SU(N) CARTAN-CASIMIR BRACKET, HARMONIC M_N & 2*t_shift TAIL
# ==============================================================================

def harmonic(n: int) -> Fraction:
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))


def suN_irrep_exact(N: int, a: tuple[int, ...]) -> tuple[int, Fraction]:
    """Exact integer d_R and rational C_2(a) for SU(N) Dynkin label a."""
    p = [0] * N
    acc = 0
    for j in range(N - 2, -1, -1):
        acc += a[j]
        p[j] = acc
    num = 1
    den = 1
    for i in range(N):
        for j in range(i + 1, N):
            num *= (p[i] - p[j] + j - i)
            den *= (j - i)
    assert num % den == 0
    d_R = num // den
    s = sum(p)
    c2_num = N * sum(p[i] * (p[i] + N - 1 - 2 * i) for i in range(N)) - s * s
    return d_R, Fraction(c2_num, N)


def verify_theorem_4_1() -> dict:
    # 1. Exhaustive verification of Cartan-Casimir bracket & Weyl polynomial bound for N=2..6, L=1..5
    harm_data = {}
    for N in range(2, 10):
        m = N // 2
        M_closed = Fraction(N) * (harmonic(2 * m) - harmonic(m))
        direct_max = max(
            sum((Fraction(1, j - i) for i in range(1, r + 1) for j in range(r + 1, N + 1)), Fraction(0))
            for r in range(1, N)
        )
        assert M_closed == direct_max
        alpha_N = M_closed / Fraction(N * (N - 1), 2)
        assert alpha_N == Fraction(2, N - 1) * (harmonic(2 * m) - harmonic(m))
        harm_data[N] = {"M_N": M_closed, "alpha_N": alpha_N}

    # Verify exact parity-doubling identity M_{2m+1}/(2m+1) = M_{2m}/(2m)
    for m in range(1, 5):
        assert harm_data[2 * m + 1]["M_N"] / (2 * m + 1) == harm_data[2 * m]["M_N"] / (2 * m)

    # Check sharp bracket & attainment towers for N=2..6, L=1..5
    bracket_checks = 0
    for N in range(2, 7):
        alpha_N = harm_data[N]["alpha_N"]
        n_pairs = N * (N - 1) // 2
        r_mid = N // 2
        mid_prod = r_mid * (N - r_mid)

        def dfs(idx, cur, rem):
            nonlocal bracket_checks
            if idx == N - 1:
                L = sum(cur)
                if L == 0:
                    return
                d_R, c2 = suN_irrep_exact(N, tuple(cur))
                c2_lo = Fraction(L * L, 2) + Fraction(N - 1) * L
                c2_hi_exact = Fraction(mid_prod, N) * (L * L) + Fraction(mid_prod) * L
                c2_hi_univ = Fraction(N, 4) * (L * L) + Fraction(N * N, 4) * L
                assert c2_lo <= c2 <= c2_hi_exact <= c2_hi_univ
                assert Fraction(d_R) <= (1 + alpha_N * L) ** n_pairs
                bracket_checks += 1
                return
            for v in range(rem + 1):
                cur.append(v)
                dfs(idx + 1, cur, rem - v)
                cur.pop()

        L_lim = 5 if N <= 5 else 4
        dfs(0, [], L_lim)

        # Verify exact attainment on both infinite towers at L = 4 (m = 2)
        L_test = 4
        if N == 2:
            a_lo = (L_test,)
        else:
            a_lo = (L_test // 2,) + (0,) * (N - 3) + (L_test // 2,)
        _, c2_att_lo = suN_irrep_exact(N, a_lo)
        assert c2_att_lo == Fraction(L_test * L_test, 2) + Fraction(N - 1) * L_test

        a_hi = tuple(L_test if r == r_mid else 0 for r in range(1, N))
        _, c2_att_hi = suN_irrep_exact(N, a_hi)
        assert c2_att_hi == Fraction(mid_prod, N) * (L_test * L_test) + Fraction(mid_prod) * L_test

    # Witness values for Table 3 Rows 1-2:
    _, c2_n3_lo = suN_irrep_exact(3, (2, 2))
    _, c2_n3_hi = suN_irrep_exact(3, (4, 0))
    _, c2_n4_lo = suN_irrep_exact(4, (2, 0, 2))
    _, c2_n4_hi = suN_irrep_exact(4, (0, 4, 0))
    assert c2_n3_lo == Fraction(16, 1) and c2_n3_hi == Fraction(56, 3)
    assert c2_n4_lo == Fraction(20, 1) and c2_n4_hi == Fraction(32, 1)

    # 2. Certified 140-digit mpmath.iv 2*t_shift Bakry-Emery tail ratio & infinite-tail sum!
    def tail_ratio_iv(N: int, t_prime: Fraction, L: int) -> iv.mpf:
        n_pairs = N * (N - 1) // 2
        alpha_q = harm_data[N]["alpha_N"]
        alpha_iv = iv.mpf(alpha_q.numerator) / iv.mpf(alpha_q.denominator)
        tp_iv = iv.mpf(t_prime.numerator) / iv.mpf(t_prime.denominator)
        comb_r = iv.mpf(L + N - 1) / iv.mpf(L + 1)
        poly_r = ((iv.mpf(1) + alpha_iv * (L + 1)) / (iv.mpf(1) + alpha_iv * L)) ** (2 * n_pairs)
        exp_r = iv.exp(-iv.mpf(2) * tp_iv * (iv.mpf(L + N) - iv.mpf(1) / 2))
        return comb_r * poly_r * exp_r

    def tail_sum_b0sq_iv(N: int, t_prime: Fraction, L_cut: int, L_ex: int) -> tuple[iv.mpf, iv.mpf]:
        n_pairs = N * (N - 1) // 2
        alpha_q = harm_data[N]["alpha_N"]
        alpha_iv = iv.mpf(alpha_q.numerator) / iv.mpf(alpha_q.denominator)
        tp_iv = iv.mpf(t_prime.numerator) / iv.mpf(t_prime.denominator)
        r_ex = tail_ratio_iv(N, t_prime, L_ex)
        assert mp.mpf(r_ex.b) < 1

        def term(Lv: int) -> iv.mpf:
            cnt = iv.mpf(math.comb(Lv + N - 2, N - 2))
            c2_lo = iv.mpf(Lv * Lv) / 2 + iv.mpf((N - 1) * Lv)
            d_hi = (iv.mpf(1) + alpha_iv * Lv) ** n_pairs
            return cnt * (d_hi ** 2) * iv.exp(-iv.mpf(2) * tp_iv * c2_lo)

        s = iv.mpf(0)
        for Lv in range(L_cut + 1, L_ex + 1):
            s += term(Lv)
        # Rigorous geometric majorant: sum_{L > L_ex} term(L) <= term(L_ex) * r_ex / (1 - r_ex)
        s_tot = s + term(L_ex) * r_ex / (iv.mpf(1) - r_ex)
        return r_ex, s_tot

    r_n3_l6 = tail_ratio_iv(3, Fraction(1, 2), 6)
    assert mp.mpf(r_n3_l6.b) < mp.mpf(1) / 100
    r_n4_l44, tb0_n4_l4 = tail_sum_b0sq_iv(4, Fraction(1, 2), 4, 44)
    assert mp.mpf(r_n4_l44.b) < mp.mpf(1) / (10 ** 10)

    # Also compute shifted times s_4(3) = ln(3)/3, s_4(4) = ln(3)/4
    s4_3 = iv.log(iv.mpf(3)) / iv.mpf(3)
    s4_4 = iv.log(iv.mpf(3)) / iv.mpf(4)

    return {
        "harm": harm_data,
        "bracket_checks": bracket_checks,
        "c2_n3_lo": c2_n3_lo,
        "c2_n3_hi": c2_n3_hi,
        "c2_n4_lo": c2_n4_lo,
        "c2_n4_hi": c2_n4_hi,
        "r_n3_l6": r_n3_l6,
        "tb0_n4_l4": tb0_n4_l4,
        "s4_3": s4_3,
        "s4_4": s4_4,
    }


def ast_audit_self() -> dict:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert float_lits == 0 and float_calls == 0
    return {"float_literals": float_lits, "float_calls": float_calls}


def main():
    ast_res = ast_audit_self()
    t2 = verify_theorem_2_1()
    t3 = verify_theorem_3_1()
    t4 = verify_theorem_4_1()

    def rrow(label: str, exact_str: str, q: Fraction) -> dict:
        lo, hi = frac_outward_dec(q, 12)
        return {"label": label, "exact": exact_str, "lo": lo, "hi": hi}

    def irow_dec(label: str, exact_str: str, x: iv.mpf) -> dict:
        lo, hi = iv_outward_dec(x, 12)
        return {"label": label, "exact": exact_str, "lo": lo, "hi": hi}

    def irow_sci(label: str, exact_str: str, x: iv.mpf) -> dict:
        lo, hi = iv_outward_sci(x, 10)
        return {"label": label, "exact": exact_str, "lo": lo, "hi": hi}

    table1 = [
        rrow("Single-link norm ||V_z^{(1)}||_2^2", "1/4", t2["v1_l2"]),
        rrow("Single-link ratio E(V_z^{(1)})/||V_z^{(1)}||_2^2", "3/2", t2["v1_ratio"]),
        rrow("Product-mode energy E_1(V_z^{(12)}) = E_2(V_z^{(12)})", "3/8", t2["v12_e1"]),
        rrow("Product-mode ratio E_{1+2}(V_z^{(12)})/||V_z^{(12)}||_2^2", "3", t2["v12_ratio"]),
        rrow("Pure curl-mode norm ||V_z^{(x)}||_2^2", "1/8", t2["vx_l2"]),
        rrow("Pure curl-mode ratio E_{1+2}(V_z^{(x)})/||V_z^{(x)}||_2^2", "3", t2["vx_ratio"]),
        rrow("Gegenbauer l=1 norm ||phi_0^{(1)}||_{L^2(S^3)}^2 (k=0)", "3/4", t2["geg"][0]["l2"]),
        rrow("Gegenbauer l=1 norm ||phi_2^{(1)}||_{L^2(S^3)}^2 (k=2)", "15/4", t2["geg"][2]["l2"]),
    ]

    table2 = [
        rrow("B_1 (k=1): internal propagation S_int(B_1)", "0", t3["B1"]["S_int"]),
        rrow("B_2 (k=2): internal propagation S_int(B_2)", "10", t3["B2"]["S_int"]),
        rrow("B_2 (k=2): resolvent gain 168 / S_eff(B_2)", "84/79", t3["B2"]["gain"]),
        rrow("B_4^* (k=4, edge): internal propagation S_int(B_4^*)", "22", t3["B4_edge"]["S_int"]),
        rrow("B_4^* (k=4, edge): resolvent gain 168 / S_eff(B_4^*)", "21/19", t3["B4_edge"]["gain"]),
        rrow("B_4^{body} (k=4, body): conservation defect Delta_DS", "9", t3["B4_body"]["Delta_DS"]),
        rrow("B_16 (k=16, star): internal propagation S_int(B_16)", "57", t3["B16"]["S_int"]),
        rrow("B_16 (k=16, star): resolvent gain 168 / S_eff(B_16)", "56/47", t3["B16"]["gain"]),
    ]

    table3 = [
        rrow("SU(3), L=4: sharp upper Casimir C_2(4 w_1)", "56/3", t4["c2_n3_hi"]),
        rrow("SU(4), L=4: sharp lower/upper C_2 ratio 20/32", "5/8", t4["c2_n4_lo"] / t4["c2_n4_hi"]),
        rrow("SU(4): harmonic Weyl constant alpha_4 = M_4/6", "7/18", t4["harm"][4]["alpha_N"]),
        rrow("SU(5): harmonic Weyl constant alpha_5 = M_5/10", "7/24", t4["harm"][5]["alpha_N"]),
        rrow("SU(6): harmonic Weyl constant alpha_6 = M_6/15", "37/150", t4["harm"][6]["alpha_N"]),
        rrow("SU(7): harmonic Weyl constant alpha_7 = M_7/21", "37/180", t4["harm"][7]["alpha_N"]),
        irow_sci("SU(3), t'=1/2, L=6: tail ratio r_max(3, 1/2, 6)", "140-dig iv", t4["r_n3_l6"]),
        irow_sci("SU(4), t'=1/2, L_cut=4: 2t' tail sum T_{B0}^2", "140-dig iv", t4["tb0_n4_l4"]),
    ]

    payload = {
        "ast_audit": ast_res,
        "bracket_irrep_checks": t4["bracket_checks"],
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    raw = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    sha16 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    out_path = pathlib.Path(__file__).resolve().parent / "certified_tables.json"
    out_path.write_text(raw, encoding="utf-8")
    assert len(table1) == 8 and len(table2) == 8 and len(table3) == 8
    print(f"YM148_CERTIFIED_24_ROWS_OK AST={ast_res} CHECKS={t4['bracket_checks']} SHA16={sha16}")
    for idx, tbl in enumerate((table1, table2, table3), 1):
        print(f"--- TABLE {idx} ---")
        for row in tbl:
            print(f"  {row['label']:55s} | {row['exact']:10s} | [{row['lo']}, {row['hi']}]")


if __name__ == "__main__":
    main()
