# SPDX-License-Identifier: AGPL-3.0-or-later
"""Versioned, provisional capability weighting; never an acceptance decision."""
from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import datetime
from functools import lru_cache
from pathlib import Path

POLICY = "AIRR-RATING-1.3"
SNAPSHOT = Path(__file__).resolve().parents[1] / "registry/benchmarks/epoch-frontiermath-tier4-v2-20260912.json"
LIGHTWEIGHT_MODEL_RE = re.compile(r"(?:^|[-_/\s])(carbon|flash[-_]?lite|haiku|nano|mini|instant)(?:$|[-_/\s0-9])")
LIGHTWEIGHT_MODEL_WEIGHT = 0.25
LIGHTWEIGHT_SINGLE_FRONTIER_SPREAD = 2.0
OUTLIER_SPREAD_THRESHOLD = 2.5
EXTREME_OUTLIER_THRESHOLD = 2.5
MODERATE_UPWARD_SPREAD_THRESHOLD = 1.5
PAIRWISE_DAMP_START = 2.0
PAIRWISE_REJECT_THRESHOLD = 3.0
PAIRWISE_LITE_DAMP_START = 2.5
EXTRAORDINARY_SCORE_FLOOR = 6.5
CRITERION_COHERENCE_SCORE_FLOOR = 7.5
CRITERION_INCOHERENT_WEIGHT_FACTOR = 0.25
OUTLIER_DAMPED_WEIGHT = 0.00

TIER_LABELS = {
    1: "Critical concerns",
    2: "Substantial revision needed",
    3: "Acceptable",
    4: "Strong",
    5: "Very good",
    6: "Excellent",
    7: "Exceptional",
    8: "Potentially field-shaping",
    9: "Potentially historic",
    10: "Millennium-resolution benchmark",
}


@lru_cache(maxsize=1)
def load_benchmark():
    raw = SNAPSHOT.read_bytes()
    data = json.loads(raw)
    if data["benchmark"] != "FrontierMath Tier 4 (v2)" or data["license"] != "CC-BY-4.0":
        raise ValueError("Unexpected benchmark snapshot")
    seen = set()
    for row in data["results"]:
        key = (row["organization"], row["model_version"])
        if key in seen:
            raise ValueError("Ambiguous benchmark configuration")
        seen.add(key)
        for k in ("accuracy", "standard_error"):
            value = row[k]
            if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value) or not 0 <= value <= 1:
                raise ValueError("Benchmark values must be finite proportions")
    return {**data, "snapshot_sha256": hashlib.sha256(raw).hexdigest()}


def identity(report):
    runtime = report.get("runtime_provenance")
    source = runtime or report
    return source["provider"].strip(), source["model_id"].strip()


def provider_family(provider: str) -> str:
    low = provider.strip().lower()
    if low.startswith("google"):
        return "Google"
    if low.startswith("openai"):
        return "OpenAI"
    if low.startswith("anthropic"):
        return "Anthropic"
    return provider.strip()


def is_lightweight_model(model_id: str) -> bool:
    low = model_id.strip().lower()
    return bool(LIGHTWEIGHT_MODEL_RE.search(low))


def weight_for(report, benchmark, applicable=True):
    runtime = report.get("runtime_provenance")
    reason = "No evidenced exact benchmark configuration"
    _, model_id = identity(report)
    if not applicable:
        if is_lightweight_model(model_id):
            return {"weight": LIGHTWEIGHT_MODEL_WEIGHT, "matched": False, "reason": "Lightweight model tier down-weighted under AIRR-RATING-1.1"}
        return {"weight": 1.0, "matched": False, "reason": "Benchmark outside declared mathematical scope"}
    if runtime and re.fullmatch(r"[0-9a-f]{64}", str(runtime.get("evidence_sha256", ""))) and runtime.get("basis") in {"platform_runtime_metadata", "author_verified_ui", "operator_verified_ui"}:
        key = runtime["model_id"] + "_" + runtime["reasoning_effort"]
        hits = [r for r in benchmark["results"] if r["organization"] == runtime["provider"] and r["model_version"] == key]
        if len(hits) > 1:
            raise ValueError("Ambiguous benchmark mapping")
        if hits:
            row = hits[0]
            # One reported standard error is a cautious policy margin, not a paper CI.
            q = max(0.0, row["accuracy"] - row["standard_error"])
            return {"weight": 1.0 + 2.0*q, "matched": True, "reason": "Exact evidenced model and effort",
                    "benchmark_key": key, "accuracy": row["accuracy"], "standard_error": row["standard_error"], "run_id": row["run_id"]}
    if is_lightweight_model(model_id):
        return {"weight": LIGHTWEIGHT_MODEL_WEIGHT, "matched": False, "reason": "Lightweight model tier down-weighted under AIRR-RATING-1.1"}
    return {"weight": 1.0, "matched": False, "reason": reason}


