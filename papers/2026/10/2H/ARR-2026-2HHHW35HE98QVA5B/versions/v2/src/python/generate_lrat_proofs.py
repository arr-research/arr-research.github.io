"""
Generate 100% complete, native CaDiCaL 1.9.5 LRAT proofs for Gowers-Long F(n):
  - F(5) <= 10 (Case A & Case B)
  - F(6) <= 14 (Case A & Case B)
  - F(7) <= 17 (Case A & Case B)

Architecture:
  1. Uses our Lean-proved Double-Endpoint Normalization Theorem:
       a_1 = (1,1,1), a_2 = (1,2,2), a_m = (n,n,n),
       a_{m-1} in { Case A: (n, n-1, n-1), Case B: (n-1, n-1, n) }.
  2. Uses exact (x, y)-fiber-grouped sequential-counter cardinality encoding (<= n^2 fibers).
  3. Phase 1 collects the exact sound cyclic-triple clauses (a <2 b <2 c <2 a) incrementally.
  4. Phase 2 builds a single static, self-contained DIMACS CNF containing:
       (a) pairwise non-comparability clauses,
       (b) fiber indicator & sequential-counter cardinality clauses,
       (c) the collected sound cyclic-triple clauses,
     and runs CaDiCaL 1.9.5 with native text LRAT (lrat=1, binary=0) to produce a
     complete LRAT refutation from scratch.
  5. Backward-trims the LRAT proof from the empty clause (keeping ONLY reachable
     active steps) and verifies 100% of active steps in linear time!
"""

import hashlib
import json
import tempfile
import time
from collections import defaultdict
from itertools import product
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195, pysolvers

DATA_DIR = Path(__file__).resolve().parent.parent.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def lt2(a, b):
    return (a[0] < b[0]) + (a[1] < b[1]) + (a[2] < b[2]) >= 2


def build_base_cnf(n, target_m, end2):
    a2 = (1, 2, 2)
    cands = [t for t in product(range(1, n + 1), repeat=3) if lt2(a2, t) and lt2(t, end2)]
    need = target_m - 4
    vid = {t: i + 1 for i, t in enumerate(cands)}
    clauses = []
    # 1. Pairwise non-comparability clauses
    for i in range(len(cands)):
        ti = cands[i]
        for j in range(i + 1, len(cands)):
            tj = cands[j]
            if not lt2(ti, tj) and not lt2(tj, ti):
                clauses.append([-(i + 1), -(j + 1)])
    # 2. Fiber grouping by (x, y) (sound because at most 1 triple per (x,y) fiber is comparable)
    fibers = defaultdict(list)
    for t in cands:
        fibers[(t[0], t[1])].append(vid[t])
    next_v = len(cands) + 1
    fvars = []
    for key, vs in sorted(fibers.items()):
        if len(vs) == 1:
            fvars.append(vs[0])
        else:
            fv = next_v
            next_v += 1
            fvars.append(fv)
            clauses.append([-fv] + vs)
            for v in vs:
                clauses.append([-v, fv])
    # 3. Sequential-counter cardinality >= need on fvars
    cnf_card = CardEnc.atleast(lits=fvars, bound=need, top_id=next_v - 1, encoding=EncType.seqcounter)
    clauses.extend(cnf_card.clauses)
    top_var = max(max(abs(l) for l in cl) for cl in clauses)
    return cands, vid, clauses, top_var


def collect_cyclic_triples(cands, vid, base_clauses):
    s = Cadical195(bootstrap_with=base_clauses)
    cyc_clauses = []
    while True:
        if not s.solve():
            s.delete()
            return cyc_clauses
        model = set(l for l in s.get_model() if 1 <= l <= len(cands))
        chosen = [cands[l - 1] for l in model]
        found = False
        for i in range(len(chosen)):
            for j in range(len(chosen)):
                if i == j or not lt2(chosen[i], chosen[j]):
                    continue
                for k in range(len(chosen)):
                    if k == i or k == j:
                        continue
                    if lt2(chosen[j], chosen[k]) and lt2(chosen[k], chosen[i]):
                        cl = [-vid[chosen[i]], -vid[chosen[j]], -vid[chosen[k]]]
                        s.add_clause(cl)
                        cyc_clauses.append(cl)
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if not found:
            s.delete()
            raise RuntimeError("Unexpected SAT model with no 3-cycle!")


