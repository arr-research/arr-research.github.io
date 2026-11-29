"""120-digit zero-quadrature interval certification for Paper YM-12 (ARR-2026-784X6XTEQS9EQ96Z):
Exact All-Coupling Variational Free-Energy Enclosures, (d-1)-Ladder Holder Upper Bounds,
Axial-Gauge Gibbs-Bogoliubov Lower Bounds, and Convexity Plaquette Expectation Brackets
in d-Dimensional SU(N) and U(N) Wilson Lattice Yang-Mills Theory.

Strict discipline:
- Zero black-box special functions (I_m(s) computed via positive power series + monotone geometric tail).
- Zero numerical quadrature (Z_{1p}(U(N), beta) via exact Toeplitz-Bessel det; Z_{1p}(SU(N), beta) via
  exact winding-sector sum + weighted Hadamard tail, and exact 2 I_1(beta)/beta for SU(2)).
- Zero 64-bit IEEE-754 float intermediate rounding for certified outward integers (direct mp.floor / mp.ceil at 120 dps).
"""

import fractions
import itertools
import json
from pathlib import Path
import mpmath as mp
from mpmath import iv

mp.mp.dps = 120
iv.dps = 120


def iv_lo(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(num: int, den: int) -> iv.mpf:
    return iv.mpf(num) / iv.mpf(den)


def bessel_I_iv(m: int, x: iv.mpf) -> iv.mpf:
    """Exact 120-digit interval enclosure of I_m(x) via positive power series + monotone geometric tail."""
    m = abs(int(m))
    if iv_hi(x) == 0:
        return iv.mpf(1) if m == 0 else iv.mpf(0)
    hx = x / iv.mpf(2)
    hx2 = hx * hx
    term = (hx ** m) / iv.mpf(mp.factorial(m))
    total = term
    k = 0
    while True:
        k += 1
        term = term * hx2 / (iv.mpf(k) * iv.mpf(m + k))
        total = total + term
        ratio_hi = iv_hi(hx2) / (mp.mpf(k + 1) * mp.mpf(m + k + 1))
        if ratio_hi < mp.mpf("0.5"):
            rem_hi = iv_hi(term) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem_hi < mp.mpf("1e-105") * max(mp.mpf(1), iv_lo(total)):
                return iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def det_iv(mat):
    """Exact pivot-free interval Leibniz determinant (optimal for N <= 5, handles singular rows cleanly)."""
    n = len(mat)
    if n <= 5:
        total = iv.mpf(0)
        for perm in itertools.permutations(range(n)):
            # Compute permutation sign
            inv = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if perm[i] > perm[j]:
                        inv += 1
            prod = iv.mpf(1)
            for r in range(n):
                prod = prod * mat[r][perm[r]]
            total = total + prod if (inv % 2 == 0) else total - prod
        return total
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    det = iv.mpf(1)
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(iv_lo(A[r][col]) + iv_hi(A[r][col])))
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        assert iv_lo(pv) > 0 or iv_hi(pv) < 0, f"Pivot contains zero at col={col}"
        det = det * pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            for c in range(col + 1, n):
                A[r][c] = A[r][c] - fac * A[col][c]
    return det if sign == 1 else -det


def Z_UN_sector_iv(N: int, q: int, s: iv.mpf) -> iv.mpf:
    """Exact 120-digit enclosure of Z_{U(N)}^{(q)}(s) = det_{1<=j,l<=N} I_{j-l+q}(s)."""
    cache = {}
    mat = []
    for j in range(N):
        row = []
        for l in range(N):
            idx = abs(j - l + q)
            if idx not in cache:
                cache[idx] = bessel_I_iv(idx, s)
            row.append(cache[idx])
        mat.append(row)
    return det_iv(mat)


