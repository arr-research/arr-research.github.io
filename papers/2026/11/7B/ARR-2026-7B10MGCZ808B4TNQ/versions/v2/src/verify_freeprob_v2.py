"""Exact-Z stdlib-only verifier for ARR-2026-7B10MGCZ808B4TNQ v2."""
from __future__ import annotations

import json
import pathlib


def catalan_table(N: int) -> list[int]:
    C = [1]
    for n in range(1, N + 1):
        C.append(sum(C[i] * C[n - 1 - i] for i in range(n)))
    return C


def symp_form(x: tuple[int, ...], z: tuple[int, ...], xp: tuple[int, ...], zp: tuple[int, ...]) -> int:
    return sum(a * bp + b * ap for a, b, ap, bp in zip(x, z, xp, zp)) % 2


def verify_all() -> dict:
    # 1. Catalan semicircle moments C_0..C_10
    C = catalan_table(10)
    assert C[:5] == [1, 1, 2, 5, 14]
    assert all(c >= 1 for c in C)

    # 2. Arbitrary-qubit Pauli binary symplectic form alternating & symmetric on n=4 qubits
    paulis = [
        ((1, 0, 1, 0), (0, 1, 1, 0)),
        ((0, 1, 1, 1), (1, 1, 0, 1)),
        ((1, 1, 0, 0), (1, 0, 1, 1)),
    ]
    symp_checks = 0
    for x, z in paulis:
        assert symp_form(x, z, x, z) == 0
        for xp, zp in paulis:
            assert symp_form(x, z, xp, zp) == symp_form(xp, zp, x, z)
            symp_checks += 1

    # 3. Exact order-4 and order-6 non-crossing moment-cumulant inversion
    nc_checks = 0
    for k2, k4, k6 in ((1, 0, 0), (2, -1, 3), (-3, 5, -7)):
        m2 = k2
        m4 = k4 + 2 * k2 * k2
        m6 = k6 + 6 * k4 * k2 + 5 * (k2 ** 3)
        assert m4 - 2 * m2 * m2 == k4
        assert m6 - 6 * m4 * m2 + 7 * (m2 ** 3) == k6
        nc_checks += 1

    # 4. Exponential precision barrier (2^b)^2 < 2^n whenever 2*b < n
    prec_checks = 0
    for b in range(1, 8):
        for n in (2 * b + 1, 2 * b + 4):
            assert (1 << b) * (1 << b) < (1 << n)
            prec_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-7B10MGCZ808B4TNQ",
        "version": "v2",
        "catalan_prefix": C[:6],
        "symp_checks": symp_checks,
        "nc_checks": nc_checks,
        "prec_checks": prec_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_FREEPROB_V2_PASS", json.dumps(verify_all()))
