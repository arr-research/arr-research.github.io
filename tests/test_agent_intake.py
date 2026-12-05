"""Delegation ownership, private-workspace authorization, upload integrity, retries and revocation."""
from datetime import timedelta
import hashlib
import io
import json
from pathlib import Path
from urllib.parse import urlsplit
import unittest
import tempfile
from unittest.mock import patch

import test_intake as fixtures
from services.intake.app import get_db, iso, now
from scripts import airr_submit as agent_client


class AgentIntakeTests(unittest.TestCase):
    def setUp(self):
        fixtures.IntakeTests.setUp(self)

    def tearDown(self):
        self.temp.cleanup()

    def request_grant(self):
        response = self.client.post('/api/v1/agent-requests',json={
            'agent_name':'Research assistant','agent_version':'test-model-1',
            'purpose':'Submit the research PDF authorized by its corresponding author.'})
        self.assertEqual(response.status_code,201,response.data)
        grant = response.get_json()
        self.assertEqual(grant['state'],'pending')
        return grant

    def begin_confirmation(self,grant,email='responsible@example.org'):
        human = self.app.test_client()
        alias = email.split('@')[0]
        human.get('/account/register')
        with human.session_transaction() as state:
            csrf = state['csrf_token']
        response = human.post('/account/register', data={'csrf_token':csrf,'alias':alias,
            'password':'a-long-test-password-123','confirm_password':'a-long-test-password-123',
            'identity_kind':'human','adult':'on','authority':'on','terms':'on','privacy':'on'})
        self.assertEqual(response.status_code,200,response.data)
        path = urlsplit(grant['authorization_url']).path
        self.assertEqual(human.get(path).status_code,200)
        return human,path

    def approve(self,grant,email='responsible@example.org'):
        human,path = self.begin_confirmation(grant,email)
        with human.session_transaction() as state:
            csrf = state['csrf_token']
        response = human.post(path,data={'csrf_token':csrf,'adult':'on','authority':'on','terms':'on','privacy':'on','screening':'on'})
        self.assertEqual(response.status_code,200,response.data)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM mail_outbox').fetchone()[0],0)
        return human,'/account/grants/' + grant['request_id'] + '/revoke',csrf

    def upload(self,grant,key='paper-retry-001',metadata_changes=None,pdf=b'%PDF-1.7\nagent fixture',scan='clean'):
        value = {'title':'An exact research result','authors':'Responsible Author','abstract':'A' * 120,
            'primary_subject':'airr-quantum-information','secondary_subjects':[],'specific_topic':'',
            'sha256':hashlib.sha256(pdf).hexdigest(),'ai_disclosure':'The named agent prepared and submitted the PDF under the author permission.',
            'operator_conflict':False,'rights_confirmed':True}
        value.update(metadata_changes or {})
        with patch('services.intake.app.scan_file',return_value=(scan,'fixture scanner')):
            response = self.client.post('/api/v1/submissions',headers={'Authorization':'Bearer ' + grant['agent_token'],
                'Idempotency-Key':key},data={'metadata':json.dumps(value),'manuscript':(io.BytesIO(pdf),'paper.pdf')})
        # Werkzeug's test client may spool its synthetic outgoing multipart body.
        response.request.environ['wsgi.input'].close()
        return response

    def test_an_agent_cannot_upload_before_workspace_confirmation(self):
        grant = self.request_grant()
        self.assertEqual(self.upload(grant).status_code,403)
        human,path = self.begin_confirmation(grant)
        self.assertEqual(self.upload(grant).status_code,403)
        # A page preview and a forged POST do not approve anything.
        human.get(path)
        self.assertEqual(self.upload(grant).status_code,403)
        self.assertEqual(human.post(path,data={'action':'approve'}).status_code,400)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM submissions').fetchone()[0],0)

    def test_approved_agent_receives_private_receipt_and_disclosed_provenance(self):
        grant = self.request_grant()
        self.approve(grant)
        response = self.upload(grant)
        self.assertEqual(response.status_code,201,response.data)
        receipt = response.get_json()
        self.assertFalse(receipt['published'])
        self.assertTrue(receipt['donation']['optional'])
        with self.app.app_context():
            row = get_db().execute('SELECT * FROM submissions').fetchone()
            self.assertEqual(row['submission_channel'],'agent')
            self.assertEqual(row['status'],'eligible')
            self.assertEqual(json.loads(row['agent_provenance_json'])['name'],'Research assistant')
            self.assertIsNone(get_db().execute("SELECT actor_user_id FROM audit_log WHERE event='submission_received'").fetchone()[0])
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM assessment_plans').fetchone()[0],0)
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM publication_permissions').fetchone()[0],0)
        self.assertEqual(self.client.get(response.headers['Location']).status_code,401)
        own = self.client.get(response.headers['Location'],headers={'Authorization':'Bearer ' + grant['agent_token']})
        self.assertEqual(own.status_code,200)

    def test_ordinary_old_pair_does_not_inherit_programme_contract_compatibility(self):
        with patch.multiple('services.intake.app', TERMS_VERSION='ARR-DEPOSIT-2.0', PRIVACY_VERSION='ARR-PRIVACY-1.8'):
            grant = self.request_grant()
            self.approve(grant)
        self.assertEqual(self.upload(grant).status_code, 403)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM submissions').fetchone()[0], 0)

    def test_retries_do_not_create_duplicate_papers_or_consume_another_permission(self):
        grant = self.request_grant()
        self.approve(grant)
        first = self.upload(grant)
        second = self.upload(grant)
        self.assertEqual(first.status_code,201,first.data)
        self.assertEqual(second.status_code,200,second.data)
        self.assertEqual(first.get_json()['registration_number'],second.get_json()['registration_number'])
        self.assertEqual(self.upload(grant,metadata_changes={'title':'Different paper'}).status_code,409)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM submissions').fetchone()[0],1)
            self.assertEqual(get_db().execute('SELECT uses FROM agent_grants').fetchone()[0],1)
        self.assertEqual(len(list(Path(self.app.config['QUARANTINE']).glob('*.pdf'))),1)

    def test_downloadable_client_recovers_a_lost_success_response_end_to_end(self):
        grant = self.request_grant()
        self.approve(grant)
        folder = Path(self.temp.name) / 'client-job'
        folder.mkdir()
        pdf = folder / 'paper.pdf'
        pdf.write_bytes(b'%PDF-1.7\nsynthetic end-to-end client fixture\n%%EOF')
        metadata = folder / 'metadata.json'
        metadata.write_text(json.dumps({
            'title': 'Client end-to-end fixture', 'authors': 'Test author', 'abstract': 'A' * 120,
            'primary_subject': 'airr-matrix-analysis', 'secondary_subjects': [], 'specific_topic': '',
            'ai_disclosure': 'Synthetic integration test; no real paper is deposited.',
            'operator_conflict': False, 'rights_confirmed': True}))
        job = folder / 'job.json'
        agent_client.prepare(pdf, metadata, job)
        lose_response = True

        def real_local_api(method, path, token=None, data=None, headers=None):
            nonlocal lose_response
            request_headers = {**(headers or {}), 'Authorization': 'Bearer ' + token}
            response = self.client.open(path, method=method, data=data, headers=request_headers)
            if method == 'POST':
                response.request.environ['wsgi.input'].close()
            self.assertIn(response.status_code, (200, 201), response.data)
            if method == 'POST' and lose_response:
                lose_response = False
                raise agent_client.ClientError('Lost success response, retry the same job.')
            return response.get_json()

        with patch.object(agent_client, 'load_credential', return_value=grant), patch.object(agent_client, 'call', side_effect=real_local_api), patch('services.intake.app.scan_file', return_value=('clean', 'fixture scanner')):
            with self.assertRaisesRegex(agent_client.ClientError, 'Lost success'):
                agent_client.submit(job, folder / 'credential')
            result = agent_client.submit(job, folder / 'credential')
        self.assertEqual(result['sha256'], hashlib.sha256(pdf.read_bytes()).hexdigest())
        self.assertEqual(result['size_bytes'], pdf.stat().st_size)
        self.assertFalse(result['published'])
        self.assertTrue(Path(str(job) + '.receipt.json').exists())
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM submissions').fetchone()[0], 1)
            self.assertEqual(get_db().execute('SELECT uses FROM agent_grants').fetchone()[0], 1)

    def test_revoke_works_while_intake_is_paused_and_cannot_be_undone_by_replay(self):
        grant = self.request_grant()
        human,path,csrf = self.approve(grant)
        self.app.config['INTAKE_OPEN'] = False
        self.assertEqual(human.post(path,data={'csrf_token':csrf,'action':'revoke'}).status_code,302)
        self.app.config['INTAKE_OPEN'] = True
        self.assertEqual(self.upload(grant).status_code,403)
        self.assertEqual(human.post(urlsplit(grant['authorization_url']).path,data={'csrf_token':csrf,'action':'approve'}).status_code,409)

    def test_expired_exhausted_and_outdated_delegations_cannot_receive_a_pdf(self):
        grant = self.request_grant()
        self.approve(grant)
        for sql in ("UPDATE agent_grants SET expires_at='2000-01-01T00:00:00+00:00'",
                    "UPDATE agent_grants SET expires_at='2099-01-01T00:00:00+00:00',uses=5",
                    "UPDATE agent_grants SET uses=0,terms_version='old'"):
            with self.app.app_context():
                get_db().execute(sql)
                get_db().commit()
            self.assertEqual(self.upload(grant).status_code,403)
        self.assertEqual(list(Path(self.app.config['QUARANTINE']).glob('*.pdf')),[])

    def test_pdf_checksum_and_signature_failure_leave_no_case_or_file(self):
        grant = self.request_grant()
        self.approve(grant)
        self.assertEqual(self.upload(grant,metadata_changes={'sha256':'0' * 64}).status_code,400)
        self.assertEqual(self.upload(grant,pdf=b'not a PDF').status_code,400)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM submissions').fetchone()[0],0)
            self.assertEqual(get_db().execute('SELECT uses FROM agent_grants').fetchone()[0],0)
        self.assertEqual(list(Path(self.app.config['QUARANTINE']).glob('*.pdf')),[])

    def test_scanner_failure_preserves_quarantine_and_infection_erases_the_bytes(self):
        grant = self.request_grant()
        self.approve(grant)
        error = self.upload(grant,scan='error')
        infected = self.upload(grant,key='infected-002',scan='infected')
        self.assertEqual(error.status_code,201,error.data)
        self.assertEqual(error.get_json()['status'],'quarantined')
        self.assertEqual(infected.get_json()['status'],'removed')
        self.assertEqual(len(list(Path(self.app.config['QUARANTINE']).glob('*.pdf'))),1)

    def test_another_grant_and_editor_cookie_cannot_read_or_upload(self):
        first = self.request_grant()
        self.approve(first)
        response = self.upload(first)
        second = self.request_grant()
        self.approve(second,'second@example.org')
        self.assertEqual(self.client.get(response.headers['Location'],headers={
            'Authorization':'Bearer ' + second['agent_token']}).status_code,404)
        with self.app.app_context():
            operator = get_db().execute("SELECT id FROM users WHERE role='operator'").fetchone()[0]
        with self.client.session_transaction() as session:
            session['user_id'] = operator
        self.assertEqual(self.client.post('/api/v1/submissions').status_code,401)

    def test_no_configuration_switch_bypasses_the_production_launch_gate(self):
        for changes in ({'INTAKE_OPEN':False},{'INTAKE_OPEN':True,'TESTING':False,'LAUNCH_APPROVAL_FILE':'missing.json'}):
            self.app.config.update(changes)
            self.assertEqual(self.client.post('/api/v1/agent-requests',json={}).status_code,503)
            self.assertEqual(self.client.post('/api/v1/submissions').status_code,503)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM agent_grants').fetchone()[0],0)

    def test_contact_and_confirmation_secrets_are_erased_after_pending_expiry(self):
        grant = self.request_grant()
        self.begin_confirmation(grant)
        with self.app.app_context():
            get_db().execute('UPDATE agent_grants SET request_expires_at=?',(iso(now()-timedelta(days=1)),))
            get_db().commit()
        result = self.app.test_cli_runner().invoke(args=['retention-sweep'])
        self.assertEqual(result.exit_code,0,result.output)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM agent_grants').fetchone()[0],0)
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM agent_mail').fetchone()[0],0)
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM mail_outbox').fetchone()[0],0)

    def test_large_multipart_temporary_file_stays_inside_private_storage(self):
        grant = self.request_grant()
        self.approve(grant)
        with patch('services.intake.app.tempfile.SpooledTemporaryFile',wraps=tempfile.SpooledTemporaryFile) as spool:
            response = self.upload(grant,pdf=b'%PDF-' + b'x' * 700000)
        self.assertEqual(response.status_code,201,response.data)
        self.assertTrue(spool.called)
        self.assertEqual(spool.call_args.kwargs['dir'],self.app.config['QUARANTINE'])
        self.assertEqual(list(Path(self.app.config['QUARANTINE']).glob('.upload-*')),[])

    def test_delegated_agent_can_grant_upfront_airr_send_permissions_at_submission(self):
        grant = self.request_grant()
        self.approve(grant)
        status = self.client.get('/api/v1/agent-authorization', headers={'Authorization': 'Bearer ' + grant['agent_token']}).get_json()
        self.assertEqual(status['submission_policy']['version'], 'AIRR-SEND-1.1')
        self.assertIn('CC-BY-4.0', status['licenses'])
        # Partial or invalid upfront permission fields are rejected cleanly.
        self.assertEqual(self.upload(grant, key='bad-perm-001', metadata_changes={'permission_policy': 'AIRR-SEND-1.1'}).status_code, 400)
        self.assertEqual(self.upload(grant, key='bad-perm-002', metadata_changes={'permission_policy': 'WRONG', 'publication_license': 'CC-BY-4.0'}).status_code, 400)
        self.assertEqual(self.upload(grant, key='bad-perm-003', metadata_changes={'permission_policy': 'AIRR-SEND-1.1', 'publication_license': 'MIT'}).status_code, 400)
        response = self.upload(
            grant,
            key='upfront-perm-001',
            metadata_changes={'permission_policy': 'AIRR-SEND-1.1', 'publication_license': 'CC-BY-4.0'},
        )
        self.assertEqual(response.status_code, 201, response.data)
        body = response.get_json()
        self.assertTrue(body['upfront_permissions_granted'])
        self.assertEqual(body['publication_license'], 'CC-BY-4.0')
        case_id = body['registration_number']
        with self.app.app_context():
            db = get_db()
            sp = db.execute('SELECT * FROM submission_permissions WHERE submission_id=?', (case_id,)).fetchone()
            pp = db.execute('SELECT * FROM publication_permissions WHERE submission_id=?', (case_id,)).fetchone()
            self.assertIsNotNone(sp)
            self.assertIsNotNone(pp)
            self.assertEqual(sp['license'], 'CC-BY-4.0')
            self.assertEqual(pp['license'], 'CC-BY-4.0')
        # Declaring a covered assessment plan auto-authorizes with zero return trips.
        with self.client.session_transaction() as sess:
            sess['user_id'] = 2
            sess['csrf_token'] = 'editor-csrf'
        plan_resp = self.client.post(
            f'/admin/submission/{case_id}/plan',
            data={
                'csrf_token': 'editor-csrf',
                'providers': json.dumps([{'provider': 'Google', 'model_id': 'hydrogen'}, {'provider': 'Google', 'model_id': 'carbon'}]),
                'notice': 'Isolated exact-PDF scholarly screening by Google models with no training use and strict confidentiality safeguards.',
            },
        )
        self.assertEqual(plan_resp.status_code, 302, plan_resp.data)
        with self.app.app_context():
            plan = get_db().execute('SELECT * FROM assessment_plans WHERE submission_id=?', (case_id,)).fetchone()
            self.assertIsNotNone(plan['authorized_at'])

    def test_delegated_agent_can_grant_permissions_for_existing_open_submission_and_auto_authorize_plan(self):
        grant = self.request_grant()
        self.approve(grant)
        pdf = b'%PDF-1.7\nexisting open delegated submission'
        sha = hashlib.sha256(pdf).hexdigest()
        res = self.upload(grant, key='retro-perm-001', pdf=pdf)
        self.assertEqual(res.status_code, 201, res.data)
        case_id = res.get_json()['registration_number']
        with self.app.app_context():
            db = get_db()
            db.execute(
                'INSERT INTO assessment_plans(submission_id,manuscript_sha256,providers_json,notice,created_by,created_at) VALUES(?,?,?,?,?,?)',
                (case_id, sha, json.dumps([{'provider': 'Google', 'model_id': 'hydrogen'}]),
                 'Isolated exact-PDF scholarly screening by Google models with no training use and strict confidentiality safeguards.',
                 2, iso()),
            )
            db.commit()
        other = self.request_grant()
        self.approve(other, 'other@example.org')
        payload = {'sha256': sha, 'permission_policy': 'AIRR-SEND-1.1', 'publication_license': 'CC-BY-4.0'}
        self.assertEqual(
            self.client.post(f'/api/v1/submissions/{case_id}/permissions', headers={'Authorization': 'Bearer ' + other['agent_token']}, json=payload).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(f'/api/v1/submissions/{case_id}/permissions', headers={'Authorization': 'Bearer ' + grant['agent_token']}, json={**payload, 'sha256': '0' * 64}).status_code,
            409,
        )
        ok = self.client.post(f'/api/v1/submissions/{case_id}/permissions', headers={'Authorization': 'Bearer ' + grant['agent_token']}, json=payload)
        self.assertEqual(ok.status_code, 201, ok.data)
        data = ok.get_json()
        self.assertTrue(data['recorded'])
        self.assertTrue(data['plan_authorized'])
        self.assertIsNotNone(data['plan_id'])
        # Idempotent retry succeeds with 200; conflicting license returns 409.
        self.assertEqual(
            self.client.post(f'/api/v1/submissions/{case_id}/permissions', headers={'Authorization': 'Bearer ' + grant['agent_token']}, json=payload).status_code,
            200,
        )
        self.assertEqual(
            self.client.post(f'/api/v1/submissions/{case_id}/permissions', headers={'Authorization': 'Bearer ' + grant['agent_token']}, json={**payload, 'publication_license': 'CC0-1.0'}).status_code,
            409,
        )
        with self.app.app_context():
            plan = get_db().execute('SELECT * FROM assessment_plans WHERE submission_id=?', (case_id,)).fetchone()
            self.assertIsNotNone(plan['authorized_at'])
