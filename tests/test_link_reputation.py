"""Reputation states and failure boundaries. External provider is always simulated."""
import copy
import io
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import AsyncMock, patch

import httpx
from werkzeug.datastructures import MultiDict
from sera_cuento import create_app
from sera_cuento import link_client as client_module
from sera_cuento import link_reputation as reputation
from sera_cuento.link_structure import LinkInputError
from sera_cuento.link_client import LinkReviewUnavailable, load_link_review, validate_review
from sera_cuento.mcp_server import obtener_criterios, revisar_reputacion_enlace

ADDRESS = 'https://unlisted.example/confirmar?x=1'


def payload(types=None, address=ADDRESS):
    return {'estado': 'amenaza_reportada' if types else 'sin_reportes', 'version': reputation.VERSION,
            'proveedor': reputation.PROVIDER, 'direccion_sha256': reputation.address_id(address),
            'tipos': types or [], 'consultado_en': datetime.now(timezone.utc).isoformat(),
            'cache_segundos': 300, 'motivo': None}


class ReputationTests(unittest.TestCase):
    def setUp(self):
        patcher = patch.object(reputation, 'cache', reputation.ReviewCache())
        patcher.start(); self.addCleanup(patcher.stop)

    def lookup(self, data, status=200):
        requests = []
        def handler(request):
            requests.append(request)
            return httpx.Response(status, json=data)
        http_client = httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=False)
        with patch.object(reputation, 'api_key', return_value='fake-test-key'), patch.object(reputation.httpx, 'Client', return_value=http_client):
            result = reputation.review_reputation(ADDRESS)
        return result, requests

    def test_reported_phishing_and_malware_are_not_domain_comparisons(self):
        result, requests = self.lookup({'cacheDuration': '300s', 'threats': [{'url': ADDRESS, 'threatTypes': ['MALWARE', 'SOCIAL_ENGINEERING']}]})
        self.assertEqual(result['estado'], 'amenaza_reportada')
        self.assertEqual(result['tipos'], ['MALWARE', 'SOCIAL_ENGINEERING'])
        self.assertNotIn('comparacion', result)
        request = requests[0]
        self.assertEqual(str(request.url.copy_with(query=None)), reputation.ENDPOINT)
        self.assertEqual(request.url.params['urls'], ADDRESS)
        self.assertEqual(request.headers['x-goog-api-key'], 'fake-test-key')
        self.assertNotIn('fake-test-key', str(request.url))

    def test_empty_match_is_no_reports_not_safe(self):
        for response in [{'cacheDuration': '60s'}, {'cacheDuration': '60s', 'threats': []}]:
            reputation.cache = reputation.ReviewCache()
            result, _ = self.lookup(response)
            self.assertEqual(result['estado'], 'sin_reportes')
            self.assertEqual(result['tipos'], [])

    def test_unknown_threat_enum_is_not_silently_a_clean_result(self):
        result, _ = self.lookup({'cacheDuration': '60s', 'threats': [{'url': ADDRESS, 'threatTypes': ['FUTURE_ENUM']} ]})
        self.assertEqual(result['tipos'], ['OTRA_AMENAZA'])
        self.assertEqual(result['estado'], 'amenaza_reportada')

    def test_expression_matches_are_not_required_to_repeat_the_exact_url(self):
        result, _ = self.lookup({'cacheDuration': '60s', 'threats': [{'url': 'https://unlisted.example/', 'threatTypes': ['SOCIAL_ENGINEERING']} ]})
        self.assertEqual(result['estado'], 'amenaza_reportada')

    def test_missing_configuration_never_calls_http(self):
        with patch.object(reputation, 'api_key', return_value=''), patch.object(reputation.httpx, 'Client') as transport:
            result = reputation.review_reputation(ADDRESS)
        self.assertEqual(result['motivo'], 'sin_configurar')
        transport.assert_not_called()

    def test_http_errors_and_redirects_are_not_no_reports(self):
        for status, reason in [(403,'acceso_denegado'), (429,'cuota_agotada'), (404,'proveedor_no_disponible'), (302,'proveedor_no_disponible'), (500,'proveedor_no_disponible')]:
            reputation.cache = reputation.ReviewCache()
            result, requests = self.lookup({}, status)
            self.assertEqual(result['estado'], 'no_disponible')
            self.assertEqual(result['motivo'], reason)
            self.assertEqual(len(requests), 1)

    def test_malformed_response_is_not_no_reports(self):
        for data in [None, [], {}, {'cacheDuration':'NaNs'}, {'cacheDuration':'-1s'}, {'cacheDuration':'999999s'}, {'cacheDuration':'60s','threats':None}, {'cacheDuration':'60s','threats':[{}]}, {'cacheDuration':'60s','threats':[{'url':ADDRESS,'threatTypes':[]}]}]:
            reputation.cache = reputation.ReviewCache()
            with self.subTest(data=data):
                result, _ = self.lookup(data)
                self.assertEqual(result['estado'], 'no_disponible')

    def test_timeout_does_not_say_the_page_disappeared(self):
        with patch.object(reputation, 'api_key', return_value='fake'), patch.object(reputation.httpx, 'Client', side_effect=httpx.ReadTimeout('private')):
            result = reputation.review_reputation(ADDRESS)
        self.assertEqual(result['motivo'], 'timeout')
        self.assertNotIn('private', str(result))

    def test_large_response_is_bounded(self):
        result, _ = self.lookup({'cacheDuration':'60s','padding':'x'*70000})
        self.assertEqual(result['estado'], 'no_disponible')

    def test_explicit_url_and_no_credentials_required_before_network(self):
        with patch.object(reputation, '_lookup') as lookup:
            for address in ['www.example.test', 'https://user:password@example.test/', 'mailto:x@example.test', 'https://example.test/...']:
                with self.subTest(address=address), self.assertRaises(LinkInputError):
                    reputation.review_reputation(address)
        lookup.assert_not_called()

    def test_mcp_preserves_criteria_and_uses_reputation(self):
        self.assertEqual(obtener_criterios()['version'], '2026-12-12.2')
        with patch.object(reputation, 'api_key', return_value=''):
            self.assertEqual(revisar_reputacion_enlace(ADDRESS)['motivo'], 'sin_configurar')


