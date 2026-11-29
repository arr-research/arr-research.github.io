# SPDX-License-Identifier: AGPL-3.0-or-later
"""Extract readable section outlines and theorem statements from paper sources for HTML discovery.

Pure standard-library parser: turns LaTeX section headings and key theorem/proposition/corollary
environments into clean, Unicode-formatted HTML highlights so search engines and readers can
inspect core mathematical results directly on the landing page rather than only inside PDFs.
"""
from __future__ import annotations

import html
from pathlib import Path
import re

from assessmentlib import assessments_for
from texlib import plain_text


SECTION_RE = re.compile(r"\\section\*?\s*(?:\[[^\]]*\])?\s*\{")
SUBSECTION_RE = re.compile(r"\\subsection\*?\s*(?:\[[^\]]*\])?\s*\{")
ENV_NAMES = (
    "maintheorem",
    "mainthm",
    "theorem",
    "thm",
    "proposition",
    "prop",
    "corollary",
    "cor",
    "conjecture",
    "conj",
    "lemma",
    "lem",
)
ENV_LABEL = {
    "maintheorem": "Main Theorem",
    "mainthm": "Main Theorem",
    "theorem": "Theorem",
    "thm": "Theorem",
    "proposition": "Proposition",
    "prop": "Proposition",
    "corollary": "Corollary",
    "cor": "Corollary",
    "conjecture": "Conjecture",
    "conj": "Conjecture",
    "lemma": "Lemma",
    "lem": "Lemma",
}
ENV_PRIORITY = {
    "maintheorem": 0,
    "mainthm": 0,
    "theorem": 1,
    "thm": 1,
    "proposition": 2,
    "prop": 2,
    "corollary": 3,
    "cor": 3,
    "conjecture": 4,
    "conj": 4,
    "lemma": 5,
    "lem": 5,
}
ENV_BEGIN_RE = re.compile(
    r"\\begin\{(" + "|".join(ENV_NAMES) + r")\*?\}(?:\s*\[([^\]]{1,140})\])?",
    re.S,
)
SKIP_SECTIONS = {
    "references",
    "bibliography",
    "acknowledgments",
    "acknowledgements",
    "acknowledgment",
    "acknowledgement",
    "funding",
    "conflict of interest",
    "competing interests",
}


def _strip_comments(source: str) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", "", source)


def _balanced_braces(source: str, open_index: int) -> tuple[str, int]:
    """Read a balanced {...} group starting at open_index (which must point to '{')."""
    depth = 0
    for idx in range(open_index, len(source)):
        ch = source[idx]
        if ch == "{" and (idx == 0 or source[idx - 1] != "\\"):
            depth += 1
        elif ch == "}" and source[idx - 1] != "\\":
            depth -= 1
            if depth == 0:
                return source[open_index + 1 : idx], idx + 1
    return source[open_index + 1 :], len(source)


def _remove_command_with_arg(text: str, commands: tuple[str, ...]) -> str:
    pattern = re.compile(r"\\(?:" + "|".join(commands) + r")\*?\s*(?:\[[^\]]*\])?\s*\{")
    out: list[str] = []
    pos = 0
    for match in pattern.finditer(text):
        if match.start() < pos:
            continue
        out.append(text[pos : match.start()])
        _, end = _balanced_braces(text, match.end() - 1)
        pos = end
    out.append(text[pos:])
    return "".join(out)


def _unwrap_command_arg(text: str, commands: tuple[str, ...]) -> str:
    pattern = re.compile(r"\\(?:" + "|".join(commands) + r")\s*\{")
    for _ in range(3):
        if not pattern.search(text):
            break
        out: list[str] = []
        pos = 0
        for match in pattern.finditer(text):
            if match.start() < pos:
                continue
            out.append(text[pos : match.start()])
            inner, end = _balanced_braces(text, match.end() - 1)
            out.append(inner)
            pos = end
        out.append(text[pos:])
        text = "".join(out)
    return text


