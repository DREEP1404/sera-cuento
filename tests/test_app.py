"""Contratos HTTP de la demo; proveedor y OCR aislados, sin red ni claves reales."""
import io
import unittest
from unittest.mock import patch

from PIL import Image
from werkzeug.datastructures import MultiDict

from sera_cuento import create_app
from sera_cuento.engine import TechnicalError


def result(origin='texto'):
    return {
        'estado_analisis': 'evaluado', 'nivel_riesgo': 'bajo', 'causa': '',
        'explicacion': 'No se observa una petición preocupante.', 'hallazgos': [],
        'recomendaciones': ['Verifica por un contacto conocido si tienes dudas.'],
        'advertencia': 'Bajo no significa mensaje seguro.', 'origen': origin,
    }


class FakeEngine:
    def __init__(self):
        self.calls = []
        self.error = None

    def analyze(self, text, origin='texto'):
        self.calls.append((text, origin))
        if self.error:
            raise self.error
        return result(origin)


def png_bytes():
    stream = io.BytesIO()
    Image.new('RGB', (20, 20), 'white').save(stream, format='PNG')
    return stream.getvalue()


class AppContractTests(unittest.TestCase):
    def setUp(self):
        self.engine = FakeEngine()
        self.app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only-key'}, engine=self.engine)
        self.client = self.app.test_client()
        with self.client.session_transaction() as session:
            session['csrf_token'] = 'test-csrf'

    def submit(self, **fields):
        return self.client.post('/api/analizar', data={'csrf_token': 'test-csrf', **fields})

    def assert_no_evaluation(self, response):
        self.assertEqual(response.status_code, 422)
        self.assertNotEqual(response.get_json().get('nivel_riesgo'), 'bajo')
        self.assertFalse(self.engine.calls)

    def test_home_explains_orientation_and_has_csrf(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'csrf_token', response.data)
        self.assertIn('no certifica que un mensaje sea auténtico', response.get_data(as_text=True))

    def test_legacy_help_redirects_to_home_without_analysis(self):
        response = self.client.get('/como-funciona')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers['Location'], '/')
        self.assertEqual(self.client.get(response.headers['Location']).status_code, 200)
        self.assertFalse(self.engine.calls)

    def test_text_runs_without_image(self):
        response = self.submit(texto='Tenemos clase mañana.')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['nivel_riesgo'], 'bajo')
        self.assertEqual(self.engine.calls, [('Tenemos clase mañana.', 'texto')])

    def test_empty_input_rejected_before_engine(self):
        self.assert_no_evaluation(self.submit(texto='  \n '))

    def test_text_limit_rejected_without_truncation(self):
        self.assert_no_evaluation(self.submit(texto='a' * 6001))

    def test_text_boundary_is_accepted(self):
        response = self.submit(texto='á' * 6000)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(self.engine.calls[0][0]), 6000)

    def test_two_modalities_rejected(self):
        self.assert_no_evaluation(self.submit(texto='Mensaje', imagen=(io.BytesIO(png_bytes()), 'captura.png')))

    def test_csrf_is_required(self):
        response = self.client.post('/api/analizar', data={'texto': 'Mensaje'})
        self.assertEqual(response.status_code, 403)
        self.assertFalse(self.engine.calls)

    def test_wrong_csrf_is_rejected(self):
        response = self.client.post('/api/analizar', data={'csrf_token': 'wrong', 'texto': 'Mensaje'})
        self.assertEqual(response.status_code, 403)
        self.assertFalse(self.engine.calls)

    def test_unicode_csrf_is_rejected_without_server_error(self):
        response = self.client.post('/api/analizar', data={'csrf_token': 'ñ-token', 'texto': 'Mensaje'})
        self.assertEqual(response.status_code, 403)
        self.assertFalse(self.engine.calls)

    def test_duplicate_text_fields_rejected_without_choosing_one(self):
        fields = MultiDict([('csrf_token', 'test-csrf'), ('texto', 'Uno'), ('texto', 'Otro')])
        response = self.client.post('/api/analizar', data=fields)
        self.assert_no_evaluation(response)

    def test_external_host_is_rejected(self):
        response = self.client.get('/api/estado', headers={'Host': 'untrusted.example'})
        self.assertEqual(response.status_code, 403)

    def test_cross_origin_request_does_not_reach_engine(self):
        response = self.client.post('/api/analizar', data={'csrf_token': 'test-csrf', 'texto': 'Mensaje'},
                                    headers={'Origin': 'https://untrusted.example'})
        self.assertEqual(response.status_code, 403)
        self.assertFalse(self.engine.calls)

    def test_corrupt_image_rejected(self):
        self.assert_no_evaluation(self.submit(imagen=(io.BytesIO(b'not a png'), 'captura.png')))

    def test_unsupported_image_format_rejected(self):
        stream = io.BytesIO()
        Image.new('RGB', (20, 20)).save(stream, format='GIF')
        self.assert_no_evaluation(self.submit(imagen=(io.BytesIO(stream.getvalue()), 'captura.gif')))

    def test_valid_image_uses_same_engine_with_ocr_origin(self):
        with patch('sera_cuento.extract_text', return_value='Texto extraído de prueba.') as ocr:
            response = self.submit(imagen=(io.BytesIO(png_bytes()), 'captura.png'))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(ocr.called)
        self.assertEqual(self.engine.calls, [('Texto extraído de prueba.', 'imagen')])

    def test_empty_ocr_is_insufficient_evidence_not_low_or_technical_failure(self):
        with patch('sera_cuento.extract_text', return_value=' \n '):
            response = self.submit(imagen=(io.BytesIO(png_bytes()), 'captura.png'))
        data = response.get_json()
        self.assertEqual(data['estado_analisis'], 'evidencia_insuficiente')
        self.assertEqual(data['nivel_riesgo'], 'indeterminado')
        self.assertFalse(self.engine.calls)

    def test_ocr_text_limit_rejected_without_silent_truncation(self):
        with patch('sera_cuento.extract_text', return_value='a' * 6001):
            response = self.submit(imagen=(io.BytesIO(png_bytes()), 'captura.png'))
        self.assert_no_evaluation(response)

    def test_invalid_image_does_not_leave_analyzer_busy(self):
        first = self.submit(imagen=(io.BytesIO(b'not a png'), 'captura.png'))
        self.assertEqual(first.status_code, 422)
        second = self.submit(texto='Mensaje después del error.')
        self.assertEqual(second.status_code, 200)
        self.assertEqual(self.engine.calls, [('Mensaje después del error.', 'texto')])

    def test_timeout_is_explicit_technical_failure(self):
        self.engine.error = TechnicalError('api_timeout')
        response = self.submit(texto='Mensaje sintético.')
        self.assertIn(response.status_code, (503, 504))
        data = response.get_json()
        self.assertEqual(data['estado_analisis'], 'fallo_tecnico')
        self.assertEqual(data['nivel_riesgo'], 'indeterminado')
        self.assertTrue(data['causa'])
        self.assertEqual(data['hallazgos'], [])

    def test_unexpected_exception_does_not_expose_internal_details(self):
        sentinel = 'private-error-detail-do-not-render'
        self.engine.error = ValueError(sentinel)
        response = self.submit(texto='Mensaje sintético.')
        self.assertEqual(response.status_code, 503)
        self.assertNotIn(sentinel, response.get_data(as_text=True))
        self.assertEqual(response.get_json()['nivel_riesgo'], 'indeterminado')

    def test_status_does_not_expose_key(self):
        sentinel = 'private-test-sentinel-do-not-render'
        with patch.dict('os.environ', {'GEMINI_API_KEY': sentinel}):
            response = self.client.get('/api/estado')
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(sentinel, response.get_data(as_text=True))
        data = response.get_json()
        self.assertIsInstance(data['gemini_configurada'], bool)
        self.assertIsInstance(data['ocr_disponible'], bool)

    def test_api_result_not_cached(self):
        response = self.submit(texto='Mensaje sintético.')
        self.assertIn('no-store', response.headers.get('Cache-Control', ''))

    def test_oversized_request_rejected_before_engine(self):
        response = self.client.post('/api/analizar', data=b'x' * (6 * 1024 * 1024),
                                    content_type='application/octet-stream')
        try:
            self.assertEqual(response.status_code, 413)
            self.assertFalse(self.engine.calls)
        finally:
            response.close()
            response.request.environ['wsgi.input'].close()


    def test_low_risk_text_keeps_bare_domain_available_for_confirmation(self):
        message = 'entra aquí para mas informacion->>> xnxx.com'
        response = self.submit(texto=message)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['nivel_riesgo'], 'bajo')
        self.assertEqual(response.get_json()['enlaces_detectados'], ['xnxx.com'])
        self.assertEqual(self.engine.calls, [(message, 'texto')])

    def test_image_transcription_can_supply_bare_domain_without_lookup(self):
        with patch('sera_cuento.extract_text', return_value='Más información: example.com'):
            response = self.submit(imagen=(io.BytesIO(png_bytes()), 'captura.png'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['origen'], 'imagen')
        self.assertEqual(response.get_json()['enlaces_detectados'], ['example.com'])

    def test_text_without_links_does_not_offer_reputation_followup(self):
        for message in ['Hola hermano', 'A', 'Hoy comí arroz con pollo.', 'persona@example.com', 'captura.png']:
            with self.subTest(message=message):
                self.assertEqual(self.submit(texto=message).get_json()['enlaces_detectados'], [])


if __name__ == '__main__':
    unittest.main()
