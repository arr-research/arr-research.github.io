# AIRR frontier-model assessment policy — ARR-ASSESS-1.0

**Founder-authored rule updated: 2026-09-09 — AIRR-FOUNDER-1.0.**

**Review eligibility and rating revision: 2026-12-05 — AIRR-RATING-1.4** (superseding AIRR-RATING-1.0 / 1.1 / 1.2 / 1.3; monotonic ranking, multi-review consensus without minor-revision or single-conservative-reviewer vetoes, and automatic graduation of reworked historical imports).
This revision takes effect when this commit is released. The
assessment response format remains ARR-ASSESS-1.0. The aggregation method has its
own version so that original reports do not need to be rewritten.

**Effective:** 2026-08-30  
**Operator:** Lluis Eriksson  
**Public registry:** `registry/model-assessments.json`

## Purpose and boundary

AIRR's defining function is hostile audit by the strongest available frontier
models. They are instructed to attack, rather than merely summarize, each exact
artifact: seek counterexamples, hidden assumptions, proof gaps, unsupported novelty
and reproducibility failures. A paper that survives the gate has passed a materially
harder, more transparent filter than unreviewed repository upload. A model report is
still evidence about one model's inspection, not peer review, a proof certificate,
a priority ruling, an endorsement, or a substitute for qualified human and formal
verification.

For each new admission, the operator declares a version-locked frontier-model audit
set suited to the available services, quota and subject. AIRR promises no fixed
provider, model or reasoning tier. Founder-authored admission requires two distinct
identified models. Every valid result obtained in the
declared round is retained. An unresolved material objection blocks acceptance: the
editor must request a corrected version or decline the submission. The human editor
decides whether an objection is material and records that decision.
For already published work, a later material objection triggers the correction,
withdrawal or documented-no-change procedure; it is never silently deleted.

Legacy AIRR records explicitly labelled `not_assessed` remain so until a real,
version-locked report is imported. AIRR never backfills a score from memory, a title,
or an assessment of a different version.

## Administrator workflow

**Owner instruction, 7 November 2026: numerical stars before publication.**
Every newly added public manuscript version, including a Working paper,
must carry at least one genuine exact-PDF numerical assessment with the
overall star rating and all five criterion ratings. The PR validation gate
checks added version metadata against the bound, validated original model
response. A qualitative-only report or a score for an ancestor cannot
satisfy this requirement. Existing historical records remain transparent;
this prospective gate never backfills missing scores. A low score or an
adverse recommendation is retained, not repeatedly sampled for improvement.
An unknown model configuration retains its factual label and neutral
weight; it does not establish an identified-model admission quorum.
Publication as a Working paper and editorial admission remain distinct.

1. Generate the locked prompt with
   `python scripts/prepare_model_assessment.py ARR-ID --version vN`.
2. Before the round, select the frontier service or services available and suitable
   for the case. In each fresh conversation, attach the canonical PDF and paste the
   generated prompt with `--prior-involvement` set to the factual declaration
   for that model. Verify and record fresh-context controls before supplying the
   paper. The selection may remain private while the round is running,
   but every published result must disclose the exact provider and public model
   identifier.
3. Copy the model's single JSON response. Validate it without publication using
   `python scripts/record_model_assessment.py --clipboard`.
4. Inspect the response, resolve obvious transcription or identifier errors by
   obtaining a new model response, and adjudicate every material objection. Never
   edit a model's scientific conclusion while presenting it as the original result.
5. Append the exact structured result with
   `python scripts/record_model_assessment.py --clipboard --review-context context.json --runtime-provenance runtime.json --publish`, review the Git
   diff, run the repository tests and publish through the protected release flow.

The separate context JSON follows `review_context` in the public assessment schema;
its digest refers to retained operator evidence, not an assertion by the reviewer.
The public response hash detects accidental duplicate imports. AIRR does not request
or publish private chain-of-thought. Concise findings and their evidence are enough.
The separate runtime JSON follows `runtime_provenance` in the schema. Omit either
operator file when the corresponding evidence is unavailable; never fill it with
an inferred model configuration or invented isolation controls.