def _median(values: list[float]) -> float:
    s = sorted(values)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 == 1 else 0.5 * (s[mid - 1] + s[mid])


def _core_criterion_min(report) -> int:
    criteria = report.get("criteria") or {}
    stars = [
        int(criteria[k]["stars"])
        for k in ("correctness_confidence", "significance", "novelty")
        if isinstance(criteria.get(k), dict) and "stars" in criteria[k]
    ]
    return min(stars) if stars else 5


def aggregate_ratings(items, *, benchmark=None, applicable=True):
    reports = list(items)
    if not reports:
        return None
    locks = {(r["paper_id"], r["version_id"], r["canonical_sha256"]) for r in reports}
    if len(locks) != 1:
        raise ValueError("Ratings cannot pool paper versions or PDF hashes")
    latest = {}
    for report in reports:
        score = report["millennium_score"]
        if isinstance(score, bool) or not isinstance(score, (float,int)) or not math.isfinite(score) or not 0 <= score <= 10:
            raise ValueError("Invalid rating")
        at = datetime.fromisoformat(report["assessed_at"].replace("Z", "+00:00"))
        if at.utcoffset() is None:
            raise ValueError("Report date needs timezone")
        key = identity(report)  # repeated runs and effort settings of one model get one voice
        previous = latest.get(key)
        if previous and previous[0] == at and (previous[1].get("source_response_sha256") != report.get("source_response_sha256") or previous[1]["millennium_score"] != score):
            raise ValueError("Conflicting simultaneous reports require explicit adjudication")
        if previous is None or at > previous[0]:
            latest[key] = (at, report)
    selected = [r for _,r in sorted(latest.values(), key=lambda x:(x[0],identity(x[1])))]
    benchmark = load_benchmark() if benchmark is None else benchmark
    weighted = [{"assessment_id": r.get("assessment_id"), "model": identity(r), "score": float(r["millennium_score"]),
                 "involvement": r["independence"], **weight_for(r, benchmark, applicable)} for r in selected]
    meta_by_idx = {
        idx: {
            "core_min": _core_criterion_min(r),
            "recommendation": r.get("recommendation", "accept"),
            "has_objections": bool(r.get("unresolved_material_objections")),
        }
        for idx, r in enumerate(selected)
    }

    # AIRR-RATING-1.3 robust anti-inflation and extraordinary-claim formulas:
    # (1) Lightweight-model gate:
    #     - Excluded (w = 0.00) whenever >= 2 non-lightweight frontier models exist.
    #     - Excluded (w = 0.00) when 1 frontier model exists and the lightweight model scores
    #       strictly > 2.00 points above it (uncorroborated lightweight upward inflation).
    frontier_items = [x for x in weighted if not is_lightweight_model(x["model"][1])]
    if len(frontier_items) >= 2:
        for x in weighted:
            if is_lightweight_model(x["model"][1]):
                x["weight"] = 0.0
                x["reason"] = "Lightweight model excluded once >=2 frontier models exist (AIRR-RATING-1.3)"
    elif len(frontier_items) == 1:
        f_score = frontier_items[0]["score"]
        for x in weighted:
            if is_lightweight_model(x["model"][1]) and (x["score"] - f_score) > LIGHTWEIGHT_SINGLE_FRONTIER_SPREAD:
                x["weight"] = 0.0
                x["reason"] = f"Lightweight upward outlier excluded (+{x['score'] - f_score:.2f} above frontier model under AIRR-RATING-1.3)"

    # (2) Internal criterion-coherence guard (for multi-model sets):
    #     A report claiming >= 7.50 while giving <= 3 stars to correctness, significance, or novelty,
    #     or recommending non-acceptance, is internally incoherent and down-weighted when peer reports exist.
    active_idxs = [i for i, x in enumerate(weighted) if x["weight"] > 0]
    if len(active_idxs) >= 2:
        coherent_idxs = [
            i for i in active_idxs
            if not (
                weighted[i]["score"] >= CRITERION_COHERENCE_SCORE_FLOOR
                and (meta_by_idx[i]["core_min"] <= 3 or meta_by_idx[i]["recommendation"] != "accept")
            )
        ]
        if coherent_idxs:
            for i in active_idxs:
                if i not in coherent_idxs:
                    if meta_by_idx[i]["recommendation"] in {"major_revision", "reject"} or meta_by_idx[i]["core_min"] <= 2:
                        weighted[i]["weight"] = OUTLIER_DAMPED_WEIGHT
                        weighted[i]["reason"] = "Internally incoherent high score excluded (criteria/recommendation conflict under AIRR-RATING-1.3)"
                    else:
                        weighted[i]["weight"] *= CRITERION_INCOHERENT_WEIGHT_FACTOR
                        weighted[i]["reason"] = "Internally incoherent high score down-weighted x0.25 (core criterion <=3 or non-accept under AIRR-RATING-1.3)"

    # (3) Asymmetric upward-outlier damping and exclusion among active models (n >= 3):
    #     - Strictly > 2.50 above active median -> excluded (w = 0.00, retaining >= 2 active models).
    #     - Score >= 6.50 and 1.50 < spread <= 2.50 -> smooth quadratic upward damping
    #       w_eff = w / (1 + ((spread - 1.50) / 0.50)^2).
    active = [x for x in weighted if x["weight"] > 0]
    if len(active) >= 3:
        med = _median([x["score"] for x in active])
        for x in sorted(active, key=lambda y: y["score"], reverse=True):
            spread = x["score"] - med
            if spread > EXTREME_OUTLIER_THRESHOLD and sum(1 for y in active if y["weight"] > 0) > 2:
                x["weight"] = OUTLIER_DAMPED_WEIGHT
                x["reason"] = f"Extreme upward outlier excluded (+{spread:.2f} above median {med:.2f} under AIRR-RATING-1.3)"
            elif x["score"] >= EXTRAORDINARY_SCORE_FLOOR and spread > MODERATE_UPWARD_SPREAD_THRESHOLD:
                factor = 1.0 / (1.0 + ((spread - MODERATE_UPWARD_SPREAD_THRESHOLD) / 0.5) ** 2)
                x["weight"] *= factor
                x["reason"] = f"Upward outlier damped x{factor:.2f} (+{spread:.2f} above median {med:.2f} under AIRR-RATING-1.3)"

    # (4) Pairwise asymmetric high-score disagreement rejection (n_active == 2):
    #     An uncorroborated extraordinary score (>= 6.50) contradicted by its sole peer cannot
    #     drag a lower-scored paper into high tiers:
    #     - Against a frontier peer: gap >= 3.00 -> excluded (w = 0.00);
    #       2.00 < gap < 3.00 -> linear ramp w_eff = w * (3.00 - gap).
    #     - Against a lightweight peer: gap >= 2.50 -> smooth damping w_eff = w / (1 + ((gap - 2.00) / 0.75)^2).
    active = [x for x in weighted if x["weight"] > 0]
    if len(active) == 2:
        lo, hi = sorted(active, key=lambda y: y["score"])
        gap = hi["score"] - lo["score"]
        if hi["score"] >= EXTRAORDINARY_SCORE_FLOOR:
            if not is_lightweight_model(lo["model"][1]):
                if gap >= PAIRWISE_REJECT_THRESHOLD:
                    hi["weight"] = OUTLIER_DAMPED_WEIGHT
                    hi["reason"] = f"Uncorroborated high-score outlier excluded (+{gap:.2f} above peer {lo['score']:.2f} under AIRR-RATING-1.3)"
                elif gap > PAIRWISE_DAMP_START:
                    factor = max(0.0, (PAIRWISE_REJECT_THRESHOLD - gap) / (PAIRWISE_REJECT_THRESHOLD - PAIRWISE_DAMP_START))
                    hi["weight"] *= factor
                    hi["reason"] = f"Uncorroborated high-score excess damped x{factor:.2f} (+{gap:.2f} above peer {lo['score']:.2f} under AIRR-RATING-1.3)"
            elif gap >= PAIRWISE_LITE_DAMP_START:
                factor = 1.0 / (1.0 + ((gap - PAIRWISE_DAMP_START) / 0.75) ** 2)
                hi["weight"] *= factor
                hi["reason"] = f"High-score excess damped x{factor:.2f} (+{gap:.2f} above lightweight peer {lo['score']:.2f} under AIRR-RATING-1.3)"

    active_after = [(i, x) for i, x in enumerate(weighted) if x["weight"] > 0]
    total = sum(x["weight"] for _, x in active_after)
    score = sum(x["score"]*x["weight"] for _, x in active_after)/total
    raw_mean = sum(x["score"] for x in weighted)/len(weighted)
    providers = {provider_family(identity(r)[0]) for r in selected}
    active_providers = {provider_family(x["model"][0]) for _, x in active_after}
    active_frontier_count = sum(1 for _, x in active_after if not is_lightweight_model(x["model"][1]))
    active_scores = [x["score"] for _, x in active_after]
    active_min = min(active_scores)
    active_max = max(active_scores)
    active_spread = active_max - active_min
    active_criteria_coherent = all(
        meta_by_idx[i]["core_min"] >= 4 and meta_by_idx[i]["recommendation"] == "accept"
        for i, _ in active_after
    )
    blockers = [r.get("assessment_id") for r in reports if r["recommendation"] != "accept" or r["unresolved_material_objections"]]
    material = [r.get("assessment_id") for r in reports if r["unresolved_material_objections"]]
    reasons = []
    if len(selected)<2: reasons.append("Only one distinct model")
    if len(providers)<2: reasons.append("One provider; shared blind spots possible")
    def isolated(r):
        c=r.get("review_context",{})
        return (c.get("mode")=="fresh_blind" and all(c.get(k) is True for k in ("history_isolated","memory_disabled","other_reports_withheld"))
                and c.get("basis") in {"platform_runtime_metadata","author_verified_ui","operator_verified_ui"}
                and bool(re.fullmatch(r"[0-9a-f]{64}",str(c.get("evidence_sha256","")))))
    if any(not isolated(r) for r in selected):reasons.append("Fresh blinded review context not documented for every model")
    if any(not x["matched"] for x in weighted):reasons.append("Benchmark match incomplete" if applicable else "Mathematical benchmark not applied to this subject")
    span = max(x["score"] for x in weighted)-min(x["score"] for x in weighted)
    if span>1.0:reasons.append("Review scores differ by more than one point")
    if blockers:reasons.append("Adverse reports or unresolved objections require editorial disposition")
    backing = "Limited" if reasons else "Broader model support"
    return {"policy": POLICY,"count":len(selected),"provider_count":len(providers),"cross_provider":len(providers)>=2,
            "active_count":len(active_after),"active_provider_count":len(active_providers),
            "active_frontier_count":active_frontier_count,"active_minimum":active_min,
            "active_maximum":active_max,"active_spread":active_spread,
            "active_criteria_coherent":active_criteria_coherent,
            "preserved_reports":len(reports),"score":score,"unweighted_mean":raw_mean,
            "minimum":min(x["score"] for x in weighted),"maximum":max(x["score"] for x in weighted),
            "weights":weighted,"benchmark_matches":sum(x["matched"] for x in weighted),
            "benchmark_snapshot":benchmark["snapshot_id"],"benchmark_snapshot_sha256":benchmark.get("snapshot_sha256"),
            "evidence_backing":backing,"evidence_reasons":reasons,"confidence_probability":None,
            "confidence_note":"Qualitative evidence description, not a calibrated probability or confidence interval. Model-only evidence never establishes high confidence.",
            "blocking_report_ids":blockers,"material_objection_report_ids":material,"acceptance_determined":False}


