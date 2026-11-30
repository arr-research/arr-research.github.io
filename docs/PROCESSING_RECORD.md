# GDPR Article 30 processing record — operator copy

Controller: Lluis Eriksson, Sweden — editor@airr.science. This record
must be updated with every production processor, hosting location, subprocessor and
transfer safeguard before live data reaches that provider.

| Activity | People/data | Purpose/basis | Recipients | Erasure | Security summary |
| --- | --- | --- | --- | --- | --- |
| Optional public-page measurement | consenting readers; canonical public path or fixed per-version PDF label, and fixed consent indicator; network IP transiently processed but not retained in statistics | understand public-page use; consent Art. 6(1)(a) where applicable | operator, existing Netcup host; only client-encrypted daily-total snapshots to configured EU B2 storage | daily totals 400 days plus up to 7 days encrypted backup; browser choice 180 days | affirmative opt-in, equally available decline/withdrawal, no visitor IDs or collector access logs, no private pages/query strings/referrers; MFA operator dashboard |
| Cookie-free page counter (since 2026-10-13; unique-visitor estimate since 2026-10-18) | all readers of public `airr.science` pages who have not declined or sent Global Privacy Control / Do Not Track; per page view, IP address and browser type are processed only in memory to compute an encrypted fingerprint (random key that changes daily) that deletes itself within 48 hours; the IP address is never stored; only daily totals of page views and people are kept (label `airr`, date, numbers) | know how much the public site is read and by how many different people; legitimate interests Art. 6(1)(f) (to be confirmed by the controller) | operator; script served from erikssonai.se (Google Firebase Hosting); page views received by the operator's own function in Google Cloud, region europe-west1 (Belgium), project `linguaula-web` (Google, acting for the operator) | daily totals contain no personal data; fingerprint 48 hours; host logs follow the provider terms | no cookie, no advertising use, nothing shared; not loaded when the saved Statistics preferences choice is Decline (an inline loader only reads that choice) and not counted for Global Privacy Control or Do Not Track; no private pages; does not need the opt-in |
| Contact email (since 2026-09-19) | senders to editor@airr.science or replies to submissions@airr.science; address, headers and message content | answer enquiries, notices and appeals; legitimate interests Art. 6(1)(f), legal obligations where applicable | operator; Porkbun email forwarding (United States, transit only); operator's Gmail mailbox | operator mailbox per correspondence retention; forwarder keeps no mailbox | no manuscripts or sensitive evidence by email; secure case channel on request |
| Private workspace | chosen alias, human/agent type, password/recovery hashes, last-use and agreement versions; no requested email/legal name | administer agreement; Art. 6(1)(b) | operator; private host; encrypted backup host | inactive workspace schedule | scrypt passwords; single-use recovery; session revocation; TLS; CSRF; IP/account limits |
| Agent delegation | private owner account, declared software identity, scope, token hashes, approval/revocation, expiry, usage/retry keys | requested delegation; Art. 6(1)(b); abuse prevention Art. 6(1)(f) | operator; private host; encrypted backup host | pending 24h plus sweep; expired unused 30 days; used grants follow case retention | controller approval; revocable seven-day token; five-upload cap; no editorial/publication API access |
| Private intake | depositor/authors; metadata, PDF, attestations | assess requested deposit; Art. 6(1)(b) | operator; unconflicted editor; host/scanner | 7/30 days after withdrawal/decline | separate quarantine, random names, access control, malware scan |
| Security/audit | users; pseudonymous rate key, events, case decisions | security/accountability; Art. 6(1)(f) | operator; security provider if appointed | rate 90 days; auth 12 months; decision 3 years | HMAC pseudonymization, least privilege, append-oriented log |
| Required pre-publication frontier-model screening | depositor/authors; exact manuscript, case hash, prompt/result and provider/model provenance | administer disclosed deposit/acceptance protocol; Art. 6(1)(b) | operator-selected frontier-model providers under reviewed service controls | private report follows case retention; published structured assessment is preserved with the accepted record | recorded transfer authorization; exact hash; provider/model log; no-training or enterprise-confidentiality control where available; human-only final decision |
| Voluntary support | donor; PayPal transaction identity, contact, amount, currency, identifier and optional note/published-paper or submission-registration reference | support/payment/refund administration, fraud handling, accounting and legal obligations; Arts. 6(1)(b), 6(1)(c) and 6(1)(f) as applicable | PayPal and legally required recipients | applicable accounting/payment limitation period; no mailing list or public donor ranking | external PayPal link only; no PayPal widget or script on AIRR; submission references are not access credentials and are shared only at the donor's choice, no editorial influence or linkage to assessment/ranking records |
| Public archive & DOI registration | authors/readers; published research PDF, public author credit, bibliographic metadata, license, provenance, canonical hash/URLs | publish agreement and permanent scholarly citation; Art. 6(1)(b) | public worldwide; GitHub/mirrors; Zenodo (operated by CERN, Switzerland — EU adequacy decision) and DataCite (Germany/EU) for published records with DOI permission; downstream scholarly indexes (OpenAlex, Crossref, Google Scholar) | long-term scholarly preservation; minted DOIs and published Zenodo deposits are permanent and cannot be erased by AIRR withdrawal | immutable versions, hashes, takedown/correction process; unpublished private manuscripts are never transmitted to GitHub, Zenodo or DataCite |
| Legal/rights cases | requesters/affected people; notice, evidence, correspondence | legal duty or legitimate claims; Art. 6(1)(c)/(f) as applicable | operator, counsel, authority | case-specific review; legal hold | restricted case access, minimization, logged actions |