### Runtime identity corrections

The model-authored JSON and its response hash remain immutable. When independently
verifiable platform runtime metadata or a contemporaneous operator/author UI record
establishes that the response self-reported the wrong model identifier, AIRR appends
a separate `runtime_provenance` object. It records the effective provider, exact
model identifier, reasoning-effort tier, evidentiary basis, and evidence SHA-256.
The public heading uses this independently evidenced runtime identity; the original
self-report remains preserved beneath the unchanged response hash. Reasoning effort
is published only when directly evidenced and is never inferred from response style.

### Preserved public intake reports

An already-public ARR-INTAKE-ASSESS-1.1 report may be projected into the assessment
registry with `scripts/import_public_intake_assessment.py`. The importer requires
this public version's screening file and exactly matching PDF. It retains the
native protocol, assessment date, score, findings and participation declaration;
`intake_source` binds the unchanged source path, raw file digest and submission ID.
The structured response hash is calculated from the original intake response,
not a fabricated ARR-ASSESS response. Validation checks both the raw bytes and a
lossless reconstruction against the public file. No new review, runtime identity,
context isolation or editorial decision is asserted by the import.

### Historical reports without a compatible response format

An original historical verdict may lack a protocol identifier, exact review time,
or fields required by the current response schema. Do not invent those fields or
ask for a repeated review merely to populate them. Preserve the original verdict,
full report and sealed receipt as public exact-PDF evidence. The separate
`registry/preserved-model-reviews.json` records their public paths and byte hashes;
validation checks the matching version, PDF and receipt bindings.

These reports appear in the matching paper's review-context section, outside the
current aggregate and ranking. The display retains the original date precision,
native scientific-importance score, separately labelled technical-quality score,
comments, objections and provenance limits. Publishing historical evidence is not
a new assessment, a new score, a conversion into ARR-ASSESS-1.0, or an editorial
decision. It cannot satisfy the modern assessment requirement for admission.

Bounded correction follow-ups retain their narrower scope. An explicitly
reconfirmed score for a changed PDF is displayed as such, together with its
reliance on the earlier audit; it is not a new full or independent review. A
follow-up that issues no score retains empty scores and cannot borrow a
predecessor's grade. These formats additionally require the original artifact
manifest, its receipt digest, and the manifest's bindings to the unchanged report
and verdict. A seal timestamp is not substituted for a missing review date.

## Prior participation, separate review context and aggregation

Current public `accepted` and `corrected` versions must have at least one genuine,
valid exact-version PDF assessment from which a score can be calculated. Record
validation and the site build enforce this coverage requirement. A report for a
private candidate or predecessor cannot satisfy it. The rule does not generate
missing grades, remove adverse findings, waive the applicable review quorum, or
make an editorial decision. Historical predecessor pages and Working papers
published before the prospective 7 November2026 gate may remain unrated.
Bind an already-public intake source explicitly to each authorized
version using the lossless import procedure above.

Each report identifies whether that model was involved in producing the manuscript.
Prior participation does not disqualify a model from reviewing, recommending
acceptance or contributing its score. This supersedes the former exclusion of
involved models from the headline aggregate. Participation has no numerical penalty.
The declaration is preserved: a new conversation does not change an involved model
into a model that was not involved.

New review rounds use fresh conversations, without inherited manuscript-development
history, saved memory, access to the author's development workspace, or the other
reviewers' reports. Supply the locked manuscript, the standard rubric, relevant
public sources and a factual declaration of prior model involvement. Do not supply
earlier scores, desired acceptance outcomes or the author's rebuttals to earlier
reviewers. Select the round before it starts. Three or four distinct suitable models
are a useful target when available; founder-authored admission still requires at
least two. Separate effort settings or new threads of one model do not create
additional model identities.

