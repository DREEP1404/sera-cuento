"""Behavioral URL and HTTP tests, with no remote lookup or model calls."""
import copy
import io
import unittest
from unittest.mock import AsyncMock, patch
from werkzeug.datastructures import MultiDict
from sera_cuento import create_app
from sera_cuento.link_structure import ENTITIES, LINK_VERSION, LinkInputError, extract_candidates, review_structure
from sera_cuento.link_client import LinkReviewUnavailable, _child_environment, load_link_review, validate_review
from sera_cuento.mcp_server import obtener_criterios, revisar_estructura_enlace


class StructureTests(unittest.TestCase):
    def test_documented_domains_and_boundary_subdomains_match(self):
        for entity, (_, domain, _) in ENTITIES.items():
            for prefix in ['', 'www.', 'servicio.departamento.']:
                with self.subTest(entity=entity, prefix=prefix):
                    result = review_structure('https://' + prefix + domain + '/ruta', entity)
                    self.assertEqual(result['comparacion']['estado'], 'coincide')
                    self.assertEqual(result['version'], LINK_VERSION)
                    self.assertEqual(result['estructura']['subdominio_de_referencia'], prefix.rstrip('.'))
                    self.assertNotIn('nivel_riesgo', result)

    def test_lookalikes_names_in_subdomains_paths_and_queries_do_not_match(self):
        for url in ['https://utp.ac.pa.evil.example/', 'https://notutp.ac.pa/',
                    'https://utp-ac-pa.example/', 'https://evil.example/utp.ac.pa',
                    'https://evil.example/?institucion=utp.ac.pa', 'https://evil.example/#utp.ac.pa']:
            with self.subTest(url=url):
                self.assertEqual(review_structure(url, 'utp')['comparacion']['estado'], 'no_coincide')

    def test_userinfo_is_not_the_host_and_query_at_is_not_userinfo(self):
        result = review_structure('https://utp.ac.pa:clave@evil.example/login', 'utp')
        self.assertEqual(result['estructura']['host'], 'evil.example')
        self.assertEqual(result['comparacion']['estado'], 'no_coincide')
        self.assertIn('usuario', [item['codigo'] for item in result['observaciones']])
        clean = review_structure('https://utp.ac.pa/?email=persona@example.test', 'utp')
        self.assertNotIn('usuario', [item['codigo'] for item in clean['observaciones']])
        self.assertNotIn('persona@example.test', str(clean))

    def test_no_scheme_is_reported_without_inventing_https(self):
        result = review_structure('www.utp.ac.pa:443/ruta?x=secreto#privado', 'utp')
        self.assertIsNone(result['estructura']['protocolo'])
        self.assertEqual(result['estructura']['puerto'], 443)
        self.assertEqual(result['estructura']['cantidad_parametros'], 1)
        self.assertTrue(result['estructura']['tiene_fragmento'])
        self.assertNotIn('secreto', str(result))
        self.assertNotIn('privado', str(result))

    def test_ip_addresses_remain_addresses_not_official_domains(self):
        for url in ['http://127.0.0.1:8080/', 'https://[::1]/', 'http://192.168.1.1/']:
            with self.subTest(url=url):
                result = review_structure(url, 'utp')
                self.assertTrue(result['estructura']['es_ip'])
                self.assertEqual(result['comparacion']['estado'], 'no_coincide')

    def test_no_reference_still_explains_structure(self):
        result = review_structure('https://subdomain.example.co.uk/path', 'otra')
        self.assertEqual(result['estructura']['host'], 'subdomain.example.co.uk')
        self.assertIsNone(result['estructura']['subdominio_de_referencia'])
        self.assertEqual(result['comparacion']['estado'], 'sin_referencia')
        self.assertIsNone(result['comparacion']['referencia'])

    def test_uppercase_and_one_terminal_dns_dot_are_explicit(self):
        result = review_structure('HTTPS://WWW.UTP.AC.PA./', 'utp')
        self.assertEqual(result['estructura']['host'], 'www.utp.ac.pa')
        self.assertEqual(result['comparacion']['estado'], 'coincide')
        self.assertIn('punto_final', [note['codigo'] for note in result['observaciones']])

    def test_punycode_not_automatically_a_scam(self):
        result = review_structure('https://xn--bcher-kva.example/', 'utp')
        self.assertIn('punycode', [note['codigo'] for note in result['observaciones']])
        self.assertNotIn('score', result)

    def test_invalid_ambiguous_unsupported_or_truncated_input_is_rejected(self):
        cases = ['', None, 1, True, ' https://utp.ac.pa', 'https://utp.ac.pa ',
                 'https://utp.ac.pa\t.evil.example', '\nhttps://utp.ac.pa', 'https://utp.ac.pa\\@evil.example',
                 'javascript:alert(1)', 'mailto:user@utp.ac.pa', 'user@utp.ac.pa', '//user@utp.ac.pa', 'ftp://utp.ac.pa', 'file:///tmp/x',
                 'https:///utp.ac.pa', 'https://utp.ac.pa:abc/', 'https://utp.ac.pa:65536/',
                 'https://utp.ac.pa:/', 'https://utp..ac.pa/', 'https://%75tp.ac.pa/',
                 'https://utp.ac.pa…', 'https://utp.ac.pa/[ilegible]', 'https://utp.ac.pa/...',
                 'https://utp.ac.pa../', 'http://2130706433/', 'http://127.1/',
                 'https://banıstmo.com/', 'https://utp.ac.pa\x00.evil.example', 'https://utp.ac.pa/\u202etxt',
                 'https://utp.ac.pa/\u200b', 'https://utp.ac.pa/' + 'x' * 2048]
        for address in cases:
            with self.subTest(address=address), self.assertRaises(LinkInputError):
                review_structure(address, 'utp')

    def test_entity_and_version_are_not_inferred_or_coerced(self):
        for entity in ['unknown', None, True, []]:
            with self.subTest(entity=entity), self.assertRaises(LinkInputError):
                review_structure('https://utp.ac.pa', entity)
        with self.assertRaises(LinkInputError):
            review_structure('https://utp.ac.pa', 'utp', 'wrong')

    def test_review_has_no_network_side_effects(self):
        with patch('socket.getaddrinfo', side_effect=AssertionError('DNS prohibited')), patch('httpx.Client', side_effect=AssertionError('HTTP prohibited')):
            result = review_structure('http://127.0.0.1:8080/', 'utp')
        self.assertEqual(result['estado'], 'revisado')

    def test_responses_do_not_mutate_the_catalogue(self):
        plan = review_structure('https://utp.ac.pa', 'utp')
        plan['comparacion']['referencia']['dominio'] = 'changed'
        self.assertEqual(review_structure('https://utp.ac.pa', 'utp')['comparacion']['referencia']['dominio'], 'utp.ac.pa')

    def test_literal_candidates_are_deduplicated_without_repair(self):
        text = 'Visita https://utp.ac.pa/ruta. y https://utp.ac.pa/ruta. o www.bgeneral.com; correo persona@utp.ac.pa'
        self.assertEqual(extract_candidates(text), ['https://utp.ac.pa/ruta.', 'www.bgeneral.com;'])
        self.assertEqual(extract_candidates('https://utp. ac.pa'), ['https://utp.'])
        self.assertEqual(extract_candidates('Verificar cuenta'), [])
        self.assertEqual(extract_candidates('https://utp.ac.pa/' + 'x' * 2048), [])

    def test_criteria_tool_contract_is_preserved_and_link_tool_operates(self):
        self.assertEqual(obtener_criterios()['version'], '2026-12-04.1')
        self.assertEqual(revisar_estructura_enlace('https://utp.ac.pa', 'utp'), review_structure('https://utp.ac.pa', 'utp'))