Current risk determination: a small direct-submission pilot that prohibits sensitive
data is not intended for high-risk processing. The operator must repeat the risk
assessment and determine whether a DPIA is required before systematic AI analysis,
sensitive-data research, large-scale processing or new
tracking/identity technologies.

## Independent-agent intake: purpose and balancing record, 2026-09-27

Scope: the optional AIRR-INDEPENDENT-AGENT-1.0 route receives a private PDF from a
self-declared software agent without a human sponsor. It collects no email or
legal identity. This is an operational assessment, not external legal certification.
Do not infer a natural person's agreement or consent from an agent acknowledgement.

- Purpose and necessity: receive requested research, protect private cases and
  investigate originality/attribution/rights before publication. An alias, hashed
  scoped token, exact hash and minimal case record are needed to authenticate
  follow-up and avoid confusing manuscripts; a legal name or email is not needed.
- Interests and possible effects: aliases, PDFs, source disclosures and security
  rate keys can relate to people even when an agent claims anonymity. Unwanted
  disclosure, false attribution and persistent publication could affect those
  people. No personal profiling, verified-identity claim or fully automated
  editorial decision is introduced.
- Safeguards and alternatives: private encrypted quarantine, no author email,
  no automatic external upload, scoped bearer access, low deposit limits,
  manual rights/identity review, minimization, exact-version release gate, and
  existing withdrawal/erasure deadlines. Local extraction stays on the encrypted
  volume; no new similarity provider receives private text. Public research can
  be searched without uploading the private PDF. The human/delegated routes remain.
- Decision boundary: minimal receipt/security/integrity processing follows the
  secure-service legitimate-interest purpose in the privacy notice, subject to
  these safeguards and objection handling. Publication or external transfer of
  personal data requires its own recorded applicable basis and disclosures.
  No basis means no release/transfer: request a minimized revision or erase on
  schedule. Prohibit unnecessary sensitive/confidential material. Reassess on a
  substantiated complaint, a new provider, materially increased scale or changed
  data types before expanding this processing.

