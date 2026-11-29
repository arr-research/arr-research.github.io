"""
Exact 140-digit interval-arithmetic certification for YM-25:
d-Dimensional SU(2) Georgi-Glashow (Adjoint-Higgs) Lattice Yang-Mills Theory:
kappa-Uniform Fundamental Confinement, beta-Independent Adjoint String Breaking,
All-Coupling Free-Energy Enclosures (SU(2) -> Compact U(1) London Limit),
and Sharp Bakry-Emery Curvature.

Zero black-box special functions, zero numerical quadrature, zero 64-bit
IEEE-754 intermediate rounding in any certified bound.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import mpmath as mp

SCALE = 10**12
mp.mp.dps = 140
mp.iv.dps = 140


def iv_besseli(m: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Verified interval enclosure of I_m(x) via Maclaurin series + geometric tail."""
    if m < 0:
        m = -m
    if x.b == 0:
        return mp.iv.mpf(1) if m == 0 else mp.iv.mpf(0)
    xh = x / mp.iv.mpf(2)
    x2 = xh * xh
    term = (xh ** m) / mp.iv.mpf(math.factorial(m))
    total = term
    k = 0
    x2_hi = mp.mpf(x2.b)
    while True:
        k += 1
        term = term * x2 / mp.iv.mpf(k * (m + k))
        total = total + term
        ratio_hi = x2_hi / mp.mpf((k + 1) * (m + k + 1))
        if ratio_hi < mp.mpf("0.5") and mp.mpf(term.b) < mp.mpf("1e-115"):
            tail_hi = mp.mpf(term.b) * ratio_hi / (mp.mpf(1) - ratio_hi)
            total = mp.iv.mpf([total.a, total.b + tail_hi])
            break
    return total


def iv_su2_c0(alpha: mp.iv.mpf) -> mp.iv.mpf:
    if alpha.b == 0:
        return mp.iv.mpf(1)
    return (mp.iv.mpf(2) * iv_besseli(1, alpha)) / alpha


def iv_sinh(x: mp.iv.mpf) -> mp.iv.mpf:
    return (mp.iv.exp(x) - mp.iv.exp(-x)) / mp.iv.mpf(2)


def iv_cosh(x: mp.iv.mpf) -> mp.iv.mpf:
    return (mp.iv.exp(x) + mp.iv.exp(-x)) / mp.iv.mpf(2)


def iv_tanh(x: mp.iv.mpf) -> mp.iv.mpf:
    e2 = mp.iv.exp(mp.iv.mpf(2) * x)
    return (e2 - mp.iv.mpf(1)) / (e2 + mp.iv.mpf(1))


def iv_sinh_over_x(x: mp.iv.mpf) -> mp.iv.mpf:
    if x.b == 0:
        return mp.iv.mpf(1)
    return iv_sinh(x) / x


def iv_langevin(x: mp.iv.mpf) -> mp.iv.mpf:
    """Exact Langevin function m(x) = coth(x) - 1/x for x > 0."""
    return (iv_cosh(x) / iv_sinh(x)) - (mp.iv.mpf(1) / x)


def iv_kraft_F(d: int, rho: mp.iv.mpf) -> mp.iv.mpf:
    """Exact odd-subset branching polynomial F_d(rho) = (rho/2) * [(1+rho)^{2d-3} - (1-rho)^{2d-3}]."""
    p = 2 * d - 3
    return (rho / mp.iv.mpf(2)) * (((mp.iv.mpf(1) + rho) ** p) - ((mp.iv.mpf(1) - rho) ** p))


def floor_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.floor(mp.mpf(x.a) * mp.mpf(scale)))


def ceil_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.ceil(mp.mpf(x.b) * mp.mpf(scale)))