The operator records the verified controls separately in `review_context` and
retains the underlying evidence. A `fresh_blind` record requires all three controls:
history isolation (including workspace access), disabled memory, and withheld
other reports. A model cannot write this operator-controlled object itself.
Unverified controls must not be marked true. If a service does not expose a control,
record that limitation and instruct the reviewer not to use the unavailable context;
an instruction is not technical verification. Reports with incomplete context evidence,
including legacy reports, remain usable as explicitly limited evidence. Missing
context metadata is shown as unknown, not retrospectively certified. A documented
review with verified controls is required for the stronger evidence description.
Statistical independence is not implied
by separate conversations, different product names or different providers.

AIRR publishes a bounded capability-weighted mean, score range and model count.
Only the latest report for each provider and base model contributes numerically,
across all its effort settings. Earlier reports and objections remain visible;
an unresolved adverse report still requires an editorial disposition. Conflicting
reports at the same time are an error requiring investigation, not a best-score
selection. Different papers, versions and PDF hashes are never pooled.

### Provisional capability weighting and evidence description

For a mathematical paper with an exact evidenced runtime model and effort match in
the pinned Epoch AI FrontierMath Tier 4 v2 snapshot, let `p` be benchmark accuracy
and `SE` its reported standard error, both as proportions. Define:

```
q = max(0, p - SE)
w = 1 + 2*q                         # 1 <= w <= 3
paper_score = sum(w * original_score) / sum(w)
```

The subtraction of one standard error and the coefficient 2 are provisional AIRR
policy choices. They are not fitted estimates of referee reliability. The benchmark
measures solving difficult mathematics, not reviewing papers, novelty judgment or
truth. Unknown configurations receive neutral weight 1, without inventing a zero
benchmark score or borrowing another model's effort tier. Mathematical scope is the curated Mathematics subject hierarchy plus explicit
Mathematical Physics; other subjects receive no adjustment. Keywords do not
activate it. A single report keeps its original
score; with several models, the stronger measured configuration has more influence
when they disagree. Raw reports are never numerically altered.

Under **AIRR-RATING-1.3**, five deterministic anti-inflation and extraordinary-claim
corroboration formulas protect the aggregate and public tier display against
uncorroborated sky-high scores without mutating raw reports:

1. **Lightweight-model gate:** Lightweight tiers (`carbon`, `flash-lite`, `haiku`,
   `nano`, `mini`, `instant`) carry base weight `0.25`, and are excluded (`w = 0`)
   once at least two frontier models exist or when a lightweight score exceeds a
   lone frontier model by strictly more than `2.00` points.
2. **Internal criterion-coherence guard:** Among multi-model sets, a report claiming
   `millennium_score >= 7.50` while assigning `<= 3` stars to `correctness_confidence`,
   `significance`, or `novelty` — or recommending non-acceptance — is down-weighted
   (`x0.25`) or excluded (`w = 0` for `major_revision`/`reject` or core criterion `<= 2`).
3. **Asymmetric upward-outlier damping and exclusion (`n >= 3`):** Against the active
   median `m`, any score exceeding `m + 2.50` is excluded (`w = 0`, preserving at least
   two active models), and any high score (`>= 6.50`) with `1.50 < score - m <= 2.50`
   is quadratically damped by `w / (1 + ((spread - 1.50) / 0.50)^2)`.
4. **Pairwise asymmetric high-score rejection (`n = 2`):** An uncorroborated high score
   (`>= 6.50`) contradicting a frontier peer by `gap >= 3.00` is discarded (`w = 0`);
   for `2.00 < gap < 3.00` its weight is linearly damped by `(3.00 - gap)`. Against a
   lightweight peer with `gap >= 2.50`, its weight is damped by
   `1 / (1 + ((gap - 2.00) / 0.75)^2)`.