def Z1p_and_dZ1p_iv(group: str, N: int, beta: iv.mpf):
    """Exact 120-digit enclosure of (Z_{1p}(G, beta), u_1(G, beta)) where
    Z_{1p}(G, beta) = int_G exp((beta/N) ReTr U) dU and
    u_1(G, beta) = (d/d beta) ln Z_{1p}(G, beta) = (1/N) <ReTr U>_{1p, beta}.
    Note: s = beta / N, so d/d beta = (1/N) d/ds, and I_m'(s) = (I_{m-1}(s) + I_{m+1}(s))/2."""
    s = beta / iv.mpf(N)
    if group == "SU" and N == 2:
        # Exact SU(2): Z_{1p}(SU(2), beta) = 2 I_1(beta) / beta = I_1(2s)/s
        # d/d beta ln(2 I_1(beta)/beta) = I_1'(beta)/I_1(beta) - 1/beta = I_2(beta)/I_1(beta)
        I1 = bessel_I_iv(1, beta)
        I2 = bessel_I_iv(2, beta)
        Z = iv.mpf(2) * I1 / beta
        u1 = I2 / I1
        return Z, u1

    if group == "U":
        # Z = det_{j,l} I_{j-l}(s); dZ/ds via Jacobi's formula (sum of N determinants with 1 row differentiated)
        cache = {}
        def getI(idx):
            idx = abs(idx)
            if idx not in cache:
                cache[idx] = bessel_I_iv(idx, s)
            return cache[idx]
        def getIprime(idx):
            return (getI(idx - 1) + getI(idx + 1)) / iv.mpf(2)
        mat = [[getI(j - l) for l in range(N)] for j in range(N)]
        Z = det_iv(mat)
        dZ_ds = iv.mpf(0)
        for r in range(N):
            mat_r = [
                [getIprime(j - l) if j == r else mat[j][l] for l in range(N)]
                for j in range(N)
            ]
            dZ_ds = dZ_ds + det_iv(mat_r)
        u1 = (dZ_ds / Z) / iv.mpf(N)
        return Z, u1

    # group == "SU" and N >= 3:
    # Z_{SU(N)}(s) = Z_{U(N)}^{(0)}(s) + 2 sum_{q=1}^Q Z_{U(N)}^{(q)}(s) + tail
    s_hi = iv_hi(s)
    I0_hi = iv_hi(bessel_I_iv(0, s))
    Q = max(N + 6, int(mp.ceil(s_hi * 2)) + N + 10)
    while True:
        m0 = Q + 2 - N
        rho = (s_hi / (mp.mpf(2) * (m0 + 1))) ** N
        if rho < mp.mpf("0.25"):
            B0 = (mp.sqrt(N) * I0_hi * ((s_hi / 2) ** m0) / mp.factorial(m0)) ** N
            tail_Z = mp.mpf(2) * B0 / (mp.mpf(1) - rho)
            if tail_Z < mp.mpf("1e-95"):
                break
        Q += 4

    # Also bound tail of dZ/ds: since |d/ds Z^{(q)}(s)| <= N * Z^{(q)}? Better:
    # For each row derivative, I'_m(s) <= I_0(s) * (s/2)^{m-1}/(m-1)! (since m-1 >= m0-1 >= 1).
    # By Hadamard, |d/ds Z^{(Q+1+r)}(s)| <= N * (sqrt(N)*I0*(s/2)^{m0-1}/(m0-1)!)^N * rho_d^r
    m0_d = max(1, Q + 1 - N)
    rho_d = (s_hi / (mp.mpf(2) * (m0_d + 1))) ** N
    while rho_d >= mp.mpf("0.25"):
        Q += 4
        m0_d = Q + 1 - N
        rho_d = (s_hi / (mp.mpf(2) * (m0_d + 1))) ** N
    B0_d = mp.mpf(N) * ((mp.sqrt(N) * I0_hi * ((s_hi / 2) ** m0_d) / mp.factorial(m0_d)) ** N)
    tail_dZ = mp.mpf(2) * B0_d / (mp.mpf(1) - rho_d)

    cache = {}
    def getI(idx):
        idx = abs(idx)
        if idx not in cache:
            cache[idx] = bessel_I_iv(idx, s)
        return cache[idx]
    def getIprime(idx):
        return (getI(idx - 1) + getI(idx + 1)) / iv.mpf(2)

    def sector_Z_and_dZ(q: int):
        mat = [[getI(j - l + q) for l in range(N)] for j in range(N)]
        zq = det_iv(mat)
        dzq = iv.mpf(0)
        for r in range(N):
            mat_r = [
                [getIprime(j - l + q) if j == r else mat[j][l] for l in range(N)]
                for j in range(N)
            ]
            dzq = dzq + det_iv(mat_r)
        return zq, dzq

    Z0, dZ0 = sector_Z_and_dZ(0)
    Z_tot = Z0
    dZ_tot = dZ0
    for q in range(1, Q + 1):
        zq, dzq = sector_Z_and_dZ(q)
        Z_tot = Z_tot + iv.mpf(2) * zq
        dZ_tot = dZ_tot + iv.mpf(2) * dzq

    Z_iv = iv.mpf([iv_lo(Z_tot), iv_hi(Z_tot) + tail_Z])
    dZ_iv = iv.mpf([iv_lo(dZ_tot) - tail_dZ, iv_hi(dZ_tot) + tail_dZ])
    u1_iv = (dZ_iv / Z_iv) / iv.mpf(N)
    return Z_iv, u1_iv


