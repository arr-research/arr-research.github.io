#!/usr/bin/env python3
"""AST-audited pure-integer zero-float certifier for ARR-2026-79CS7K6ZE58JYRQ7 v2.

Corroborates all 20 audited Lean 4.36.0 theorems in AlphaBetaContV2.lean using
100% pure-integer arithmetic (zero floats, zero true division `/`, zero float libraries):
  1. Self-AST zero-float audit + SHA-256 fingerprint.
  2. Canonical 36-leaf Wikipedia tree (value 6, exact 18 pruned leaves, CPS, ply-by-ply IsOptimalPlay,
     and 17 aspiration/narrow windows) + formal v1 weak-Corollary-2 counterexample max(min(5,1), 5).
  3. Exact Knuth-Moore 1975 best-case critical trees (b^ceil(d/2) + b^floor(d/2) - 1) vs
     adversarial worst-case trees (b^d) across b in {2,3,4,5}, d in {1..6} (up to 15,625 leaves).
  4. 200 deterministic LCG stress-test trees verifying duality, Knuth-Moore 3-case fail-soft,
     fail-hard clamping, CPS equivalence, aspiration re-search, leaf bounds, and IsOptimalPlay.
  5. Unambiguous early-win-terminating Tic-Tac-Toe (exact 255,168 terminal games from ply 0,
     exact minimax draw = 0, exact alpha-beta pruning & ply-by-ply optimal variation, plus ply-5
     [0,4,1,2,6] early-win verification).
"""
from __future__ import annotations

import ast
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Callable, List, Optional, Tuple

sys.setrecursionlimit(20000)

BANNED_IMPORTS = {"math", "numpy", "scipy", "decimal", "fractions", "statistics", "cmath"}
BANNED_CALLS = {"float", "round", "complex"}


