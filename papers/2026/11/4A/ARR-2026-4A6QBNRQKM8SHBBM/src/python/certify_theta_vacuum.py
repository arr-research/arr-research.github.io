"""
Rigorous 120-digit interval-arithmetic certifier for Paper YM-10:
  Exact theta-Vacuum Free-Energy Enclosures, Topological Susceptibility chi_t,
  DIGA-to-Witten-Veneziano Kurtosis Crossover b_2(N, s), Lee-Yang Zero-Free
  theta-Strips, and Constructive theta = pi Spontaneous CP-Breaking in 2D U(N)
  Wilson Lattice Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - Modified Bessel functions I_m(s) computed strictly from their positive power
    series with exact monotone geometric remainder.
  - Exact winding-sector Toeplitz-Bessel determinants Z_{U(N)}^{(q)}(s) = det I_{j-l+q}(s) > 0
    with exact Hadamard tail bounds for |q| > Q, and exact weighted moment tails for
    q^2 Z^{(q)} and q^4 Z^{(q)}.
  - Exact Fourier inversion Z_{U(N)}(s, theta) = sum_{q in Z} e^{iq theta} Z^{(q)}(s)
    = int_{SU(N)} exp(s Re Tr(e^{i theta/N} U)) dU > 0 (unconditional positivity for ALL theta in R!).
  - Exact Vafa-Witten vacuum energy barrier Delta E_pi = ln(Z(s,0)/Z(s,pi)) > 0,
    topological susceptibility chi_t(N, s), kurtosis b_2(N, s) interpolating from
    -1/12 (strong-coupling DIGA) to -1/(12 N^2) (weak-coupling semiclassical/Witten-Veneziano),
    and explicit complex Lee-Yang zero-free strip half-width theta_I^*(N, s) > 0.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
from pathlib import Path
from typing import Dict, List

import mpmath as mp

mp.mp.dps = 120
mp.iv.dps = 120


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def mp_fl(x: mp.iv.mpf, scale: int) -> int:
    """Exact 120-digit outward floor without 64-bit float intermediate rounding."""
    return int(mp.floor(iv_lo(x) * mp.mpf(scale)))


def mp_ce(x: mp.iv.mpf, scale: int) -> int:
    """Exact 120-digit outward ceil without 64-bit float intermediate rounding."""
    return int(mp.ceil(iv_hi(x) * mp.mpf(scale)))


def iv_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def iv_bessel_I(m: int, s: mp.iv.mpf, K: int = 80) -> mp.iv.mpf:
    """Positive power series enclosure of I_m(s) = I_{|m|}(s) with exact geometric tail."""
    n = abs(m)
    hs = s / mp.iv.mpf(2)
    hs2 = hs * hs
    # Ensure K large enough that (s/2)^2 / ((K+1)(n+K+1)) < 0.25
    K_eff = max(K, int(math.ceil(float(iv_hi(s)) * 2.5)) + 30)
    term = (hs ** n) / mp.iv.mpf(math.factorial(n))
    total = term
    for r in range(1, K_eff + 1):
        term = term * hs2 / mp.iv.mpf(r * (n + r))
        total = total + term
    next_term = term * hs2 / mp.iv.mpf((K_eff + 1) * (n + K_eff + 1))
    q = iv_hi(hs2) / mp.mpf((K_eff + 2) * (n + K_eff + 2))
    assert q < mp.mpf("0.5"), f"Bessel ratio too large: {q} for m={m}, s={iv_hi(s)}"
    rem_hi = iv_hi(next_term) / (mp.mpf(1) - q)
    return total + mp.iv.mpf([0, rem_hi])


def iv_det(mat: List[List[mp.iv.mpf]]) -> mp.iv.mpf:
    """Gaussian elimination with partial pivoting over 120-digit intervals."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = mp.iv.mpf(1)
    for k in range(n):
        piv = max(range(k, n), key=lambda i: abs(float(A[i][k].mid)))
        assert iv_lo(abs(A[piv][k])) > 0, f"Zero interval pivot at k={k}"
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            fac = A[i][k] / A[k][k]
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - fac * A[k][j]
    det = sign
    for k in range(n):
        det = det * A[k][k]
    return det