def axgb_lower_bound(group: str, N: int, d: int, beta: iv.mpf, h_num: int, h_den: int) -> iv.mpf:
    """Exact certified axial-gauge Gibbs-Bogoliubov lower bound at rational trial field h = h_num / h_den:
    f_d(G, beta) >= beta * ((2/d) u_1^2 + ((d-2)/d) u_1^4) - (2/d) * (N h u_1 - ln Z_1(G, h)),
    where Z_1(G, h) = Z_{1p}(G, N h)."""
    if h_num == 0:
        return iv.mpf(0)
    h = iv_frac(h_num, h_den)
    Z1, u1 = Z1p_and_dZ1p_iv(group, N, iv.mpf(N) * h)
    c2 = iv_frac(2, d)
    cd2 = iv_frac(d - 2, d)
    energy = beta * (c2 * (u1 ** 2) + cd2 * (u1 ** 4))
    kl = c2 * (iv.mpf(N) * h * u1 - iv.log(Z1))
    return energy - kl


def _fast_axgb_approx(group: str, N: int, d: int, b_f: float, h_f: float) -> float:
    """Fast 25-digit heuristic ONLY to pick a single good rational trial field h = p/q;
    the actual lower bound is certified at 120-digit interval arithmetic for that exact rational h."""
    if h_f <= 0:
        return 0.0
    old_dps = mp.mp.dps
    mp.mp.dps = 25
    try:
        beta = mp.mpf(b_f)
        h = mp.mpf(h_f)
        s = h  # since N*h / N = h
        if group == "SU" and N == 2:
            I1 = mp.besseli(1, 2 * s)
            I2 = mp.besseli(2, 2 * s)
            Z1 = I1 / s
            u1 = I2 / I1
        elif group == "U":
            M = mp.matrix([[mp.besseli(abs(j - l), s) for l in range(N)] for j in range(N)])
            Z1 = mp.det(M)
            dZ = mp.mpf(0)
            for r in range(N):
                Mr = M.copy()
                for l in range(N):
                    idx = abs(r - l)
                    Mr[r, l] = (mp.besseli(abs(idx - 1), s) + mp.besseli(idx + 1, s)) / 2
                dZ += mp.det(Mr)
            u1 = (dZ / Z1) / N
        else:
            Q = int(mp.ceil(s * 1.5)) + N + 8
            Z1 = mp.mpf(0)
            dZ = mp.mpf(0)
            for q in range(0, Q + 1):
                mult = 1 if q == 0 else 2
                M = mp.matrix([[mp.besseli(abs(j - l + q), s) for l in range(N)] for j in range(N)])
                zq = mp.det(M)
                dzq = mp.mpf(0)
                for r in range(N):
                    Mr = M.copy()
                    for l in range(N):
                        idx = abs(r - l + q)
                        Mr[r, l] = (mp.besseli(abs(idx - 1), s) + mp.besseli(idx + 1, s)) / 2
                    dzq += mp.det(Mr)
                Z1 += mult * zq
                dZ += mult * dzq
                if q > N and abs(zq) < mp.mpf("1e-20") * abs(Z1):
                    break
            u1 = (dZ / Z1) / N
        val = beta * (mp.mpf(2) / d * u1 ** 2 + mp.mpf(d - 2) / d * u1 ** 4) - mp.mpf(2) / d * (N * h * u1 - mp.log(Z1))
        return float(val)
    finally:
        mp.mp.dps = old_dps