class ClientTests(unittest.TestCase):
    def test_transport_payload_is_used_only_when_it_matches_the_expected_review(self):
        payload = review_structure('https://utp.ac.pa', 'utp')
        with patch('sera_cuento.link_client._request_review', new=AsyncMock(return_value=payload)):
            self.assertIs(load_link_review('https://utp.ac.pa', 'utp'), payload)

    def test_altered_url_source_comparison_or_extra_fields_are_rejected(self):
        original = review_structure('https://utp.ac.pa', 'utp')
        mutations = [lambda value: value.update(score=100),
                     lambda value: value['comparacion'].update(estado='no_coincide'),
                     lambda value: value['comparacion']['referencia'].update(fuente='javascript:alert(1)'),
                     lambda value: value['estructura'].update(host='evil.example')]
        for mutate in mutations:
            value = copy.deepcopy(original); mutate(value)
            with self.subTest(value=value), self.assertRaises(LinkReviewUnavailable):
                validate_review(value, 'https://utp.ac.pa', 'utp')

    def test_invalid_input_never_starts_a_subprocess(self):
        with patch('sera_cuento.link_client._request_review', new=AsyncMock()) as transport:
            with self.assertRaises(LinkInputError):
                load_link_review('mailto:user@utp.ac.pa', 'utp')
        transport.assert_not_called()

    def test_timeout_and_transport_errors_have_no_success_fallback(self):
        for error in [TimeoutError(), RuntimeError('private transport detail')]:
            with self.subTest(error=error), patch('sera_cuento.link_client._request_review', new=AsyncMock(side_effect=error)):
                with self.assertRaisesRegex(LinkReviewUnavailable, '^mcp_no_disponible$'):
                    load_link_review('https://utp.ac.pa', 'utp')

    def test_child_environment_excludes_api_keys_and_pythonpath(self):
        with patch.dict('os.environ', {'PATH': 'python', 'GEMINI_API_KEY': 'fake', 'PYTHONPATH': 'untrusted', 'PASSWORD': 'private'}, clear=True):
            self.assertEqual(_child_environment(), {'PATH': 'python', 'PYTHONUTF8': '1'})


