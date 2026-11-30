# Private intake production runbook

## Model participation — AIRR-RATING-1.0, 2026-09-12

Disclosed prior model participation does not disqualify an assessment, whether or
not the paper is founder-authored. The template defaults to `unknown`; the operator
must supply the factual declaration. Start a new review conversation, withhold
development history and other reports, and record only the context controls actually
verified. A model may recommend acceptance and contribute its score. Human editor
conflicts, exact-hash authorization, material-objection adjudication, founder-model
quorum and public-release controls remain separate. This receiver behavior requires
deployment of the policy revision; a public Pages update does not deploy Netcup.

## Score coverage when an authorized version becomes public

Record validation and the site build reject any current `accepted` or `corrected`
version without a genuine, valid exact-version PDF assessment and calculable score.
This is a coverage requirement; it neither creates a report nor decides acceptance.
Working papers and preserved predecessor versions can still show `Not yet rated`.

Include its genuine, exact-PDF reports in the public assessment registry as part
of preparing that authorized release. An editorial `accepted` label alone cannot
supply a score. For an already-public intake report, use:

```text
python scripts/import_public_intake_assessment.py PAPER_ID path/to/version/screening/report.json --version vN --publish
```

Import every report from the round, including adverse findings. Inspect existing
`intake_source` entries first so the same source is not submitted twice. The
importer validates the unchanged native source and reviewed PDF; it does not
authorize disclosure of a private report. A revised PDF needs its own assessment.
Even when an admission version retains the exact PDF, bind the public report to
that specific version explicitly instead of attaching a predecessor's registry
entry to it. Preserve the original report and assessment date.

Before release, build the catalogue and check the version in
`_site/registry/rating-snapshot.json` and its paper page. Confirm that its weighted
score has real underlying reports, all objections remain visible, and model
configuration or context controls have not been inferred. Benchmark updates use
the separately versioned procedure in `MODEL_ASSESSMENT_POLICY.md`.

## Founder-authored review — AIRR-FOUNDER-1.0, 2026-09-09

The configured operator can explicitly declare founder authorship on a clean,
current private case. This records his author-editor role; it does not accept the
paper. Acceptance requires the authorized round to include at least two distinct
provider/model pairs and actual reports from both. Prior participation must remain
accurate, including `involved_in_manuscript` for a model that helped prepare it.
Every blocking report remains visible and blocks acceptance until corrected or
individually adjudicated with inspectable evidence. Other conflicts and appeals
retain independent-editor controls. Publication still requires a separate human
decision, author permission and public release.

Host administrators may record explicit instructions received outside the author
form with `flask --app services.intake.app prepare-founder-round CASE evidence.json`.
This command uses the existing configured operator, without changing accounts,
credentials or MFA. It records external authorization as such, never as a web
signature. It cannot overwrite an existing round. Optional `--request-changes`
requests a new author revision; it cannot accept or publish anything.

The private evidence JSON must contain exactly `submission_id`,
`manuscript_sha256`, `notice`, `author_instruction`, `source_reference`,
`authorization_recorded_at`, `models` and `founder_authorship_basis`. Preserve the
actual instruction and its dated source; do not invent consent. The notice states
the service conditions and settings the author actually authorized, without
inventing no-training or retention guarantees. `models` is an array of distinct
objects with `provider` and `model_id`. The exact case and PDF hash are mandatory.

After an actual model invocation, `flask --app services.intake.app record-assessment
report.json runtime.json` validates the same report schema, current artifact and
authorized providers as the web form. Runtime evidence identifies `provider`,
`model_id`, the original file's `report_sha256`, and `source_reference`; retain
the actual platform invocation/response evidence in private storage. Both original
and canonical response hashes are recorded, with immutable findings. The result
states whether the model gate is ready and always reports `accepted: false`.
Neither command sends email or records a final editorial decision.

Keep these evidence files on the encrypted private volume, never in public Git.

## Explicit founder instructions received outside the web form

For a declared sole-author founder case, including an ordinary deposit, the authenticated host can record an actual
human editorial instruction with `record-external-founder-decision evidence.json`.
This does not simulate a web login or signature. The evidence binds the exact
case/PDF, its active private owner, the configured MFA operator's name, their actual instruction and dated
source, and every recorded report hash. The normal authorized two-model and
objection gates apply. Additional conflicts, appeals, stale evidence, changed
bytes and replacement decisions are rejected. Models cannot supply the human act.

