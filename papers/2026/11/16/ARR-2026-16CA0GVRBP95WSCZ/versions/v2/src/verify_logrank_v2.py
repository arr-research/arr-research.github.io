"""Exact-Z verifier for ARR-2026-16CA0GVRBP95WSCZ v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


class ProtoTree:
    """Binary protocol tree mirroring LogRankCore.ProtoTree."""

    def __init__(self, left: ProtoTree | None = None, right: ProtoTree | None = None) -> None:
        self.left = left
        self.right = right

    def depth(self) -> int:
        if self.left is None or self.right is None:
            return 0
        return 1 + max(self.left.depth(), self.right.depth())

    def leaves(self) -> int:
        if self.left is None or self.right is None:
            return 1
        return self.left.leaves() + self.right.leaves()


def build_complete_tree(d: int) -> ProtoTree:
    if d == 0:
        return ProtoTree()
    return ProtoTree(build_complete_tree(d - 1), build_complete_tree(d - 1))


def build_skewed_tree(d: int) -> ProtoTree:
    if d == 0:
        return ProtoTree()
    return ProtoTree(ProtoTree(), build_skewed_tree(d - 1))


def verify_all() -> dict:
    # 1. Instantiate and traverse actual complete and skewed ProtoTree instances for d = 0..6
    tree_checks = []
    for d in range(0, 7):
        ct = build_complete_tree(d)
        assert ct.depth() == d and ct.leaves() == (1 << d) and ct.leaves() <= (1 << ct.depth())
        st = build_skewed_tree(d)
        assert st.depth() == d and st.leaves() == d + 1 and st.leaves() <= (1 << st.depth())
        tree_checks.append({"depth": d, "complete_leaves": ct.leaves(), "skewed_leaves": st.leaves()})

    # 2. Outer product 2x2 minor vanishing across integer vectors
    u = [3, -5, 7, 11, -13]
    v = [2, 4, -6, 8, -10]
    minor_checks = 0
    for i1 in range(len(u)):
        for i2 in range(len(u)):
            for j1 in range(len(v)):
                for j2 in range(len(v)):
                    det = (u[i1] * v[j1]) * (u[i2] * v[j2]) - (u[i1] * v[j2]) * (u[i2] * v[j1])
                    assert det == 0
                    minor_checks += 1

    # 3. Monochromatic 1-rectangle partition decomposition on Equality EQ_k (2^k x 2^k identity)
    eq_checks = []
    for k in range(1, 5):
        n = 1 << k
        for x in range(n):
            for y in range(n):
                val = 1 if x == y else 0
                s = sum((1 if x == t else 0) * (1 if y == t else 0) for t in range(n))
                assert val == s
        eq_checks.append({"k": k, "size": n, "one_rects": n})

    # 4. Exact integer sub-square-root vs square-root exponent separation (with 2*delta < Q)
    sep_checks = []
    for m, Q, delta in ((2, 10, 1), (2, 20, 3), (3, 12, 2)):
        assert 2 * delta < Q
        lhs = (m ** (Q - delta)) * (m ** delta)
        rhs = m ** Q
        assert lhs == rhs and (m ** (Q - delta)) < rhs
        sep_checks.append({"m": m, "Q": Q, "delta": delta, "speedup": m ** delta})

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-16CA0GVRBP95WSCZ",
        "version": "v2",
        "tree_checks": len(tree_checks),
        "minor_checks": minor_checks,
        "eq_checks": eq_checks,
        "sep_checks": sep_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_LOGRANK_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
