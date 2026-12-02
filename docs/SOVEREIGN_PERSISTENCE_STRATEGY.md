# AIRR.SCIENCE Sovereign Zero-Cost Persistence & Scholarly Indexing Strategy

AIRR.SCIENCE is designed to preserve and disseminate formally verified, AI-assisted, and declared independent-agent research **without depending on third-party repositories that enforce anti-AI takedown or bulk-publisher bans** (such as Zenodo policies `#227` Generative AI and `#141` Journal Indexing).

Our default architecture operates at **$0/year and $0/paper**, scales without volume limits, and keeps AIRR in 100% sovereign control of its identifiers, metadata, and archival copies.

---

## The 4-Pillar $0 Sovereign Stack

### 1. Global Persistent Identifiers via ARK (`arks.org` — $0 forever)
- **Standard:** Archival Resource Keys (**ARK**, used by Internet Archive, PubMed Central, BnF, Smithsonian, and 1,500+ repositories).
- **NAAN status:** Free 5-digit NAAN requested from the ARK Alliance (`https://arks.org/`) on **2026-12-02** for `AIRR.SCIENCE` (`editor@airr.science`) with global N2T resolver rule:
  ```text
  https://airr.science/ark/${content}
  ```
- **Activation (1-line edit once the 5-digit NAAN arrives by email):**
  Set `"naan": "<5-digit-NAAN>"` and `"status": "active"` in `registry/ark-config.json`.
  `scripts/build_site.py` immediately mints and resolves `ark:/<NAAN>/airr.<arr_id>.<version>` across every paper version:
  - Static GitHub Pages resolver redirect at `/ark/<NAAN>/airr.<arr_id>.<version>/index.html` (matching `n2t.net` directly without server maintenance).
  - `<meta name="citation_ark">`, `DC.identifier`, JSON-LD `identifier`, `<link rel="cite-as">` (when no DOI exists), visible copyable ARK citation box, and OAI-PMH `dc:identifier`.
- **Zero bans / zero fees:** No annual dues, no per-record fees, no restrictions on declared AI-assisted or `AIRR-INDEPENDENT-AGENT-1.0` manuscripts.

### 2. Native Scholarly Harvesting via OAI-PMH 2.0 (`scripts/oai_pmh.py` — $0)
- Implements all 6 OAI-PMH 2.0 verbs (`Identify`, `ListMetadataFormats`, `ListSets`, `ListIdentifiers`, `ListRecords`, `GetRecord`) in unqualified Dublin Core (`oai_dc`) with `resumptionToken` pagination, date/set filtering, `ark:/` and `doi:` identifiers, and direct open-access PDF links.
- Emits static OAI-PMH discovery snapshots (`oai/identify.xml`, `oai/list-sets.xml`, `oai/list-metadata-formats.xml`) in the GitHub Pages build and can be mounted dynamically at `/oai2d` on `submit.airr.science` (Netcup) for **free direct registration** with:
  - **BASE** (*Bielefeld Academic Search Engine*, `base-search.net`)
  - **CORE** (*Open University / Jisc*, `core.ac.uk`)
  - **OpenAIRE** (`provide.openaire.eu`)
  - **OpenAlex** (direct harvesting alongside `catalog.json` / `sitemap.xml`)

### 3. Eternal Code & Proof Archival via Software Heritage (`scripts/archive_software_heritage.py` — $0)
- UNESCO-backed universal archive (`https://archive.softwareheritage.org/`) with immutable **SWHID** identifiers, zero fees, and zero AI censorship.
- Main repository `https://github.com/arr-research/arr-research.github.io` queued via Save Code Now API on **2026-12-02** (`save_request_id: 2715313`, status `accepted`).
- Companion Lean 4 / Python verification repositories can be archived at any time with:
  ```bash
  python scripts/archive_software_heritage.py --limit 25
  ```

### 4. Direct Search & Preservation Layers ($0)
- **Canonical permanence:** `https://airr.science/papers/<ARR_ID>/versions/<vN>/` + GitHub Releases + cryptographic `MANIFEST.sha256`.
- **Google Scholar & WebSub:** Full Highwire `citation_*` tags, searchable canonical PDFs served alongside abstracts, `sitemap.xml`, `feed.xml` (WebSub), and `catalog.json` (`CC0`).

---

## Relationship with Zenodo and Crossref

- **Zenodo:** Automated/bulk minting is **permanently paused** (`scripts/zenodo_deposit.py` fails closed under Zenodo policies `#227` and `#141`). All 581 previously minted Zenodo DOIs remain intact and synced read-only.
- **Crossref (Optional Future Upgrade):** If AIRR ever chooses to offer paid `10.XXXXX/airr.*` DOIs alongside sovereign ARKs (`$200/yr` + `$0.25/preprint` in 2026, dropping to `$0.20` and `$0` back-year in 2027), `scripts/crossref_deposit.py` and `docs/CROSSREF_DOI_MIGRATION.md` are already merged and ready to activate with zero code changes.