def best_lower_bound(group: str, N: int, d: int, beta: iv.mpf):
    """Evaluate BOTH the exact (d-1)-ladder Jensen bound (2/d) ln Z_{1p}(G, beta) AND
    axial-gauge Gibbs-Bogoliubov at the fast-selected optimal rational h, certified at 120-digit iv."""
    Z1p, _ = Z1p_and_dZ1p_iv(group, N, beta)
    f_ladder = iv_frac(2, d) * iv.log(Z1p)
    best_lo = iv_lo(f_ladder)
    best_src = "ladder"
    best_h = "0"

    b_f = float(iv_lo(beta))
    h_max = max(1.0, 2.2 * (d - 1) * b_f / N)
    # Fast heuristic sweep to choose ONE rational h = hn / 20
    best_heur = float(best_lo)
    best_pair = None
    for k in range(1, 41):
        hn = max(1, int(round(h_max * k / 40.0 * 20)))
        fr = fractions.Fraction(hn, 20)
        hv = _fast_axgb_approx(group, N, d, b_f, float(fr))
        if hv > best_heur:
            best_heur = hv
            best_pair = (fr.numerator, fr.denominator)

    if best_pair is not None:
        val = axgb_lower_bound(group, N, d, beta, best_pair[0], best_pair[1])
        if iv_lo(val) > best_lo:
            best_lo = iv_lo(val)
            best_src = "axGB"
            best_h = f"{best_pair[0]}/{best_pair[1]}"
    return best_lo, best_src, best_h


def upper_bound_ladder_holder(group: str, N: int, d: int, beta: iv.mpf):
    """Exact certified (d-1)-ladder Holder upper bound:
    f_d(G, beta) <= min_{alpha} (1 / C(d, 2)) sum_{k=1}^{d-1} k * alpha_k * ln Z_{1p}(G, beta / alpha_k).
    Evaluate uniform alpha_k = 1/(d-1) (giving (1/(d-1)) ln Z_{1p}(G, (d-1)*beta)) AND weighted alpha_k = k / C(d,2)."""
    # 1) Uniform weights: (1/(d-1)) ln Z_{1p}(G, (d-1)*beta)
    Z_unif, _ = Z1p_and_dZ1p_iv(group, N, iv.mpf(d - 1) * beta)
    hi_unif = iv_hi(iv_frac(1, d - 1) * iv.log(Z_unif))

    # 2) Proportional weights: alpha_k = k / C(d, 2)
    M = d * (d - 1) // 2
    acc = iv.mpf(0)
    for k in range(1, d):
        # alpha_k = k / M -> beta / alpha_k = (M / k) * beta
        Zk, _ = Z1p_and_dZ1p_iv(group, N, iv_frac(M, k) * beta)
        acc = acc + iv_frac(k * k, M * M) * iv.log(Zk)
    hi_prop = iv_hi(acc)

    if hi_prop < hi_unif:
        return hi_prop, "prop_Holder"
    return hi_unif, "unif_Holder"


def certify_case(case_id: str, d: int, group: str, N: int, beta_num: int, beta_den: int):
    beta = iv_frac(beta_num, beta_den)
    b_frac = fractions.Fraction(beta_num, beta_den)

    f_lo, lo_src, h_opt = best_lower_bound(group, N, d, beta)
    f_hi, hi_src = upper_bound_ladder_holder(group, N, d, beta)
    assert f_lo > mp.mpf(0), f"Non-positive f_lo for {case_id}"
    assert f_lo < f_hi, f"Inversion f_lo >= f_hi for {case_id}: {float(f_lo)} >= {float(f_hi)}"

    # Convexity plaquette bracket: P_d(beta) in [(f_lo(beta) - f_hi(beta1))/(beta - beta1),
    #                                            (f_hi(beta2) - f_lo(beta))/(beta2 - beta)]
    # Pick optimal beta1 in (0, beta) and beta2 > beta from a small rational grid
    p_lo = mp.mpf(0)
    p_hi = mp.mpf(1)
    for frac1 in [(1, 4), (1, 2), (2, 3), (3, 4), (4, 5)]:
        b1_f = b_frac * fractions.Fraction(*frac1)
        b1_iv = iv_frac(b1_f.numerator, b1_f.denominator)
        f1_hi, _ = upper_bound_ladder_holder(group, N, d, b1_iv)
        cand_lo = (f_lo - f1_hi) / iv_hi(beta - b1_iv)
        if cand_lo > p_lo:
            p_lo = cand_lo
    for mult2 in [(5, 4), (3, 2), (2, 1), (3, 1)]:
        b2_f = b_frac * fractions.Fraction(*mult2)
        b2_iv = iv_frac(b2_f.numerator, b2_f.denominator)
        f2_hi, _ = upper_bound_ladder_holder(group, N, d, b2_iv)
        cand_hi = (f2_hi - f_lo) / iv_lo(b2_iv - beta)
        if cand_hi < p_hi:
            p_hi = cand_hi

    assert mp.mpf(0) <= p_lo < p_hi <= mp.mpf(1), f"Invalid plaquette bracket for {case_id}: [{float(p_lo)}, {float(p_hi)}]"

    # Direct 120-digit outward integers (ZERO 64-bit float rounding!)
    f_lo_e4 = int(mp.floor(f_lo * mp.mpf(10 ** 4)))
    f_hi_e4 = int(mp.ceil(f_hi * mp.mpf(10 ** 4)))
    p_lo_e4 = int(mp.floor(p_lo * mp.mpf(10 ** 4)))
    p_hi_e4 = int(mp.ceil(p_hi * mp.mpf(10 ** 4)))
    assert 0 < f_lo_e4 < f_hi_e4
    assert 0 <= p_lo_e4 < p_hi_e4 <= 10000

    return {
        "case_id": case_id,
        "PASS": True,
        "d": d,
        "group": f"{group}({N})",
        "group_type": group,
        "N": N,
        "beta_rational": f"{b_frac.numerator}/{b_frac.denominator}",
        "beta_float": float(b_frac),
        "lo_method": lo_src,
        "h_opt_rational": h_opt,
        "hi_method": hi_src,
        "f_lo_float": float(f_lo),
        "f_hi_float": float(f_hi),
        "p_lo_float": float(p_lo),
        "p_hi_float": float(p_hi),
        "e4": {
            "f_lo": f_lo_e4,
            "f_hi": f_hi_e4,
            "p_lo": p_lo_e4,
            "p_hi": p_hi_e4,
        },
    }