Publication remains a separate instruction and command:
`record-external-founder-publication evidence.json`. It requires the prior human
acceptance, exact file hash, author identity, distribution scope and rights basis.
Historical authors can retain `LicenseRef-Author-Retained` while explicitly
permitting AIRR to distribute the manuscript, assessments and associated sources;
this grants no additional public reuse licence. A Creative Commons licence must
be specifically authorized. Neither command creates a public release, expands an
agent token, changes credentials or replaces an existing permission.

Both commands use the `flask --app services.intake.app` prefix. Their exact
evidence schemas are defined in `services/intake/external_editorial.py`. Original
preassessments remain unchanged; a model's own same-hash intake binding must be
labelled as such and cannot count as another scientific review.

## Local antivirus transport

The default `clamdscan` client streams to the configured local ClamAV daemon.
Passing file descriptors across the application's systemd mount namespace caused
AppArmor to reject an actual upload on 2026-09-08, despite a successful daemon
ping. Do not disable AppArmor or widen manuscript permissions to work around it.
Readiness now scans harmless bytes from the actual quarantine directory under
the application's service identity, with a four-second timeout and cleanup.

On the configured Netcup host, `/tmp` is tmpfs and ClamAV's stream limit is
26,214,400 bytes, matching the 25 MiB upload cap. Preserve local-only daemon
access and memory-backed scanner temporary storage when reprovisioning. A
custom scanner must pass the same actual-file readiness check.

## Planned upgrades and monitoring

Use the current `services/intake/deploy/upgrade.py` with a full pinned commit.
The helper first pauses the monitor timer and lets any running monitor finish.
It then pauses and drains other background jobs before stopping the application.
Executing oneshot jobs can be `activating`, so `is-active` alone is insufficient.
If a job does not finish within the bounded wait, the upgrade aborts before
application downtime and restores the timers.

On completion or rollback, background timers resume before monitoring. If a
worker fails to restart, the monitor is still resumed to report that real fault.
This ordering avoids alerts caused solely by the planned pause; it does not
disable health checks or notification settings. After an upgrade, inspect the
latest `/var/lib/airr-monitor/status.json` and check its timestamp and all results.

## Launch gate

The direct-submission pilot uses the versioned `AIRR-PILOT-1.0` readiness record.
The record identifies the real operator's authorization, its date and source,
and evidence for the checks below. An installation tool may record an explicit
operator instruction; it must not invent a signature or completed review.
Reception is separate from editorial acceptance and public release.

- [x] The operator supplied and authorized the service/postal contact in
  `LEGAL_AND_COMPLAINTS.md` on 2026-09-08. Verify the actual public contact page
  before installing the launch record.
- [ ] Terms, privacy, contact, complaint handling, actual infrastructure recipients,
  contracts, locations and transfer arrangements have a documented review in
  `PROCESSING_RECORD.md`. Record unresolved points and seek qualified advice where
  needed. A blanket requirement to hire counsel is not a technical reception gate,
  and the record must not claim external legal certification.
- [ ] The intake instance directory and backups are encrypted, private and outside
  the public Git checkout; restore and erasure have been tested.
- [ ] HTTPS, HSTS, a 32-byte-or-longer persistent session secret and secure cookies
  are verified; proxy forwarded headers are trusted only from the actual proxy.
- [ ] ClamAV definitions are current and a harmless EICAR test proves detection.
  The service proves fail-closed behavior when the scanner is stopped.
- [ ] Operator TOTP and a recovery procedure are tested. Independent editors require
  TOTP when appointed; their appointment is required before handling another conflicted
  final decision or an appeal, not before receiving an ordinary manuscript.
- [ ] Daily `scan-pending` and `retention-sweep`, monitoring and encrypted backups
  are scheduled; failed jobs alert the operator.
- [ ] The incident procedure covers containment, evidence, risk assessment and the
  conditional 72-hour IMY process. Record the technical exercises actually run;
  do not present an automated rehearsal as the operator's personal participation.
- [ ] The public receiver uses a bot trap plus IP and private-account limits; abuse
  monitoring and an emergency shutdown procedure are tested.
- [ ] The host uses `/readyz` for readiness and refuses traffic while HTTPS origin,
  secure cookies, the scanner or SMTP operator notice is missing.
- [ ] An end-to-end dummy case proves direct upload, operator email notification
  without an attachment, clean/infected paths, manual accept/decline, conflict
  escalation, appeal and deletion.

Independent custody of recovery keys is an ongoing continuity task: record its
actual status and owner. A verified restore does not prove independent custody.
Do not replace an existing unresolved task with a fictional completion date.

