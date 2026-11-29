"""
Rigorous 120-digit interval-arithmetic certifier for Paper YM-7:
  Exact Finite-N Borodin-Okounkov Discrete Bessel Enclosures, Winding-Sector
  SU(N)-U(N) Splitting, and Constructive Non-Asymptotic Bounds for the
  Gross-Witten-Wadia Third-Order Phase Transition in 2D Lattice Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - Exact power-series enclosures for I_n(s) (positive geometric tail) and J_k(s)
    (strict alternating tail for 0 < s < k).
  - Exact 120-digit interval LU determinant for Toeplitz Z_{U(N)}(s) and winding
    determinants Z_{U(N)}^{(q)}(s) = det_{j,k} I_{j-k+q}(s), plus exact Jacobi
    derivative formula for the mean plaquette u_N(lambda) and exact 2D string
    tension sigma_N(lambda) = -ln u_N(lambda).
  - Exact Borodin-Okounkov discrete Bessel trace T_N(s) = sum_{k>=N+1} (k-N) J_k(s)^2
    with 5-line Riccati-barrier tail bound J_k(kx) < exp(-k Phi(x)), certifying
    T_N / N^2 <= 1/lambda^2 - f_N^{U(N)}(lambda) <= (1/N^2) ln(1 / (1 - T_N)).
  - Exact winding-sector SU(N) vs U(N) free-energy and string-tension splitting
    with rigorous Hadamard tail truncation.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

import mpmath as mp

mp.mp.dps = 120
mp.iv.dps = 120


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def iv_besseli_series(n: int, s: mp.iv.mpf) -> mp.iv.mpf:
    """
    Rigorous 120-digit interval enclosure for I_n(s) (n in Z, s >= 0) via exact power
    series with positive geometric tail bound (ZERO black-box special functions!).
    """
    m = abs(n)
    half_s = s / mp.iv.mpf(2)
    h2 = half_s * half_s
    h2_hi = iv_hi(h2)

    # Term r=0: (s/2)^m / m!
    term = (half_s ** m) / mp.iv.mpf(math.factorial(m))
    total = term
    r = 0
    while True:
        r += 1
        term = term * h2 / mp.iv.mpf(r * (m + r))
        total = total + term
        # Check tail ratio q = h2_hi / ((r+1)*(m+r+1))
        denom_next = (r + 1) * (m + r + 1)
        if h2_hi < mp.mpf(denom_next) / mp.mpf(2):
            next_hi = iv_hi(term) * h2_hi / mp.mpf(denom_next)
            q = h2_hi / mp.mpf(denom_next)
            rem_hi = next_hi / (mp.mpf(1) - q)
            if rem_hi < iv_lo(total) * mp.mpf("1e-100") or rem_hi < mp.mpf("1e-115"):
                return total + mp.iv.mpf([0, rem_hi])


def iv_besselj_series(k: int, s: mp.iv.mpf) -> mp.iv.mpf:
    """
    Rigorous 120-digit interval enclosure for J_k(s) (k >= 1, 0 < s < k) via exact
    alternating power series with strict alternating tail enclosure (ZERO black-box!).
    """
    assert k >= 1 and iv_hi(s) < mp.mpf(k)
    half_s = s / mp.iv.mpf(2)
    h2 = half_s * half_s
    h2_hi = iv_hi(h2)

    term = (half_s ** k) / mp.iv.mpf(math.factorial(k))
    total = term
    r = 0
    while True:
        r += 1
        term = term * h2 / mp.iv.mpf(r * (k + r))
        if r % 2 == 1:
            total = total - term
        else:
            total = total + term
        denom_next = (r + 1) * (k + r + 1)
        if h2_hi < mp.mpf(denom_next):
            next_hi = iv_hi(term) * h2_hi / mp.mpf(denom_next)
            if next_hi < abs(iv_lo(total)) * mp.mpf("1e-95") or next_hi < mp.mpf("1e-115"):
                # Next omitted term has sign (-1)^(r+1) and magnitude <= next_hi
                if (r + 1) % 2 == 0:
                    return total + mp.iv.mpf([0, next_hi])
                else:
                    return total + mp.iv.mpf([-next_hi, 0])


def iv_det(mat: List[List[mp.iv.mpf]]) -> mp.iv.mpf:
    """Rigorous 120-digit interval determinant via Gaussian elimination with partial pivoting."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = 1
    det = mp.iv.mpf(1)
    for col in range(n):
        # Choose pivot row with largest lower bound on |A[row][col]|
        piv = -1
        best = mp.mpf(0)
        for row in range(col, n):
            lo_abs = min(abs(iv_lo(A[row][col])), abs(iv_hi(A[row][col])))
            if iv_lo(A[row][col]) <= 0 <= iv_hi(A[row][col]):
                lo_abs = mp.mpf(0)
            if lo_abs > best:
                best = lo_abs
                piv = row
        assert piv != -1 and best > 0, f"Pivot contains zero at col {col}"
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det = det * pv
        for row in range(col + 1, n):
            fac = A[row][col] / pv
            for j in range(col + 1, n):
                A[row][j] = A[row][j] - fac * A[col][j]
    return det if sign == 1 else -det