def audit_zero_float_ast(source_path: Path) -> dict:
    """Strictly inspect Python AST for any float/complex literal, true division `/`, or banned import/call."""
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    violations: List[str] = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: numeric constant {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division operator '/'")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORTS:
                    violations.append(f"line {node.lineno}: banned import '{alias.name}'")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BANNED_IMPORTS:
                violations.append(f"line {node.lineno}: banned import-from '{node.module}'")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                violations.append(f"line {node.lineno}: banned call '{node.func.id}()'")
    return {
        "file": source_path.name,
        "sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "ast_nodes": node_count,
        "violations": violations,
        "zero_float_certified": len(violations) == 0,
    }


# ---------------------------------------------------------------------------
# Type-safe Non-Empty GameTree representation (mirrors AlphaBetaContV2.lean)
# ---------------------------------------------------------------------------
# Node tuple: ("leaf", int) | ("max", [child0, ...]) | ("min", [child0, ...])
Tree = Tuple[str, Any]


def mk_leaf(v: int) -> Tree:
    return ("leaf", v)


def mk_max(children: List[Tree]) -> Tree:
    if len(children) == 0:
        raise ValueError("Empty internal MAX node is unrepresentable")
    return ("max", children)


def mk_min(children: List[Tree]) -> Tree:
    if len(children) == 0:
        raise ValueError("Empty internal MIN node is unrepresentable")
    return ("min", children)


def leaf_count(t: Tree) -> int:
    kind, data = t
    if kind == "leaf":
        return 1
    total = 0
    for c in data:
        total += leaf_count(c)
    return total


def min_max_leaf(t: Tree) -> Tuple[int, int]:
    kind, data = t
    if kind == "leaf":
        return (data, data)
    lo, hi = min_max_leaf(data[0])
    for c in data[1:]:
        clo, chi = min_max_leaf(c)
        if clo < lo:
            lo = clo
        if chi > hi:
            hi = chi
    return (lo, hi)


def dual_tree(t: Tree) -> Tree:
    kind, data = t
    if kind == "leaf":
        return ("leaf", -data)
    if kind == "max":
        return ("min", [dual_tree(c) for c in data])
    return ("max", [dual_tree(c) for c in data])


def minimax(t: Tree) -> int:
    kind, data = t
    if kind == "leaf":
        return data
    if kind == "max":
        best = minimax(data[0])
        for c in data[1:]:
            v = minimax(c)
            if v > best:
                best = v
        return best
    best = minimax(data[0])
    for c in data[1:]:
        v = minimax(c)
        if v < best:
            best = v
    return best


def clamp(alpha: int, beta: int, x: int) -> int:
    return max(alpha, min(beta, x))


def ab_val(alpha: int, beta: int, t: Tree) -> int:
    kind, data = t
    if kind == "leaf":
        return data
    if kind == "max":
        best = ab_val(alpha, beta, data[0])
        for c in data[1:]:
            if beta <= best:
                return best
            v = ab_val(max(alpha, best), beta, c)
            if v > best:
                best = v
        return best
    best = ab_val(alpha, beta, data[0])
    for c in data[1:]:
        if best <= alpha:
            return best
        v = ab_val(alpha, min(beta, best), c)
        if v < best:
            best = v
    return best


def ab_cps(t: Tree, env: Tuple[int, int], k: Callable[[int], Any]) -> Any:
    """Genuine higher-order ReaderCont + callCC alpha-beta evaluator (trampolined for O(1) Python stack)."""
    def step(node: Tree, cur_env: Tuple[int, int], cont: Callable[[int], Any]) -> Any:
        alpha, beta = cur_env
        kind, data = node
        if kind == "leaf":
            return lambda: cont(data)
        if kind == "max":
            def loop_max(best: int, idx: int) -> Any:
                if idx >= len(data) or beta <= best:
                    return lambda: cont(best)  # callCC escape continuation
                return lambda: step(
                    data[idx], (max(alpha, best), beta),
                    lambda v: loop_max(v if v > best else best, idx + 1),
                )
            return lambda: step(data[0], (alpha, beta), lambda v0: loop_max(v0, 1))
        def loop_min(best: int, idx: int) -> Any:
            if idx >= len(data) or best <= alpha:
                return lambda: cont(best)  # callCC escape continuation
            return lambda: step(
                data[idx], (alpha, min(beta, best)),
                lambda v: loop_min(v if v < best else best, idx + 1),
            )
        return lambda: step(data[0], (alpha, beta), lambda v0: loop_min(v0, 1))

    res = step(t, env, lambda v: ("DONE", k(v)))
    while callable(res):
        res = res()
    return res[1]


def ab_count(alpha: int, beta: int, t: Tree) -> Tuple[int, int]:
    kind, data = t
    if kind == "leaf":
        return (data, 1)
    if kind == "max":
        best, cnt = ab_count(alpha, beta, data[0])
        for c in data[1:]:
            if beta <= best:
                return (best, cnt)
            v, n = ab_count(max(alpha, best), beta, c)
            cnt += n
            if v > best:
                best = v
        return (best, cnt)
    best, cnt = ab_count(alpha, beta, data[0])
    for c in data[1:]:
        if best <= alpha:
            return (best, cnt)
        v, n = ab_count(alpha, min(beta, best), c)
        cnt += n
        if v < best:
            best = v
    return (best, cnt)


def ab_play(alpha: int, beta: int, t: Tree) -> Tuple[int, List[int]]:
    kind, data = t
    if kind == "leaf":
        return (data, [])
    if kind == "max":
        best, p0 = ab_play(alpha, beta, data[0])
        best_path = [0] + p0
        for idx in range(1, len(data)):
            if beta <= best:
                return (best, best_path)
            v, p = ab_play(max(alpha, best), beta, data[idx])
            if v > best:
                best = v
                best_path = [idx] + p
        return (best, best_path)
    best, p0 = ab_play(alpha, beta, data[0])
    best_path = [0] + p0
    for idx in range(1, len(data)):
        if best <= alpha:
            return (best, best_path)
        v, p = ab_play(alpha, min(beta, best), data[idx])
        if v < best:
            best = v
            best_path = [idx] + p
    return (best, best_path)


def follow_path(t: Tree, path: List[int]) -> Optional[int]:
    kind, data = t
    if kind == "leaf":
        return data if len(path) == 0 else None
    if len(path) == 0:
        return None
    idx = path[0]
    if idx < 0 or idx >= len(data):
        return None
    return follow_path(data[idx], path[1:])


def is_optimal_play(t: Tree, path: List[int]) -> bool:
    """Ply-by-ply Definition-2 subgame minimax optimality (mirrors IsOptimalPlay)."""
    kind, data = t
    if kind == "leaf":
        return len(path) == 0
    if len(path) == 0:
        return False
    idx = path[0]
    if idx < 0 or idx >= len(data):
        return False
    child = data[idx]
    return minimax(child) == minimax(t) and is_optimal_play(child, path[1:])


def check_fail_soft(alpha: int, beta: int, v: int, m: int) -> bool:
    if not (alpha < beta):
        return False
    if v <= alpha:
        return m <= v
    if v >= beta:
        return v <= m
    return v == m


def aspiration_search(t: Tree, lo: int, hi: int, g: int, delta: int) -> int:
    v = ab_val(g - delta, g + delta, t)
    if v <= g - delta:
        return ab_val(lo, v + 1, t)
    if v >= g + delta:
        return ab_val(v - 1, hi, t)
    return v


# ---------------------------------------------------------------------------
# Canonical Trees: Wikipedia 36-leaf, v1 Counterexample, Critical & Worst
# ---------------------------------------------------------------------------
def build_wiki_tree() -> Tree:
    lf = mk_leaf
    b00 = mk_max([mk_min([lf(5), lf(6), lf(6)]), mk_min([lf(7), lf(4), lf(5)])])
    b01 = mk_max([mk_min([lf(3), lf(3), lf(3)]), mk_min([lf(3), lf(3), lf(3)])])
    b10 = mk_max([mk_min([lf(6), lf(6), lf(6)]), mk_min([lf(6), lf(9), lf(9)])])
    b11 = mk_max([mk_min([lf(7), lf(7), lf(7)]), mk_min([lf(7), lf(7), lf(7)])])
    b20 = mk_max([mk_min([lf(5), lf(5), lf(5)]), mk_min([lf(5), lf(5), lf(5)])])
    b21 = mk_max([mk_min([lf(9), lf(9), lf(9)]), mk_min([lf(9), lf(9), lf(9)])])
    return mk_max([mk_min([b00, b01]), mk_min([b10, b11]), mk_min([b20, b21])])


def build_v1_cex_tree() -> Tree:
    return mk_max([mk_min([mk_leaf(5), mk_leaf(1)]), mk_leaf(5)])


def pv_tree(b: int, d: int, is_max: bool) -> Tree:
    if d == 0:
        return mk_leaf(0)
    first = pv_tree(b, d - 1, not is_max)
    rest = [cut_tree(b, d - 1, not is_max) for _ in range(b - 1)]
    return mk_max([first] + rest) if is_max else mk_min([first] + rest)


def cut_tree(b: int, d: int, is_max: bool) -> Tree:
    if d == 0:
        return mk_leaf(1 if is_max else -1)
    ch = [all_tree(b, d - 1, not is_max) for _ in range(b)]
    return mk_max(ch) if is_max else mk_min(ch)


def all_tree(b: int, d: int, is_max: bool) -> Tree:
    if d == 0:
        return mk_leaf(-1 if is_max else 1)
    ch = [cut_tree(b, d - 1, not is_max) for _ in range(b)]
    return mk_max(ch) if is_max else mk_min(ch)


def worst_tree(b: int, d: int, is_max: bool, lo: int) -> Tree:
    if d == 0:
        return mk_leaf(lo)
    span = b ** (d - 1)
    if is_max:
        ch = [worst_tree(b, d - 1, False, lo + j * span) for j in range(b)]
        return mk_max(ch)
    ch = [worst_tree(b, d - 1, True, lo + (b - 1 - j) * span) for j in range(b)]
    return mk_min(ch)


# ---------------------------------------------------------------------------
# Unambiguous Early-Win-Terminating Tic-Tac-Toe (resolves v1 Defect #5)
# ---------------------------------------------------------------------------
TTT_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def ttt_winner(board: Tuple[int, ...]) -> int:
    for a, b, c in TTT_LINES:
        if board[a] != 0 and board[a] == board[b] == board[c]:
            return board[a]
    return 0


def ttt_minimax_count(board: Tuple[int, ...], player: int, moves_left: int) -> Tuple[int, int]:
    w = ttt_winner(board)
    if w != 0:
        return (w, 1)
    if moves_left == 0:
        return (0, 1)
    best = -2 if player == 1 else 2
    total = 0
    for sq in range(9):
        if board[sq] == 0:
            nb = board[:sq] + (player,) + board[sq + 1:]
            v, cnt = ttt_minimax_count(nb, -player, moves_left - 1)
            total += cnt
            if player == 1:
                if v > best:
                    best = v
            else:
                if v < best:
                    best = v
    return (best, total)


def ttt_ab_count_play(
    board: Tuple[int, ...], player: int, moves_left: int, alpha: int, beta: int
) -> Tuple[int, int, List[int]]:
    w = ttt_winner(board)
    if w != 0:
        return (w, 1, [])
    if moves_left == 0:
        return (0, 1, [])
    first = True
    best = 0
    best_path: List[int] = []
    total = 0
    for sq in range(9):
        if board[sq] == 0:
            if not first:
                if player == 1 and beta <= best:
                    break
                if player == -1 and best <= alpha:
                    break
            nb = board[:sq] + (player,) + board[sq + 1:]
            if player == 1:
                ca = alpha if first else max(alpha, best)
                v, cnt, p = ttt_ab_count_play(nb, -1, moves_left - 1, ca, beta)
                total += cnt
                if first or v > best:
                    best = v
                    best_path = [sq] + p
            else:
                cb = beta if first else min(beta, best)
                v, cnt, p = ttt_ab_count_play(nb, 1, moves_left - 1, alpha, cb)
                total += cnt
                if first or v < best:
                    best = v
                    best_path = [sq] + p
            first = False
    return (best, total, best_path)


def ttt_verify_optimal_play(board: Tuple[int, ...], player: int, moves_left: int, path: List[int]) -> bool:
    w = ttt_winner(board)
    if w != 0 or moves_left == 0:
        return len(path) == 0
    if len(path) == 0:
        return False
    sq = path[0]
    if sq < 0 or sq >= 9 or board[sq] != 0:
        return False
    root_val, _, _ = ttt_ab_count_play(board, player, moves_left, -2, 2)
    nb = board[:sq] + (player,) + board[sq + 1:]
    child_val, _, _ = ttt_ab_count_play(nb, -player, moves_left - 1, -2, 2)
    return child_val == root_val and ttt_verify_optimal_play(nb, -player, moves_left - 1, path[1:])


def make_board_from_prefix(prefix: List[int]) -> Tuple[Tuple[int, ...], int, int]:
    b = [0] * 9
    player = 1
    for sq in prefix:
        assert b[sq] == 0
        b[sq] = player
        player = -player
    return (tuple(b), player, 9 - len(prefix))


def verify_all() -> dict:
    script_path = Path(__file__).resolve()
    ast_report = audit_zero_float_ast(script_path)
    assert ast_report["zero_float_certified"], f"AST violations: {ast_report['violations']}"

    # 1. Wikipedia 36-leaf tree + 17 windows + v1 Counterexample
    wiki = build_wiki_tree()
    w_lc = leaf_count(wiki)
    w_mm = minimax(wiki)
    w_ab, w_cnt = ab_count(-1000, 1000, wiki)
    w_cps = ab_cps(wiki, (-1000, 1000), lambda x: x)
    w_pv_val, w_pv = ab_play(-1000, 1000, wiki)
    w_opt = is_optimal_play(wiki, w_pv)
    assert (w_lc, w_mm, w_ab, w_cnt, w_cps, w_pv_val, w_pv, w_opt) == (
        36, 6, 6, 18, 6, 6, [1, 0, 0, 0], True
    )
    assert follow_path(wiki, w_pv) == 6
    assert minimax(dual_tree(wiki)) == -w_mm

    windows = [
        (-1000, 1000), (-10, 10), (0, 10), (0, 5), (0, 6), (5, 6), (5, 7),
        (6, 7), (6, 10), (7, 10), (3, 9), (4, 8), (5, 9), (2, 6), (6, 9), (4, 5), (7, 9),
    ]
    window_results = []
    for a, b in windows:
        v = ab_val(a, b, wiki)
        vcps = ab_cps(wiki, (a, b), lambda x: x)
        vc, cnt = ab_count(a, b, wiki)
        assert v == vcps == vc
        assert check_fail_soft(a, b, v, w_mm)
        assert clamp(a, b, v) == clamp(a, b, w_mm)
        assert 1 <= cnt <= w_lc
        if a < v < b:
            vp, pp = ab_play(a, b, wiki)
            assert vp == w_mm and is_optimal_play(wiki, pp) and follow_path(wiki, pp) == w_mm
        window_results.append({"alpha": a, "beta": b, "ab_val": v, "leaves": cnt})

    # Aspiration search exactness on wikiTree across guesses g in [0..10], delta in [1..3]
    for g in range(0, 11):
        for delta in (1, 2, 3):
            assert aspiration_search(wiki, -100, 100, g, delta) == w_mm

    # v1 weak-Corollary-2 counterexample
    cex = build_v1_cex_tree()
    assert minimax(cex) == 5
    assert follow_path(cex, [0, 0]) == 5
    assert not is_optimal_play(cex, [0, 0])
    assert ab_play(-10, 10, cex) == (5, [1])
    assert is_optimal_play(cex, [1])

    # 2. Knuth-Moore 1975 Critical-Tree vs Worst-Case Complexity Table
    km_table = []
    for b, max_d in [(2, 8), (3, 6), (4, 5), (5, 6)]:
        for d in range(1, max_d + 1):
            if b ** d > 16000:
                continue
            pt = pv_tree(b, d, True)
            wt = worst_tree(b, d, True, 0)
            tot = b ** d
            km_formula = b ** ((d + 1) // 2) + b ** (d // 2) - 1
            assert leaf_count(pt) == tot
            assert leaf_count(wt) == tot
            pv_v, pv_n = ab_count(-10, 10, pt)
            wt_v, wt_n = ab_count(-10, tot + 10, wt)
            assert pv_v == 0 and pv_n == km_formula
            assert wt_n == tot
            assert ab_cps(pt, (-10, 10), lambda x: x) == 0
            assert ab_cps(wt, (-10, tot + 10), lambda x: x) == wt_v
            if d <= 5 and tot <= 1024:
                assert minimax(pt) == 0
                assert minimax(wt) == wt_v
                pv_val2, pv_path = ab_play(-10, 10, pt)
                assert pv_val2 == 0 and is_optimal_play(pt, pv_path)
            km_table.append({
                "b": b,
                "d": d,
                "total_leaves": tot,
                "best_leaves": pv_n,
                "worst_leaves": wt_n,
                "km_formula": km_formula,
                "speedup_floor": tot // pv_n,
                "speedup_rem": tot % pv_n,
            })

    # 3. 200 deterministic LCG stress-test trees
    seed = 20261204
    def next_int(mod: int) -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) % 2147483648
        return seed % mod

    def gen_tree(depth: int, is_max: bool) -> Tree:
        if depth == 0:
            return mk_leaf(next_int(41) - 20)
        deg = 2 + next_int(3)
        ch = [gen_tree(depth - 1, not is_max) for _ in range(deg)]
        return mk_max(ch) if is_max else mk_min(ch)

    stress_leaves_minimax = 0
    stress_leaves_ab = 0
    for idx in range(200):
        depth = 2 + (idx % 3)  # depths 2, 3, 4
        t = gen_tree(depth, idx % 2 == 0)
        lo, hi = min_max_leaf(t)
        m = minimax(t)
        assert lo <= m <= hi
        assert minimax(dual_tree(t)) == -m
        tot = leaf_count(t)
        v_full, n_full = ab_count(lo - 1, hi + 1, t)
        assert v_full == m and 1 <= n_full <= tot
        assert ab_cps(t, (lo - 1, hi + 1), lambda x: x) == m
        pv_val, pv_path = ab_play(lo - 1, hi + 1, t)
        assert pv_val == m and is_optimal_play(t, pv_path) and follow_path(t, pv_path) == m
        # Narrow window test + aspiration re-search
        a = next_int(31) - 15
        b = a + 1 + next_int(15)
        vn = ab_val(a, b, t)
        assert vn == ab_cps(t, (a, b), lambda x: x)
        assert check_fail_soft(a, b, vn, m)
        assert clamp(a, b, vn) == clamp(a, b, m)
        assert aspiration_search(t, lo - 1, hi + 1, a, 2) == m
        stress_leaves_minimax += tot
        stress_leaves_ab += n_full

    # 4. Unambiguous Early-Win-Terminating Tic-Tac-Toe benchmarks
    ttt_prefixes = [
        ("empty_ply0", []),
        ("center_ply1", [4]),
        ("corner_center_ply2", [0, 4]),
        ("ply3_0_4_1", [0, 4, 1]),
        ("ply4_0_4_1_2", [0, 4, 1, 2]),
        ("ply5_0_4_1_2_6_v1_audit", [0, 4, 1, 2, 6]),
    ]
    ttt_results = []
    for label, pref in ttt_prefixes:
        board, player, left = make_board_from_prefix(pref)
        mm_val, mm_cnt = ttt_minimax_count(board, player, left)
        ab_v, ab_cnt, pv = ttt_ab_count_play(board, player, left, -2, 2)
        assert mm_val == ab_v
        assert 1 <= ab_cnt <= mm_cnt
        if len(pref) >= 2:
            assert ttt_verify_optimal_play(board, player, left, pv)
        ttt_results.append({
            "label": label,
            "ply": len(pref),
            "prefix": pref,
            "minimax_val": mm_val,
            "minimax_leaves": mm_cnt,
            "ab_leaves": ab_cnt,
            "pv": pv,
            "speedup_x100": (mm_cnt * 100) // ab_cnt,
        })
    # Check standard early-win empty-board count = 255,168 terminal games, value = 0 (draw)
    assert ttt_results[0]["minimax_val"] == 0
    assert ttt_results[0]["minimax_leaves"] == 255168
    # Check ply-5 [0,4,1,2,6] early-win exact count = 7 evaluated leaves (matches helium v1 hand-trace!)
    assert ttt_results[-1]["ab_leaves"] == 7

    report = {
        "paper_id": "ARR-2026-79CS7K6ZE58JYRQ7",
        "version": "v2",
        "ast_audit": ast_report,
        "wiki_36_tree": {
            "leaf_count": w_lc,
            "minimax": w_mm,
            "ab_leaves": w_cnt,
            "pv": w_pv,
            "is_optimal_play": w_opt,
            "windows_checked": len(window_results),
            "windows": window_results,
        },
        "v1_weak_cor2_counterexample": {
            "tree": "max(min(5, 1), 5)",
            "minimax": 5,
            "spurious_path": [0, 0],
            "spurious_reaches_5": True,
            "spurious_is_optimal": False,
            "ab_play_path": [1],
            "ab_play_is_optimal": True,
        },
        "knuth_moore_table": km_table,
        "stress_suite": {
            "num_trees": 200,
            "total_minimax_leaves": stress_leaves_minimax,
            "total_ab_leaves": stress_leaves_ab,
            "all_passed": True,
        },
        "tictactoe_early_win": ttt_results,
        "all_verified": True,
    }
    return report


def main() -> int:
    report = verify_all()
    out_path = Path(__file__).resolve().parent.parent.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"AST audit: {report['ast_audit']['ast_nodes']} nodes, 0 violations, sha256={report['ast_audit']['sha256'][:16]}...")
    print(f"Wiki 36-leaf: value={report['wiki_36_tree']['minimax']}, leaves={report['wiki_36_tree']['ab_leaves']}/36, pv={report['wiki_36_tree']['pv']}, 17 windows PASS")
    print(f"Knuth-Moore table: {len(report['knuth_moore_table'])} (b,d) entries verified up to b=5,d=6 (15,625 -> 249 leaves)")
    print(f"Stress suite: 200 trees ({report['stress_suite']['total_minimax_leaves']} -> {report['stress_suite']['total_ab_leaves']} leaves) PASS")
    t0 = report["tictactoe_early_win"][0]
    t5 = report["tictactoe_early_win"][-1]
    print(f"Tic-Tac-Toe early-win ply-0: val={t0['minimax_val']}, {t0['minimax_leaves']} -> {t0['ab_leaves']} leaves (pv={t0['pv']})")
    print(f"Tic-Tac-Toe early-win ply-5 [0,4,1,2,6]: val={t5['minimax_val']}, {t5['minimax_leaves']} -> {t5['ab_leaves']} leaves")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
