"""
AST-Audited Zero-Float Independent Exact-Q Verifier for Localized Weil Positivity v2
(`ARR-2026-7XT7AB8WJP9QPTGT` v2 — Supports a in {0.72, 0.80, 0.85, 0.90}).

Strict epistemic contract:
  - ZERO float literals anywhere in this module (enforced by self AST audit).
  - ZERO `/` (ast.Div) operators anywhere in this module (uses integer-only `q_div`).
  - ZERO imports of float-capable numerical libraries (`math`, `numpy`, `scipy`, `mpmath`).
  - ZERO calls to `float()`, `round()`, `complex()`.
  - Independently verifies:
      1. Exact-Q global smooth remainder `r_sm(a, Pmax)` from scratch (pure int/Fraction).
      2. Exact-Q `||K_P||_HS^2` and Bernoulli smooth coefficients consistency.
      3. Exact-Q linkage between JSON certificates and Lean 4.36.0 Theorems 25-28 brackets.
      4. Independent exact-Q unpivoted LDL^T (`D_i > 0`) on `M_pi - (delta_pi + s_pi) I`
         for all 4 supports (8 parity sectors: a = 0.72, 0.80, 0.85, 0.90).
      5. Independent exact-Q Lemma 5.3 block coercivity transport `((1 + b/d)^2/s + 1/d)^{-1} - r_sm`.
      6. Exact-Q Gauss-Stieltjes endpoint identity `R_m(1) = H_m` for m = 1..20.
      7. Exact-Q telescoping V^2 partial-fraction & finite collapse check.
      8. Live 24-attack adversarial red-team battery (must reject 24/24).
      9. Deterministic SHA-256 manifest + `master_sha256` -> `results/verification_certificate.json`.
"""

import ast
import copy
import hashlib
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.joinpath("data")
LEAN_DIR = ROOT.joinpath("lean")
RESULTS_DIR = ROOT.joinpath("results")
SCRIPTS_DIR = ROOT.joinpath("scripts")