def clean_tex_prose(raw: str, *, limit: int = 620) -> str:
    """Turn a LaTeX theorem/section body into readable plain Unicode text."""
    text = raw
    # Replace display math environments with inline $...$ so texlib.plain_text renders them cleanly.
    text = re.sub(r"\\\[(.+?)\\\]", lambda m: f" ${m.group(1)}$ ", text, flags=re.S)
    text = re.sub(
        r"\\begin\{(?:equation|align|alignat|gather|multline|flalign)\*?\}(.+?)\\end\{(?:equation|align|alignat|gather|multline|flalign)\*?\}",
        lambda m: f" ${m.group(1)}$ ",
        text,
        flags=re.S,
    )
    text = re.sub(r"\\begin\{(?:enumerate|itemize)\}(?:\[[^\]]*\])?", " ", text)
    text = re.sub(r"\\end\{(?:enumerate|itemize)\}", " ", text)
    text = re.sub(r"\\item\s*(?:\[([^\]]+)\])?", lambda m: f" ({m.group(1)}) " if m.group(1) else " · ", text)
    text = _remove_command_with_arg(text, ("label", "index", "cite", "citep", "citet", "nocite", "tag", "phantom", "vphantom", "hphantom"))
    text = _unwrap_command_arg(text, ("emph", "textbf", "textit", "texttt", "textrm", "textsc", "textsf", "underline", "texorpdfstring"))
    text = re.sub(r"\\(?:eqref|cref|Cref|autoref|ref)\{[^}]*\}", "the stated relation", text)
    text = re.sub(r"\\(?:smallskip|medskip|bigskip|noindent|newline|quad|qquad|hfill|break|allowbreak)\b", " ", text)
    text = re.sub(r"\\\\(?:\[[^\]]*\])?", " ", text)
    # Normalize common LaTeX diacritics and long arrows before plain_text
    for latex_seq, unicode_char in (
        (r'\"o', "ö"), (r'\"{o}', "ö"), (r'\"O', "Ö"), (r'\"{O}', "Ö"),
        (r'\"a', "ä"), (r'\"{a}', "ä"), (r'\"A', "Ä"), (r'\"{A}', "Ä"),
        (r'\"u', "ü"), (r'\"{u}', "ü"), (r'\"U', "Ü"), (r'\"{U}', "Ü"),
        (r"\'e", "é"), (r"\'{e}", "é"), (r"\'a", "á"), (r"\'{a}", "á"),
        (r"\'i", "í"), (r"\'{i}", "í"), (r"\'o", "ó"), (r"\'{o}", "ó"),
        (r"\'u", "ú"), (r"\'{u}", "ú"), (r"\`e", "è"), (r"\`a", "à"),
        (r"\Longleftrightarrow", "⇔"), (r"\Longrightarrow", "⇒"),
        (r"\Longleftarrow", "⇐"), (r"\iff", "⇔"),
        (r"\_", "_"), (r"\%", "%"), (r"\&", "&"),
    ):
        text = text.replace(latex_seq, unicode_char)
    text = text.replace("``", "“").replace("''", "”").replace("---", "—").replace("--", "–").replace("~", " ")
    # Collapse newlines before plain_text so texlib's single-line regex never sees "\\\n" or trailing "\\" before "$".
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\\(?=\s*\$)", " ", text)
    text = plain_text(text)
    # Replace stray arrow macro names that survived outside $...$
    for bare, sym in (("Longleftrightarrow", "⇔"), ("Longrightarrow", "⇒"), ("Longleftarrow", "⇐")):
        text = re.sub(rf"\b{bare}\b", sym, text)
    # Remove any stray TeX macros that lived outside $...$
    text = re.sub(r"\\[A-Za-z]+\*?", "", text)
    text = text.replace("\\", "")
    text = re.sub(r"[{}]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.;:)])", r"\1", text)
    if len(text) <= limit:
        return text
    window = text[: limit - 1]
    sentence_end = max(window.rfind(". "), window.rfind("; "))
    if sentence_end >= limit * 2 // 3:
        return window[: sentence_end + 1]
    word_end = window.rfind(" ")
    cut = (window[:word_end] if word_end >= limit // 2 else window).rstrip(" ,;:–—-(")
    return cut + "…"


def _find_tex_source(paper_path: Path) -> Path | None:
    for candidate in ("paper.tex", "main.tex", "manuscript.tex"):
        path = paper_path / candidate
        if path.is_file():
            return path
    for path in sorted(paper_path.glob("*.tex")):
        if path.is_file():
            return path
    return None


MD_HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*#*\s*$")
MD_THEOREM_RE = re.compile(
    r"^(?:\*\*|__)(Main Theorem|Theorem|Proposition|Corollary|Conjecture|Lemma)\b([^*\n_]{0,120})(?:\*\*|__)[:.\s]*(.+)$",
    re.I,
)


def extract_markdown_highlights(
    paper_path: Path,
    *,
    max_sections: int = 12,
    max_theorems: int = 6,
    max_chars: int = 9_500,
) -> dict[str, list]:
    """Extract section headings and bold theorem statements from paper.md when TeX is absent."""
    md_file = paper_path / "paper.md"
    if not md_file.is_file():
        return {"sections": [], "theorems": []}
    try:
        raw = md_file.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {"sections": [], "theorems": []}

    sections: list[str] = []
    seen_sections: set[str] = set()
    for line in raw.splitlines():
        m = MD_HEADING_RE.match(line.strip())
        if not m:
            continue
        cleaned = clean_tex_prose(re.sub(r"[*_`]+", "", m.group(2)), limit=140)
        cleaned = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", cleaned).strip()
        key = cleaned.casefold()
        if not cleaned or len(cleaned) < 3 or key in SKIP_SECTIONS or key == "abstract" or key in seen_sections:
            continue
        seen_sections.add(key)
        sections.append(cleaned)
        if len(sections) >= max_sections:
            break

    theorems: list[dict[str, str]] = []
    budget = max_chars
    for block in re.split(r"\n\s*\n", raw):
        para = " ".join(line.strip() for line in block.splitlines() if line.strip())
        m = MD_THEOREM_RE.match(para)
        if not m:
            continue
        kind = m.group(1).title()
        raw_title = re.sub(r"^[\s0-9A-Za-z.\-]+[\(\[\u2014\-:]*", "", m.group(2)).strip(" ()[]:.—-")
        opt_title = clean_tex_prose(raw_title, limit=110) if raw_title else ""
        body = clean_tex_prose(re.sub(r"[*_`]+", "", m.group(3)), limit=580)
        if len(body) < 40:
            continue
        if len(body) > budget and theorems:
            break
        theorems.append({"kind": kind, "title": opt_title, "body": body})
        budget -= len(body)
        if len(theorems) >= max_theorems:
            break

    return {"sections": sections, "theorems": theorems}


def extract_tex_highlights(
    paper_path: Path,
    *,
    max_sections: int = 12,
    max_theorems: int = 6,
    max_chars: int = 9_500,
) -> dict[str, list]:
    """Extract section headings and top theorem statements from a paper's TeX source."""
    tex_file = _find_tex_source(paper_path)
    if tex_file is None:
        return {"sections": [], "theorems": []}
    try:
        raw = tex_file.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {"sections": [], "theorems": []}
    text = _strip_comments(raw)
    body_start = text.find(r"\begin{document}")
    if body_start != -1:
        text = text[body_start + len(r"\begin{document}") :]
    body_end = text.find(r"\end{document}")
    if body_end != -1:
        text = text[:body_end]

    sections: list[str] = []
    seen_sections: set[str] = set()
    for heading_re in (SECTION_RE, SUBSECTION_RE):
        for match in heading_re.finditer(text):
            heading, _ = _balanced_braces(text, match.end() - 1)
            cleaned = clean_tex_prose(heading, limit=140)
            key = cleaned.casefold()
            if not cleaned or len(cleaned) < 3 or key in SKIP_SECTIONS or key in {"abstract"} or key in seen_sections:
                continue
            seen_sections.add(key)
            sections.append(cleaned)
            if len(sections) >= max_sections:
                break
        if sections:
            break

    candidates: list[tuple[int, int, str, str, str]] = []
    for order, match in enumerate(ENV_BEGIN_RE.finditer(text)):
        env = match.group(1)
        opt_title = clean_tex_prose(match.group(2) or "", limit=110)
        end_pattern = re.compile(r"\\end\{" + re.escape(env) + r"\*?\}")
        end_match = end_pattern.search(text, match.end())
        if end_match is None:
            continue
        body = clean_tex_prose(text[match.end() : end_match.start()], limit=580)
        if len(body) < 40:
            continue
        candidates.append((ENV_PRIORITY[env], order, ENV_LABEL[env], opt_title, body))

    # Prefer main theorems / propositions / corollaries / conjectures ahead of helper lemmas,
    # then restore document order among the selected items.
    selected = sorted(candidates, key=lambda item: (item[0], item[1]))[:max_theorems]
    selected.sort(key=lambda item: item[1])

    theorems: list[dict[str, str]] = []
    budget = max_chars
    for _, _, label, opt_title, body in selected:
        if len(body) > budget and theorems:
            break
        theorems.append({"kind": label, "title": opt_title, "body": body})
        budget -= len(body)

    return {"sections": sections, "theorems": theorems}


def extract_assessment_highlights(paper, assessments: list[dict], *, max_items: int = 4) -> list[str]:
    """Collect deduplicated novelty candidates from exact-version model assessments."""
    items = assessments_for(assessments, paper)
    if not items:
        return []
    highlights: list[str] = []
    seen: set[str] = set()
    # Prefer highest-scored or most recent exact-version reports first.
    ordered = sorted(
        items,
        key=lambda item: (item.get("millennium_score") or 0.0, item.get("assessed_at") or ""),
        reverse=True,
    )
    for report in ordered:
        for field in ("strong_novelty_candidates", "strengths"):
            values = report.get(field) or []
            for entry in values:
                cleaned = " ".join(str(entry).split()).strip()
                if len(cleaned) < 28:
                    continue
                if len(cleaned) > 360:
                    cut = cleaned[:359]
                    dot = cut.rfind(". ")
                    cleaned = cut[: dot + 1] if dot > 200 else cut.rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
                key = re.sub(r"[^a-z0-9]+", "", cleaned.casefold())[:80]
                if key in seen:
                    continue
                seen.add(key)
                highlights.append(cleaned)
                if len(highlights) >= max_items:
                    return highlights
    return highlights


def render_manuscript_highlights(paper, assessments: list[dict]) -> str:
    """Render readable HTML highlights (#key-results) for original AIRR manuscripts."""
    metadata = paper.metadata
    if isinstance(metadata.get("archival_source"), dict) or metadata.get("status") == "withdrawn":
        return ""
    tex_data = extract_tex_highlights(paper.path)
    sections = tex_data["sections"]
    theorems = tex_data["theorems"]
    if not sections and not theorems:
        md_data = extract_markdown_highlights(paper.path)
        sections = md_data["sections"]
        theorems = md_data["theorems"]
    novelty_points = extract_assessment_highlights(paper, assessments, max_items=3 if theorems else 4)
    if not sections and not theorems and not novelty_points:
        return ""

    blocks: list[str] = []
    if sections:
        outline_items = "".join(f"<li>{html.escape(item, quote=True)}</li>" for item in sections)
        blocks.append(
            '<div class="highlights-outline">'
            "<h3>Manuscript structure</h3>"
            f'<ol class="section-outline">{outline_items}</ol>'
            "</div>"
        )
    if theorems:
        cards = []
        for idx, item in enumerate(theorems, start=1):
            heading = f'{item["kind"]} {idx}' + (f' — {item["title"]}' if item["title"] else "")
            cards.append(
                f'<article class="theorem-card">'
                f'<h4>{html.escape(heading, quote=True)}</h4>'
                f'<p>{html.escape(item["body"], quote=True)}</p>'
                f"</article>"
            )
        blocks.append(
            '<div class="highlights-theorems">'
            "<h3>Selected results from the manuscript source</h3>"
            f'<div class="theorem-list">{"".join(cards)}</div>'
            "</div>"
        )
    if novelty_points:
        li = "".join(f"<li>{html.escape(point, quote=True)}</li>" for point in novelty_points)
        blocks.append(
            '<div class="highlights-findings">'
            "<h3>Key contributions noted in exact-version screening</h3>"
            f'<ul class="novelty-highlights">{li}</ul>'
            '<p class="highlights-note">Excerpted from published exact-version model assessment reports (not peer review). <a href="#model-assessments">Full reports below →</a></p>'
            "</div>"
        )

    return (
        '<section class="manuscript-highlights" id="key-results" aria-label="Manuscript structure and key results">'
        '<div class="section-heading"><div><span>Readable overview</span><h2>Structure &amp; key results</h2></div>'
        '<span class="highlights-tag">Extracted for web &amp; scholarly indexing</span></div>'
        + "".join(blocks)
        + "</section>"
    )
