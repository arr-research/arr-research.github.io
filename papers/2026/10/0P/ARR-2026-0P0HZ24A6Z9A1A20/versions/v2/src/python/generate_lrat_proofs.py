"""
Generate and 100% pure-RUP verify complete native CaDiCaL 1.9.5 LRAT proofs in ALL of Z
for Green's Problem 37 (`ARR-2026-0P0HZ24A6Z9A1A20` v2):
  - k=3: exact step-up lower bounds certifying m(N, 3) for ALL N = 1..15 in Z!
      (N=1..4 proved by pure arithmetic in Lean 4 via Small-Difference Diameter Compression;
       N=5, 6, 9, 10, 11, 13 certified by complete native pure-RUP LRAT proofs in Z,
       forcing N=7, 8, 12, 14, 15 via Lean-proved monotonicity!)
  - k=4: exact step-up lower bounds certifying m(N, 4) for ALL N = 1..11 in Z!
      (N=1..3 proved by pure arithmetic in Lean 4 via Small-Difference Diameter Compression;
       N=4, 5, 6, 8, 9, 10 certified by complete native pure-RUP LRAT proofs in Z,
       forcing N=7, 11 via Lean-proved monotonicity!)

Every CNF uses ONLY our Lean-4-proved reductions:
  1. Translation min(A) = 0 (`x_0 = 1`),
  2. Gap Compression (`g_i <= N`, enforced by suffix-existence variables `t_i`),
  3. Small-Difference Diameter Compression (`diam(A) <= D_k(N, s)`),
  4. Reflection Symmetry Breaking (`2*a + (k-1)*N <= D_k(N, s)` for d=N),
  5. Sinz Sequential-Counter Cardinality (`AtMost(x_1..x_W, s - 1)`).
"""

import gzip
import hashlib
import json
import tempfile
import time
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195, pysolvers

