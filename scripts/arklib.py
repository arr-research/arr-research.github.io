# SPDX-License-Identifier: AGPL-3.0-or-later
"""Sovereign, zero-cost ARK (Archival Resource Key) identifier helpers for AIRR.SCIENCE."""
from __future__ import annotations

import html
import json
from pathlib import Path
import re

from arrlib import ROOT


ARK_CONFIG_PATH = ROOT / "registry" / "ark-config.json"
NAAN_RE = re.compile(r"^\d{5,9}$")
DEFAULT_ARK_CONFIG: dict[str, str] = {
    "schema_version": "1.0",
    "naan": "",
    "shoulder": "airr.",
    "resolver_base": "https://airr.science",
    "global_resolver": "https://n2t.net",
    "status": "pending_naan_assignment",
}


def load_ark_config(path: Path = ARK_CONFIG_PATH) -> dict[str, str]:
    """Load ARK NAAN configuration; returns inactive config when naan is empty."""
    cfg = dict(DEFAULT_ARK_CONFIG)
    if path.is_file():
        raw = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            for key in ("naan", "shoulder", "resolver_base", "global_resolver", "status"):
                if isinstance(raw.get(key), str):
                    cfg[key] = raw[key].strip()
    if cfg["naan"] and not NAAN_RE.fullmatch(cfg["naan"]):
        raise ValueError(f"Invalid ARK NAAN (expected 5-9 digits): {cfg['naan']!r}")
    return cfg


def is_ark_enabled(config: dict[str, str] | None) -> bool:
    return bool(config and NAAN_RE.fullmatch(str(config.get("naan") or "")))


def ark_for(paper_id: str, version: str, config: dict[str, str] | None) -> str:
    """Return canonical bare ARK string (ark:/NAAN/airr.<id>.<version>) or empty string if inactive."""
    if not is_ark_enabled(config):
        return ""
    naan = config["naan"]
    shoulder = config.get("shoulder", "airr.")
    return f"ark:/{naan}/{shoulder}{paper_id.strip().lower()}.{version.strip().lower()}"


def ark_global_url(ark: str, config: dict[str, str] | None = None) -> str:
    if not ark:
        return ""
    base = (config or DEFAULT_ARK_CONFIG).get("global_resolver", "https://n2t.net").rstrip("/")
    return f"{base}/{ark}"


def ark_local_path(paper_id: str, version: str, config: dict[str, str] | None) -> str:
    """Return filesystem-safe local resolver path (no ':' for Windows/GitHub Pages portability)."""
    if not is_ark_enabled(config):
        return ""
    naan = config["naan"]
    shoulder = config.get("shoulder", "airr.")
    return f"ark/{naan}/{shoulder}{paper_id.strip().lower()}.{version.strip().lower()}/"


def ark_redirect_html(ark: str, target_url: str, title: str) -> str:
    """Generate a static HTML redirect page for sovereign ARK resolution on GitHub Pages."""
    safe_target = html.escape(target_url, quote=True)
    safe_ark = html.escape(ark)
    safe_title = html.escape(title)
    return (
        "<!doctype html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        f"  <title>{safe_ark} — {safe_title}</title>\n"
        f'  <link rel="canonical" href="{safe_target}">\n'
        f'  <meta http-equiv="refresh" content="0; url={safe_target}">\n'
        "</head>\n"
        "<body>\n"
        f'  <p>Resolving persistent identifier <code>{safe_ark}</code> to '
        f'<a href="{safe_target}">{safe_target}</a>.</p>\n'
        "</body>\n"
        "</html>\n"
    )
