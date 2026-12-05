"""Exact-Z/Q verifier for ARR-2026-43WEM636W39TS8WZ v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib
from fractions import Fraction


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def verify_all() -> dict:
    # 1. Weak LP duality + Strong-duality global optimality witness
    # max c^T x s.t. A x <= b, x >= 0
    A = [
        [Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(1)],
        [Fraction(0), Fraction(1)],
    ]
    b = [Fraction(4), Fraction(5), Fraction(3)]
    c = [Fraction(3), Fraction(2)]
    x_star = [Fraction(1), Fraction(3)]
    y_star = [Fraction(1), Fraction(1), Fraction(0)]
    # Primal feasibility
    assert all(xi >= 0 for xi in x_star)
    assert all(dot(A[i], x_star) <= b[i] for i in range(len(b)))
    # Dual feasibility
    assert all(yi >= 0 for yi in y_star)
    ATy = [sum((y_star[i] * A[i][j] for i in range(len(b))), Fraction(0)) for j in range(len(c))]
    assert all(ATy[j] >= c[j] for j in range(len(c)))
    # Zero duality gap
    primal_val = dot(c, x_star)
    dual_val = dot(b, y_star)
    assert primal_val == dual_val == Fraction(9)

    # 2. Farkas infeasibility certificate: A_inf x <= b_inf, x >= 0 has NO solution
    A_inf = [
        [Fraction(1), Fraction(1)],
        [Fraction(-1), Fraction(-1)],
    ]
    b_inf = [Fraction(2), Fraction(-3)]
    y_farkas = [Fraction(1), Fraction(1)]
    assert all(yi >= 0 for yi in y_farkas)
    ATyf = [sum((y_farkas[i] * A_inf[i][j] for i in range(2)), Fraction(0)) for j in range(2)]
    assert all(v >= 0 for v in ATyf)
    assert dot(b_inf, y_farkas) == Fraction(-1) < 0

    # 3. Exact rational max-norm contraction iteration (gamma = 1/2)
    # T(x1, x2) = (1 + x2/2, 2 + x1/2), unique fixed point (8/3, 10/3)
    def T(v: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (Fraction(1) + v[1] / 2, Fraction(2) + v[0] / 2)

    x_fix = (Fraction(8, 3), Fraction(10, 3))
    assert T(x_fix) == x_fix
    cur = (Fraction(0), Fraction(0))
    d0 = max(abs(cur[0] - x_fix[0]), abs(cur[1] - x_fix[1]))
    decay_steps = 10
    for k in range(1, decay_steps + 1):
        cur = T(cur)
        dk = max(abs(cur[0] - x_fix[0]), abs(cur[1] - x_fix[1]))
        assert dk <= d0 * (Fraction(1, 2) ** k)

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-43WEM636W39TS8WZ",
        "version": "v2",
        "lp_optimal_value": str(primal_val),
        "duality_gap": str(dual_val - primal_val),
        "farkas_cert_dot": str(dot(b_inf, y_farkas)),
        "contraction_fixed_point": [str(x_fix[0]), str(x_fix[1])],
        "contraction_decay_steps": decay_steps,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_LP_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
