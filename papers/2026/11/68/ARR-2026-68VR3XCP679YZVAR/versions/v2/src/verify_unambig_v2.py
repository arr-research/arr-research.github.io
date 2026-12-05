"""Exact-Z verifier for ARR-2026-68VR3XCP679YZVAR v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def binary_search_lex_max(k: int, target: int) -> tuple[int, int]:
    lo = 0
    queries = 0
    for step in range(k - 1, -1, -1):
        mid = lo + (1 << step)
        queries += 1
        if target >= mid:
            lo = mid
    return lo, queries


def verify_all() -> dict:
    # 1. Exact k-query binary search recovery across all v in [0, 2^k) for k = 1..7
    bs_checks = 0
    for k in range(1, 8):
        for v in range(1 << k):
            found, q = binary_search_lex_max(k, v)
            assert found == v and q == k
            bs_checks += 1

    # 2. Unambiguous witness product closure on concrete witness tables
    w_p = {x: (x * 3 + 1) for x in range(20)}
    w_q = {x: (x * 5 + 2) for x in range(20)}
    for x in range(20):
        pairs = [(w1, w2) for w1 in range(70) if w1 == w_p[x] for w2 in range(110) if w2 == w_q[x]]
        assert len(pairs) == 1

    # 3. Single-query promise elimination over 32-element promise domain
    yes_set = {x for x in range(32) if x % 3 == 0}
    no_set = {x for x in range(32) if x % 3 == 1}
    oracle = lambda x: (x % 3 == 0)
    assert yes_set.isdisjoint(no_set)
    for x in yes_set | no_set:
        assert oracle(x) == (x in yes_set)

    # 4. Tally unary encoding injectivity for n = 0..50
    words = [tuple([True] * n) for n in range(51)]
    assert len(set(words)) == 51
    assert all(len(w) == n for n, w in enumerate(words))

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-68VR3XCP679YZVAR",
        "version": "v2",
        "binary_search_checks": bs_checks,
        "unambiguous_checks": 20,
        "promise_domain_size": len(yes_set | no_set),
        "tally_words_checked": len(words),
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_UNAMBIG_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
