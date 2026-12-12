"""Deterministic recovery catalogue and MCP boundary, without provider/network calls."""
import copy
import itertools
import json
import os
import unittest
from types import SimpleNamespace
from unittest.mock import ANY, AsyncMock, patch
from urllib.parse import urlsplit

from sera_cuento.recovery import (
    RecoveryUnavailable, _decode_response, child_environment,
    load_orientation, validate_orientation,
)
from sera_cuento.recovery_catalogue import RECOVERY_VERSION, SITUATIONS, build_orientation
from sera_cuento.mcp_server import obtener_criterios, obtener_orientacion_posterior
from sera_cuento.criteria import VERSION as CRITERIA_VERSION


class RecoveryCatalogueTests(unittest.TestCase):
    def test_every_nonempty_combination_has_ordered_unique_sourced_steps(self):
        for size in range(1, len(SITUATIONS) + 1):
            for selected in itertools.combinations(SITUATIONS, size):
                with self.subTest(selected=selected):
                    plan = build_orientation(list(selected))
                    self.assertEqual(plan['estado'], 'orientacion')
                    self.assertEqual(plan['version'], RECOVERY_VERSION)
                    self.assertEqual(plan['situaciones'], list(selected))
                    self.assertEqual(plan, build_orientation(list(reversed(selected))))
                    steps = plan['pasos']
                    self.assertGreaterEqual(len(steps), 1)
                    self.assertLessEqual(len(steps), 12)
                    self.assertEqual(len(steps), len({step['id'] for step in steps}))
                    self.assertEqual([step['prioridad'] for step in steps], sorted(step['prioridad'] for step in steps))
                    sources = {source['id']: source for source in plan['fuentes']}
                    for step in steps:
                        self.assertTrue(step['titulo'].strip())
                        self.assertTrue(step['descripcion'].strip())
                        self.assertTrue(step['fuentes'])
                        self.assertLessEqual(set(step['fuentes']), set(sources))
                    for source in sources.values():
                        parsed = urlsplit(source['url'])
                        self.assertEqual(parsed.scheme, 'https')
                        self.assertIn(parsed.hostname, {'www.bgeneral.com', 'consumer.ftc.gov', 'support.google.com'})
                        self.assertIsNone(parsed.username)
                        self.assertEqual(source['revisado_en'], '2026-12-12')

    def test_just_opening_a_link_does_not_claim_password_payment_or_installation(self):
        ids = {step['id'] for step in build_orientation(['abri_enlace'])['pasos']}
        self.assertEqual(ids, {'detener_contacto', 'revisar_enlace_abierto', 'conservar_evidencia'})

    def test_download_is_distinct_from_installation_and_combination_deduplicates_scan(self):
        downloaded = {step['id'] for step in build_orientation(['descargue_archivo'])['pasos']}
        installed = {step['id'] for step in build_orientation(['descargue_archivo', 'instale_aplicacion'])['pasos']}
        self.assertIn('revisar_descarga', downloaded)
        self.assertNotIn('proteger_dispositivo', downloaded)
        self.assertIn('proteger_dispositivo', installed)
        self.assertNotIn('revisar_descarga', installed)

    def test_payment_contact_precedes_access_recovery_when_both_selected(self):
        steps = [step['id'] for step in build_orientation(['comparti_acceso', 'envie_dinero'])['pasos']]
        self.assertLess(steps.index('contactar_pago'), steps.index('proteger_acceso'))
        self.assertEqual(steps.count('conservar_evidencia'), 1)

    def test_bad_selections_and_versions_are_rejected_without_coercion(self):
        invalid = [None, 'abri_enlace', (), [], [True], [1], [''], ['http://example.test'],
                   ['abri_enlace', 'abri_enlace'], list(SITUATIONS) + ['abri_enlace']]
        for selected in invalid:
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                build_orientation(selected)
        for version in [None, True, 1, 'unavailable']:
            with self.subTest(version=version), self.assertRaises(ValueError):
                build_orientation(['abri_enlace'], version=version)

    def test_returned_data_cannot_mutate_catalogue_for_next_request(self):
        plan = build_orientation(['abri_enlace'])
        plan['pasos'][0]['titulo'] = 'modified'
        plan['pasos'][0]['fuentes'].clear()
        plan['fuentes'][0]['url'] = 'https://example.test/'
        fresh = build_orientation(['abri_enlace'])
        self.assertNotEqual(fresh['pasos'][0]['titulo'], 'modified')
        self.assertTrue(fresh['pasos'][0]['fuentes'])
        self.assertNotEqual(fresh['fuentes'][0]['url'], 'https://example.test/')

    def test_both_mcp_tools_keep_their_versioned_contracts(self):
        self.assertEqual(obtener_criterios()['version'], CRITERIA_VERSION)
        self.assertEqual(obtener_orientacion_posterior(['abri_enlace']), build_orientation(['abri_enlace']))
        with self.assertRaises(ValueError):
            obtener_orientacion_posterior(['abri_enlace'], version='wrong')