def apply_display_tier_gates(result):
    """Apply AIRR-RATING-1.3 extraordinary-claim corroboration gates (7*..10*)."""
    if result is None:
        return None
    stars = result["stars"]
    tier = result["tier"]
    tier_capped = False
    tier_cap_reason = None
    active_providers = result.get("active_provider_count", result.get("provider_count", 1))
    active_frontier = result.get("active_frontier_count", result.get("count", 1))
    active_min = result.get("active_minimum", result.get("minimum", 0.0))
    active_spread = result.get("active_spread", result.get("maximum", 0.0) - result.get("minimum", 0.0))
    coherent = result.get("active_criteria_coherent", True)
    has_blockers = bool(result.get("blocking_report_ids"))

    def corroborated(level: int) -> bool:
        if has_blockers or active_providers < 2 or not coherent:
            return False
        if level == 10:
            return active_frontier >= 3 and active_min >= 9.0 and active_spread <= 1.0
        if level == 9:
            return active_frontier >= 2 and active_min >= 8.0 and active_spread <= 1.5
        if level == 8:
            return active_frontier >= 2 and active_min >= 7.0 and active_spread <= 1.5
        if level == 7:
            return active_frontier >= 2 and active_min >= 6.0 and active_spread <= 2.0
        return True

    if stars >= 7:
        while stars >= 7 and not corroborated(stars):
            stars -= 1
            tier_capped = True
        if tier_capped:
            if active_providers < 2:
                tier_cap_reason = "Unverified high score (single-provider)"
                tier = TIER_LABELS[stars]
            elif has_blockers:
                tier_cap_reason = "Uncorroborated high score (adverse report)"
                tier = tier_cap_reason
            elif not coherent:
                tier_cap_reason = "Uncorroborated high score (criterion mismatch)"
                tier = tier_cap_reason
            elif active_spread > 2.0:
                tier_cap_reason = "Uncorroborated high score (model disagreement)"
                tier = tier_cap_reason
            else:
                tier_cap_reason = "Unconfirmed high score (below tier floor)"
                tier = tier_cap_reason
    return {
        **result,
        "stars": stars,
        "tier": tier,
        "tier_capped": tier_capped,
        "tier_cap_reason": tier_cap_reason,
    }