DATA_DIR = Path(__file__).resolve().parent.parent.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def diam_bound(N, s, k):
    """Exact Small-Difference Diameter Compression bound D_k(N, s) (Lean Theorem 8)."""
    S = k - 1
    for _ in range(s - k):
        S += min(N, S // (k - 1) + 1)
    return S


def build_exact_z_cnf(N, s, k):
    """Build exact Z-complete CNF for 'exists A subset Z, |A| <= s covering all k-APs d=1..N'."""
    W = diam_bound(N, s, k)
    clauses = [[1]]  # x_0 = 1 (min A = 0)
    nxt = W + 2
    # 1. AP coverage clauses for each d = 1..N
    for d in range(1, N + 1):
        max_a = W - (k - 1) * d
        if d == N:
            # Reflection symmetry break: 2*a + (k-1)*N <= W
            max_a = (W - (k - 1) * N) // 2
        yvars = []
        for a in range(0, max_a + 1):
            yv = nxt
            nxt += 1
            yvars.append(yv)
            for j in range(k):
                clauses.append([-yv, a + j * d + 1])
        clauses.append(yvars)
    # 2. Gap-compression clauses: x_a & t_{a+N+1} => OR_{j=a+1..a+N} x_j
    if W > N:
        tvar = {}
        for i in range(W, -1, -1):
            tv = nxt
            nxt += 1
            tvar[i] = tv
            clauses.append([-(i + 1), tv])
            if i < W:
                clauses.append([-tvar[i + 1], tv])
                clauses.append([-tv, i + 1, tvar[i + 1]])
            else:
                clauses.append([-tv, i + 1])
        for a in range(0, W - N):
            clauses.append([-(a + 1), -tvar[a + N + 1]] + [j + 1 for j in range(a + 1, a + N + 1)])
    # 3. Sinz sequential-counter cardinality: AtMost(x_1..x_W, s - 1)
    card = CardEnc.atmost(lits=list(range(2, W + 2)), bound=s - 1, top_id=nxt - 1, encoding=EncType.seqcounter)
    clauses.extend(card.clauses)
    top_var = max(max(abs(l) for l in cl) for cl in clauses)
    # 4. Expand any unit clause [l] -> [l, u], [l, -u] (fresh dummy var u = top_var + 1)
    #    so CaDiCaL assigns exact contiguous IDs 1..M to original clauses without online
    #    unit-derivation interleaving. Logically equivalent and trivially sound for any alpha(u).
    if any(len(cl) == 1 for cl in clauses):
        u = top_var + 1
        expanded = []
        for cl in clauses:
            if len(cl) == 1:
                expanded.append([cl[0], u])
                expanded.append([cl[0], -u])
            else:
                expanded.append(cl)
        clauses = expanded
        top_var = u
    return W, top_var, clauses


def write_dimacs(path, num_vars, clauses):
    lines = [f"p cnf {num_vars} {len(clauses)}"]
    for cl in clauses:
        lines.append(" ".join(str(l) for l in cl) + " 0")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def solve_native_lrat(clauses):
    s = Cadical195(with_proof=False)
    pysolvers.cadical195_set(s.cadical, "lrat", 1)
    pysolvers.cadical195_set(s.cadical, "binary", 0)
    s.prfile = tempfile.TemporaryFile()
    s.prfp = pysolvers.cadical195_tracepr(s.cadical, s.prfile)
    for cl in clauses:
        s.add_clause(cl)
    sat = s.solve()
    assert not sat, "Expected UNSAT!"
    pysolvers.flushpr(s.prfp)
    s.prfile.seek(0)
    lrat_text = s.prfile.read().decode("utf-8")
    s.delete()
    return lrat_text


def trim_and_verify_pure_rup(clauses, lrat_text):
    """Backward reachability trim from empty clause + 100% pure-RUP verification."""
    adds = {}
    order = []
    empty_cid = None
    for line in lrat_text.splitlines():
        s = line.strip()
        if not s or s.startswith("c"):
            continue
        toks = s.split()
        cid = int(toks[0])
        if toks[1] == "d":
            continue
        z1 = toks.index("0", 1)
        lits = [int(t) for t in toks[1:z1]]
        hints = [int(t) for t in toks[z1 + 1:-1]]
        assert all(h > 0 for h in hints), f"Non-RUP negative hint in clause {cid}!"
        adds[cid] = (lits, hints)
        order.append(cid)
        if len(lits) == 0:
            empty_cid = cid
            break
    assert empty_cid is not None, "Empty clause never derived!"

    # Backward BFS from empty_cid
    needed = set()
    stack = [empty_cid]
    n_orig = len(clauses)
    while stack:
        cur = stack.pop()
        if cur <= n_orig or cur in needed:
            continue
        needed.add(cur)
        _, hints = adds[cur]
        for h in hints:
            if h > n_orig and h not in needed:
                stack.append(h)

    trimmed = [cid for cid in order if cid in needed]

    # Forward pure-RUP verification of 100% of trimmed steps
    db = {idx + 1: cl for idx, cl in enumerate(clauses)}
    out_lines = []
    for cid in trimmed:
        lits, hints = adds[cid]
        falsified = set(lits)
        conflict = False
        for h in hints:
            hcl = db[h]
            unit_lit = None
            unassigned = 0
            for hl in hcl:
                if hl in falsified:
                    continue
                if (-hl) in falsified:
                    unassigned = 2
                    break
                unit_lit = hl
                unassigned += 1
                if unassigned > 1:
                    break
            if unassigned == 0:
                conflict = True
                break
            elif unassigned == 1:
                falsified.add(-unit_lit)
            else:
                raise AssertionError(f"Invalid RUP hint {h} for clause {cid}")
        assert conflict, f"RUP did not reach conflict for clause {cid}"
        db[cid] = lits
        lit_str = (" ".join(str(l) for l in lits) + " ") if lits else ""
        hint_str = " ".join(str(h) for h in hints)
        out_lines.append(f"{cid} {lit_str}0 {hint_str} 0")

    return len(order), len(trimmed), empty_cid, "\n".join(out_lines) + "\n"


TARGETS = [
    # k=3 step-up points in ALL of Z (certifying m(1,3)..m(15,3))
    (3, 5, 6),
    (3, 6, 7),
    (3, 9, 8),
    (3, 10, 9),
    (3, 11, 10),
    (3, 13, 11),
    # k=4 step-up points in ALL of Z (certifying m(1,4)..m(11,4))
    (4, 4, 8),
    (4, 5, 9),
    (4, 6, 10),
    (4, 8, 12),
    (4, 9, 13),
    (4, 10, 14),
]


def main():
    summary = []
    for k, N, s in TARGETS:
        stem = f"g37_k{k}_N{N}_s{s}"
        W, nvars, clauses = build_exact_z_cnf(N, s, k)
        cnf_path = DATA_DIR.joinpath(f"{stem}.cnf")
        write_dimacs(cnf_path, nvars, clauses)
        cnf_sha = hashlib.sha256(cnf_path.read_bytes()).hexdigest()

        t0 = time.perf_counter()
        raw_lrat = solve_native_lrat(clauses)
        t_solve = time.perf_counter() - t0

        t1 = time.perf_counter()
        raw_adds, trimmed_steps, empty_cid, trimmed_text = trim_and_verify_pure_rup(clauses, raw_lrat)
        t_ver = time.perf_counter() - t1

        raw_bytes = trimmed_text.encode("utf-8")
        raw_sha = hashlib.sha256(raw_bytes).hexdigest()

        # Store raw .lrat if <= 2 MiB, otherwise .lrat.gz (and also save raw if <= 10 MiB? Always save compact!)
        if len(raw_bytes) <= 1_500_000:
            lrat_path = DATA_DIR.joinpath(f"{stem}.lrat")
            lrat_path.write_bytes(raw_bytes)
            stored_file = lrat_path.name
            stored_bytes = len(raw_bytes)
            stored_sha = raw_sha
        else:
            lrat_path = DATA_DIR.joinpath(f"{stem}.lrat.gz")
            with gzip.open(lrat_path, "wb", compresslevel=9) as f:
                f.write(raw_bytes)
            stored_file = lrat_path.name
            stored_bytes = lrat_path.stat().st_size
            stored_sha = hashlib.sha256(lrat_path.read_bytes()).hexdigest()

        rec = {
            "stem": stem,
            "k": k,
            "N": N,
            "s_unsat": s,
            "proves_m_ge": s + 1,
            "diam_bound_W": W,
            "old_v1_window": N * (s - 1),
            "num_vars": nvars,
            "total_clauses": len(clauses),
            "raw_lrat_adds": raw_adds,
            "trimmed_lrat_steps": trimmed_steps,
            "empty_cid": empty_cid,
            "pure_rup_verified": True,
            "solve_sec": round(t_solve, 3),
            "trim_verify_sec": round(t_ver, 3),
            "cnf_sha256": cnf_sha,
            "raw_lrat_sha256": raw_sha,
            "raw_lrat_bytes": len(raw_bytes),
            "stored_lrat_file": stored_file,
            "stored_lrat_bytes": stored_bytes,
            "stored_lrat_sha256": stored_sha,
        }
        summary.append(rec)
        print(
            f"VERIFIED {stem} (W={W} vs old {N*(s-1)}): clauses={len(clauses)} | "
            f"raw={raw_adds} -> trimmed={trimmed_steps} steps ({stored_file}, {stored_bytes/1024:.1f} KiB) | "
            f"solve={t_solve:.2f}s ver={t_ver:.2f}s",
            flush=True,
        )
        DATA_DIR.joinpath("lrat_generation_summary.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8"
        )
    print("ALL 12 COMPLETE NATIVE Z-REDUCTION LRAT CERTIFICATES GENERATED & VERIFIED!")


if __name__ == "__main__":
    main()