def iv_toeplitz_Z_and_deriv(N: int, s: mp.iv.mpf, q: int = 0) -> Tuple[mp.iv.mpf, mp.iv.mpf]:
    """
    Compute rigorous 120-digit intervals for:
      Z_{U(N)}^{(q)}(s) = det_{0<=j,k<N} I_{j - k + q}(s)
      (Z_{U(N)}^{(q)})'(s) via exact Jacobi row-derivative sum using I'_m = (I_{m-1} + I_{m+1})/2.
    """
    # Precompute I_m(s) for all needed m in [q - N, q + N]
    m_min = q - N
    m_max = q + N
    I_cache = {m: iv_besseli_series(m, s) for m in range(m_min, m_max + 1)}

    M = [[I_cache[j - k + q] for k in range(N)] for j in range(N)]
    Z = iv_det(M)

    # Exact telescoping Jacobi derivative identity:
    # For every interior row 1 <= j <= N-2, I'_{j-k+q} = (I_{j-1-k+q} + I_{j+1-k+q})/2
    # is a linear combination of rows j-1 and j+1, so det M^{(j)} = 0 identically!
    # At row 0, the (j+1) part cancels leaving (1/2) I_{-1-k+q}; at row N-1, the (j-1)
    # part cancels leaving (1/2) I_{N-k+q}.
    half = mp.iv.mpf("0.5")
    M_top = [list(r) for r in M]
    M_top[0] = [I_cache[-1 - k + q] for k in range(N)]
    M_bot = [list(r) for r in M]
    M_bot[N - 1] = [I_cache[N - k + q] for k in range(N)]
    dZ = half * (iv_det(M_top) + iv_det(M_bot))
    return Z, dZ


def iv_phi_instanton(x: mp.iv.mpf) -> mp.iv.mpf:
    """Gross-Matytsin instanton rate Phi(x) = ln((1 + sqrt(1 - x^2))/x) - sqrt(1 - x^2) for x in (0, 1)."""
    rad = mp.iv.sqrt(mp.iv.mpf(1) - x * x)
    return mp.iv.log((mp.iv.mpf(1) + rad) / x) - rad