5. **Extraordinary-claim corroboration gates (`7★–10★`):** Displaying 7★ or higher
   requires cross-provider frontier corroboration (`active_provider_count >= 2`), zero
   blocking reports, coherent core criteria (`>= 4★` on correctness, significance and
   novelty), and tier-specific floors (`7★`: `n_frontier >= 2`, `min >= 6.00`,
   `spread <= 2.00`; `8★`: `n_frontier >= 2`, `min >= 7.00`, `spread <= 1.50`; `9★`:
   `n_frontier >= 2`, `min >= 8.00`, `spread <= 1.50`; `10★`: `n_frontier >= 3`,
   `min >= 9.00`, `spread <= 1.00`). Failing any gate caps the displayed stars to the
   highest corroborated tier (at most `6★` for single-provider records) and ranks
   capped entries below corroborated higher tiers.

The initial snapshot was retrieved on 12 September 2026 from [Epoch AI's native
benchmark data](https://epoch.ai/data/benchmark_data.zip), under CC-BY-4.0. Its CSV,
normalized values, source links, retrieval time and hashes are preserved in
`registry/benchmarks/`. [Epoch AI's methodology](https://epoch.ai/benchmarks/about)
describes its error bars as one standard error. For example, Astra High's 0.976
accuracy and 0.024 standard error produce weight 2.904. Sol High has no exact row
in this snapshot and receives weight 1; Sol Max's result is not substituted.
Two hypothetical scores of 6 (Astra High) and 8 (Sol High) therefore yield 6.51.

Each score has a qualitative evidence description. It remains **Limited** if there
is only one distinct model or provider, unverified fresh context, incomplete
benchmark matching, disagreement exceeding one point, or an adverse report needing
disposition. Otherwise it may say **Broader model support**. These labels describe
the observed evidence, not a calibrated confidence interval or probability of
correctness. Models alone do not establish high confidence. Strengthening the
claim requires independent expert review, formal verification where applicable,
reproduction and subsequent scrutiny. The public machine-readable record explicitly
leaves `confidence_probability` null.

Benchmark snapshots are pinned, not fetched during a site build. A future benchmark
or formula revision requires a new identified snapshot and an explicit policy
change; preserve the old rating snapshot before release. A newly leading model does
not automatically depreciate old scores. New scientific reports are dated
reassessments of the same exact artifact, or separate assessments of a new version.
Before offering numerical correctness probabilities, validate the method against
held-out papers with known errors and independently adjudicated results, including
false acceptance rates, shared errors and calibration by subject.

The operator may select which frontier services to consult, but cannot conceal the
identity of a published model report. Model identity, assessment time, exact paper
version and artifact hash are part of the public provenance.

Model selection may remain private until the batch is complete to reduce strategic
prompting, but the batch rule must be fixed before the first run. Every valid result
obtained in that batch is recorded, including low scores, rejection recommendations
and disagreements. The operator may not repeatedly sample and publish only the most
favourable response. Invalid JSON may be rerun solely to obtain schema-conforming
output; the invalid-response hash and rerun reason remain in the private audit log.
Later reassessment is a new dated batch, not a silent replacement. Donations,
authorship, personal relationships and an editor's preferred result cannot affect
model selection or report visibility.

### Founder-authored admission and prior model involvement

Founder-authored admission requires documented review by two identified models.
Reports from models involved in preparation may support that admission decision
when their involvement is accurately declared. Their scores also enter the
aggregate under the review-context policy above. This does not relabel them as
`not_involved_in_manuscript` or establish statistical independence. A fresh reviewing
conversation is a distinct evaluation context, not a different model. Draft
generation alone is not a review report.
The version-locking, actual-response provenance, retention and material-objection
rules above continue to apply. The human decision follows GOVERNANCE.md.

## The 0.00–10.00 Millennium scale

This is a high-ceiling research scale, not a school grade and not a probability of
correctness. The public whole-star display is the nearest integer, with a minimum of
one star for a completed assessment.

| Stars | Public label | Interpretation |
|---:|---|---|
| 1 | Critical concerns | Main claims require fundamental re-examination. |
| 2 | Substantial revision needed | There is research value, but major issues remain. |
| 3 | Acceptable | Substantive, inspectable work at the AIRR publication floor. |
| 4 | Strong | A clear and technically serious contribution. |
| 5 | Very good | A notably good paper; this is not a mediocre or failing grade. |
| 6 | Excellent | Deep, convincing work with broad technical strength. |
| 7 | Exceptional | Unusually strong and consequential research. |
| 8 | Potentially field-shaping | A result that may materially redirect a field. |
| 9 | Potentially historic | A result that may become a landmark after verification. |
| 10 | Millennium-resolution benchmark | Reserved for an unconditional solution of a recognized Millennium Prize Problem surviving extraordinary independent verification. |

A single model may use 10.00 only as the top anchor defined above. Its output cannot
by itself establish that the benchmark has been met. AIRR must display the underlying
reports and any human or formal verification rather than turning the number into a
truth claim.

## Five criterion ratings

Models separately assign one to five stars, each with a concise basis, for:

- correctness confidence;
- rigor and completeness;
- novelty relative to sources actually checked;
- significance if the claims hold; and
- reproducibility or independent inspectability.

These criterion stars diagnose a paper; they are not silently averaged into the
overall score. “Not checked” must be stated in the basis and cannot be presented as
positive evidence.

## Editorial highlights and rankings

The scientific ranking contains only exact-version papers with at least one eligible
published assessment. It orders papers by weighted score, then distinct model count, then
title. Unrated papers remain in the catalogue as `Not yet rated`; zero is never
substituted for missing evidence.

Every current catalogue paper appears in assessment coverage, including accepted,
corrected and historical records. An editorial acceptance does not invent a modern
score. Private candidate preassessments cannot be attached to their public
predecessors. Missing reports are queued for real exact-version assessment.

An editorial highlight is a separate, signed human note explaining why a leading
paper matters, its concrete strengths and its caveats. It cannot alter model reports
or buy ranking position. Corrections and later model assessments remain visible so
future systems can compare how evaluations changed over time.

## Error and appeal procedure

Authors may challenge a report by identifying the exact assessment, claim and
evidence. The original model output remains preserved. AIRR may append an author
response, a new independent assessment, or an editorial adjudication; substantive
changes to the paper require a new version. The editor cannot characterize a
model-detected issue as resolved without a public, concise basis.

## Review input clarifications

An operator preparation error must not be attributed to a manuscript. A missing
file in a curated review packet does not prove that the file is absent from the
public source. Preserve the original report, identify the exact affected PDF and
report IDs, and record the available source paths and SHA-256 hashes. Restore the
scientific inputs and obtain genuine new assessments when the omission could
affect a score or finding.

The assessment registry may include `operator_notices` separately from its native
`assessments`. Notices are displayed only on the matching version and PDF. Their
references and public source bytes are validated; they never edit native model
fields, change score weights or issue editorial decisions. Later reports remain
separate dated evidence, and older objections are not silently discarded.

Packet curation should remove prior recommendations and scores while retaining
scientific certificates, datasets and executable verification programs, including
programs whose filenames contain "review". Preserve actual public source paths.
When a canonical PDF is also a replay input, include the same verified published
bytes at that genuine source location; never substitute another PDF or create an
unverified path to force a check to succeed. Check both included-file integrity
and the scope of omitted scientific dependencies before dispatch.

### Qualitative exact-PDF narrative notes

Narrative evidence format1.1 permits `score:null` when the actual model assigned no numerical grade. The public page states that explicitly and retains the complete original report, exact PDF/version binding, source hashes, identity limits and context. Numeric format1.0 reports retain their original scores and display. A missing grade is neither zero nor an inferred rubric. Neither format contributes to the modern weighted aggregate or substitutes for the identified-model admission quorum, editorial decision or human peer review. All original objections remain visible.
