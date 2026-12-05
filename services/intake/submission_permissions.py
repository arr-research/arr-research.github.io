"""Versioned, exact-PDF permissions granted at submission, never backfilled."""
import hashlib
import json

VERSION = 'AIRR-SEND-1.1'
PROVIDERS = ('OpenAI', 'Anthropic', 'Google', 'OpenRouter')
DOI_PROVIDERS = ('Zenodo (CERN)', 'DataCite')
NOTICE = ("AIRR may send this manuscript to OpenAI, Anthropic, Google or OpenRouter "
          "for AI assessment and originality checking, using models selected by the editor. "
          "OpenRouter may route it to the named providers only. AIRR must use services with "
          "no model-training use and appropriate confidentiality and transfer safeguards; "
          "retention and processing location depend on the selected service, including possible "
          "processing outside the EEA. No zero-retention guarantee is made. The editor records "
          "the actual provider, model and service controls in your case. Your PDF, author credit, "
          "metadata, assessments and editorial decisions may be published worldwide after checks, "
          "as a Working paper or Accepted record under the selected manuscript license. "
          "If published after checks, AIRR may also deposit this exact PDF and its bibliographic "
          "metadata (title, public author credit, abstract, subjects, license and canonical AIRR "
          "links) with Zenodo (operated by CERN) and DataCite to mint and assign a permanent DOI, "
          "and syndicate metadata to scholarly indexes. Metadata is CC0. Third-party material "
          "retains its own rights. Submission does not guarantee acceptance, publication or DOI "
          "assignment. Check decisions and requests with your secret key; no email or further "
          "permission click is required within this scope. Submitted PDFs, reports, citation "
          "history and minted DOIs are preserved; withdrawal changes status without erasing "
          "published copies or DOIs.")
LICENSES = {'CC-BY-4.0', 'CC-BY-SA-4.0', 'CC0-1.0'}


def policy():
    value = dict(
        version=VERSION,
        providers=list(PROVIDERS),
        doi_registration=True,
        doi_providers=list(DOI_PROVIDERS),
        notice=NOTICE,
    )
    value['hash'] = hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()
    return value


def migrate(db):
    db.execute("""CREATE TABLE IF NOT EXISTS submission_permissions (
        submission_id TEXT PRIMARY KEY REFERENCES submissions(id),
        manuscript_sha256 TEXT NOT NULL, actor_user_id INTEGER NOT NULL REFERENCES users(id),
        policy_json TEXT NOT NULL, license TEXT NOT NULL, authorized_at TEXT NOT NULL)""")


def validate_agreement(form):
    value = policy()
    if not form.get('agreement') or form.get('permission_policy') != value['hash']:
        raise ValueError('Read and accept the current submission permissions before sending.')
    license_id = form.get('publication_license')
    if license_id not in LICENSES:
        raise ValueError('Choose a manuscript publication license before sending.')
    return dict(policy=value, license=license_id)


def validate_api_agreement(payload, *, license_field='publication_license'):
    value = policy()
    accepted = payload.get('upfront_permissions_accepted', True)
    if accepted is not True:
        raise ValueError('Set upfront_permissions_accepted to true when granting upfront submission permissions.')
    supplied_policy = payload.get('permission_policy')
    if not isinstance(supplied_policy, str) or supplied_policy.strip() not in {value['version'], value['hash']}:
        raise ValueError(f"permission_policy must equal {value['version']} or its current SHA-256 hash.")
    license_id = payload.get(license_field)
    if not isinstance(license_id, str) or license_id not in LICENSES:
        raise ValueError(f'{license_field} must be one of: ' + ', '.join(sorted(LICENSES)) + '.')
    return dict(policy=value, license=license_id)


def record(db, case_id, actor, permission, timestamp, *, record_publication=True):
    checksum = db.execute('SELECT sha256 FROM submissions WHERE id=?', (case_id,)).fetchone()[0]
    db.execute('INSERT INTO submission_permissions VALUES(?,?,?,?,?,?)',
               (case_id, checksum, actor, json.dumps(permission['policy'], sort_keys=True), permission['license'], timestamp))
    if record_publication:
        db.execute('INSERT INTO publication_permissions VALUES(?,?,?,?)',
                   (case_id, checksum, permission['license'], timestamp))
    db.execute('INSERT INTO audit_log(occurred_at,actor_user_id,event,submission_id,detail_json) VALUES(?,?,?,?,?)',
               (timestamp, actor, 'submission_permissions_granted', case_id,
                json.dumps(dict(policy=permission['policy'], license=permission['license'], sha256=checksum,
                                publication_recorded=bool(record_publication)))))


def auto_authorize_pending_plan(db, row, upfront, timestamp):
    if not upfront:
        return None
    plan = db.execute('SELECT * FROM assessment_plans WHERE submission_id=? ORDER BY id DESC LIMIT 1',
                      (row['id'],)).fetchone()
    if not plan or plan['authorized_at'] or plan['manuscript_sha256'] != row['sha256']:
        return None
    providers = json.loads(plan['providers_json'])
    if not permits(upfront, providers):
        return None
    proof = hashlib.sha256((upfront['policy_json'] + plan['notice'] + plan['providers_json'] + row['sha256']).encode()).hexdigest()
    db.execute('UPDATE assessment_plans SET authorized_at=?,authorization_hash=? WHERE id=? AND authorized_at IS NULL',
               (timestamp, proof, plan['id']))
    return plan['id']


def get(db, row):
    saved = db.execute('SELECT * FROM submission_permissions WHERE submission_id=? AND manuscript_sha256=?',
                       (row['id'], row['sha256'])).fetchone()
    return saved


def permits(saved, providers):
    allowed = {name.casefold() for name in json.loads(saved['policy_json'])['providers']}
    return all(item['provider'].strip().casefold() in allowed for item in providers)


def permits_doi(saved):
    if not saved:
        return False
    return bool(json.loads(saved['policy_json']).get('doi_registration'))


def doi_authorized(db, row, upfront=None):
    saved = upfront if upfront is not None else get(db, row)
    if permits_doi(saved):
        return True
    audit = db.execute(
        "SELECT detail_json FROM audit_log WHERE event='publication_permission_recorded' "
        "AND submission_id=? ORDER BY id DESC LIMIT 1",
        (row['id'],),
    ).fetchone()
    if not audit:
        return False
    detail = json.loads(audit['detail_json'])
    return detail.get('sha256') == row['sha256'] and detail.get('doi_registration') is True
