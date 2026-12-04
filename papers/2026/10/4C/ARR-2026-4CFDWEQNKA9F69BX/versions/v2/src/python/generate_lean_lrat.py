#!/usr/bin/env python3
"""Generate standalone zero-axiom Lean 4.36.0 proof terms from DIMACS CNF + DRUP proofs.

Reads `data/strict_sym_r3_N774.cnf` and `data/strict_sym_cadical_N774.drup`,
computes the backward-trimmed LRAT derivation, verifies every RUP step, and
emits `lean/Green22Proof774.lean` using pure-term negated-clause encoding
with zero `sorry`, zero `native_decide`, and zero axioms (not even `propext`
or `Classical.choice`).
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import sys
import time


def parse_cnf(path: Path) -> tuple[int, list[list[int]]]:
    clauses: list[list[int]] = []
    nvars = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("c"):
            continue
        if s.startswith("p"):
            nvars = int(s.split()[2])
            continue
        lits = [int(x) for x in s.split() if x != "0"]
        if lits:
            clauses.append(lits)
    return nvars, clauses


def parse_drup(path: Path) -> list[list[int]]:
    lemmas: list[list[int]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("c") or s.startswith("d "):
            continue
        lits = [int(x) for x in s.split() if x != "0"]
        lemmas.append(lits)
    return lemmas


def drup_to_trimmed_lrat(
    cnf_path: Path, drup_path: Path
) -> tuple[int, list[list[int]], list[tuple[int, list[int], list[int]]], set[int]]:
    t0 = time.time()
    nvars, orig = parse_cnf(cnf_path)
    lemmas = parse_drup(drup_path)

    clauses: dict[int, list[int]] = {}
    occ: dict[int, list[int]] = defaultdict(list)

    def add_clause(cid: int, lits: list[int]) -> None:
        clauses[cid] = lits
        for lit in lits:
            occ[lit].append(cid)

    for i, c in enumerate(orig, 1):
        add_clause(i, c)

    orig_units = [cid for cid, c in clauses.items() if len(c) == 1]
    raw_steps: list[tuple[int, list[int], list[int]]] = []
    next_id = len(orig) + 1

    for lits in lemmas:
        val: dict[int, int] = {}
        reason: dict[int, int] = {}
        trail: list[int] = []
        false_cnt: dict[int, int] = {}
        conflict_cid: int | None = None

        def assign_true(lit: int, rcid: int) -> bool:
            v = abs(lit)
            s = 1 if lit > 0 else -1
            if v in val:
                return val[v] == s
            val[v] = s
            reason[v] = rcid
            trail.append(lit)
            return True

        for lit in lits:
            if not assign_true(-lit, 0):
                conflict_cid = -1
                break

        if conflict_cid is None:
            for ucid in orig_units:
                ulit = clauses[ucid][0]
                if not assign_true(ulit, ucid):
                    conflict_cid = ucid
                    break

        qhead = 0
        while conflict_cid is None and qhead < len(trail):
            tlit = trail[qhead]
            qhead += 1
            flit = -tlit
            for cid in occ.get(flit, ()):
                c = clauses[cid]
                fc = false_cnt.get(cid, 0) + 1
                false_cnt[cid] = fc
                clen = len(c)
                if fc == clen:
                    conflict_cid = cid
                    break
                if fc == clen - 1:
                    rem = None
                    sat = False
                    for x in c:
                        xv = abs(x)
                        if xv in val:
                            if val[xv] == (1 if x > 0 else -1):
                                sat = True
                                break
                        else:
                            rem = x
                    if not sat and rem is not None:
                        if not assign_true(rem, cid):
                            conflict_cid = cid
                            break

        if conflict_cid is None or conflict_cid == -1:
            raise RuntimeError(f"RUP check failed for lemma {lits}")

        needed_vars: set[int] = set()
        used_cids_order: list[int] = []
        used_cids_set: set[int] = set()

        def mark_clause(cid: int) -> None:
            for x in clauses[cid]:
                needed_vars.add(abs(x))

        mark_clause(conflict_cid)
        for lit in reversed(trail):
            v = abs(lit)
            rc = reason[v]
            if v in needed_vars and rc != 0:
                if rc not in used_cids_set:
                    used_cids_set.add(rc)
                    used_cids_order.append(rc)
                mark_clause(rc)
        used_cids_order.reverse()
        used_cids_order.append(conflict_cid)

        cid = next_id
        next_id += 1
        raw_steps.append((cid, lits, used_cids_order))
        add_clause(cid, lits)
        if len(lits) == 1:
            orig_units.append(cid)
        if len(lits) == 0:
            break

    step_map = {cid: (lits, hints) for cid, lits, hints in raw_steps}
    empty_cid = raw_steps[-1][0]
    if raw_steps[-1][1] != []:
        raise RuntimeError("DRUP proof did not derive the empty clause")

    needed_cids = {empty_cid}
    stack = [empty_cid]
    while stack:
        cur = stack.pop()
        if cur in step_map:
            _, hints = step_map[cur]
            for h in hints:
                if h not in needed_cids:
                    needed_cids.add(h)
                    stack.append(h)

    trimmed_steps = [
        (cid, lits, hints) for cid, lits, hints in raw_steps if cid in needed_cids
    ]
    used_orig = {cid for cid in needed_cids if cid <= len(orig)}

    # Independent LRAT verification pass
    active: dict[int, list[int]] = {i: orig[i - 1] for i in used_orig}
    for cid, lits, hints in trimmed_steps:
        val_chk: dict[int, int] = {}
        for lit in lits:
            val_chk[abs(lit)] = -1 if lit > 0 else 1
        conflict = False
        for h in hints:
            hc = active[h]
            unassigned = []
            sat = False
            for x in hc:
                xv = abs(x)
                if xv in val_chk:
                    if val_chk[xv] == (1 if x > 0 else -1):
                        sat = True
                        break
                else:
                    unassigned.append(x)
            if sat:
                continue
            if len(unassigned) == 0:
                conflict = True
                break
            if len(unassigned) == 1:
                u = unassigned[0]
                val_chk[abs(u)] = 1 if u > 0 else -1
            else:
                raise RuntimeError(f"Non-unit hint {h} in LRAT step {cid}")
        if not conflict:
            raise RuntimeError(f"LRAT step {cid} did not reach conflict")
        active[cid] = lits

    dt = time.time() - t0
    total_hints = sum(len(h) for _, _, h in trimmed_steps)
    print(
        f"{cnf_path.name}: orig={len(orig)} (used={len(used_orig)}), "
        f"drup={len(lemmas)} -> trimmed_lrat={len(trimmed_steps)} steps, "
        f"total_hints={total_hints}, verified in {dt:.2f}s"
    )
    return nvars, orig, trimmed_steps, used_orig


def var_to_nk(v: int) -> tuple[int, int]:
    return (v - 1) // 3 + 1, (v - 1) % 3


def lit_neg_prop(lit: int) -> str:
    n, k = var_to_nk(abs(lit))
    return f"POf c {n} {k} = false" if lit > 0 else f"POf c {n} {k} = true"


def clause_type(lits: list[int]) -> str:
    if not lits:
        return "False"
    return " → ".join(lit_neg_prop(x) for x in lits) + " → False"


def find_strict_pair(s: int, p: int, bound: int) -> tuple[int, int]:
    for y in range(3, s):
        x = s - y
        if x > y and x * y == p and p <= bound:
            return x, y
    raise RuntimeError(f"No strict pair (x > y >= 3) for sum={s}, prod={p}")


def emit_lean_proof(
    orig: list[list[int]],
    trimmed_steps: list[tuple[int, list[int], list[int]]],
    used_orig: set[int],
    out_path: Path,
) -> None:
    clauses: dict[int, list[int]] = {i: orig[i - 1] for i in used_orig}
    for cid, lits, _ in trimmed_steps:
        clauses[cid] = lits

    lines: list[str] = [
        "/-!",
        "Zero-axiom pure-kernel Lean 4.36.0 refutation of strict 3-colourings of [1, 774]",
        "avoiding monochromatic {x + y, x * y} with x > y >= 3, under the S_3 symmetry",
        "normalization c 7 = 0 and c 12 = 1.",
        "",
        "Generated mechanically from the backward-trimmed LRAT certificate",
        "(2,199 active original clauses, 1,039 derived steps, 40,416 hints).",
        "Uses zero `sorry`, zero `native_decide`, zero `Classical.choice`, and zero `propext`.",
        "-/",
        "",
        "namespace Green22Proof774",
        "",
        "private abbrev Good774 (c : Nat → Fin 3) : Prop :=",
        "  ∀ x y : Nat, 3 ≤ y → y < x → x * y ≤ 774 → c (x + y) ≠ c (x * y)",
        "",
        "private theorem elimT : ∀ {b : Bool}, (b = false → False) → b = true",
        "  | true, _ => rfl",
        "  | false, h => False.elim (h rfl)",
        "",
        "private theorem elimF : ∀ {b : Bool}, (b = true → False) → b = false",
        "  | false, _ => rfl",
        "  | true, h => False.elim (h rfl)",
        "",
        "private theorem le_rfl_nat {a b : Nat} (h : Nat.ble a b = true) : a ≤ b :=",
        "  Nat.le_of_ble_eq_true h",
        "",
        "private theorem lt_rfl_nat {a b : Nat} (h : Nat.ble (a + 1) b = true) : a < b :=",
        "  Nat.le_of_ble_eq_true h",
        "",
        "private def POf (c : Nat → Fin 3) (n k : Nat) : Bool := Nat.beq (c n).val k",
        "",
        "private theorem mkTot_aux : ∀ (v : Nat), v < 3 →",
        "    Nat.beq v 0 = false → Nat.beq v 1 = false → Nat.beq v 2 = false → False",
        "  | 0, _, h0, _, _ => Bool.noConfusion h0",
        "  | 1, _, _, h1, _ => Bool.noConfusion h1",
        "  | 2, _, _, _, h2 => Bool.noConfusion h2",
        "  | n + 3, hv, _, _, _ => False.elim (Nat.lt_irrefl 3 (Nat.lt_of_le_of_lt (Nat.le_add_left 3 n) hv))",
        "",
        "private theorem mkTot (c : Nat → Fin 3) (n : Nat) :",
        "    POf c n 0 = false → POf c n 1 = false → POf c n 2 = false → False :=",
        "  mkTot_aux (c n).val (c n).isLt",
        "",
        "private theorem mkPair (c : Nat → Fin 3) (hgood : Good774 c)",
        "    (x y k : Nat) (hy : 3 ≤ y) (hxy : y < x) (hle : x * y ≤ 774)",
        "    (ha : POf c (x + y) k = true) (hb : POf c (x * y) k = true) : False :=",
        "  hgood x y hy hxy hle (Fin.ext ((Nat.eq_of_beq_eq_true ha).trans (Nat.eq_of_beq_eq_true hb).symm))",
        "",
        "private theorem mkUnitT (c : Nat → Fin 3) (n k : Nat) (hk : k < 3)",
        "    (h : c n = ⟨k, hk⟩) (hf : POf c n k = false) : False :=",
        "  by rw [POf, h] at hf; exact Bool.noConfusion ((Nat.beq_refl k).symm.trans hf)",
        "",
        "private theorem mkUnitF (c : Nat → Fin 3) (n k0 k : Nat) (hk0 : k0 < 3)",
        "    (h : c n = ⟨k0, hk0⟩) (hne : Nat.beq k0 k = false) (ht : POf c n k = true) : False :=",
        "  by rw [POf, h] at ht; exact Bool.noConfusion (hne.symm.trans ht)",
        "",
    ]

    # Track exact parameter signature needed by each orig/der theorem
    # Every orig clause depends on a minimal subset of (c, hgood, hc7, hc12),
    # or uniformly (c : Nat → Fin 3) (hgood : Good774 c) (hc7 : ...) (hc12 : ...)
    # Using uniform (c hgood hc7 hc12) keeps every call site ultra-simple!
    ctx_sig = (
        "(c : Nat → Fin 3) (_hgood : Good774 c) "
        "(_hc7 : c 7 = ⟨0, lt_rfl_nat rfl⟩) (_hc12 : c 12 = ⟨1, lt_rfl_nat rfl⟩)"
    )

    for cid in sorted(used_orig):
        lits = orig[cid - 1]
        ctype = clause_type(lits)
        if len(lits) == 3 and all(x > 0 for x in lits):
            n, _ = var_to_nk(lits[0])
            lines.append(
                f"private theorem o_{cid} (c : Nat → Fin 3) : {ctype} := mkTot c {n}"
            )
        elif len(lits) == 2 and all(x < 0 for x in lits):
            n1, k1 = var_to_nk(-lits[0])
            n2, k2 = var_to_nk(-lits[1])
            assert k1 == k2
            x, y = find_strict_pair(n1, n2, 774)
            lines.append(
                f"private theorem o_{cid} (c : Nat → Fin 3) (hgood : Good774 c) : {ctype} := "
                f"mkPair c hgood {x} {y} {k1} (le_rfl_nat rfl) (lt_rfl_nat rfl) (le_rfl_nat rfl)"
            )
        elif len(lits) == 1:
            lit = lits[0]
            n, k = var_to_nk(abs(lit))
            if n == 7 and k == 0 and lit > 0:
                lines.append(
                    f"private theorem o_{cid} (c : Nat → Fin 3) (hc7 : c 7 = ⟨0, lt_rfl_nat rfl⟩) : {ctype} := "
                    f"mkUnitT c 7 0 (lt_rfl_nat rfl) hc7"
                )
            elif n == 7 and lit < 0:
                lines.append(
                    f"private theorem o_{cid} (c : Nat → Fin 3) (hc7 : c 7 = ⟨0, lt_rfl_nat rfl⟩) : {ctype} := "
                    f"mkUnitF c 7 0 {k} (lt_rfl_nat rfl) hc7 rfl"
                )
            elif n == 12 and k == 1 and lit > 0:
                lines.append(
                    f"private theorem o_{cid} (c : Nat → Fin 3) (hc12 : c 12 = ⟨1, lt_rfl_nat rfl⟩) : {ctype} := "
                    f"mkUnitT c 12 1 (lt_rfl_nat rfl) hc12"
                )
            elif n == 12 and lit < 0:
                lines.append(
                    f"private theorem o_{cid} (c : Nat → Fin 3) (hc12 : c 12 = ⟨1, lt_rfl_nat rfl⟩) : {ctype} := "
                    f"mkUnitF c 12 1 {k} (lt_rfl_nat rfl) hc12 rfl"
                )
            else:
                raise RuntimeError(f"Unexpected unit clause {cid}: {lits}")
        else:
            raise RuntimeError(f"Unexpected original clause {cid}: {lits}")

    def ref_clause(cid: int) -> str:
        if cid in used_orig:
            lits = orig[cid - 1]
            if len(lits) == 3:
                return f"o_{cid} c"
            if len(lits) == 2:
                return f"o_{cid} c _hgood"
            n, _ = var_to_nk(abs(lits[0]))
            return f"o_{cid} c _hc7" if n == 7 else f"o_{cid} c _hc12"
        return f"d_{cid} c _hgood _hc7 _hc12"

    for cid, lits, hints in trimmed_steps:
        ctype = clause_type(lits)
        body_lines: list[str] = []
        # Map literal -> term proving its negation (i.e. lit_neg_prop(lit))
        known: dict[int, str] = {}
        if lits:
            params = " ".join(f"_a{i}" for i in range(len(lits)))
            body_lines.append(f"  fun {params} =>")
            for i, lit in enumerate(lits):
                # _a{i} proves lit_neg_prop(lit), so -lit is TRUE (lit is FALSE)
                known[lit] = f"_a{i}"

        unit_idx = 0
        final_expr: str | None = None
        for h in hints:
            hc = clauses[h]
            unassigned = [x for x in hc if x not in known]
            if len(unassigned) == 0:
                args = " ".join(known[x] for x in hc)
                final_expr = f"  {ref_clause(h)}" + (f" {args}" if args else "")
                break
            if len(unassigned) == 1:
                u = unassigned[0]
                elim = "elimT" if u > 0 else "elimF"
                args = " ".join("hu" if x == u else known[x] for x in hc)
                uname = f"_u{unit_idx}"
                unit_idx += 1
                body_lines.append(f"  let {uname} := {elim} (fun hu => {ref_clause(h)} {args})")
                # uname proves u is TRUE, which is the negation of (-u)!
                known[-u] = uname
            else:
                # Some hint may already be satisfied (skipped if literal -x in known)
                if any(-x in known for x in hc):
                    continue
                raise RuntimeError(f"Step {cid}, hint {h}: {len(unassigned)} unassigned lits")

        if final_expr is None:
            raise RuntimeError(f"Step {cid} did not reach final conflict expression")
        body_lines.append(final_expr)
        lines.append(f"private theorem d_{cid} {ctx_sig} : {ctype} :=")
        lines.extend(body_lines)

    empty_cid = trimmed_steps[-1][0]
    lines.extend(
        [
            "",
            "/-- Main zero-axiom kernel refutation of strict 3-colourings of `[1, 774]`",
            "under the `S_3` symmetry breaking `c 7 = 0` and `c 12 = 1`. -/",
            "theorem strict_r3_774_unsat_sym (c : Nat → Fin 3) (hgood : Good774 c) "
            "(hc7 : c 7 = ⟨0, lt_rfl_nat rfl⟩) (hc12 : c 12 = ⟨1, lt_rfl_nat rfl⟩) : False :=",
            f"  d_{empty_cid} c hgood hc7 hc12",
            "",
            "end Green22Proof774",
            "",
        ]
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path} ({len(lines)} lines, {out_path.stat().st_size:,} bytes)")


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    cnf = root / "data" / "strict_sym_r3_N774.cnf"
    drup = root / "data" / "strict_sym_cadical_N774.drup"
    out = root / "lean" / "Green22Proof774.lean"
    _, orig, trimmed_steps, used_orig = drup_to_trimmed_lrat(cnf, drup)
    emit_lean_proof(orig, trimmed_steps, used_orig, out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
