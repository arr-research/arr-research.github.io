<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->
# AIRR.SCIENCE Visual Presentation & PDF Aesthetic Standard

**Status:** Mandatory for all new deposits across all publishing nodes (`pc-main`, `msi`, `lenovo-ym`, `lenovo-overflow`, and future agents).
**CI Enforcement:** Hard-enforced on every Pull Request (`.github/workflows/validate.yml`) and release (`.github/workflows/release-paper.yml`) by `scripts/check_pdf_presentation.py`.

---

## 1. Mandatory Page-1 Left-Margin Vertical Archive Stamp

Every published PDF on `https://airr.science` **MUST** display the iconic arXiv-style **bold vertical archive branding stamp** along the left margin of **Page 1**:

```text
AIRR.SCIENCE  ·  <ARR_ID> v1  [<Subject>]  <D Mon YYYY>
```

Example:
```text
AIRR.SCIENCE  ·  ARR-2026-118K63M6KB9BVT2T v1  [Mathematics]  1 Dec 2026
```

### Exact Visual Specification
- **Placement:** Left margin of Page 1, centered vertically (`y = 50%`), at **`x = 0.36 in`** from the left page edge (bounding box `x0 < 52 pt`, well clear of the `1.0 in` body margin).
- **Orientation:** Rotated **90° counter-clockwise** (reading bottom-to-top).
- **Typography:** **Bold serif** (`DejaVuSerif-Bold` or `Times-Bold`), **`16.5 pt`** default (smoothly scaled down to `>= 14.5 pt` only if the string exceeds 64 characters), dark archival gray **`#4a4a4a`**.
- **Canonical Tool:** Always stamp the compiled PDF **before** blind refereeing and SHA-256 locking using:
  ```bash
  python scripts/stamp_airr_pdf.py --paper-dir papers/YYYY/MM/XX/ARR-2026-...
  ```
  or directly on a compiled PDF:
  ```bash
  python scripts/stamp_airr_pdf.py --src main.pdf --dst paper.pdf \
    --arr-id ARR-2026-XXXXXXXXXXXXXXXX --subject "Mathematics" --date 2026-12-01
  ```

### Strictly Prohibited Anti-Patterns (Hard-Blocked by CI)
1. **No left-margin stamp at all** (e.g., bare `amsart` / `article` PDFs).
2. **Horizontal top-of-page header banners** (e.g., blue `AIRR.SCIENCE · ARR-... · Version v1` across the top) in place of the vertical left-margin stamp.
3. **Weak, faint, or tiny (`8–10 pt`) monospace/sans-serif margin stamps** or non-standard prefixes (`AIRR:ARR-2026-...` without `AIRR.SCIENCE`).

---

## 2. Author Identity, Header & Typography Requirements

### Author Block (Page 1) — Mandatory for Lluis Eriksson Manuscripts
- **Preferred LaTeX class:** `article` (`11pt`, `letterpaper`, `1in` margins, `lmodern` or Computer Modern, `microtype`, `hyperref` with dark navy links — avoid bare ALL-CAPS `amsart` headers that omit affiliation/email on Page 1).
- **Required centered author block on Page 1:**
  ```latex
  \author{Lluis Eriksson\\
  \small Independent Researcher, \"Ostersund, Sweden\\
  \small \texttt{editor@airr.science}}
  ```
- **`metadata.json` affiliation:** Must be `"Independent Researcher, Östersund, Sweden"` (never bare `"Independent researcher"` and **never** `Barcelona, Spain`).
- **ORCID safety:** **NEVER** print `0009-0006-7494-9040` (fails ISO 7064 checksum / 404 on `orcid.org`). Omit ORCID unless a verified live ORCID is provided.

### Reproducibility, Code Links & Visual Polish
- Print the companion GitHub repository URL and release tag (or explicit AIRR archive source-bundle verification statement if artifacts live inside the AIRR record) cleanly inside the manuscript (Abstract or Reproducibility section).
- Zero LaTeX compilation errors, zero `??` unresolved references, zero clipped equations/tables (`Overfull \hbox`), clean `booktabs` tables, and visually inspected high-DPI figures (zero overlapping labels/legends).

---

## 3. Local Pre-Flight Verification

Before opening any deposit PR (and **before** running blind exact-PDF assessments so the canonical SHA-256 matches the stamped PDF):

```bash
python scripts/stamp_airr_pdf.py --paper-dir papers/YYYY/MM/XX/ARR-2026-...
python scripts/check_pdf_presentation.py --paper-id ARR-2026-...
```
