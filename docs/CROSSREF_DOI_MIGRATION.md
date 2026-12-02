# Crossref Independent DOI Prefix & Preprint Registration Guide

AIRR.SCIENCE is migrating publisher-scale DOI minting from third-party Zenodo deposits to an **independent Crossref DOI prefix (`10.XXXXX/airr.*`)** under the Crossref **Posted Content (`preprint`)** model.

This eliminates third-party repository takedown risk (Zenodo policies `#227` Generative AI and `#141` Journal Indexing / Bulk Submissions) and gives AIRR full control over persistent DOIs for all eligible records (`>= 7.50` / `8★ Potentially field-shaping` and above by default, or the entire original catalogue).

---

## 1. Fee Structure (2026–2027)

- **Annual membership fee (lowest tier, `< $1,000 USD` annual publishing revenue/expenses):** **$200 USD / year**.
- **Preprint / Posted Content registration fee:**
  - **Current-year records (2026):** **$0.25 USD** per DOI (drops to **$0.20 USD** starting **1 January 2027**).
  - **Back-year records:** **$0.15 USD** in 2026, becoming **$0.00 USD (free)** starting **1 January 2027** (any 2026 AIRR paper deposited on or after 1 January 2027 incurs zero per-record fee).

---

## 2. Step-by-Step Onboarding Checklist (Sweden)

### Step 1 — Legal Entity (Crossref accepts organizations only)
Crossref membership must be held by a legal entity (not a private individual):
- **Option A — Swedish non-profit association (*Ideell förening*):** Free to establish with board minutes + bylaws (*stadgar*), then register for an *organisationsnummer* at **Skatteverket** (free, no share capital required). Cleanest fit for a non-commercial open-science archive (`AIRR.SCIENCE`).
- **Option B — Existing Swedish sole proprietorship (*Enskild firma*) or *Aktiebolag (AB)*:** If an existing publishing/research business entity already holds an *organisationsnummer*, it can serve as the parent organization on the Crossref application immediately.
- **Option C — Crossref Sponsor:** An accredited Crossref Sponsoring Organization can sponsor membership if desired, though direct membership at `$200/year` gives direct control over the prefix and credentials.

### Step 2 — Apply for Crossref Membership
1. Submit the membership application at [https://www.crossref.org/membership/](https://www.crossref.org/membership/) in the name of the parent legal entity.
2. Specify:
   - **Content type:** `Posted Content` (`preprint`, `working_paper`, `report`).
   - **Domain:** `https://airr.science` (static HTML landing pages per version, zero login/cookie/JS walls, no fake DOIs).
   - **Editorial & VOR-linking contact:** `editor@airr.science`.
3. Once approved, Crossref assigns:
   - Your permanent DOI prefix (`10.XXXXX`).
   - Deposit credentials (`login_id` / `login_passwd`).
4. Request test-server activation from `support@crossref.org` for `https://test.crossref.org/servlet/deposit`.

### Step 3 — Verify Crossref Preprint Compliance on `airr.science`
AIRR already satisfies Crossref's Posted Content requirements:
- **Unique landing page per version:** `https://airr.science/papers/<ARR_ID>/versions/<vN>/` (never resolving directly to raw PDF).
- **Unique DOI per version:** `10.XXXXX/airr.<arr_id>.<version>` (e.g. `10.XXXXX/airr.arr-2026-3dzwzgwqzv9n681w.v1`), with `<rel:intra_work_relation relationship-type="isVersionOf">` linking subsequent versions.
- **Full DOI display:** `https://doi.org/...` shown prominently with `citation_doi`, `<link rel="cite-as">`, JSON-LD `identifier`, and prefix-aware label (`Official Crossref DOI` for `/airr.` DOIs; `Official DataCite DOI (archived via Zenodo)` preserved for existing `10.5281/zenodo.*` records).
- **VOR matching SLA:** Monitor `editor@airr.science` for Crossref Version-of-Record (VOR) notifications and link any subsequently journal-published VOR within 7 days.

---

## 3. Running `scripts/crossref_deposit.py`

### Offline Dry-Run & XML Inspection (works today, before membership approval)
```bash
python scripts/crossref_deposit.py --min-score 7.5 --dry-run --output-xml crossref_preview.xml
```

### Sandbox Verification (`test.crossref.org`)
```bash
export CROSSREF_PREFIX="10.XXXXX"
export CROSSREF_USER="your-crossref-login"
export CROSSREF_PASS="your-crossref-password"
python scripts/crossref_deposit.py --min-score 7.5 --sandbox --publish
```

### Production Minting (all `>= 7.50` / `8★ Potentially field-shaping+` without a DOI)
```bash
python scripts/crossref_deposit.py --min-score 7.5 --publish --write-doi
```
Then commit the updated `metadata.json` (and `registry/external-dois.json` for hash-pinned records, stored with `"source": "crossref"`) via PR so `airr.science` publishes the new Crossref DOIs live.

### Preserving Existing Zenodo DOIs
Never overwrite or remove existing `10.5281/zenodo.*` DOIs unless a record is explicitly withdrawn/revoked by Zenodo. `select_papers_for_crossref()` skips records that already declare a DOI by default (`--include-existing-doi` is opt-in only).
