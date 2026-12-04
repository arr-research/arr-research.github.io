import GowersLongV2

open GowersLongV2

/-- Parse a DIMACS CNF file into `GowersLongV2.CNF`. -/
def parseCnf (content : String) : CNF :=
  let lines := content.splitOn "\n"
  lines.foldl (init := []) fun acc line =>
    let s := line.trimAscii.toString
    if s.isEmpty || s.startsWith "c" || s.startsWith "p" then acc
    else
      let toks := (s.splitOn " ").filter (fun t => !t.isEmpty)
      let lits := toks.foldl (init := []) fun lacc tok =>
        match tok.toInt? with
        | some v => if v == 0 then lacc else lacc ++ [v]
        | none => lacc
      acc ++ [lits]

/-- Parse a text LRAT file into `List (Nat × Clause × List Nat)` (pure-RUP addition steps). -/
def parseLrat (content : String) : Except String (List (Nat × Clause × List Nat)) := do
  let lines := content.splitOn "\n"
  let mut steps : List (Nat × Clause × List Nat) := []
  for line in lines do
    let s := line.trimAscii.toString
    if s.isEmpty || s.startsWith "c" then continue
    let toks := (s.splitOn " ").filter (fun t => !t.isEmpty)
    match toks with
    | [] => continue
    | cidTok :: rest =>
      match cidTok.toNat? with
      | none => throw s!"Invalid clause ID: {cidTok}"
      | some cid =>
        match rest with
        | "d" :: _ => continue
        | _ =>
          let mut lits : List Lit := []
          let mut hints : List Nat := []
          let mut inHints := false
          for tok in rest do
            match tok.toInt? with
            | none => throw s!"Invalid integer token: {tok}"
            | some v =>
              if v == 0 then
                if !inHints then inHints := true
                else break
              else if !inHints then
                lits := lits ++ [v]
              else
                if v < 0 then throw s!"Negative RAT hint rejected by pure-RUP checker: {v}"
                hints := hints ++ [v.toNat]
          steps := steps ++ [(cid, lits, hints)]
  return steps

def checkOne (label cnfPath lratPath : String) : IO Unit := do
  let cnfText ← IO.FS.readFile cnfPath
  let lratText ← IO.FS.readFile lratPath
  let cnf := parseCnf cnfText
  match parseLrat lratText with
  | .error e => throw (IO.userError s!"{label}: parse error: {e}")
  | .ok steps =>
    let ok := GowersLongV2.verifyLrat cnf steps
    if ok then
      IO.println s!"LEAN_VERIFIED_LRAT_PASS {label} (clauses={cnf.length}, steps={steps.length})"
    else
      throw (IO.userError s!"LEAN_VERIFIED_LRAT_FAIL {label}")

def main (args : List String) : IO Unit := do
  match args with
  | [label, cnfPath, lratPath] => checkOne label cnfPath lratPath
  | _ => throw (IO.userError "Usage: CheckLrat <label> <cnfPath> <lratPath>")