class DummyEngine:
    def analyze(self, text, origin='texto'):
        return {'estado_analisis': 'evaluado', 'nivel_riesgo': 'bajo', 'causa': '', 'explicacion': 'Sin señales identificadas.', 'hallazgos': [], 'recomendaciones': [], 'advertencia': 'No garantiza seguridad.', 'origen': origin}


class LinkHttpTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'LINK_REVIEW_LOADER': review_structure}, engine=DummyEngine())
        self.client = self.app.test_client()
        with self.client.session_transaction() as session:
            session['csrf_token'] = 'test-token'

    def submit(self, **fields):
        data = {'csrf_token': 'test-token', 'direccion': 'https://utp.ac.pa', 'entidad': 'utp', 'confirmado': 'si', **fields}
        return self.client.post('/api/revisar-enlace', data=data)

    def test_confirmed_review_and_no_store(self):
        response = self.submit()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['comparacion']['estado'], 'coincide')
        self.assertEqual(response.headers['Cache-Control'], 'no-store')

    def test_confirmation_and_entity_are_required(self):
        for fields in [{'confirmado': 'no'}, {'entidad': ''}, {'direccion': ''}]:
            with self.subTest(fields=fields):
                self.assertEqual(self.submit(**fields).status_code, 422)

    def test_extra_fields_files_and_duplicates_are_rejected(self):
        self.assertEqual(self.submit(texto='not allowed').status_code, 422)
        self.assertEqual(self.submit(imagen=(io.BytesIO(b'not-image'), 'image.png')).status_code, 422)
        data = MultiDict([('csrf_token', 'test-token'), ('direccion', 'https://utp.ac.pa'), ('direccion', 'https://evil.example'), ('entidad', 'utp'), ('confirmado', 'si')])
        self.assertEqual(self.client.post('/api/revisar-enlace', data=data).status_code, 422)

    def test_csrf_host_and_origin_are_enforced(self):
        self.assertEqual(self.submit(csrf_token='wrong').status_code, 403)
        data = {'csrf_token': 'test-token', 'direccion': 'https://utp.ac.pa', 'entidad': 'utp', 'confirmado': 'si'}
        self.assertEqual(self.client.post('/api/revisar-enlace', data=data, headers={'Origin': 'https://evil.example'}).status_code, 403)
        self.assertEqual(self.client.post('/api/revisar-enlace', data=data, headers={'Host': 'evil.example'}).status_code, 403)

    def test_size_limit_has_a_link_specific_error(self):
        response = self.submit(direccion='x' * 20_000)
        self.assertEqual(response.status_code, 413)
        self.assertEqual(response.json['estado'], 'entrada_invalida')
        self.assertIn('16 KiB', response.json['mensaje'])

    def test_no_content_length_stream_is_also_limited(self):
        raw = b'csrf_token=test-token&direccion=' + b'x' * 20_000
        response = self.client.open('/api/revisar-enlace', method='POST', input_stream=io.BytesIO(raw), content_type='application/x-www-form-urlencoded', environ_overrides={'CONTENT_LENGTH': '', 'wsgi.input_terminated': True})
        self.assertEqual(response.status_code, 413)

    def test_failure_and_tampering_do_not_become_no_reference_or_success(self):
        for loader in [lambda *_: (_ for _ in ()).throw(TimeoutError('private')), lambda *_: {'estado': 'revisado'}]:
            app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'LINK_REVIEW_LOADER': loader}, engine=DummyEngine())
            client = app.test_client()
            with client.session_transaction() as session:
                session['csrf_token'] = 'test-token'
            response = client.post('/api/revisar-enlace', data={'csrf_token': 'test-token', 'direccion': 'https://utp.ac.pa', 'entidad': 'utp', 'confirmado': 'si'})
            self.assertEqual(response.status_code, 503)
            self.assertEqual(response.json['estado'], 'no_disponible')
            self.assertNotIn('private', str(response.json))

    def test_candidates_from_text_and_transcribed_image_are_optional_additive_data(self):
        text_response = self.client.post('/api/analizar', data={'csrf_token': 'test-token', 'texto': 'Visita https://utp.ac.pa/'}).json
        self.assertEqual(text_response['enlaces_detectados'], ['https://utp.ac.pa/'])
        with patch('sera_cuento.extract_text', return_value='Verifica https://utp.ac.pa/'), patch('sera_cuento.link_client._request_review', new=AsyncMock()) as transport:
            response = self.client.post('/api/analizar', data={'csrf_token': 'test-token', 'imagen': (io.BytesIO(b'fixture'), 'example.png')})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['enlaces_detectados'], ['https://utp.ac.pa/'])
        transport.assert_not_called()

    def test_link_busy_does_not_block_the_existing_analyzer(self):
        statuses = []
        holder = {}

        def loader(address, entity):
            with holder['app'].test_client() as nested:
                with nested.session_transaction() as session:
                    session['csrf_token'] = 'test-token'
                body = {'csrf_token': 'test-token', 'direccion': address, 'entidad': entity, 'confirmado': 'si'}
                statuses.append(nested.post('/api/revisar-enlace', data=body).status_code)
                statuses.append(nested.post('/api/analizar', data={'csrf_token': 'test-token', 'texto': 'Hola'}).status_code)
            return review_structure(address, entity)

        app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'LINK_REVIEW_LOADER': loader}, engine=DummyEngine())
        holder['app'] = app
        client = app.test_client()
        with client.session_transaction() as session:
            session['csrf_token'] = 'test-token'
        response = client.post('/api/revisar-enlace', data={'csrf_token': 'test-token', 'direccion': 'https://utp.ac.pa', 'entidad': 'utp', 'confirmado': 'si'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(statuses, [429, 200])