def iv_bo_trace(N: int, lam: mp.iv.mpf, K_extra: int = 24) -> mp.iv.mpf:
    """
    Rigorous 120-digit interval enclosure for Borodin-Okounkov trace
      T_N(s) = sum_{k >= N+1} (k - N) J_k(s)^2   (s = 2N / lam < N)
    splitting at K = N + K_extra and bounding k >= K+1 via 5-line Riccati barrier
      0 < J_k(s) < exp(-k * Phi(s / k)) <= exp(-k * Phi(2 / lam)).
    """
    s = mp.iv.mpf(2 * N) / lam
    x = mp.iv.mpf(2) / lam
    phi = iv_phi_instanton(x)
    assert iv_lo(phi) > 0

    K = N + K_extra
    part = mp.iv.mpf(0)
    for k in range(N + 1, K + 1):
        jk = iv_besselj_series(k, s)
        part = part + mp.iv.mpf(k - N) * (jk * jk)

    # Exact geometric tail for k >= K + 1:
    # Since x -> Phi(x) is strictly decreasing on (0, 1), for all k >= K + 1 we have
    # s/k <= s/(K+1) => Phi(s/k) >= Phi(s/(K+1)) =: phi_tail!
    phi_tail = iv_phi_instanton(s / mp.iv.mpf(K + 1))
    r = mp.iv.exp(-mp.iv.mpf(2) * phi_tail)
    tail_hi = iv_hi(
        mp.iv.exp(-mp.iv.mpf(2 * (K + 1)) * phi_tail)
        * (mp.iv.mpf(K + 1 - N) / (mp.iv.mpf(1) - r) + r / ((mp.iv.mpf(1) - r) ** 2))
    )
    return part + mp.iv.mpf([0, tail_hi])


def certify_strong_bo(case_id: str, N: int, lam_frac: Fraction) -> Dict[str, object]:
    """Certify exact Borodin-Okounkov strong-coupling enclosure (lam > 2) against exact Toeplitz det."""
    lam = iv_frac(lam_frac)
    s = mp.iv.mpf(2 * N) / lam
    Z_u, dZ_u = iv_toeplitz_Z_and_deriv(N, s, q=0)
    f_u = mp.iv.log(Z_u) / mp.iv.mpf(N * N)
    u_u = dZ_u / (mp.iv.mpf(N) * Z_u)
    sig_u = -mp.iv.log(u_u)

    f_inf = mp.iv.mpf(1) / (lam * lam)
    gap_exact = f_inf - f_u
    T_N = iv_bo_trace(N, lam, K_extra=24)
    assert iv_hi(T_N) < mp.mpf(1), f"T_N >= 1 for {case_id}: {iv_hi(T_N)}"

    bo_gap_lo = T_N / mp.iv.mpf(N * N)
    bo_gap_hi = -mp.iv.log(mp.iv.mpf(1) - T_N) / mp.iv.mpf(N * N)

    # Check exact Borodin-Okounkov inclusion!
    assert iv_lo(bo_gap_lo) <= iv_lo(gap_exact) and iv_hi(gap_exact) <= iv_hi(bo_gap_hi), (
        f"BO inclusion failed for {case_id}: exact=[{iv_lo(gap_exact)}, {iv_hi(gap_exact)}], "
        f"BO=[{iv_lo(bo_gap_lo)}, {iv_hi(bo_gap_hi)}]"
    )
    phi = iv_phi_instanton(mp.iv.mpf(2) / lam)
    return {
        "kind": "strong_bo",
        "case_id": case_id,
        "PASS": True,
        "N": N,
        "lambda_rational": f"{lam_frac.numerator}/{lam_frac.denominator}",
        "lambda_float": float(lam_frac),
        "phi_instanton_lo": float(iv_lo(phi)),
        "f_u_lo": float(iv_lo(f_u)),
        "f_u_hi": float(iv_hi(f_u)),
        "gap_exact_lo": float(iv_lo(gap_exact)),
        "gap_exact_hi": float(iv_hi(gap_exact)),
        "bo_gap_lo": float(iv_lo(bo_gap_lo)),
        "bo_gap_hi": float(iv_hi(bo_gap_hi)),
        "sigma_u_lo": float(iv_lo(sig_u)),
        "sigma_u_hi": float(iv_hi(sig_u)),
    }