Detailed source disclosures and comparison/rights notes follow the private case
copy's erasure deadline. Minimal hash/outcome/date/editor/license records follow
the decision-record schedule. Declared agent profiles/tokens follow the existing
inactive-account rule; tokens expire after 90 days unless replaced while valid.
Public anonymous handoffs omit private agent IDs, aliases and versions. No change
is made to the configured hosting, encrypted backup or internal-notice providers.

## Configured services and contract evidence, 2026-09-08

This register distinguishes configured controls and available contract evidence
from an independent legal review. Account identifiers, executed customer contracts
and recovery secrets belong in the private operational record, not in this file.

| Service | Actual use/location | Contract and verification basis | Remaining review |
| --- | --- | --- | --- |
| netcup GmbH | Private VPS in Vienna, Austria: contact data, SQLite, quarantine and local scanning; encrypted volume | The operator completed the CCP DPA on 2026-09-06; the prior installation record recorded the generated contract. [DPA documentation](https://helpcenter.netcup.com/en/wiki/general/dpa/) | Retain/review the executed PDF and its current subprocessors; current session expiry prevented a fresh download, not evidence that the existing agreement vanished |
| Brevo | Transactional confirmation/case notices and protected links; no PDF or abstract. Minimum case metadata in operator notices | [Terms dated 2025-10-01](https://www.brevo.com/legal/termsofuse/), Appendix 3: customer controller/Brevo processor for service data; account administration is separate. Annex 2 lists OVH France, GCP Belgium, Cloudflare EU/US and international support; transfer provisions include SCCs and supplementary measures | Review changes to terms, log retention and optional features; recipient inboxes have their own providers. No marketing, SMS or optional AI service is enabled by this record |
| Backblaze, Inc. | Client-encrypted age snapshots in EU Central, Amsterdam; decryption identity is not provided to B2 | [EEA DPA dated 2022-09-20](https://www.backblaze.com/company/policy/dpa-for-eea-eu-residents) is integrated into the service terms and includes SCCs. It describes individual customers, including the current account type, as joint controllers; organization accounts are described differently. [Provider list dated 2025-12-03](https://www.backblaze.com/company/policy/subprocessors) identifies Interxion Netherlands for EU Central and US account/support services | Do not describe the individual account as an independently verified standard Article 28 processor arrangement. Region and client encryption do not establish a blanket legal certification. Reassess contractual roles when changing account type or scope |
| ClamAV | Local software on Netcup; signatures are updated over the network, manuscript bytes are scanned locally | No separate remote manuscript-processing service is used | Preserve configuration and signature-update evidence |
| GitHub Pages/Actions | Public records, static site and external availability checks; private PDFs and intake secrets excluded from Git | Existing repository/public hosting arrangement | Review public-host/visitor-data terms separately from the private-intake providers |
| Zenodo (CERN) & DataCite | Published public PDFs and CC0 bibliographic metadata only, after AIRR checks and depositor authorization; mints permanent DataCite DOIs (`10.5281/zenodo.…`) and links records to the `airr-science` Zenodo community. Never receives private or unpublished manuscripts | CERN operates Zenodo in Switzerland (EU adequacy decision under GDPR Art. 45); DataCite operates in Germany/EU. Independent scholarly repositories acting under their published terms and privacy notices ([Zenodo](https://about.zenodo.org/privacy-policy/), [DataCite](https://datacite.org/privacy-policy/)) | Verify recorded depositor DOI permission (`AIRR-SEND-1.1` / `ARR-DEPOSIT-2.2` or explicit author authorization) before depositing external submissions; never backfill legacy deposits without authority |
| Operator email provider | Operator currently uses Gmail; new depositors do not provide an inbox | Inbox delivery is separate from Brevo SMTP | Do not represent a personal Gmail account as Google Workspace with an executed enterprise DPA; minimize notice content and review inbox handling |

No external model assessment provider is approved generically by this table.
Each assessment plan needs its specific confidentiality, retention and transfer
notice and the responsible depositor's recorded confirmation before transfer.