Until reception checks are complete, the public site must keep the direct-submit button
disabled. It must not solicit invitations or accept manuscript email attachments.
After recorded authorization and a successful `/readyz`, set the repository variable
`ARR_INTAKE_URL` to the receiver's HTTPS origin and redeploy Pages.

The readiness record does not grant editorial powers. If an independent reviewer
is unavailable, another conflicted acceptance remains provisional and an appeal stays
unresolved. No case may bypass those guards because reception has opened.

## Per-case procedure

### Submission limits

Each account has a rolling 24-hour allowance of 10 submissions, shared by the
web form and all its agents. Each connection has a broader limit of 50 attempts
per channel (form or agent API) over the same period, allowing shared networks.
Existing rate counters survive upgrades. A completed agent retry with the same
idempotency key recovers its receipt without using another submission allowance.
Invalid attempts that reach a rate check can count toward it; limits do not reset
at midnight. PDFs remain limited to 25 MiB and the antivirus check still applies.
These limits do not enlarge any existing agent delegation's five-PDF scope.

### Delegated agents

The [agent API](AGENT_SUBMISSIONS.md) uses this same launch gate. An agent first
requests a delegation without uploading a PDF or sending an email. The responsible
adult signs into an alias workspace, reviews and approves the scope there.
Permission lasts seven days, permits at most five PDFs and can be revoked in
workspace settings even while intake is paused. Global, IP and account limits apply.

The API checks the declared PDF hash and uses idempotency keys to recover receipts
without duplicating cases. A token reads only its own receipts, never a PDF,
editor page, another grant's case, assessment authorization or release controls.
Workspace approval establishes an authenticated action, not verified legal identity.
The responsible person still needs the authority checked during screening.

Test pending/expired/revoked/exhausted grants, link previews, missing CSRF,
cross-grant access, changed-content retries, scanner failure, pending-authorization
erasure and large multipart spooling before opening. Agent labels, purpose and
manuscript metadata are untrusted data. Receipt donation information is not
permission for an agent to pay. Public release must preserve the declared agent
provenance where relevant and authorized.

### Browser form and shared review

1. The responsible adult signs into a private alias workspace, supplies scholarly
   metadata, accepts the versioned terms/privacy notice and uploads one PDF. No
   email, legal name or invitation is required; public author credit is optional.
2. The service enforces CSRF, bot-trap, per-IP and per-account limits before accepting
   the manuscript.
3. The service stores random bytes outside the web root and scans. No editor can
   download until status is `clean`; scan errors stay in quarantine.
   The depositor then sees a browser-session receipt with their assigned `SUB-...`
   registration number, timestamp, fingerprint and downloadable text. It explicitly
   distinguishes pending approval from registration. The optional PayPal reference
   is a non-secret registration number, not a manuscript access credential; it may
   be copied by the donor for support administration only. No donation is required
   and no donation fields enter the editorial data or ranking.
4. After a clean scan, the depositor may separately authorize worldwide release of
   that exact SHA-256 version and choose its manuscript license. The editor can then
   create a public record marked **Working paper — not admitted to the AIRR accepted
   collection**, with a stable AIRR identifier, immutable version URL and citation
   exports. This step is optional and is not acceptance. Agent uploads require the
   responsible person to give this permission in the workspace; an agent token
   cannot give it.
5. Email the operator only the case identifier, title, scanner state and protected
   editor URL. Never attach the PDF or abstract. SMTP failure is audited and alerted.
6. Verify identity/authority, scope, rights, disclosures, conflicts and minimum
   completeness before substantive assessment.
7. Review the exact SHA-256 version. External AI gets nothing until the depositor separately confirms the declared
   provider-specific notice in their private case. The initial screening
   acknowledgment is not transfer authorization.
8. Lluis records accept, decline or changes requested. Founder-authored cases follow
   AIRR-FOUNDER-1.0: two distinct actual model reviews, disclosed prior model
   participation and author-editor role. Other conflicts route acceptance to the
   independent editor. No decision publishes automatically.
9. Notify the depositor and explain the appeal window. A change request creates a
   new Working-paper version without overwriting the earlier one. Admission creates
   a new accepted metadata version, preserving the same canonical PDF hash when the
   manuscript itself did not change.
10. Run and audit retention erasure. Keep the private review copy behind a public
    Working paper while assessment remains active; apply the accepted-copy schedule
    only after accepted release verification.

## Incident procedure