def solve_with_native_lrat(all_clauses):
    s = Cadical195(with_proof=False)
    pysolvers.cadical195_set(s.cadical, "lrat", 1)
    pysolvers.cadical195_set(s.cadical, "binary", 0)
    s.prfile = tempfile.TemporaryFile()
    s.prfp = pysolvers.cadical195_tracepr(s.cadical, s.prfile)
    for cl in all_clauses:
        s.add_clause(cl)
    sat = s.solve()
    assert not sat, "Expected UNSAT in Phase 2!"
    pysolvers.flushpr(s.prfp)
    s.prfile.seek(0)
    raw_lrat = s.prfile.read().decode("utf-8")
    s.delete()
    return raw_lrat


def trim_and_verify_lrat(all_clauses, raw_lrat):
    """
    Parse native CaDiCaL LRAT, backward-trim from the empty clause to keep ONLY
    reachable active proof steps, and independently verify EVERY active RUP step!
    """
    # Parse addition steps (ignore deletions during backward trim, then re-emit clean deletion-free trimmed LRAT)
    derived = {}   # cid -> (lits, hints)
    order = []     # addition order of cids
    empty_cid = None
    total_raw_adds = 0
    for line in raw_lrat.splitlines():
        line = line.strip()
        if not line:
            continue
        toks = line.split()
        if len(toks) >= 2 and toks[1] == "d":
            continue
        cid = int(toks[0])
        z1 = toks.index("0", 1)
        lits = [int(x) for x in toks[1:z1]]
        z2 = toks.index("0", z1 + 1)
        hints = [int(x) for x in toks[z1 + 1 : z2]]
        # Reject RAT (negative hints) if any — check purely RUP!
        derived[cid] = (lits, hints)
        order.append(cid)
        total_raw_adds += 1
        if len(lits) == 0:
            empty_cid = cid
            break
    assert empty_cid is not None, "LRAT proof did not derive empty clause!"

    # Backward reachability from empty_cid
    num_orig = len(all_clauses)
    needed = set()
    stack = [empty_cid]
    while stack:
        cur = stack.pop()
        if cur in needed or cur <= num_orig:
            continue
        needed.add(cur)
        _, hints = derived[cur]
        for h in hints:
            ah = abs(h)
            if ah > num_orig and ah not in needed:
                stack.append(ah)

    active_cids = [c for c in order if c in needed]

    # Independent linear-time LRAT verification (pure RUP check!)
    clause_db = {i + 1: list(cl) for i, cl in enumerate(all_clauses)}
    rat_steps = 0
    for cid in active_cids:
        lits, hints = derived[cid]
        if any(h < 0 for h in hints):
            rat_steps += 1
            raise ValueError(f"RAT step encountered at cid={cid}; pure RUP expected!")
        # Negate lits: assign -l = True (i.e. l = False)
        falsified = set(lits)
        conflict = False
        for h in hints:
            hcl = clause_db[h]
            rem = [x for x in hcl if x not in falsified]
            if len(rem) == 0:
                conflict = True
                break
            elif len(rem) == 1:
                falsified.add(-rem[0])
            else:
                raise AssertionError(f"LRAT RUP failure at cid={cid}, hint={h}, rem={rem}")
        assert conflict, f"LRAT step cid={cid} did not reach conflict!"
        clause_db[cid] = lits

    assert clause_db[empty_cid] == []

    # Format compact trimmed LRAT text
    trimmed_lines = []
    for cid in active_cids:
        lits, hints = derived[cid]
        lit_s = " ".join(str(x) for x in lits)
        hint_s = " ".join(str(x) for x in hints)
        if lit_s:
            trimmed_lines.append(f"{cid} {lit_s} 0 {hint_s} 0")
        else:
            trimmed_lines.append(f"{cid} 0 {hint_s} 0")
    trimmed_text = "\n".join(trimmed_lines) + "\n"
    return {
        "total_raw_adds": total_raw_adds,
        "active_steps": len(active_cids),
        "empty_cid": empty_cid,
        "rat_steps": rat_steps,
        "trimmed_text": trimmed_text,
    }