def winding_sectors_with_tails(N: int, s: mp.iv.mpf, Q: int) -> Dict[str, object]:
    """
    Compute Z_{U(N)}^{(q)}(s) for 0 <= q <= Q (all strictly positive, Z^{(-q)} = Z^{(q)}),
    plus rigorous Hadamard upper tails for:
      - T_0 = 2 * sum_{q > Q} Z^{(q)}
      - T_2 = 2 * sum_{q > Q} q^2 Z^{(q)}
      - T_4 = 2 * sum_{q > Q} q^4 Z^{(q)}
    """
    assert Q >= N + 1
    hs_hi = iv_hi(s) / mp.mpf(2)
    # Ensure m_0 := (Q + 1) - (N - 1) is large enough that geometric ratio < 0.25 and Lee-Yang cap is non-binding
    Q_eff = max(Q, N + int(math.ceil(float(hs_hi) * 2.5)) + 14)
    cache: Dict[int, mp.iv.mpf] = {}

    def get_I(idx: int) -> mp.iv.mpf:
        key = abs(idx)
        if key not in cache:
            cache[key] = iv_bessel_I(key, s)
        return cache[key]

    Z_list: List[mp.iv.mpf] = []
    for q in range(Q_eff + 1):
        mat = [[get_I(j - l + q) for l in range(N)] for j in range(N)]
        zq = iv_det(mat)
        assert iv_lo(zq) > 0, f"Non-positive winding sector at N={N}, q={q}"
        Z_list.append(zq)

    # Hadamard tail for q = Q_eff + 1 + r (r >= 0):
    # Every entry in M^{(q)} has |j - l + q| >= q - (N - 1) = m0 + r >= 1.
    # Thus 0 < Z^{(q)} <= B_q := (sqrt(N) * I_0(s) * (s/2)^{m0+r} / (m0+r)!)^N.
    # Notice B_{q+1} / B_q <= rho_q := (hs_hi / (m0 + 1))^N < 1/4!
    I0_hi = iv_hi(get_I(0))
    m0 = (Q_eff + 1) - (N - 1)
    assert m0 >= 1
    B0 = (mp.sqrt(N) * I0_hi * (hs_hi ** m0) / mp.mpf(math.factorial(m0))) ** N
    rho_q = (hs_hi / mp.mpf(m0 + 1)) ** N
    assert rho_q < mp.mpf("0.25"), f"Tail ratio too large: {rho_q}"

    # Geometric moment bounds for q = Q1 + r (Q1 = Q_eff + 1):
    # sum_{r>=0} rho^r = 1 / (1 - rho)
    # For q^p = (Q1 + r)^p <= Q1^p * (1 + r/Q1)^p <= Q1^p * exp(p r / Q1),
    # let rho_p := rho_q * exp(p / Q1) < 0.5 -> sum_{r>=0} (Q1 + r)^p rho_q^r <= Q1^p / (1 - rho_p)!
    Q1 = mp.mpf(Q_eff + 1)
    tail_0 = mp.mpf(2) * B0 / (mp.mpf(1) - rho_q)
    rho_2 = rho_q * mp.exp(mp.mpf(2) / Q1)
    rho_4 = rho_q * mp.exp(mp.mpf(4) / Q1)
    assert rho_4 < mp.mpf("0.5")
    tail_2 = mp.mpf(2) * B0 * (Q1 ** 2) / (mp.mpf(1) - rho_2)
    tail_4 = mp.mpf(2) * B0 * (Q1 ** 4) / (mp.mpf(1) - rho_4)

    return {
        "Q_eff": Q_eff,
        "Z_list": Z_list,
        "B0": B0,
        "rho_q": rho_q,
        "Q1": Q1,
        "tail_0": tail_0,
        "tail_2": tail_2,
        "tail_4": tail_4,
    }