FORBIDDEN_IMPORTS = frozenset({"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "statistics"})
FORBIDDEN_CALLS = frozenset({"float", "round", "complex"})


def q_zero() -> Fraction:
    return Fraction(0, 1)


def q_one() -> Fraction:
    return Fraction(1, 1)


def q_div(a: Fraction, b: Fraction) -> Fraction:
    if b.numerator == 0:
        raise ZeroDivisionError("q_div by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def q_pow(a: Fraction, n: int) -> Fraction:
    if n < 0:
        raise ValueError("negative exponent in q_pow")
    return Fraction(a.numerator ** n, a.denominator ** n)


def q_parse(s: str) -> Fraction:
    if "/" in s:
        p, q = s.split("/", 1)
        return Fraction(int(p), int(q))
    return Fraction(int(s), 1)


def int_factorial(n: int) -> int:
    acc = 1
    for k in range(2, n + 1):
        acc *= k
    return acc


def int_comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def ast_audit_source(source_text: str, filename: str = "<memory>") -> list[str]:
    tree = ast.parse(source_text, filename=filename)
    violations: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: forbidden numeric constant {type(node.value).__name__}")
        elif isinstance(node, ast.Div):
            violations.append(f"line {getattr(node, 'lineno', 0)}: forbidden ast.Div operator")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top in FORBIDDEN_IMPORTS:
                    violations.append(f"line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            top = (node.module or "").split(".")[0]
            if top in FORBIDDEN_IMPORTS:
                violations.append(f"line {node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                violations.append(f"line {node.lineno}: forbidden call {node.func.id}()")
    return violations


def exact_r_sm(a_frac: Fraction, pmax: int) -> Fraction:
    """Pure exact-Q global smooth remainder bound r_sm(a, Pmax)."""
    ratio = q_div(Fraction(2, 1) * a_frac, Fraction(3, 1))
    h_tail = q_div(Fraction(2, 3) * q_pow(ratio, pmax + 1), q_one() - ratio)
    fe = pmax + 1 if (pmax + 1) % 2 == 0 else pmax + 2
    denom_cosh = q_one() - q_div(a_frac * a_frac, Fraction((fe + 1) * (fe + 2), 1))
    cosh_num = q_div(Fraction(2, 1) * q_pow(a_frac, fe), Fraction(int_factorial(fe), 1))
    cosh_tail = q_div(cosh_num, denom_cosh)
    return Fraction(2, 1) * a_frac * (h_tail + cosh_tail)


def exact_ldl_verify(mat: list[list[Fraction]]) -> tuple[bool, Fraction]:
    """
    Independent exact-Q unpivoted LDL^T check.
    Returns (True, min_pivot) iff mat is symmetric and all pivots D_j > 0.
    """
    n = len(mat)
    if n == 0:
        return False, q_zero()
    for i in range(n):
        if len(mat[i]) != n:
            return False, q_zero()
        for j in range(i + 1, n):
            if mat[i][j] != mat[j][i]:
                return False, q_zero()
    L = [[q_zero()] * n for _ in range(n)]
    D = [q_zero()] * n
    min_piv = None
    for j in range(n):
        s = mat[j][j]
        for k in range(j):
            s = s - L[j][k] * L[j][k] * D[k]
        if s <= q_zero():
            return False, s
        D[j] = s
        if min_piv is None or s < min_piv:
            min_piv = s
        L[j][j] = q_one()
        inv_dj = q_div(q_one(), s)
        for i in range(j + 1, n):
            t = mat[i][j]
            for k in range(j):
                t = t - L[i][k] * L[j][k] * D[k]
            L[i][j] = t * inv_dj
    return True, min_piv if min_piv is not None else q_zero()


def unpack_upper_tri(dim: int, upper: list[list[str]]) -> list[list[Fraction]]:
    if len(upper) != dim:
        raise ValueError("upper triangle row count mismatch")
    mat = [[q_zero()] * dim for _ in range(dim)]
    for i in range(dim):
        row = upper[i]
        if len(row) != dim - i:
            raise ValueError("upper triangle row length mismatch")
        for off, s in enumerate(row):
            j = i + off
            val = q_parse(s)
            mat[i][j] = val
            mat[j][i] = val
    return mat


def exact_transport_lower(d_n: Fraction, s_schur: Fraction, b_up: Fraction, r_sm: Fraction) -> Fraction:
    """Exact-Q Lemma 5.3 block coercivity transport: ((1 + b/d)^2 / s + 1/d)^{-1} - r_sm."""
    if d_n <= q_zero() or s_schur <= q_zero() or b_up < q_zero() or r_sm < q_zero():
        raise ValueError("invalid nonpositive transport parameter")
    alpha = q_one() + q_div(b_up, d_n)
    denom = q_div(alpha * alpha, s_schur) + q_div(q_one(), d_n)
    return q_div(q_one(), denom) - r_sm


def verify_gauss_stieltjes_endpoints(max_m: int = 20) -> bool:
    """Exact-Q verification that R_m(1) = H_m via Jacobi continued fraction for m = 1..max_m."""
    h_acc = q_zero()
    for m in range(1, max_m + 1):
        h_acc = h_acc + Fraction(1, m)
        c = Fraction(1, 2)
        for k in range(m - 1, 0, -1):
            a_k_sq = Fraction(k * k, 4 * (2 * k - 1) * (2 * k + 1))
            c = Fraction(1, 2) - q_div(a_k_sq, c)
            if c <= q_zero():
                return False
        rm_1 = q_div(Fraction(1, 2), c)
        if rm_1 != h_acc:
            return False
    return True


def verify_telescoping_v2_samples() -> bool:
    """Exact-Q check of partial-fraction identities behind Theorems 13-15 on sample indices."""
    for j in range(0, 8):
        for q in range(j + 2, j + 16, 2):
            lhs = Fraction((2 * j + 1) * (2 * q + 1), (q - j) * (q - j) * (q + j + 1) * (q + j + 1))
            rhs = Fraction(1, (q - j) * (q - j)) - Fraction(1, (q + j + 1) * (q + j + 1))
            if lhs != rhs:
                return False
    for a in range(0, 6):
        for b in range(a + 2, 10, 2):
            c_ab = Fraction(1, b * (b + 1) - a * (a + 1))
            for q in range(b + 2, b + 16, 2):
                lhs = Fraction(2 * q + 1, (q - a) * (q + a + 1) * (q - b) * (q + b + 1))
                rhs = c_ab * (
                    Fraction(1, q - b) + Fraction(1, q + b + 1)
                    - Fraction(1, q - a) - Fraction(1, q + a + 1)
                )
                if lhs != rhs:
                    return False
    return True


# Exact rational outward brackets proved in LocalizedWeilV2.lean Theorems 25-28
LEAN_BRACKETS = {
    "0.72": {
        "a_frac": Fraction(72, 100),
        "dN_lo": Fraction(407562291, 500000000),
        "rsm_hi": Fraction(331858827, 5000000000000000000000000000),
        "even": {
            "s": Fraction(6961, 100000000000000000),
            "b_hi": Fraction(63557249, 25000000),
            "c_lo": Fraction(410301, 100000000000000000000),
        },
        "odd": {
            "s": Fraction(3953, 100000000000000),
            "b_hi": Fraction(250276257, 100000000),
            "c_lo": Fraction(238589, 100000000000000000),
        },
    },
    "0.80": {
        "a_frac": Fraction(80, 100),
        "dN_lo": Fraction(175016619, 200000000),
        "rsm_hi": Fraction(176164707, 1000000000000000000000000000000),
        "even": {
            "s": Fraction(37, 2500000000000000000),
            "b_hi": Fraction(280008981, 100000000),
            "c_lo": Fraction(419453, 500000000000000000000000),
        },
        "odd": {
            "s": Fraction(279, 20000000000000000),
            "b_hi": Fraction(141895561, 50000000),
            "c_lo": Fraction(774861, 1000000000000000000000),
        },
    },
    "0.85": {
        "a_frac": Fraction(85, 100),
        "dN_lo": Fraction(471174483, 1000000000),
        "rsm_hi": Fraction(545747261, 100000000000000000000000000000000),
        "even": {
            "s": Fraction(297, 25000000000000000000000),
            "b_hi": Fraction(6016611, 1562500),
            "c_lo": Fraction(135747, 1000000000000000000000000000),
        },
        "odd": {
            "s": Fraction(3363, 100000000000000000000),
            "b_hi": Fraction(95620827, 25000000),
            "c_lo": Fraction(404533, 1000000000000000000000000),
        },
    },
    "0.90": {
        "a_frac": Fraction(90, 100),
        "dN_lo": Fraction(301967117, 500000000),
        "rsm_hi": Fraction(5572211, 10000000000000000000000000000000000),
        "even": {
            "s": Fraction(1803, 100000000000000000000000000),
            "b_hi": Fraction(437058617, 100000000),
            "c_lo": Fraction(33149, 125000000000000000000000000000),
        },
        "odd": {
            "s": Fraction(1891, 50000000000000000000000),
            "b_hi": Fraction(218723323, 50000000),
            "c_lo": Fraction(556571, 1000000000000000000000000000),
        },
    },
}


def verify_single_certificate_dict(cert: dict) -> tuple[bool, str, dict]:
    """
    Strictly verify a single support certificate dictionary in pure exact-Q arithmetic.
    Returns (ok, reason, summary_dict).
    """
    a_str = cert.get("a")
    if a_str not in LEAN_BRACKETS:
        return False, f"unknown support a={a_str}", {}
    br = LEAN_BRACKETS[a_str]
    pmax = int(cert["Pmax"])
    n_cut = int(cert["N"])
    m_cut = int(cert["M"])
    if not (n_cut > 0 and m_cut > n_cut and pmax > 0):
        return False, "invalid (N, M, Pmax) dimensions", {}

    # 1. Independently recompute exact-Q r_sm(a, Pmax) and require exact equality
    r_sm_recomp = exact_r_sm(br["a_frac"], pmax)
    r_sm_cert = q_parse(cert["r_sm_q"])
    if r_sm_recomp != r_sm_cert:
        return False, "r_sm_q mismatch against independent exact-Q formula", {}

    # 2. Check complement floor positivity & Lean bracket ordering
    d_n = q_parse(cert["d_N_lower_q"])
    d_m = q_parse(cert["d_M_lower_q"])
    if d_n <= q_zero() or d_m <= d_n:
        return False, "invalid complement floor d_N or d_M", {}
    if not (br["dN_lo"] <= d_n):
        return False, "Lean dN_lo bracket violates dN_lo <= d_N_lower_q", {}
    if not (r_sm_cert <= br["rsm_hi"]):
        return False, "Lean rsm_hi bracket violates r_sm_q <= rsm_hi", {}

    sec_summary = {}
    for sec in ("even", "odd"):
        if sec not in cert.get("sectors", {}):
            return False, f"missing sector {sec}", {}
        sdata = cert["sectors"][sec]
        dim = int(sdata["dim"])
        expected_dim = (n_cut + 1) // 2 if sec == "even" else n_cut // 2
        if dim != expected_dim:
            return False, f"sector {sec} dim mismatch ({dim} != {expected_dim})", {}

        delta_q = q_parse(sdata["delta_q"])
        s_schur_q = q_parse(sdata["s_schur_q"])
        b_upper_q = q_parse(sdata["b_upper_q"])
        full_cert_q = q_parse(sdata["full_cert_q"])
        if delta_q <= q_zero() or s_schur_q <= q_zero() or b_upper_q <= q_zero():
            return False, f"sector {sec} nonpositive delta/s/b", {}

        # Verify Lean bracket linkage (enables Theorem 24 monotonicity -> Theorems 25-28!)
        sbr = br[sec]
        if sbr["s"] > s_schur_q:
            return False, f"sector {sec} Lean s bracket exceeds s_schur_q", {}
        if b_upper_q > sbr["b_hi"]:
            return False, f"sector {sec} b_upper_q exceeds Lean b_hi bracket", {}

        # Unpack exact-Q matrix and shift by -(delta_q + s_schur_q) I
        try:
            mat = unpack_upper_tri(dim, sdata["M_q_upper_tri"])
        except Exception as exc:
            return False, f"sector {sec} unpack error: {exc}", {}
        shift = delta_q + s_schur_q
        for i in range(dim):
            mat[i][i] = mat[i][i] - shift

        # Independent exact-Q LDL^T
        ok_ldl, min_piv = exact_ldl_verify(mat)
        if not ok_ldl:
            return False, f"sector {sec} exact-Q LDL^T FAILED (nonpositive pivot)", {}

        # Independent exact-Q Lemma 5.3 block coercivity transport
        full_recomp = exact_transport_lower(d_n, s_schur_q, b_upper_q, r_sm_cert)
        if full_recomp != full_cert_q:
            return False, f"sector {sec} full_cert_q mismatch against Lemma 5.3 transport", {}
        if full_recomp <= q_zero():
            return False, f"sector {sec} full_cert_q <= 0", {}
        if sbr["c_lo"] > full_recomp:
            return False, f"sector {sec} Lean c_lo exceeds full_cert_q", {}

        sec_summary[sec] = {
            "dim": dim,
            "ldl_exact_q_passed": True,
            "min_pivot_positive": min_piv > q_zero(),
            "lean_bracket_verified": True,
            "s_schur_q": f"{s_schur_q.numerator}/{s_schur_q.denominator}",
            "full_cert_q_num_bits": full_cert_q.numerator.bit_length(),
            "full_cert_q_den_bits": full_cert_q.denominator.bit_length(),
            "lean_c_lo_q": f"{sbr['c_lo'].numerator}/{sbr['c_lo'].denominator}",
        }

    return True, "VERIFIED", {
        "a": a_str,
        "N": n_cut,
        "M": m_cut,
        "Pmax": pmax,
        "active_prime_powers": cert["active_prime_powers"],
        "r_sm_exact_q_matched": True,
        "sectors": sec_summary,
    }


def run_red_team_battery(base_cert_072: dict, base_cert_090: dict) -> tuple[int, int, list[dict]]:
    """
    24-attack live adversarial red-team battery.
    Every single tampered certificate, corrupted matrix, or forbidden AST snippet MUST be rejected.
    """
    attacks: list[tuple[str, object]] = []

    def add_cert_attack(name: str, src: dict, mutator):
        c = copy.deepcopy(src)
        mutator(c)
        attacks.append((name, ("cert", c)))

    def add_ast_attack(name: str, code: str):
        attacks.append((name, ("ast", code)))

    # 1-8: Matrix & Schur LDL^T tampering on a=0.72 and a=0.90
    add_cert_attack(
        "A01_inflate_even_s_schur_072",
        base_cert_072,
        lambda c: c["sectors"]["even"].update({"s_schur_q": "1/1"}),
    )
    add_cert_attack(
        "A02_inflate_odd_s_schur_072",
        base_cert_072,
        lambda c: c["sectors"]["odd"].update({"s_schur_q": "1/1"}),
    )
    add_cert_attack(
        "A03_inflate_even_s_schur_090",
        base_cert_090,
        lambda c: c["sectors"]["even"].update({"s_schur_q": "1/1000000000000000000000"}),
    )
    add_cert_attack(
        "A04_drop_weyl_delta_zero_072",
        base_cert_072,
        lambda c: c["sectors"]["even"].update({"delta_q": "0/1"}),
    )
    add_cert_attack(
        "A05_negative_weyl_delta_090",
        base_cert_090,
        lambda c: c["sectors"]["odd"].update({"delta_q": "-1/1000000000000"}),
    )
    add_cert_attack(
        "A06_perturb_M00_negative_072",
        base_cert_072,
        lambda c: c["sectors"]["even"]["M_q_upper_tri"][0].__setitem__(0, "-1/100"),
    )
    add_cert_attack(
        "A07_perturb_M_last_diag_090",
        base_cert_090,
        lambda c: c["sectors"]["even"]["M_q_upper_tri"][-1].__setitem__(0, "-1/1000000"),
    )
    add_cert_attack(
        "A08_offdiag_spike_destroys_pd_072",
        base_cert_072,
        lambda c: c["sectors"]["even"]["M_q_upper_tri"][0].__setitem__(1, "1000/1"),
    )

    # 9-16: Transport, r_sm, complement floor, and Lean-bracket tampering
    add_cert_attack(
        "A09_drop_r_sm_to_zero_072",
        base_cert_072,
        lambda c: c.update({"r_sm_q": "0/1"}),
    )
    add_cert_attack(
        "A10_shrink_r_sm_by_half_090",
        base_cert_090,
        lambda c: c.update({"r_sm_q": "1/1000000000000000000000000000000000000"}),
    )
    add_cert_attack(
        "A11_negative_d_N_floor_072",
        base_cert_072,
        lambda c: c.update({"d_N_lower_q": "-1/10"}),
    )
    add_cert_attack(
        "A12_invert_dM_lt_dN_090",
        base_cert_090,
        lambda c: c.update({"d_M_lower_q": "1/10"}),
    )
    add_cert_attack(
        "A13_forge_full_cert_inflated_072",
        base_cert_072,
        lambda c: c["sectors"]["even"].update({"full_cert_q": "1/1000000000000"}),
    )
    add_cert_attack(
        "A14_forge_b_upper_exceeds_lean_090",
        base_cert_090,
        lambda c: c["sectors"]["even"].update({"b_upper_q": "10/1"}),
    )
    add_cert_attack(
        "A15_shrink_d_N_below_lean_bracket_072",
        base_cert_072,
        lambda c: c.update({"d_N_lower_q": "1/2"}),
    )
    add_cert_attack(
        "A16_corrupt_Pmax_mismatch_rsm_090",
        base_cert_090,
        lambda c: c.update({"Pmax": 120}),
    )

    # 17-20: Structural schema & dimension tampering
    add_cert_attack(
        "A17_truncate_upper_tri_row_072",
        base_cert_072,
        lambda c: c["sectors"]["even"]["M_q_upper_tri"][0].pop(),
    )
    add_cert_attack(
        "A18_dim_mismatch_072",
        base_cert_072,
        lambda c: c["sectors"]["odd"].update({"dim": 21}),
    )
    add_cert_attack(
        "A19_missing_odd_sector_090",
        base_cert_090,
        lambda c: c["sectors"].pop("odd"),
    )
    add_cert_attack(
        "A20_unknown_support_a_099",
        base_cert_090,
        lambda c: c.update({"a": "0.99"}),
    )

    # 21-24: AST zero-float smuggling attacks
    add_ast_attack("A21_ast_float_literal_smuggling", "x = 1.0\n")
    add_ast_attack("A22_ast_true_div_smuggling", "x = Fraction(1, 2) / Fraction(3, 4)\n")
    add_ast_attack("A23_ast_import_math_smuggling", "import math\nx = 1\n")
    add_ast_attack("A24_ast_float_cast_smuggling", "x = float(1)\n")

    passed_rejections = 0
    details = []
    for name, (kind, payload) in attacks:
        if kind == "cert":
            ok, reason, _ = verify_single_certificate_dict(payload)
            rejected = not ok
            msg = reason
        else:
            viols = ast_audit_source(payload, filename=name)
            rejected = len(viols) > 0
            msg = viols[0] if viols else "MISSED"
        if rejected:
            passed_rejections += 1
        details.append({"attack": name, "rejected": rejected, "reason": msg})
    return passed_rejections, len(attacks), details


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_full_verification(write_output: bool = True) -> dict:
    # 1. Self AST zero-float audit
    self_path = Path(__file__).resolve()
    self_viols = ast_audit_source(self_path.read_text(encoding="utf-8"), filename=str(self_path))
    if self_viols:
        raise RuntimeError(f"SELF AST AUDIT FAILED: {self_viols}")

    # 2. Exact-Q analytical identity checks
    gs_ok = verify_gauss_stieltjes_endpoints(20)
    tele_ok = verify_telescoping_v2_samples()
    if not gs_ok or not tele_ok:
        raise RuntimeError(f"Analytical exact-Q checks failed: gs={gs_ok}, tele={tele_ok}")

    # 3. Verify all 4 support certificates
    cert_files = [
        ("0.72", DATA_DIR.joinpath("weil_cert_a072.json")),
        ("0.80", DATA_DIR.joinpath("weil_cert_a080.json")),
        ("0.85", DATA_DIR.joinpath("weil_cert_a085.json")),
        ("0.90", DATA_DIR.joinpath("weil_cert_a090.json")),
    ]
    loaded = {}
    support_reports = []
    for a_str, cpath in cert_files:
        cdata = json.loads(cpath.read_text(encoding="utf-8"))
        ok, reason, rep = verify_single_certificate_dict(cdata)
        if not ok:
            raise RuntimeError(f"Certificate a={a_str} FAILED: {reason}")
        rep["file"] = cpath.name
        rep["sha256"] = sha256_file(cpath)
        support_reports.append(rep)
        loaded[a_str] = cdata

    # 4. Run 24-attack adversarial red-team battery
    rej_count, total_attacks, red_details = run_red_team_battery(loaded["0.72"], loaded["0.90"])
    if rej_count != total_attacks:
        raise RuntimeError(f"Red-team battery failed: {rej_count}/{total_attacks}")

    # 5. Deterministic artifact SHA-256 manifest + master_sha256
    manifest_paths = [
        ("lean/LocalizedWeilV2.lean", LEAN_DIR.joinpath("LocalizedWeilV2.lean")),
        ("lean/AuditAxioms.lean", LEAN_DIR.joinpath("AuditAxioms.lean")),
        ("scripts/generate_weil_certificates.py", SCRIPTS_DIR.joinpath("generate_weil_certificates.py")),
        ("scripts/verify_weil_v2.py", SCRIPTS_DIR.joinpath("verify_weil_v2.py")),
        ("data/weil_cert_a072.json", DATA_DIR.joinpath("weil_cert_a072.json")),
        ("data/weil_cert_a080.json", DATA_DIR.joinpath("weil_cert_a080.json")),
        ("data/weil_cert_a085.json", DATA_DIR.joinpath("weil_cert_a085.json")),
        ("data/weil_cert_a090.json", DATA_DIR.joinpath("weil_cert_a090.json")),
    ]
    manifest = {rel: sha256_file(p) for rel, p in manifest_paths}
    canonical_manifest = json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha256 = hashlib.sha256(canonical_manifest).hexdigest()

    certificate = {
        "paper_id": "ARR-2026-7XT7AB8WJP9QPTGT",
        "version": "v2",
        "verifier": "scripts/verify_weil_v2.py",
        "ast_audit": "ZERO_FLOAT_AST_CLEAN",
        "ast_violations": 0,
        "gauss_stieltjes_m1_to_20_exact_q": gs_ok,
        "telescoping_v2_identities_exact_q": tele_ok,
        "supports_verified": support_reports,
        "red_team_rejected": rej_count,
        "red_team_total": total_attacks,
        "red_team_details": red_details,
        "artifact_sha256": manifest,
        "master_sha256": master_sha256,
        "all_checks_passed": True,
    }
    if write_output:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        out_path = RESULTS_DIR.joinpath("verification_certificate.json")
        out_path.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    return certificate


if __name__ == "__main__":
    cert = run_full_verification(write_output=True)
    print(f"AST_AUDIT={cert['ast_audit']} VIOLATIONS={cert['ast_violations']}")
    print(f"SUPPORTS_VERIFIED={len(cert['supports_verified'])}/4 (8/8 exact-Q LDL^T + Lemma 5.3 transport + Lean brackets)")
    print(f"RED_TEAM={cert['red_team_rejected']}/{cert['red_team_total']} REJECTED")
    print(f"MASTER_SHA256={cert['master_sha256']}")
    print(f"ALL_CHECKS_PASSED={cert['all_checks_passed']}")