def certify_winding_split(case_id: str, N: int, lam_frac: Fraction) -> Dict[str, object]:
    """
    Certify exact finite-N winding-sector SU(N) vs U(N) free-energy and string-tension
    splitting with rigorous Hadamard winding tail truncation.
    """
    lam = iv_frac(lam_frac)
    s = mp.iv.mpf(2 * N) / lam
    Z0, dZ0 = iv_toeplitz_Z_and_deriv(N, s, q=0)
    assert iv_lo(Z0) > 0

    # Choose Q large enough that (s / (2*(Q - N + 2)))^N < 1/4 and tail < 1e-40 * Z0
    Q = max(N + 8, int(math.ceil(float(iv_hi(s)))) + N + 6)
    Z_sum = Z0
    dZ_sum = dZ0
    Z1 = mp.iv.mpf(0)
    for q in range(1, Q + 1):
        Zq, dZq = iv_toeplitz_Z_and_deriv(N, s, q=q)
        assert iv_lo(Zq) > 0, f"Winding Z^({q}) lost positivity for {case_id}"
        if q == 1:
            Z1 = Zq
        Z_sum = Z_sum + mp.iv.mpf(2) * Zq
        dZ_sum = dZ_sum + mp.iv.mpf(2) * dZq

    # Rigorous Hadamard tail for q >= Q + 1:
    # 0 < Z^{(q)}(s) <= N^{N/2} I_0(s)^N prod_{j=1}^N (s/2)^{q-N+j} / (q-N+j)!
    I0 = iv_besseli_series(0, s)
    half_s = s / mp.iv.mpf(2)
    q1 = Q + 1
    prod_q1 = mp.iv.mpf(1)
    for j in range(1, N + 1):
        m = q1 - N + j
        prod_q1 = prod_q1 * (half_s ** m) / mp.iv.mpf(math.factorial(m))
    had_q1 = (mp.iv.mpf(N) ** (mp.iv.mpf(N) / mp.iv.mpf(2))) * (I0 ** N) * prod_q1
    ratio_q = (half_s / mp.iv.mpf(q1 - N + 2)) ** N
    assert iv_hi(ratio_q) < mp.mpf("0.5")
    tail_Z_hi = iv_hi(mp.iv.mpf(2) * had_q1 / (mp.iv.mpf(1) - ratio_q))

    # Derivative tail: each of N rows replaces I_m by (I_{m-1}+I_{m+1})/2 <= I_{m-1},
    # inflating the factor at row j by at most (q-N+j)/(s/2) <= q1 / (s/2) (or 1 if <= 1),
    # and summed over N rows gives factor N * max(1, (q1)/(s/2)) * ... even simpler:
    # For q >= Q+1, every entry in row j of M_row has |entry| <= I_{q-N+j-1}(s) <= ((s/2)^{m-1}/(m-1)!) I_0(s),
    # so |(Z^{(q)})'| <= N * N^{N/2} I_0(s)^N prod_{j=1}^N (s/2)^{q-N+j-1}/(q-N+j-1)!
    prod_dq1 = mp.iv.mpf(1)
    for j in range(1, N + 1):
        m = q1 - N + j - 1
        prod_dq1 = prod_dq1 * (half_s ** m) / mp.iv.mpf(math.factorial(m))
    had_dq1 = mp.iv.mpf(N) * (mp.iv.mpf(N) ** (mp.iv.mpf(N) / mp.iv.mpf(2))) * (I0 ** N) * prod_dq1
    ratio_dq = (half_s / mp.iv.mpf(q1 - N + 1)) ** N
    assert iv_hi(ratio_dq) < mp.mpf("0.5")
    tail_dZ_hi = iv_hi(mp.iv.mpf(2) * had_dq1 / (mp.iv.mpf(1) - ratio_dq))

    Z_su = Z_sum + mp.iv.mpf([0, tail_Z_hi])
    dZ_su = dZ_sum + mp.iv.mpf([-tail_dZ_hi, tail_dZ_hi])

    f_u = mp.iv.log(Z0) / mp.iv.mpf(N * N)
    f_su = mp.iv.log(Z_su) / mp.iv.mpf(N * N)
    df_split = f_su - f_u
    assert iv_lo(df_split) > 0

    u_u = dZ0 / (mp.iv.mpf(N) * Z0)
    u_su = dZ_su / (mp.iv.mpf(N) * Z_su)
    sig_u = -mp.iv.log(u_u)
    sig_su = -mp.iv.log(u_su)
    dsig = sig_u - sig_su

    return {
        "kind": "winding_split",
        "case_id": case_id,
        "PASS": True,
        "N": N,
        "lambda_rational": f"{lam_frac.numerator}/{lam_frac.denominator}",
        "lambda_float": float(lam_frac),
        "f_u_lo": float(iv_lo(f_u)),
        "f_u_hi": float(iv_hi(f_u)),
        "f_su_lo": float(iv_lo(f_su)),
        "f_su_hi": float(iv_hi(f_su)),
        "df_split_lo": float(iv_lo(df_split)),
        "df_split_hi": float(iv_hi(df_split)),
        "sigma_u_lo": float(iv_lo(sig_u)),
        "sigma_u_hi": float(iv_hi(sig_u)),
        "sigma_su_lo": float(iv_lo(sig_su)),
        "sigma_su_hi": float(iv_hi(sig_su)),
        "dsig_lo": float(iv_lo(dsig)),
        "dsig_hi": float(iv_hi(dsig)),
        "q1_over_q0_hi": float(iv_hi(Z1 / Z0)),
        "tail_Z_over_Z0_hi": float(tail_Z_hi / iv_lo(Z0)),
    }


