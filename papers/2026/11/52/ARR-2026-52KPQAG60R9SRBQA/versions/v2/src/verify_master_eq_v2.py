"""Exact-Z verifier for ARR-2026-52KPQAG60R9SRBQA v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def apply_poly(coeffs: list[int], seq, t: int) -> int:
    return sum(c * seq(t + j) for j, c in enumerate(coeffs))


def poly_mul(p: list[int], q: list[int]) -> list[int]:
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def mat_step(G: list[list[int]], rho: list[int]) -> list[int]:
    n = len(rho)
    return [sum(G[i][j] * rho[j] for j in range(n)) for i in range(n)]


def verify_all() -> dict:
    # 1. Exact Cauchy-convolution operator factorization (R * Q)(S) E = R(S)(Q(S) E)
    q_coeffs = [2, -3, 1]           # (S - 1)(S - 2)
    r_coeffs = [-6, -7, 0, 1]       # (S + 1)(S + 2)(S - 3)
    p_coeffs = poly_mul(r_coeffs, q_coeffs)
    assert p_coeffs == [-12, 4, 15, -5, -3, 1]

    seq_gen = lambda n: n * n + 3 * n - 5
    conv_checks = 0
    for t in range(12):
        lhs = apply_poly(p_coeffs, seq_gen, t)
        rhs = apply_poly(r_coeffs, lambda s: apply_poly(q_coeffs, seq_gen, s), t)
        assert lhs == rhs
        conv_checks += 1

    # 2. Characteristic-root exponential solutions + order reduction via factorization
    e_red = lambda n: 5 * (1 ** n) - 3 * (2 ** n)
    root_checks = 0
    for r in (1, -1, 2, -2, 3):
        assert apply_poly(p_coeffs, lambda n, b=r: b ** n, 0) == 0
        for t in range(8):
            assert apply_poly(p_coeffs, lambda n, b=r: b ** n, t) == 0
            root_checks += 1
    for t in range(10):
        assert apply_poly(q_coeffs, e_red, t) == 0
        assert apply_poly(p_coeffs, e_red, t) == 0

    # 3. Critical-point repeated-root secular mode annihilation (S - r)^2 (n * r^n) = 0
    secular_checks = 0
    for r in (-3, -1, 1, 2, 4):
        sq_op = poly_mul([-r, 1], [-r, 1])
        assert sq_op == [r * r, -2 * r, 1]
        for t in range(10):
            assert apply_poly(sq_op, lambda n, b=r: n * (b ** n), t) == 0
            secular_checks += 1

    # 4. Trace-preserving discrete matrix-generator evolution (columns sum to 1)
    G = [
        [2, -1, 0],
        [-1, 3, -1],
        [0, -1, 2],
    ]
    assert all(sum(G[i][j] for i in range(3)) == 1 for j in range(3))
    rho = [5, -2, 4]
    init_trace = sum(rho)
    cur = list(rho)
    trace_steps = 12
    for _ in range(trace_steps):
        cur = mat_step(G, cur)
        assert sum(cur) == init_trace

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-52KPQAG60R9SRBQA",
        "version": "v2",
        "convolution_checks": conv_checks,
        "root_checks": root_checks,
        "secular_checks": secular_checks,
        "trace_steps": trace_steps,
        "conserved_trace": init_trace,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_MASTER_EQ_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
