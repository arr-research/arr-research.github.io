# SPDX-License-Identifier: AGPL-3.0-or-later
"""Require real exact-PDF numerical assessments for newly added public versions."""
import argparse
import json
import re
import subprocess

from arrlib import ROOT, discover_papers, select_paper
from assessmentlib import assessments_for, load_assessment_registry, validate_assessment
from ratinglib import is_lightweight_model, provider_family


def publication_rating_errors(papers, reports):
    errors = []
    for paper in papers:
        valid = [r for r in assessments_for(reports, paper)
                 if not validate_assessment(r, [paper])]
        if not valid:
            errors.append(f'{paper.id} {paper.version}: new public versions require a genuine '
                          'numerical exact-PDF assessment with overall and five criterion stars; '
                          'a qualitative report or predecessor score does not satisfy this gate.')
            continue
        provider_families = {
            provider_family(((r.get('runtime_provenance') or r).get('provider') or ''))
            for r in valid
        }
        scores = [float(r['millennium_score']) for r in valid]
        frontier_scores = [
            float(r['millennium_score'])
            for r in valid
            if not is_lightweight_model(((r.get('runtime_provenance') or r).get('model_id') or ''))
        ]
        if len(provider_families) < 2 and max(scores) >= 9.50:
            errors.append(
                f'{paper.id} {paper.version}: single-provider assessment contains score >= 9.50 '
                '(Millennium-resolution benchmark); recalibrate under ARR-CALIB-2026 or provide '
                'independent cross-provider verification (>= 2 distinct provider families).'
            )
        elif len(provider_families) < 2 and (
            (sum(scores) / len(scores)) >= 6.00
            or (frontier_scores and max(frontier_scores) >= 6.00)
        ):
            errors.append(
                f'{paper.id} {paper.version}: single-provider score >= 6.00 (mean '
                f'{sum(scores) / len(scores):.2f}, max frontier '
                f'{max(frontier_scores) if frontier_scores else max(scores):.2f}) is blocked by '
                'AIRR-RATING-1.2 unified cross-provider anti-inflation gate; obtain independent '
                'cross-provider verification (>= 2 distinct provider families, e.g. Anthropic + Google) '
                'under ARR-CALIB-2026 before depositing.'
            )
    return errors


def added_metadata(base, root=ROOT):
    if not re.fullmatch(r'[0-9a-f]{40}', base):
        raise ValueError('Publication comparison requires a complete Git commit SHA.')
    if base == '0' * 40:
        command = ['git', 'ls-files', '-z', '--', 'papers/**/metadata.json']
    else:
        command = ['git', 'diff', '--name-only', '-z', '--diff-filter=AMR', base,
                   'HEAD', '--', 'papers/**/metadata.json']
    raw = subprocess.check_output(command, cwd=root).decode('utf-8')
    candidates = [p for p in raw.split('\0') if p]
    changed = set()
    for path in candidates:
        current = json.loads((root / path).read_text(encoding='utf-8'))
        old = subprocess.run(['git', 'show', f'{base}:{path}'], cwd=root,
                             capture_output=True, check=False)
        if old.returncode:
            changed.add((root / path).resolve())
            continue
        previous = json.loads(old.stdout)
        def identity(metadata):
            integrity = metadata.get('integrity', {})
            return (metadata.get('id'), metadata.get('version'), metadata.get('version_id'),
                    integrity.get('canonical_sha256'), integrity.get('pdf_sha256'))
        if identity(current) != identity(previous):
            changed.add((root / path).resolve())
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--base')
    scope.add_argument('--paper-id')
    parser.add_argument('--version', default='')
    args = parser.parse_args()
    all_papers = discover_papers()
    if args.paper_id:
        papers = [select_paper(all_papers, args.paper_id, args.version or None)]
    else:
        added = added_metadata(args.base)
        papers = [p for p in all_papers if (p.path / 'metadata.json').resolve() in added]
        if len(papers) != len(added):
            raise ValueError('Every added public metadata file must resolve to a discovered version.')
    errors = publication_rating_errors(papers, load_assessment_registry()['assessments'])
    for error in errors:
        print(error)
    if errors:
        return 1
    print(f'New-publication rating gate: {len(papers)} versions checked.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