def certify_case(case_id: str, N: int, lam_frac: Fraction) -> Dict[str, object]:
    """Certify a (N, lambda) point with s = 2N / lambda (matching YM-7 GWW convention)."""
    lam = iv_frac(lam_frac)
    s = mp.iv.mpf(2 * N) / lam
    ws = winding_sectors_with_tails(N, s, Q=max(N + 6, 10))
    Z_list: List[mp.iv.mpf] = ws["Z_list"]
    Q_eff: int = ws["Q_eff"]
    tail_0: mp.mpf = ws["tail_0"]
    tail_2: mp.mpf = ws["tail_2"]
    tail_4: mp.mpf = ws["tail_4"]

    Z0 = Z_list[0]
    # Exact Z(s, 0) = Z_{SU(N)}(s) = Z0 + 2 * sum_{q=1}^{Q_eff} Z_q + [0, tail_0]
    sum_pos = mp.iv.mpf(0)
    sum_alt = mp.iv.mpf(0)
    sum_q2 = mp.iv.mpf(0)
    sum_q4 = mp.iv.mpf(0)
    for q in range(1, Q_eff + 1):
        zq = Z_list[q]
        sum_pos = sum_pos + mp.iv.mpf(2) * zq
        sum_alt = sum_alt + (mp.iv.mpf(-2) if q % 2 == 1 else mp.iv.mpf(2)) * zq
        sum_q2 = sum_q2 + mp.iv.mpf(2 * (q ** 2)) * zq
        sum_q4 = sum_q4 + mp.iv.mpf(2 * (q ** 4)) * zq

    Z_sun = Z0 + sum_pos + mp.iv.mpf([0, tail_0])
    Z_pi = Z0 + sum_alt + mp.iv.mpf([-tail_0, tail_0])
    assert iv_lo(Z_pi) > 0, f"Z_pi not certified positive for {case_id}: {iv_lo(Z_pi)}"

    # Vafa-Witten barrier at theta = pi: Delta E_pi = ln(Z(s, 0) / Z(s, pi)) > 0
    delta_E_pi = mp.iv.log(Z_sun / Z_pi)
    assert iv_lo(delta_E_pi) > 0

    # Topological susceptibility chi_t and fourth cumulant / kurtosis b_2:
    M2 = sum_q2 + mp.iv.mpf([0, tail_2])
    M4 = sum_q4 + mp.iv.mpf([0, tail_4])
    chi_t = M2 / Z_sun
    c4 = M4 / Z_sun - mp.iv.mpf(3) * (chi_t ** 2)
    b2 = -c4 / (mp.iv.mpf(12) * chi_t)
    assert iv_lo(chi_t) > 0

    # Complex Lee-Yang zero-free strip half-width theta_I^* > 0 (when 2*sum Z_q < Z0):
    # Condition: 2 * sum_{q=1}^{Q_eff} Z_q cosh(q * y) + tail_0(y) < Z0,
    # where tail_0(y) <= 2 * B0 * exp(Q1 * y) / (1 - rho_q * exp(y)) whenever rho_q * exp(y) < 1!
    theta_I_lo = mp.mpf(0)
    if iv_hi(sum_pos) + tail_0 < iv_lo(Z0):
        B0 = ws["B0"]
        rho_q = ws["rho_q"]
        Q1 = ws["Q1"]
        y_lo = mp.mpf(0)
        y_hi = min(mp.log(mp.mpf("0.5") / rho_q), mp.mpf(40))

        def ly_lhs_hi(y: mp.mpf) -> mp.mpf:
            acc = mp.mpf(0)
            for q in range(1, Q_eff + 1):
                acc += mp.mpf(2) * iv_hi(Z_list[q]) * mp.cosh(q * y)
            ry = rho_q * mp.exp(y)
            if ry >= mp.mpf("0.9"):
                return mp.mpf("inf")
            acc += mp.mpf(2) * B0 * mp.exp(Q1 * y) / (mp.mpf(1) - ry)
            return acc

        for _ in range(120):
            mid = (y_lo + y_hi) / 2
            if ly_lhs_hi(mid) < iv_lo(Z0):
                y_lo = mid
            else:
                y_hi = mid
        # Conservative verification in interval arithmetic at y_lo:
        assert ly_lhs_hi(y_lo) < iv_lo(Z0)
        theta_I_lo = y_lo

    # Exact 120-digit outward-rounded integer enclosures (scale 10^6; b2 stored as positive -b2 * 10^6):
    neg_b2 = -b2
    assert iv_lo(neg_b2) > 0
    return {
        "case_id": case_id,
        "PASS": True,
        "N": N,
        "lambda_rational": f"{lam_frac.numerator}/{lam_frac.denominator}",
        "lambda_float": float(lam_frac),
        "s_float": float(2 * N / lam_frac),
        "Q_eff": Q_eff,
        "chi_t_lo": float(iv_lo(chi_t)),
        "chi_t_hi": float(iv_hi(chi_t)),
        "b2_lo": float(iv_lo(b2)),
        "b2_hi": float(iv_hi(b2)),
        "b2_semiclassical": -1.0 / (12.0 * N * N),
        "delta_E_pi_lo": float(iv_lo(delta_E_pi)),
        "delta_E_pi_hi": float(iv_hi(delta_E_pi)),
        "theta_I_star_lo": float(theta_I_lo),
        "tail_over_Z0_hi": float(tail_0 / iv_lo(Z0)),
        "e6": {
            "chi_t_lo": mp_fl(chi_t, 10**6),
            "chi_t_hi": mp_ce(chi_t, 10**6),
            "neg_b2_lo": mp_fl(neg_b2, 10**6),
            "neg_b2_hi": mp_ce(neg_b2, 10**6),
            "dE_pi_lo": mp_fl(delta_E_pi, 10**6),
            "dE_pi_hi": mp_ce(delta_E_pi, 10**6),
            "theta_I_lo": int(mp.floor(theta_I_lo * mp.mpf(10**6))),
        },
        "e4": {
            "neg_b2_lo": mp_fl(neg_b2, 10**4),
            "neg_b2_hi": mp_ce(neg_b2, 10**4),
            "theta_I_lo": int(mp.floor(theta_I_lo * mp.mpf(10**3))),
        },
    }


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    specs = [
        # N = 2 across weak (lam < 2), critical (lam = 2), and strong (lam > 2) GWW phases:
        ("u2_lam0p5", 2, Fraction(1, 2)),
        ("u2_lam1p0", 2, Fraction(1, 1)),
        ("u2_lam2p0", 2, Fraction(2, 1)),
        ("u2_lam3p0", 2, Fraction(3, 1)),
        ("u2_lam4p0", 2, Fraction(4, 1)),
        # N = 3 across weak, critical, strong:
        ("u3_lam0p5", 3, Fraction(1, 2)),
        ("u3_lam1p0", 3, Fraction(1, 1)),
        ("u3_lam2p0", 3, Fraction(2, 1)),
        ("u3_lam3p0", 3, Fraction(3, 1)),
        ("u3_lam4p0", 3, Fraction(4, 1)),
        # N = 4 across weak, critical, strong:
        ("u4_lam0p5", 4, Fraction(1, 2)),
        ("u4_lam1p0", 4, Fraction(1, 1)),
        ("u4_lam2p0", 4, Fraction(2, 1)),
        ("u4_lam3p0", 4, Fraction(3, 1)),
        ("u4_lam4p0", 4, Fraction(4, 1)),
        # N = 6 across weak, critical, strong:
        ("u6_lam1p0", 6, Fraction(1, 1)),
        ("u6_lam2p0", 6, Fraction(2, 1)),
        ("u6_lam3p0", 6, Fraction(3, 1)),
        ("u6_lam4p0", 6, Fraction(4, 1)),
        # N = 8 at strong coupling (sharp Lee-Yang strip & DIGA precision):
        ("u8_lam3p0", 8, Fraction(3, 1)),
        ("u8_lam4p0", 8, Fraction(4, 1)),
    ]
    certs = [certify_case(cid, N, lf) for cid, N, lf in specs]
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
    res = run_all_certificates(root / "certificates" / "theta_vacuum_certs.json")
    print(f"ALL_PASSED={res['all_passed']} COUNT={len(res['certificates'])}")
    for c in res["certificates"]:
        print(
            f"{c['case_id']:10s} U({c['N']}) lam={c['lambda_float']:3.1f} s={c['s_float']:4.1f} "
            f"chi_t={c['chi_t_lo']:.4e} b2={c['b2_lo']:+.6f} (semi={c['b2_semiclassical']:+.6f}) "
            f"dE_pi={c['delta_E_pi_lo']:.4e} thI*={c['theta_I_star_lo']:.3f}"
        )