def fmt_floor_6(x: mp.iv.mpf) -> str:
    v = int(mp.floor(mp.mpf(x.a) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_ceil_6(x: mp.iv.mpf) -> str:
    v = int(mp.ceil(mp.mpf(x.b) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def main() -> None:
    # Verify rational Kraft thresholds rho_3 = 55/100 and rho_4 = 39/100
    rho3 = mp.iv.mpf(55) / mp.iv.mpf(100)
    rho4 = mp.iv.mpf(39) / mp.iv.mpf(100)
    assert iv_kraft_F(3, rho3).b <= mp.mpf(1)
    assert iv_kraft_F(4, rho4).b <= mp.mpf(1)

    # =========================================================================
    # TABLE 1: 8 Simultaneous kappa-Uniform Fundamental Confinement & beta-Independent Adjoint String Breaking Benchmarks
    # =========================================================================
    t1_specs = [
        # (d, beta_num, beta_den, kappa_num, kappa_den, rho_num, rho_den)
        (3, 1, 50, 1, 4, 55, 100),   # 3D beta=0.02, kappa=0.25
        (3, 1, 20, 1, 2, 55, 100),   # 3D beta=0.05, kappa=0.5
        (3, 2, 25, 1, 1, 55, 100),   # 3D beta=0.08, kappa=1.0
        (3, 1, 12, 2, 1, 55, 100),   # 3D beta=1/12, kappa=2.0
        (4, 1, 200, 1, 5, 39, 100),  # 4D beta=0.005, kappa=0.2
        (4, 1, 100, 1, 2, 39, 100),  # 4D beta=0.01, kappa=0.5
        (4, 1, 60, 1, 1, 39, 100),   # 4D beta=1/60, kappa=1.0
        (4, 1, 50, 2, 1, 39, 100),   # 4D beta=0.02, kappa=2.0
    ]
    table1 = []
    for idx, (d, bn, bd, kn, kd, rn, rd) in enumerate(t1_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kappa = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        rho = mp.iv.mpf(rn) / mp.iv.mpf(rd)
        assert iv_kraft_F(d, rho).b <= mp.mpf(1)
        tb = iv_tanh(beta)
        rho4_p = rho ** 4
        assert tb.b < rho4_p.a
        sig_fund_lo = -mp.iv.log(tb / rho4_p)
        m_kap = iv_langevin(kappa)
        v_adj_ub = mp.iv.mpf(2) * mp.iv.log(mp.iv.mpf(1) / m_kap) + mp.iv.mpf(8 * (d - 1)) * kappa

        sig_i = floor_scale(sig_fund_lo)
        m_lo_i = floor_scale(m_kap)
        v_ub_i = ceil_scale(v_adj_ub)
        assert sig_i > 0 and 0 < m_lo_i < SCALE and v_ub_i > 0
        table1.append({
            "row": idx,
            "d": d,
            "beta_str": f"{bn}/{bd}" if bd > 1 and (bn * 1000) % bd != 0 else f"{bn / bd:g}",
            "kappa_str": f"{kn / kd:g}",
            "rho_str": f"{rn / rd:g}",
            "sig_fund_lo_1e12": sig_i,
            "sig_fund_disp": fmt_floor_6(sig_fund_lo),
            "m_kap_lo_1e12": m_lo_i,
            "m_kap_disp": fmt_floor_6(m_kap),
            "v_adj_ub_1e12": v_ub_i,
            "v_adj_disp": fmt_ceil_6(v_adj_ub),
        })

    # =========================================================================
    # TABLE 2: 8 All-Coupling Georgi-Glashow Free-Energy Enclosures (SU(2) -> U(1) London Limit)
    # =========================================================================
    # Upper bound (Thm 3.1): min( (d-1) ln c_0(SU(2), (d/2) beta) + ln(sinh(d kappa)/(d kappa)),
    #                             binom(d, 2) beta + d ln(sinh(kappa)/kappa) )
    # Lower bound (Thm 3.1): Abelian-Higgs factorized unitary-gauge Gibbs-Bogoliubov with (lam, h):
    #   binom(d, 2) beta * ( ((1+m(lam))/2) * (I_1(h)/I_0(h)) )^4
    #   + d * kappa * m(lam)
    #   + d * [ ln(sinh(lam)/lam) - lam * m(lam) + ln(I_0(h)) - h * (I_1(h)/I_0(h)) ]
    # Notice at lam = kappa, d*kappa*m(kappa) cancels -d*kappa*m(kappa) EXACTLY, leaving
    #   d*ln(sinh(kappa)/kappa) + binom(d,2)*beta*(((1+m(kappa))/2)*I_1(h)/I_0(h))^4 + d*[ln I_0(h) - h I_1(h)/I_0(h)]!
    t2_specs = [
        # (d, beta_num, beta_den, kappa_num, kappa_den)
        (3, 1, 1, 1, 2),
        (3, 4, 1, 4, 1),
        (3, 10, 1, 10, 1),
        (3, 10, 1, 50, 1),
        (4, 1, 1, 1, 2),
        (4, 4, 1, 4, 1),
        (4, 10, 1, 10, 1),
        (4, 10, 1, 50, 1),
    ]
    table2 = []
    for idx, (d, bn, bd, kn, kd) in enumerate(t2_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kappa = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        n_pl = d * (d - 1) // 2

        # Upper bound 1: (U, Phi)-variable d-way axial-gauge Holder
        ub1 = mp.iv.mpf(d - 1) * mp.iv.log(iv_su2_c0(mp.iv.mpf(d) / mp.iv.mpf(2) * beta)) + mp.iv.log(iv_sinh_over_x(mp.iv.mpf(d) * kappa))
        # Upper bound 2: exact beta=0 Higgs integral + classical plaquette bound
        ub2 = mp.iv.mpf(n_pl) * beta + mp.iv.mpf(d) * mp.iv.log(iv_sinh_over_x(kappa))
        if ub1.b <= ub2.b:
            f_hi = ub1
            ub_tag = "Holder"
        else:
            f_hi = ub2
            ub_tag = "Plaq"

        # Fast 1D search for optimal h >= 0 at lam = kappa (exact cancellation of lam*m(lam)!)
        bf = float(bn / bd)
        kf = float(kn / kd)
        mk_f = (1.0 / math.tanh(kf)) - (1.0 / kf)
        c_lb_f = 0.5 * (1.0 + mk_f)

        def eval_lb_fast(hf: float) -> float:
            if hf <= 0.0:
                return 0.0
            with mp.workdps(30):
                hm = mp.mpf(hf)
                i0 = mp.besseli(0, hm)
                i1 = mp.besseli(1, hm)
                r = i1 / i0
                return float(n_pl * bf * ((c_lb_f * float(r)) ** 4) + d * (float(mp.log(i0)) - hf * float(r)))

        cands = [0.0] + [bf * mult for mult in [0.2, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0]]
        best_h = max(cands, key=eval_lb_fast)
        if best_h > 0:
            lo_h, hi_h = best_h * 0.4, best_h * 1.8
            gr = (math.sqrt(5) - 1) / 2
            c_pt, d_pt = hi_h - gr * (hi_h - lo_h), lo_h + gr * (hi_h - lo_h)
            fc, fd = eval_lb_fast(c_pt), eval_lb_fast(d_pt)
            for _ in range(25):
                if fc < fd:
                    lo_h, c_pt, fc = c_pt, d_pt, fd
                    d_pt = lo_h + gr * (hi_h - lo_h)
                    fd = eval_lb_fast(d_pt)
                else:
                    hi_h, d_pt, fd = d_pt, c_pt, fc
                    c_pt = hi_h - gr * (hi_h - lo_h)
                    fc = eval_lb_fast(c_pt)
            best_h = 0.5 * (lo_h + hi_h)
            if eval_lb_fast(0.0) > eval_lb_fast(best_h):
                best_h = 0.0

        h_num = int(round(best_h * 100))
        h_iv = mp.iv.mpf(h_num) / mp.iv.mpf(100)
        m_kap = iv_langevin(kappa)
        c_lb = (mp.iv.mpf(1) + m_kap) / mp.iv.mpf(2)
        if h_num == 0:
            r_h = mp.iv.mpf(0)
            ent_h = mp.iv.mpf(0)
        else:
            i0_h = iv_besseli(0, h_iv)
            i1_h = iv_besseli(1, h_iv)
            r_h = i1_h / i0_h
            ent_h = mp.iv.log(i0_h) - h_iv * r_h
        f_lo = (
            mp.iv.mpf(d) * mp.iv.log(iv_sinh_over_x(kappa))
            + mp.iv.mpf(n_pl) * beta * ((c_lb * r_h) ** 4)
            + mp.iv.mpf(d) * ent_h
        )
        # Also compare against trivial beta=0 exact bound d*ln(sinh(kappa)/kappa)
        gap = f_hi - f_lo
        assert f_lo.a <= f_hi.b

        f_lo_i = floor_scale(f_lo)
        f_hi_i = ceil_scale(f_hi)
        gap_i = ceil_scale(gap)
        assert f_lo_i <= f_hi_i
        assert f_hi_i - f_lo_i <= gap_i + 1
        table2.append({
            "row": idx,
            "d": d,
            "beta_str": f"{bn / bd:g}",
            "kappa_str": f"{kn / kd:g}",
            "h_str": f"{h_num / 100:.2f}",
            "ub_tag": ub_tag,
            "f_lo_1e12": f_lo_i,
            "f_hi_1e12": f_hi_i,
            "gap_hi_1e12": gap_i,
            "f_lo_disp": fmt_floor_6(f_lo),
            "f_hi_disp": fmt_ceil_6(f_hi),
            "gap_disp": fmt_ceil_6(gap),
        })

    # =========================================================================
    # TABLE 3: 8 Sharp Bakry-Emery Curvature & Plaquette-Variance Benchmarks (Thm 4.1)
    # =========================================================================
    # kappa_GG = 1 - 4(d-1) beta - 2 kappa > 0, Var_GG(P_p) <= 2 / kappa_GG
    # (for SU(2): Ric = 1, |Hess(-S_W)| <= 4(d-1) beta, |Hess(-S_Higgs)| <= 2 kappa, |nabla P_p|^2 <= 4/2 = 2!)
    t3_specs = [
        # (d, bn, bd, kn, kd)
        (2, 1, 20, 1, 10),   # 2D: 1 - 4*(1/20) - 2*(1/10) = 0.6
        (2, 1, 10, 1, 5),    # 2D: 1 - 0.4 - 0.4 = 0.2
        (3, 1, 40, 1, 10),   # 3D: 1 - 8*(1/40) - 0.2 = 0.6
        (3, 1, 20, 1, 5),    # 3D: 1 - 0.4 - 0.4 = 0.2
        (3, 1, 16, 1, 8),    # 3D: 1 - 0.5 - 0.25 = 0.25
        (4, 1, 60, 1, 10),   # 4D: 1 - 12*(1/60) - 0.2 = 0.6
        (4, 1, 30, 1, 5),    # 4D: 1 - 0.4 - 0.4 = 0.2
        (4, 1, 24, 1, 8),    # 4D: 1 - 0.5 - 0.25 = 0.25
    ]
    table3 = []
    for idx, (d, bn, bd, kn, kd) in enumerate(t3_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kappa = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        kap_gg = mp.iv.mpf(1) - mp.iv.mpf(4 * (d - 1)) * beta - mp.iv.mpf(2) * kappa
        assert kap_gg.a > 0
        var_ub = mp.iv.mpf(2) / kap_gg
        kap_i = floor_scale(kap_gg)
        var_i = ceil_scale(var_ub)
        assert kap_i > 0 and var_i > 0
        assert kap_i * var_i >= 2 * SCALE * SCALE - (kap_i + var_i + 1)
        table3.append({
            "row": idx,
            "d": d,
            "beta_str": f"{bn}/{bd}",
            "kappa_str": f"{kn}/{kd}",
            "kap_lo_1e12": kap_i,
            "var_hi_1e12": var_i,
            "kap_disp": fmt_floor_6(kap_gg),
            "var_disp": fmt_ceil_6(var_ub),
        })

    out = {"scale": SCALE, "precision_digits": 140, "table1": table1, "table2": table2, "table3": table3}
    cert_path = Path(__file__).resolve().parents[2] / "certificates" / "georgi_glashow_certs.json"
    cert_path.parent.mkdir(parents=True, exist_ok=True)
    cert_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (kappa-Uniform Confinement & Adjoint String Breaking) ===")
    for r in table1:
        print(f"R{r['row']} ({r['d']}D b={r['beta_str']} k={r['kappa_str']}): sig_fund>={r['sig_fund_disp']} | m(k)>={r['m_kap_disp']} | V_adj<={r['v_adj_disp']}")
    print("=== TABLE 2 (All-Coupling Georgi-Glashow Free Energy -> U(1) London Limit) ===")
    for r in table2:
        print(f"R{r['row']} ({r['d']}D b={r['beta_str']} k={r['kappa_str']} h={r['h_str']} {r['ub_tag']}): [{r['f_lo_disp']}, {r['f_hi_disp']}] gap={r['gap_disp']}")
    print("=== TABLE 3 (Sharp Bakry-Emery Curvature 1 - 4(d-1)b - 2k > 0) ===")
    for r in table3:
        print(f"R{r['row']} ({r['d']}D b={r['beta_str']} k={r['kappa_str']}): kap>={r['kap_disp']} Var<={r['var_disp']}")
    print("YM25_CERTIFY_24_OF_24_PASSED")


if __name__ == "__main__":
    main()
