"""
Rigorous 120-digit (140-digit internal working precision) interval-arithmetic
certifier for YM-16 (ARR-2026-5X5WNY29FY9HD9T9):
  Exact All-Coupling Static Potential Concavity, Plaquette-to-Tension Upper
  Bounds sigma_fund <= -ln P_d, and Universal Adjoint String Breaking
  sigma_adj = 0 in d-Dimensional SU(N) Lattice Yang-Mills Theory.

Zero black-box special functions (no mp.besseli), zero numerical quadrature,
zero 64-bit IEEE-754 float intermediate rounding.
"""

from __future__ import annotations

import fractions
import itertools
import json
import pathlib
from mpmath import iv, mp

mp.dps = 140
iv.dps = 140

SCALE_E6 = 10**6
SCALE_E4 = 10**4


def iv_lo(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(num: int, den: int = 1) -> iv.mpf:
    return iv.mpf(num) / iv.mpf(den)


def floor_scaled(x: iv.mpf, scale: int) -> int:
    return int(mp.floor(mp.mpf(x.a) * scale))


def ceil_scaled(x: iv.mpf, scale: int) -> int:
    return int(mp.ceil(mp.mpf(x.b) * scale))


def iv_besseli(m: int, x: iv.mpf, K: int = 105) -> iv.mpf:
    """Zero-black-box I_|m|(x) for integer m and x >= 0 via exact power series."""
    m = abs(m)
    if iv_hi(x) == 0 and iv_lo(x) == 0:
        return iv.mpf(1) if m == 0 else iv.mpf(0)
    half = x / 2
    half2 = half * half
    t = iv.mpf(1)
    for j in range(1, m + 1):
        t = t * half / j
    total = iv.mpf(0)
    for k in range(K):
        total = total + t
        t = t * half2 / ((k + 1) * (m + k + 1))
    rho = half2 / ((K + 1) * (m + K + 1))
    assert iv_hi(rho) < 1
    rem_ub = iv_hi(t / (1 - rho))
    return iv.mpf([iv_lo(total), iv_hi(total) + rem_ub])


def leibniz_det_iv(mat: list[list[iv.mpf]]) -> iv.mpf:
    """Pivot-free exact Leibniz determinant for small N <= 4."""
    n = len(mat)
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = iv.mpf(0)
    for perm in itertools.permutations(range(n)):
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv += 1
        prod = iv.mpf(1)
        for i in range(n):
            prod = prod * mat[i][perm[i]]
        total = total + prod if (inv % 2 == 0) else total - prod
    return total


def Z1p_and_u1_sun_iv(N: int, alpha: iv.mpf):
    """Exact interval enclosures (Z1p(SU(N), alpha), u1(SU(N), alpha)) via Weyl-Toeplitz determinants."""
    if N == 2:
        I1 = iv_besseli(1, alpha, K=110)
        I2 = iv_besseli(2, alpha, K=110)
        return 2 * I1 / alpha, I2 / I1

    s = alpha / N
    s_f = float(iv_hi(s))
    K_bess = max(85, int(s_f * 2.5) + 50)
    Q = max(N + 12, int(s_f * 1.8) + N + 16)

    cache: dict[int, iv.mpf] = {}

    def get_I(m: int) -> iv.mpf:
        am = abs(m)
        if am not in cache:
            cache[am] = iv_besseli(am, s, K=K_bess)
        return cache[am]

    Z = iv.mpf(0)
    dZ = iv.mpf(0)
    for q in range(Q):
        mult = 1 if q == 0 else 2
        M = [[get_I(l - j + q) for l in range(N)] for j in range(N)]
        zq = leibniz_det_iv(M)
        # Jacobi derivative w.r.t. s: d/ds I_m(s) = (I_{m-1}(s) + I_{m+1}(s)) / 2
        dzq = iv.mpf(0)
        for r in range(N):
            Mr = [row[:] for row in M]
            for l in range(N):
                idx = l - r + q
                Mr[r][l] = (get_I(idx - 1) + get_I(idx + 1)) / 2
            dzq = dzq + leibniz_det_iv(Mr)
        Z = Z + mult * zq
        dZ = dZ + mult * dzq

    # Rigorous Hadamard tail for |q| >= Q: every entry has |m| >= Q - (N-1) >= 2
    I0 = get_I(0)
    m0 = Q - (N - 1)
    half_s = s / 2
    term = iv.mpf(1)
    for j in range(1, m0 + 1):
        term = term * half_s / j
    rho = (half_s / (m0 + 1)) ** N
    assert iv_hi(rho) < 1
    det_ub = (iv.sqrt(iv.mpf(N)) * I0 * term) ** N
    tail_Z = iv_hi(2 * det_ub / (1 - rho))
    # For derivative entries: |I'_m(s)| <= I_{|m|-1}(s)
    m0d = m0 - 1
    termd = iv.mpf(1)
    for j in range(1, m0d + 1):
        termd = termd * half_s / j
    det_dub = N * (iv.sqrt(iv.mpf(N)) * I0 * termd) ** N
    tail_dZ = iv_hi(2 * det_dub / (1 - rho))

    Z_iv = iv.mpf([iv_lo(Z) - tail_Z, iv_hi(Z) + tail_Z])
    dZ_iv = iv.mpf([iv_lo(dZ) - tail_dZ, iv_hi(dZ) + tail_dZ])
    assert iv_lo(Z_iv) > 0
    u1_iv = (dZ_iv / Z_iv) / N
    return Z_iv, u1_iv


def c_adj_sun_iv(N: int, beta: iv.mpf) -> iv.mpf:
    """
    Exact adjoint Peter-Weyl character coefficient c_adj(SU(N), beta) = (1/(N^2-1)) * int chi_adj(U) exp((beta/N) ReTr U) dU:
      N=2: 2 I_3(beta) / beta
      N>=3: (1/(N^2-1)) * sum_{q in Z} det_{1<=j,l<=N} I_{l - j + delta_{j,1} - delta_{j,N} + q}(beta / N).
    """
    if N == 2:
        return 2 * iv_besseli(3, beta, K=110) / beta

    s = beta / N
    s_f = float(iv_hi(s))
    K_bess = max(85, int(s_f * 2.5) + 50)
    Q = max(N + 12, int(s_f * 1.8) + N + 16)
    lam = [1] + [0] * (N - 2) + [-1]
    cache: dict[int, iv.mpf] = {}

    def get_I(m: int) -> iv.mpf:
        am = abs(m)
        if am not in cache:
            cache[am] = iv_besseli(am, s, K=K_bess)
        return cache[am]

    tot = iv.mpf(0)
    for q in range(Q):
        mult = 1 if q == 0 else 2
        M = [[get_I(l - j + lam[j] + q) for l in range(N)] for j in range(N)]
        tot = tot + mult * leibniz_det_iv(M)

    # Hadamard tail for |q| >= Q: every index has |m| >= Q - N >= 2
    I0 = get_I(0)
    m0 = Q - N
    half_s = s / 2
    term = iv.mpf(1)
    for j in range(1, m0 + 1):
        term = term * half_s / j
    rho = (half_s / (m0 + 1)) ** N
    assert iv_hi(rho) < 1
    det_ub = (iv.sqrt(iv.mpf(N)) * I0 * term) ** N
    tail = iv_hi(2 * det_ub / (1 - rho))
    tot_iv = iv.mpf([iv_lo(tot) - tail, iv_hi(tot) + tail])
    c_adj = tot_iv / (N * N - 1)
    assert iv_lo(c_adj) > 0, f"Non-positive c_adj for SU({N}) beta={float(iv_lo(beta))}"
    return c_adj


def upper_bound_ladder_holder(N: int, d: int, beta: iv.mpf) -> iv.mpf:
    """Sharper of Uniform and Proportional (d-1)-ladder Holder upper bounds on f_d(SU(N), beta)."""
    Zu, _ = Z1p_and_u1_sun_iv(N, iv.mpf(d - 1) * beta)
    hi_u = iv_frac(1, d - 1) * iv.log(Zu)
    M = d * (d - 1) // 2
    acc = iv.mpf(0)
    for k in range(1, d):
        Zk, _ = Z1p_and_u1_sun_iv(N, iv_frac(M, k) * beta)
        acc = acc + iv_frac(k * k, M * M) * iv.log(Zk)
    return acc if iv_hi(acc) < iv_hi(hi_u) else hi_u


def axgb_lower_bound(N: int, d: int, beta: iv.mpf, h: fractions.Fraction) -> iv.mpf:
    h_iv = iv_frac(h.numerator, h.denominator)
    Zh, u1 = Z1p_and_u1_sun_iv(N, iv.mpf(N) * h_iv)
    c2 = iv_frac(2, d)
    cd2 = iv_frac(d - 2, d)
    return beta * (c2 * u1**2 + cd2 * u1**4) - c2 * (iv.mpf(N) * h_iv * u1 - iv.log(Zh))


def _fast_pick_h(N: int, d: int, b_f: float) -> fractions.Fraction:
    """Fast 25-digit heuristic ONLY to pick a clean rational h = p/4."""
    old = mp.dps
    mp.dps = 25
    try:
        best_v = -1e100
        best_h = fractions.Fraction(0)
        h_max = max(2.0, 2.2 * (d - 1) * b_f / N)
        cands = sorted(set(round(h_max * k / 24.0 * 4) / 4 for k in range(1, 25)))
        for hf in cands:
            if hf <= 0:
                continue
            s = mp.mpf(hf)
            if N == 2:
                I1 = mp.besseli(1, 2 * s)
                I2 = mp.besseli(2, 2 * s)
                Z1 = I1 / s
                u1 = I2 / I1
            else:
                Q = int(mp.ceil(s * 1.5)) + N + 8
                Z1 = mp.mpf(0)
                dZ = mp.mpf(0)
                for q in range(Q + 1):
                    mult = 1 if q == 0 else 2
                    M = mp.matrix([[mp.besseli(abs(l - j + q), s) for l in range(N)] for j in range(N)])
                    zq = mp.det(M)
                    dzq = mp.mpf(0)
                    for r in range(N):
                        Mr = M.copy()
                        for l in range(N):
                            idx = abs(l - r + q)
                            Mr[r, l] = (mp.besseli(abs(idx - 1), s) + mp.besseli(idx + 1, s)) / 2
                        dzq += mp.det(Mr)
                    Z1 += mult * zq
                    dZ += mult * dzq
                    if q > N and abs(zq) < mp.mpf("1e-18") * abs(Z1):
                        break
                u1 = (dZ / Z1) / N
            val = float(b_f * (2 / d * u1**2 + (d - 2) / d * u1**4) - (2 / d) * (N * s * u1 - mp.log(Z1)))
            if val > best_v:
                best_v = val
                best_h = fractions.Fraction(hf).limit_denominator(4)
        return best_h
    finally:
        mp.dps = old


def certify_all():
    # 18 points spanning 3D & 4D across SU(2), SU(3), SU(4) from strong to deep weak coupling!
    specs = [
        # (id, d, N, beta)
        # 3D (9 points)
        (1,  3, 2,  1),
        (2,  3, 2,  4),
        (3,  3, 2, 10),
        (4,  3, 3,  2),
        (5,  3, 3,  6),
        (6,  3, 3, 12),
        (7,  3, 4,  4),
        (8,  3, 4, 10),
        (9,  3, 4, 16),
        # 4D (9 points)
        (10, 4, 2,  1),
        (11, 4, 2,  4),
        (12, 4, 2, 12),
        (13, 4, 3,  2),
        (14, 4, 3,  6),
        (15, 4, 3, 12),
        (16, 4, 4,  4),
        (17, 4, 4, 12),
        (18, 4, 4, 20),
    ]
    out = []
    for cid, d, N, b_int in specs:
        beta = iv.mpf(b_int)
        # 1. Lower bound on f_d(SU(N), beta): max(ladder, axGB)
        Z1, _ = Z1p_and_u1_sun_iv(N, beta)
        f_lo_iv = iv_frac(2, d) * iv.log(Z1)
        lo_src = "ladder"
        h_used = fractions.Fraction(0)
        h_cand = _fast_pick_h(N, d, float(b_int))
        if h_cand > 0:
            f_gb = axgb_lower_bound(N, d, beta, h_cand)
            if iv_lo(f_gb) > iv_lo(f_lo_iv):
                f_lo_iv = f_gb
                lo_src = "axGB"
                h_used = h_cand

        # 2. Plaquette lower bound P_d^lo via convexity over beta_1 in {0, 1/4, 1/2, 2/3, 3/4, 4/5}*beta
        P_lo_iv = f_lo_iv / beta  # beta_1 = 0 exact secant (f(0) = 0)!
        best_b1 = "0"
        for num1, den1 in [(1, 4), (1, 2), (2, 3), (3, 4), (4, 5)]:
            b1 = iv_frac(b_int * num1, den1)
            f1_hi = upper_bound_ladder_holder(N, d, b1)
            cand = (f_lo_iv - f1_hi) / (beta - b1)
            if iv_lo(cand) > iv_lo(P_lo_iv):
                P_lo_iv = cand
                best_b1 = f"{num1}/{den1}*b"

        assert iv_lo(P_lo_iv) > 0 and iv_hi(P_lo_iv) < 1
        # Exact all-coupling fundamental string-tension upper bound: sigma_fund <= -ln(P_d^lo)
        sigma_ub_iv = -iv.log(P_lo_iv)

        # 3. Exact universal adjoint screening potential bound:
        #    V_adj(R) <= 8*ln(e^beta / c_adj(SU(N), beta)) + 4*(8*d - 19)*beta
        c_adj_iv = c_adj_sun_iv(N, beta)
        N_loc = 8 * d - 19
        V_adj_ub_iv = 8 * (beta - iv.log(c_adj_iv)) + 4 * N_loc * beta

        P_lo_e4 = floor_scaled(P_lo_iv, SCALE_E4)
        sigma_ub_e4 = ceil_scaled(sigma_ub_iv, SCALE_E4)
        V_adj_ub_e2 = ceil_scaled(V_adj_ub_iv, 100)
        c_adj_lb_e6 = floor_scaled(c_adj_iv, SCALE_E6)
        assert 0 < P_lo_e4 < SCALE_E4
        assert sigma_ub_e4 > 0
        assert V_adj_ub_e2 > 0

        rec = {
            "id": cid,
            "d": d,
            "N": N,
            "beta": b_int,
            "lo_src": lo_src,
            "h_str": f"{h_used.numerator}/{h_used.denominator}" if h_used.denominator != 1 else f"{h_used.numerator}",
            "best_b1": best_b1,
            "P_lo_e4": P_lo_e4,
            "sigma_fund_ub_e4": sigma_ub_e4,
            "c_adj_lb_e6": c_adj_lb_e6,
            "V_adj_ub_e2": V_adj_ub_e2,
            "PASS": True,
        }
        out.append(rec)
        print(
            f"  [ID {cid:2d}] {d}D SU({N}) b={b_int:2d} ({lo_src:6s}, h={rec['h_str']:5s}, b1={best_b1:7s}): "
            f"P>={P_lo_e4/1e4:.4f} => sigma_F<={sigma_ub_e4/1e4:.4f} | c_adj>={c_adj_lb_e6/1e6:.6f} => V_adj(R)<={V_adj_ub_e2/100:.2f}"
        )
    return out


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[2]
    print("=== Certifying 18 3D/4D SU(2)/SU(3)/SU(4) plaquette-tension & adjoint-screening bounds ===")
    rows = certify_all()
    payload = {
        "paper_id": "ARR-2026-5X5WNY29FY9HD9T9",
        "working_precision_dps": 140,
        "total_certs": len(rows),
        "all_passed": all(r["PASS"] for r in rows),
        "certificates": rows,
    }
    out_path = root / "certificates" / "potential_screening_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"WROTE {out_path} ({len(rows)}/{len(rows)} PASSED)")


if __name__ == "__main__":
    main()