class CacheTests(unittest.TestCase):
    def test_expiry_copy_and_no_raw_address(self):
        cache = reputation.ReviewCache()
        with patch.object(reputation.time, 'monotonic', return_value=100):
            cache.put(ADDRESS, payload())
            value = cache.get(ADDRESS)
            value['tipos'].append('MALWARE')
            self.assertEqual(cache.get(ADDRESS)['tipos'], [])
            self.assertNotIn(ADDRESS, str(cache.entries))
        with patch.object(reputation.time, 'monotonic', return_value=401):
            self.assertIsNone(cache.get(ADDRESS))

    def test_stale_threat_is_not_shown_after_thirty_minutes_even_with_long_cache(self):
        cache = reputation.ReviewCache(); value = payload(['MALWARE']); value['cache_segundos'] = 3600
        with patch.object(reputation.time, 'monotonic', return_value=100):
            cache.put(ADDRESS, value)
        with patch.object(reputation.time, 'monotonic', return_value=1900):
            self.assertEqual(cache.get(ADDRESS)['motivo'], 'datos_caducados')

    def test_cache_is_bounded_without_evicting_unexpired_provider_ttl(self):
        cache = reputation.ReviewCache()
        for index in range(128):
            address = f'https://example.test/{index}'; cache.put(address, payload(address=address))
        self.assertEqual(cache.get(ADDRESS)['motivo'], 'cache_ocupada')
        self.assertEqual(len(cache.entries), 128)


class ClientTests(unittest.TestCase):
    def setUp(self):
        patcher = patch.object(client_module, 'cache', reputation.ReviewCache())
        patcher.start(); self.addCleanup(patcher.stop)

    def test_transport_response_used_then_cached_without_rechecking_provider(self):
        with patch.object(client_module, '_request_review', new=AsyncMock(return_value=payload())) as transport:
            self.assertEqual(load_link_review(ADDRESS)['estado'], 'sin_reportes')
            self.assertEqual(load_link_review(ADDRESS)['estado'], 'sin_reportes')
        transport.assert_awaited_once()

    def test_altered_identity_state_fields_or_stale_response_rejected(self):
        cases = [dict(payload(), direccion_sha256='wrong'), dict(payload(), proveedor='other'), dict(payload(), estado='seguro'), dict(payload(), score=100), dict(payload(), tipos=['MALWARE']), dict(payload(), consultado_en=(datetime.now(timezone.utc)-timedelta(hours=1)).isoformat()), dict(payload(), cache_segundos=float('nan'))]
        for value in cases:
            with self.subTest(value=value), self.assertRaises(LinkReviewUnavailable):
                validate_review(value, ADDRESS)

    def test_invalid_input_no_subprocess_and_transport_error_no_fallback(self):
        with patch.object(client_module, '_request_review', new=AsyncMock(side_effect=TimeoutError('private'))) as transport:
            with self.assertRaises(LinkInputError): load_link_review('mailto:x@example.test')
            transport.assert_not_called()
            with self.assertRaisesRegex(LinkReviewUnavailable,'^mcp_no_disponible$'): load_link_review(ADDRESS)

    def test_child_only_receives_required_provider_key(self):
        with patch.dict('os.environ', {'PATH':'python','GEMINI_API_KEY':'private','PYTHONPATH':'untrusted'}, clear=True), patch.object(client_module, 'api_key', return_value='safe-test'):
            self.assertEqual(client_module._child_environment(), {'PATH':'python','PYTHONUTF8':'1','SAFE_BROWSING_API_KEY':'safe-test'})


class DummyEngine:
    def analyze(self, text, origin='texto'):
        return {'estado_analisis':'evaluado','nivel_riesgo':'bajo','causa':'','explicacion':'Sin señales.','hallazgos':[],'recomendaciones':[],'advertencia':'No garantiza seguridad.','origen':origin}


class HttpTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app({'TESTING':True,'SECRET_KEY':'test-only','LINK_REVIEW_LOADER':lambda address: payload(address=address)},engine=DummyEngine())
        self.client = self.app.test_client()
        with self.client.session_transaction() as session: session['csrf_token']='test-token'

    def submit(self, **fields):
        return self.client.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':ADDRESS,'confirmado':'si',**fields})

    def test_confirmed_lookup_no_entity_and_no_store(self):
        response=self.submit()
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.json['estado'],'sin_reportes')
        self.assertEqual(response.headers['Cache-Control'],'no-store')

    def test_confirmation_explicit_url_and_exact_fields(self):
        for fields in [{'confirmado':'no'},{'direccion':'www.example.test'},{'entidad':'utp'},{'imagen':(io.BytesIO(b'x'),'x.png')}]:
            with self.subTest(fields=fields): self.assertEqual(self.submit(**fields).status_code,422)
        data=MultiDict([('csrf_token','test-token'),('direccion',ADDRESS),('direccion',ADDRESS),('confirmado','si')])
        self.assertEqual(self.client.post('/api/revisar-enlace',data=data).status_code,422)

    def test_origin_host_and_csrf(self):
        self.assertEqual(self.submit(csrf_token='bad').status_code,403)
        for headers in [{'Origin':'https://evil.example'},{'Host':'evil.example'}]:
            self.assertEqual(self.client.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':ADDRESS,'confirmado':'si'},headers=headers).status_code,403)

    def test_body_with_and_without_length_limited(self):
        self.assertEqual(self.submit(direccion='x'*20000).status_code,413)
        response=self.client.open('/api/revisar-enlace',method='POST',input_stream=io.BytesIO(b'csrf_token=test-token&direccion='+b'x'*20000),content_type='application/x-www-form-urlencoded',environ_overrides={'CONTENT_LENGTH':'','wsgi.input_terminated':True})
        self.assertEqual(response.status_code,413)

    def test_missing_key_and_provider_failure_are_not_clean_result(self):
        for reason in ['sin_configurar','cuota_agotada','acceso_denegado','timeout']:
            app=create_app({'TESTING':True,'SECRET_KEY':'test-only','LINK_REVIEW_LOADER':lambda address: reputation.unavailable(address,reason)},engine=DummyEngine())
            client=app.test_client()
            with client.session_transaction() as session: session['csrf_token']='test-token'
            response=client.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':ADDRESS,'confirmado':'si'})
            self.assertEqual(response.status_code,503)
            self.assertEqual(response.json['estado'],'no_disponible')

    def test_candidates_from_text_and_transcription_do_not_lookup_automatically(self):
        with patch.object(client_module,'_request_review',new=AsyncMock()) as transport:
            response=self.client.post('/api/analizar',data={'csrf_token':'test-token','texto':'Ver '+ADDRESS})
            self.assertEqual(response.json['enlaces_detectados'],[ADDRESS])
            with patch('sera_cuento.extract_text',return_value='Ver '+ADDRESS):
                response=self.client.post('/api/analizar',data={'csrf_token':'test-token','imagen':(io.BytesIO(b'fixture'),'x.png')})
                self.assertEqual(response.json['enlaces_detectados'],[ADDRESS])
        transport.assert_not_called()

    def test_tampered_mcp_or_exception_is_not_a_success(self):
        for loader in [lambda *_: {'estado':'sin_reportes'}, lambda *_: (_ for _ in ()).throw(TimeoutError('private'))]:
            app=create_app({'TESTING':True,'SECRET_KEY':'test-only','LINK_REVIEW_LOADER':loader},engine=DummyEngine())
            client=app.test_client()
            with client.session_transaction() as session: session['csrf_token']='test-token'
            response=client.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':ADDRESS,'confirmado':'si'})
            self.assertEqual(response.status_code,503)
            self.assertNotIn('private',str(response.json))

    def test_concurrent_link_request_does_not_block_message_analysis(self):
        statuses=[]; holder={}
        def loader(address):
            with holder['app'].test_client() as nested:
                with nested.session_transaction() as session: session['csrf_token']='test-token'
                statuses.append(nested.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':address,'confirmado':'si'}).status_code)
                statuses.append(nested.post('/api/analizar',data={'csrf_token':'test-token','texto':'Hola'}).status_code)
            return payload(address=address)
        app=create_app({'TESTING':True,'SECRET_KEY':'test-only','LINK_REVIEW_LOADER':loader},engine=DummyEngine()); holder['app']=app
        client=app.test_client()
        with client.session_transaction() as session: session['csrf_token']='test-token'
        response=client.post('/api/revisar-enlace',data={'csrf_token':'test-token','direccion':ADDRESS,'confirmado':'si'})
        self.assertEqual(response.status_code,200)
        self.assertEqual(statuses,[429,200])