class RecoveryTransportTests(unittest.TestCase):
    def test_child_environment_does_not_forward_credentials_or_pythonpath(self):
        sample = {'PATH': 'os-path', 'SYSTEMROOT': 'system', 'GEMINI_API_KEY': 'not-a-real-key',
                  'GOOGLE_APPLICATION_CREDENTIALS': 'private-file', 'PASSWORD': 'hidden', 'PYTHONPATH': 'untrusted'}
        with patch.dict(os.environ, sample, clear=True):
            actual = child_environment()
        self.assertEqual(actual, {'PATH': 'os-path', 'SYSTEMROOT': 'system', 'PYTHONUTF8': '1'})

    def test_structured_and_text_tool_responses_are_supported(self):
        plan = build_orientation(['abri_enlace'])
        response = SimpleNamespace(isError=False, structuredContent=plan, content=[])
        self.assertIs(_decode_response(response), plan)
        response.structuredContent = None
        response.content = [SimpleNamespace(type='text', text=json.dumps(plan))]
        self.assertEqual(_decode_response(response), plan)

    def test_tool_error_never_becomes_a_success(self):
        response = SimpleNamespace(isError=True, structuredContent=build_orientation(['abri_enlace']), content=[])
        with self.assertRaises(RecoveryUnavailable):
            _decode_response(response)

    def test_altered_content_url_version_selection_and_extra_fields_are_rejected(self):
        baseline = build_orientation(['abri_enlace'])
        mutations = [lambda p: p.update(version='wrong'), lambda p: p.update(situaciones=['envie_dinero']),
                     lambda p: p.update(score=100), lambda p: p['pasos'][0].update(descripcion='unreviewed text'),
                     lambda p: p['fuentes'][0].update(url='javascript:alert(1)'),
                     lambda p: p['pasos'][0].update(prioridad=float(p['pasos'][0]['prioridad']))]
        for mutate in mutations:
            payload = copy.deepcopy(baseline)
            mutate(payload)
            with self.subTest(payload=payload), self.assertRaises(RecoveryUnavailable):
                validate_orientation(payload, ['abri_enlace'])

    def test_loader_returns_actual_mcp_payload_after_validation(self):
        plan = build_orientation(['abri_enlace', 'comparti_acceso'])
        with patch('sera_cuento.recovery._request_orientation', new=AsyncMock(return_value=plan)) as request:
            actual = load_orientation(['comparti_acceso', 'abri_enlace'])
        self.assertIs(actual, plan)
        request.assert_awaited_once_with(['abri_enlace', 'comparti_acceso'], ANY)

    def test_timeout_transport_error_or_altered_plan_has_no_local_fallback(self):
        for error in [TimeoutError(), RuntimeError('private transport detail')]:
            with self.subTest(error=type(error).__name__), patch('sera_cuento.recovery._request_orientation', new=AsyncMock(side_effect=error)):
                with self.assertRaisesRegex(RecoveryUnavailable, '^mcp_no_disponible$'):
                    load_orientation(['abri_enlace'])
        with patch('sera_cuento.recovery._request_orientation', new=AsyncMock(return_value={'estado': 'orientacion'})):
            with self.assertRaises(RecoveryUnavailable):
                load_orientation(['abri_enlace'])

    def test_invalid_selection_does_not_start_mcp(self):
        with patch('sera_cuento.recovery._request_orientation', new=AsyncMock()) as request:
            with self.assertRaises(ValueError):
                load_orientation(['unknown'])
        request.assert_not_called()