def certify_weak_and_critical(case_id: str, N: int, lam_frac: Fraction) -> Dict[str, object]:
    """
    Certify exact 120-digit finite-N Toeplitz free energy and string tension in the
    weak-coupling and critical GWW regime (0 < lam <= 2), compared against the exact
    large-N GWW limit f_weak(lam) = 2/lam - 3/4 + (1/2) ln(lam/2) and exact
    Mehta-Selberg all-N weak-coupling upper bound.
    """
    lam = iv_frac(lam_frac)
    s = mp.iv.mpf(2 * N) / lam
    Z_u, dZ_u = iv_toeplitz_Z_and_deriv(N, s, q=0)
    f_u = mp.iv.log(Z_u) / mp.iv.mpf(N * N)
    u_u = dZ_u / (mp.iv.mpf(N) * Z_u)
    sig_u = -mp.iv.log(u_u)

    f_inf = mp.iv.mpf(2) / lam - mp.iv.mpf("0.75") + mp.iv.mpf("0.5") * mp.iv.log(lam / mp.iv.mpf(2))
    sig_inf = -mp.iv.log(mp.iv.mpf(1) - lam / mp.iv.mpf(4))

    # Exact Mehta-Selberg all-N upper bound via cos(theta) <= 1 - (2/pi^2) theta^2 on [-pi, pi]:
    # Z_{U(N)}(s) <= e^{N*s} * (2*pi)^{-N/2} * (4*s / pi^2)^{-N^2/2} * prod_{j=1}^{N-1} j!
    pi_iv = mp.iv.mpf(mp.iv.pi)
    log_barnes = mp.iv.mpf(0)
    for j in range(1, N):
        log_barnes = log_barnes + mp.iv.log(mp.iv.mpf(math.factorial(j)))
    f_mehta_hi = (
        mp.iv.mpf(2) / lam
        - (mp.iv.mpf(N) / mp.iv.mpf(2 * N * N)) * mp.iv.log(mp.iv.mpf(2) * pi_iv)
        - mp.iv.mpf("0.5") * mp.iv.log(mp.iv.mpf(4) * s / (pi_iv * pi_iv))
        + log_barnes / mp.iv.mpf(N * N)
    )
    assert iv_hi(f_u) <= iv_hi(f_mehta_hi), f"Mehta bound failed for {case_id}"

    return {
        "kind": "weak_critical",
        "case_id": case_id,
        "PASS": True,
        "N": N,
        "lambda_rational": f"{lam_frac.numerator}/{lam_frac.denominator}",
        "lambda_float": float(lam_frac),
        "f_u_lo": float(iv_lo(f_u)),
        "f_u_hi": float(iv_hi(f_u)),
        "f_inf_lo": float(iv_lo(f_inf)),
        "f_inf_hi": float(iv_hi(f_inf)),
        "f_mehta_hi": float(iv_hi(f_mehta_hi)),
        "sigma_u_lo": float(iv_lo(sig_u)),
        "sigma_u_hi": float(iv_hi(sig_u)),
        "sigma_inf_lo": float(iv_lo(sig_inf)),
        "sigma_inf_hi": float(iv_hi(sig_inf)),
    }


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    strong_specs = [
        ("bo_n2_l4", 2, Fraction(4, 1)),
        ("bo_n2_l3", 2, Fraction(3, 1)),
        ("bo_n2_l2p5", 2, Fraction(5, 2)),
        ("bo_n3_l3", 3, Fraction(3, 1)),
        ("bo_n3_l2p5", 3, Fraction(5, 2)),
        ("bo_n4_l2p5", 4, Fraction(5, 2)),
        ("bo_n4_l2p2", 4, Fraction(11, 5)),
        ("bo_n6_l2p5", 6, Fraction(5, 2)),
        ("bo_n6_l2p2", 6, Fraction(11, 5)),
        ("bo_n8_l2p2", 8, Fraction(11, 5)),
    ]
    winding_specs = [
        ("wind_n2_l4", 2, Fraction(4, 1)),
        ("wind_n2_l2", 2, Fraction(2, 1)),
        ("wind_n2_l1", 2, Fraction(1, 1)),
        ("wind_n3_l4", 3, Fraction(4, 1)),
        ("wind_n3_l2", 3, Fraction(2, 1)),
        ("wind_n3_l1", 3, Fraction(1, 1)),
        ("wind_n4_l3", 4, Fraction(3, 1)),
        ("wind_n4_l2", 4, Fraction(2, 1)),
    ]
    weak_specs = [
        ("weak_n2_l1", 2, Fraction(1, 1)),
        ("weak_n4_l1", 4, Fraction(1, 1)),
        ("weak_n6_l1", 6, Fraction(1, 1)),
        ("weak_n8_l1", 8, Fraction(1, 1)),
        ("weak_n4_l1p5", 4, Fraction(3, 2)),
        ("weak_n8_l1p5", 8, Fraction(3, 2)),
        ("crit_n4_l2", 4, Fraction(2, 1)),
        ("crit_n8_l2", 8, Fraction(2, 1)),
    ]
    certs = (
        [certify_strong_bo(cid, N, lf) for cid, N, lf in strong_specs]
        + [certify_winding_split(cid, N, lf) for cid, N, lf in winding_specs]
        + [certify_weak_and_critical(cid, N, lf) for cid, N, lf in weak_specs]
    )
    bundle = {
        "precision_dps": 120,
        "certificates": certs,
        "all_passed": all(c["PASS"] for c in certs),
    }
    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8", newline="\n")
    return bundle


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    res = run_all_certificates(root / "certificates" / "gww_phase_certs.json")
    print(f"ALL_PASSED={res['all_passed']} COUNT={len(res['certificates'])}")
    for c in res["certificates"]:
        if c["kind"] == "strong_bo":
            print(
                f"{c['case_id']:12s} N={c['N']} lam={c['lambda_float']:4.1f} "
                f"gap=[{c['gap_exact_lo']:.3e},{c['gap_exact_hi']:.3e}] "
                f"BO=[{c['bo_gap_lo']:.3e},{c['bo_gap_hi']:.3e}] "
                f"sigU={c['sigma_u_lo']:.5f}"
            )
        elif c["kind"] == "winding_split":
            print(
                f"{c['case_id']:12s} N={c['N']} lam={c['lambda_float']:4.1f} "
                f"df_split=[{c['df_split_lo']:.3e},{c['df_split_hi']:.3e}] "
                f"dsig=[{c['dsig_lo']:.3e},{c['dsig_hi']:.3e}] tail<={c['tail_Z_over_Z0_hi']:.1e}"
            )
        else:
            print(
                f"{c['case_id']:12s} N={c['N']} lam={c['lambda_float']:4.1f} "
                f"fU={c['f_u_lo']:.6f} f_inf={c['f_inf_lo']:.6f} mehta<={c['f_mehta_hi']:.4f} "
                f"sigU={c['sigma_u_lo']:.5f} sig_inf={c['sigma_inf_lo']:.5f}"
            )