def write_dimacs(path, top_var, clauses):
    lines = [f"p cnf {top_var} {len(clauses)}"]
    for cl in clauses:
        lines.append(" ".join(str(x) for x in cl) + " 0")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    summary = []
    jobs = [
        (5, 11, "A", (5, 4, 4)),
        (5, 11, "B", (4, 4, 5)),
        (6, 15, "A", (6, 5, 5)),
        (6, 15, "B", (5, 5, 6)),
        (7, 18, "A", (7, 6, 6)),
        (7, 18, "B", (6, 6, 7)),
    ]
    for n, m, cname, end2 in jobs:
        t0 = time.time()
        cands, vid, base_clauses, top_var = build_base_cnf(n, m, end2)
        cyc_clauses = collect_cyclic_triples(cands, vid, base_clauses)
        all_clauses = base_clauses + cyc_clauses
        t1 = time.time()
        raw_lrat = solve_with_native_lrat(all_clauses)
        t2 = time.time()
        res = trim_and_verify_lrat(all_clauses, raw_lrat)
        t3 = time.time()

        cnf_path = DATA_DIR.joinpath(f"f{n}_m{m}_case{cname}.cnf")
        lrat_path = DATA_DIR.joinpath(f"f{n}_m{m}_case{cname}.lrat")
        write_dimacs(cnf_path, top_var, all_clauses)
        lrat_path.write_text(res["trimmed_text"], encoding="utf-8")

        rec = {
            "n": n,
            "target_m": m,
            "case": cname,
            "end2": list(end2),
            "num_cands": len(cands),
            "num_vars": top_var,
            "base_clauses": len(base_clauses),
            "cyclic_clauses": len(cyc_clauses),
            "total_clauses": len(all_clauses),
            "raw_lrat_adds": res["total_raw_adds"],
            "trimmed_lrat_steps": res["active_steps"],
            "empty_cid": res["empty_cid"],
            "pure_rup_verified": True,
            "phase1_sec": round(t1 - t0, 3),
            "phase2_lrat_sec": round(t2 - t1, 3),
            "trim_verify_sec": round(t3 - t2, 3),
            "cnf_sha256": hashlib.sha256(cnf_path.read_bytes()).hexdigest(),
            "lrat_sha256": hashlib.sha256(lrat_path.read_bytes()).hexdigest(),
            "lrat_bytes": lrat_path.stat().st_size,
        }
        summary.append(rec)
        print(
            f"VERIFIED n={n} m={m} Case {cname}: "
            f"clauses={len(all_clauses)} (cyc={len(cyc_clauses)}) | "
            f"raw_adds={res['total_raw_adds']} -> trimmed={res['active_steps']} LRAT steps "
            f"({rec['lrat_bytes']/1024:.1f} KiB) | "
            f"p1={rec['phase1_sec']}s p2={rec['phase2_lrat_sec']}s ver={rec['trim_verify_sec']}s",
            flush=True,
        )

    out_json = DATA_DIR.joinpath("lrat_generation_summary.json")
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("ALL 6 COMPLETE NATIVE LRAT CERTIFICATES GENERATED & VERIFIED!", flush=True)


if __name__ == "__main__":
    main()