def run_all():
    specs = [
        # d = 3 (SU(2), SU(3), U(3)): strong, intermediate, and weak couplings!
        ("d3_su2_b1",  3, "SU", 2,  1, 1),
        ("d3_su2_b4",  3, "SU", 2,  4, 1),
        ("d3_su2_b10", 3, "SU", 2, 10, 1),
        ("d3_su3_b2",  3, "SU", 3,  2, 1),
        ("d3_su3_b6",  3, "SU", 3,  6, 1),
        ("d3_su3_b12", 3, "SU", 3, 12, 1),
        ("d3_u3_b6",   3, "U",  3,  6, 1),
        # d = 4 (SU(2), SU(3), SU(4), U(4)): strong, crossover, and deep weak coupling!
        ("d4_su2_b1",  4, "SU", 2,  1, 1),
        ("d4_su2_b3",  4, "SU", 2,  3, 1),
        ("d4_su2_b6",  4, "SU", 2,  6, 1),
        ("d4_su2_b12", 4, "SU", 2, 12, 1),
        ("d4_su3_b2",  4, "SU", 3,  2, 1),
        ("d4_su3_b6",  4, "SU", 3,  6, 1),
        ("d4_su3_b12", 4, "SU", 3, 12, 1),
        ("d4_su4_b4",  4, "SU", 4,  4, 1),
        ("d4_su4_b12", 4, "SU", 4, 12, 1),
        ("d4_u4_b12",  4, "U",  4, 12, 1),
        # d = 5 (SU(2), SU(3), U(3))
        ("d5_su2_b2",  5, "SU", 2,  2, 1),
        ("d5_su2_b8",  5, "SU", 2,  8, 1),
        ("d5_su3_b6",  5, "SU", 3,  6, 1),
        ("d5_u3_b6",   5, "U",  3,  6, 1),
    ]
    certs = [certify_case(*sp) for sp in specs]
    out = {
        "precision_dps": 120,
        "count": len(certs),
        "all_passed": all(c["PASS"] for c in certs),
        "certificates": certs,
    }
    root = Path(__file__).resolve().parents[2]
    out_path = root / "certificates" / "variational_free_energy_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"YM12_CERTS_PASS={sum(c['PASS'] for c in certs)}/{len(certs)} ALL_PASSED={out['all_passed']}")
    for c in certs:
        e4 = c["e4"]
        print(
            f"  {c['case_id']:12s} d={c['d']} {c['group']:5s} b={c['beta_rational']:3s} "
            f"f in [{e4['f_lo']/1e4:7.4f}, {e4['f_hi']/1e4:7.4f}] ({c['lo_method']:6s}/{c['hi_method']:11s}) "
            f"P in [{e4['p_lo']/1e4:.4f}, {e4['p_hi']/1e4:.4f}]"
        )
    return out


if __name__ == "__main__":
    run_all()