Contain access, preserve proportionate logs, rotate affected credentials, identify
data/people/impact, document the risk decision, notify the processor/controller as
applicable and assess IMY notification. A notifiable personal-data breach is sent
without undue delay and, where feasible, within 72 hours of awareness. Notify
affected people when legally required. Record why notification was or was not made.

## Private alias workspaces

See [PRIVATE_WORKSPACES.md](PRIVATE_WORKSPACES.md) for registration, recovery, no-email correspondence, migration, validation and rollback. Removing contact fields does not change the separate documented reception-readiness gate or prove a legal exemption.

## Private administrator dashboard

The operator signs in at `https://submit.airr.science/login` with the existing
password and authenticator, then lands at `/admin/statistics` (also available at
`/admin`). Bookmark that page for subsequent visits. The editorial queue remains
at `/`; independent editors retain their assigned-case access and cannot read
the operator dashboard or its CSV export.

The Spanish dashboard provides daily charts, custom date ranges within the
400-day traffic retention window, a daily CSV, top public pages and PDF opens,
current account records and submission counts. These are consenting page loads,
not unique people. Missing rows do not establish collection uptime. Today is
partial; comparisons are withheld when the preceding period starts before the
first retained traffic row. Account/submission history reflects records still
present, including revisions and tests. Account aliases are declared identities,
not verified distinct people. Account records are paginated 50 at a time and do
not expose email addresses, password hashes, MFA secrets or recovery material.

GitHub PDF download counts come from the public `metrics.json` snapshot, fetched
on demand and cached in each worker for ten minutes. Its source timestamp remains
visible; a failed refresh shows the dated last copy or an unavailable message,
never an invented zero. It is a cumulative metric, separate from date-filtered
PDF opens, and has no reconstructed daily history. Search Console buttons open
the owner's Google reports; no Google credentials or search statistics are
stored by intake.

The dashboard adds no database migration, tracking category or scheduled job.
All dashboard/export responses retain the existing login/MFA requirement,
operator-only authorization, `no-store`, `noindex` and private-site CSP. Deploy
with the existing pinned-commit upgrade and encrypted rollback procedure;
preserve accounts, MFA, grants, receipts and existing case decisions. Verify the
authenticated panel and CSV, unauthenticated redirect, readiness and worker
resumption before recording completion.

## One agreement at paper-key submission — AIRR-SEND-1.1

New paper-key uploads atomically store the displayed policy snapshot (including
Zenodo/DataCite DOI registration authorization under `AIRR-SEND-1.1`), actor, PDF
hash, license and time in `submission_permissions` and `publication_permissions`.
Draft saves and failed uploads grant nothing. Each revision has its own record.
A later editorial assessment plan is authorized from that immutable record when
all named providers are covered; no author message or extra permission click is
queued. Exact models and actual service safeguards must still be documented.
Providers outside the recorded scope are rejected. No legacy grants (including
DOI deposit permissions on pre-`AIRR-SEND-1.1` uploads) are backfilled.
Decisions, reasons and requests remain available to the saved-key holder without
email. Deploy the receiver before publishing the updated terms on the public site.

### Withdrawal preserves submitted versions

Paper-key holders can request a public withdrawal or stop private review, but
cannot erase a submitted PDF, report, metadata or version history through that
action. A private withdrawal sets no erasure deadline and preserves the submitted
record; a public withdrawal retains the version files, assessments, stable
citation links and any minted DataCite/Zenodo DOI with a withdrawal notice. The
current paper page identifies the latest published version; pending drafts do not
replace it. Ordinary security, legal/privacy remedies and other documented
retention rules remain separate. Unsubmitted drafts may still be deleted. This
replaces the earlier seven-day self-withdrawal erasure language for the paper-key
route.

Clean paper-key submissions, reports and their key access are excluded from routine
private-case erasure and inactive-account removal. Legacy non-key deposits retain
their recorded schedules; security and legal/privacy handling remain separate.

For new paper-key submissions under `AIRR-SEND-1.1`, sending with the agreement
constitutes direct authorization from the author or authorized depositor for
intake, disclosed AI assessment, worldwide publication of the exact PDF and
reports, deposit of the published PDF and bibliographic metadata with Zenodo
(CERN) and DataCite to mint and assign a permanent DOI, and preservation of
versions/citations. Treat the recorded upfront grant as direct authority; do not
request it again for covered operations. For legacy submissions without recorded
DOI permission (`doi_registration_authorized: false` in the release handoff and
editorial API), obtain explicit author confirmation before depositing to Zenodo.
