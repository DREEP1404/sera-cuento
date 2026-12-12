"""HTTP selection boundary; no model or real subprocess calls."""
import io
import unittest
from unittest.mock import Mock

from werkzeug.datastructures import MultiDict
from werkzeug.test import EnvironBuilder

from sera_cuento import create_app
from sera_cuento.recovery_catalogue import build_orientation


class NeverAnalyze:
    def analyze(self, *_args, **_kwargs):
        raise AssertionError('orientation must not call the analyzer')


class RecoveryHTTPTests(unittest.TestCase):
    def setUp(self):
        self.loader = Mock(side_effect=build_orientation)
        self.app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'RECOVERY_LOADER': self.loader}, engine=NeverAnalyze())
        self.client = self.app.test_client()
        with self.client.session_transaction() as session:
            session['csrf_token'] = 'csrf-test'

    def submit(self, selected=None, **kwargs):
        data = MultiDict([('csrf_token', 'csrf-test')])
        for value in selected if selected is not None else ['abri_enlace']:
            data.add('situaciones', value)
        return self.client.post('/api/orientacion-posterior', data=data, **kwargs)

    def test_direct_page_initializes_csrf_and_navigation(self):
        self.client = self.app.test_client()
        response = self.client.get('/ya-respondi')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Ya respondí', response.get_data(as_text=True))
        with self.client.session_transaction() as session:
            self.assertTrue(session['csrf_token'])
        self.loader.assert_not_called()

    def test_valid_combination_is_canonical_and_uses_injected_mcp_loader(self):
        response = self.submit(['envie_dinero', 'comparti_acceso'])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), build_orientation(['comparti_acceso', 'envie_dinero']))
        self.loader.assert_called_once_with(['comparti_acceso', 'envie_dinero'])
        self.assertEqual(response.headers['Cache-Control'], 'no-store')

    def test_empty_unknown_duplicate_or_too_many_selections_do_not_call_loader(self):
        for values in [[], ['unknown'], ['abri_enlace', 'abri_enlace'], ['abri_enlace'] * 7]:
            with self.subTest(values=values):
                response = self.submit(values)
                self.assertEqual(response.status_code, 422)
                self.assertEqual(response.get_json()['estado'], 'entrada_invalida')
        self.loader.assert_not_called()

    def test_no_free_text_version_extra_fields_or_files_are_accepted(self):
        for name, value in [('texto', 'private message'), ('version', 'anything'), ('email', 'not-a-real-address')]:
            data = {'csrf_token': 'csrf-test', 'situaciones': 'abri_enlace', name: value}
            with self.subTest(name=name):
                self.assertEqual(self.client.post('/api/orientacion-posterior', data=data).status_code, 422)
        response = self.client.post('/api/orientacion-posterior', data={'csrf_token': 'csrf-test', 'situaciones': 'abri_enlace', 'archivo': (io.BytesIO(b'not personal data'), 'example.txt')})
        self.assertEqual(response.status_code, 422)
        self.loader.assert_not_called()

    def test_csrf_missing_wrong_unicode_and_duplicate_are_rejected(self):
        for value in ['', 'wrong', 'ñ-token']:
            response = self.client.post('/api/orientacion-posterior', data={'csrf_token': value, 'situaciones': 'abri_enlace'})
            self.assertEqual(response.status_code, 403)
            self.assertEqual(response.get_json()['estado'], 'entrada_invalida')
        repeated = MultiDict([('csrf_token', 'csrf-test'), ('csrf_token', 'csrf-test'), ('situaciones', 'abri_enlace')])
        self.assertEqual(self.client.post('/api/orientacion-posterior', data=repeated).status_code, 422)
        self.loader.assert_not_called()

    def test_external_origin_and_host_do_not_call_loader(self):
        self.assertEqual(self.submit(headers={'Origin': 'https://example.test'}).status_code, 403)
        self.assertEqual(self.submit(headers={'Host': 'example.test'}).status_code, 403)
        self.loader.assert_not_called()

    def test_request_size_limit_is_specific_to_orientation(self):
        response = self.client.post('/api/orientacion-posterior', data={'csrf_token': 'csrf-test', 'situaciones': 'abri_enlace', 'extra': 'x' * 5000})
        self.assertEqual(response.status_code, 413)
        self.assertEqual(response.get_json()['estado'], 'entrada_invalida')
        self.assertNotIn('5 MiB', response.get_json()['mensaje'])
        self.loader.assert_not_called()

    def test_stream_without_content_length_still_has_body_limit(self):
        body = b'csrf_token=csrf-test&situaciones=abri_enlace&extra=' + b'x' * 5000
        builder = EnvironBuilder(path='/api/orientacion-posterior', method='POST', data=body, content_type='application/x-www-form-urlencoded')
        self.addCleanup(builder.close)
        environ = builder.get_environ()
        environ.pop('CONTENT_LENGTH', None)
        environ['wsgi.input_terminated'] = True
        response = self.client.open(environ)
        self.assertEqual(response.status_code, 413)
        self.loader.assert_not_called()

    def test_loader_failure_is_unavailable_without_internal_details_or_success(self):
        self.loader.side_effect = RuntimeError('secret transport detail')
        response = self.submit()
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.get_json()['estado'], 'no_disponible')
        self.assertNotIn('secret', response.get_data(as_text=True))
        self.assertNotIn('pasos', response.get_json())
        self.loader.side_effect = build_orientation
        self.assertEqual(self.submit().status_code, 200)

    def test_altered_mcp_output_is_not_presented_as_a_plan(self):
        self.loader.side_effect = lambda _values: {'estado': 'orientacion', 'pasos': []}
        response = self.submit()
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.get_json()['estado'], 'no_disponible')

    def test_second_request_while_preparing_is_rejected_and_slot_released(self):
        nested = []
        def load(values):
            nested.append(self.submit())
            return build_orientation(values)
        self.loader.side_effect = load
        self.assertEqual(self.submit().status_code, 200)
        self.assertEqual(nested[0].status_code, 429)
        self.assertEqual(nested[0].get_json()['estado'], 'no_disponible')
        self.loader.side_effect = build_orientation
        self.assertEqual(self.submit().status_code, 200)
