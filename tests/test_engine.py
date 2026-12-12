"""Validación del coordinador con proveedor falso: no evalúa precisión de Gemini."""
import copy
import unittest

from sera_cuento.criteria import catalogue
from sera_cuento.engine import Engine, TechnicalError, redact_sensitive, validate_output
from sera_cuento.provider import ProviderError


def low():
    return {'estado_analisis': 'evaluado', 'nivel_riesgo': 'bajo', 'causa': '',
            'explicacion': 'No se observa una solicitud preocupante en este contenido.', 'hallazgos': []}


def high(evidence='Envíame tu contraseña'):
    return {'estado_analisis': 'evaluado', 'nivel_riesgo': 'alto', 'causa': '',
            'explicacion': 'Pide entregar un secreto de acceso a otra persona.',
            'hallazgos': [{'indicador': 'I-01', 'evidencia': evidence,
                          'explicacion': 'Solicita compartir la contraseña.',
                          'limitaciones': 'No se confirma identidad ni fraude.',
                          'recomendacion': 'No entregar secretos.'}]}


class FakeProvider:
    def __init__(self, outputs=None, error=None):
        self.outputs = outputs or [low(), low()]
        self.calls = []
        self.error = error

    def generate(self, text, criteria, draft=None):
        self.calls.append((text, criteria, draft))
        if self.error:
            raise self.error
        return copy.deepcopy(self.outputs[len(self.calls) - 1])


class GroundedValidationTests(unittest.TestCase):
    def test_invented_evidence_is_rejected(self):
        with self.assertRaises(TechnicalError):
            validate_output(high('envía tu PIN'), 'Solo hay un recordatorio de clase.')

    def test_visible_evidence_is_preserved_exactly(self):
        payload = high()
        self.assertEqual(validate_output(payload, 'Envíame tu contraseña por este chat.'), payload)

    def test_unknown_indicator_is_rejected(self):
        payload = high()
        payload['hallazgos'][0]['indicador'] = 'I-99'
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Envíame tu contraseña')

    def test_risk_requires_evidence(self):
        payload = low()
        payload['nivel_riesgo'] = 'alto'
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Mensaje')

    def test_insufficient_evidence_requires_indeterminate(self):
        payload = low()
        payload.update(estado_analisis='evidencia_insuficiente', causa='Falta contexto.')
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Mensaje')

    def test_indeterminate_is_not_a_completed_evaluation(self):
        payload = low()
        payload['nivel_riesgo'] = 'indeterminado'
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Mensaje')

    def test_low_cannot_include_danger_finding(self):
        payload = high()
        payload['nivel_riesgo'] = 'bajo'
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Envíame tu contraseña')

    def test_arbitrary_score_field_is_rejected(self):
        payload = low()
        payload['score'] = 90
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Mensaje')

    def test_generated_percentage_is_rejected(self):
        payload = low()
        payload['explicacion'] = 'Esto es fraude con 99% de certeza.'
        with self.assertRaises(TechnicalError):
            validate_output(payload, 'Mensaje')

    def test_quoted_percentage_is_not_mistaken_for_model_confidence(self):
        payload = high('Ganaste un premio del 50%')
        self.assertEqual(validate_output(payload, 'Ganaste un premio del 50%'), payload)

    def test_explaining_a_discount_percentage_is_not_a_confidence_score(self):
        payload = low()
        payload['explicacion'] = 'El mensaje anuncia un descuento del 50%, sin exigir secretos ni pagos por premios.'
        self.assertEqual(validate_output(payload, 'Descuento del 50% en frutas.'), payload)


class CoordinatorTests(unittest.TestCase):
    def test_unverified_domain_claims_never_reach_public_narrative(self):
        text = ('Tu cuenta será deshabilitada. Actualiza tus datos en '
                'https://acceso-campus.example/ para conservarla.')
        payload = high('https://acceso-campus.example/')
        payload['nivel_riesgo'] = 'medio'
        payload['hallazgos'][0]['indicador'] = 'I-05'
        invented = ('El dominio externo no corresponde a una plataforma de correo '
                    'estándar o reconocida. Se verificó que es fraudulento.')
        payload['explicacion'] = payload['causa'] = invented
        for field in ('explicacion', 'limitaciones', 'recomendacion'):
            payload['hallazgos'][0][field] = invented
        result = Engine(FakeProvider([payload, payload]), catalogue).analyze(text)
        self.assertNotIn(invented, repr(result))
        self.assertEqual(result['hallazgos'][0]['evidencia'], 'https://acceso-campus.example/')
        self.assertEqual(result['nivel_riesgo'], 'medio')
        self.assertIn('terminación de un enlace', result['hallazgos'][0]['limitaciones'])
        self.assertTrue(result['hallazgos'][0]['fuentes'])
        self.assertNotIn('Inconsistencia visible', result['explicacion'])
        self.assertIn('no demuestra una inconsistencia', result['hallazgos'][0]['explicacion'])

    def test_public_low_and_insufficient_narratives_are_controlled(self):
        for insufficient in (False, True):
            with self.subTest(insufficient=insufficient):
                payload = low()
                invented = 'El remitente es auténtico y el enlace es seguro.'
                payload.update(explicacion=invented, causa=invented)
                if insufficient:
                    payload.update(estado_analisis='evidencia_insuficiente',
                                   nivel_riesgo='indeterminado')
                result = Engine(FakeProvider([payload, payload]), catalogue).analyze('Envíame el código.')
                self.assertNotIn(invented, repr(result))
                self.assertEqual(result['estado_analisis'], payload['estado_analisis'])

    def test_all_indicators_keep_quotes_and_do_not_publish_model_prose(self):
        for indicator in catalogue()['indicadores']:
            with self.subTest(indicator=indicator['id']):
                payload = high()
                payload['hallazgos'][0]['indicador'] = indicator['id']
                payload['hallazgos'][0]['explicacion'] = 'AFIRMACION_EXTERNA_NO_VERIFICADA'
                result = Engine(FakeProvider([payload, payload]), catalogue).analyze('Envíame tu contraseña')
                self.assertNotIn('AFIRMACION_EXTERNA_NO_VERIFICADA', repr(result))
                finding = result['hallazgos'][0]
                self.assertEqual(finding['evidencia'], 'Envíame tu contraseña')
                for field in ('explicacion', 'limitaciones', 'recomendacion'):
                    self.assertTrue(finding[field].strip())

    def test_two_passes_review_same_protected_input(self):
        provider = FakeProvider()
        result = Engine(provider=provider, criteria_loader=catalogue).analyze('Recordatorio de clase.')
        self.assertEqual(len(provider.calls), 2)
        self.assertIsNone(provider.calls[0][2])
        self.assertEqual(provider.calls[1][2], low())
        self.assertEqual(provider.calls[0][0], provider.calls[1][0])
        self.assertEqual(result['nivel_riesgo'], 'bajo')
        self.assertIn('bajo no significa', result['advertencia'].lower())

    def test_known_sensitive_data_is_not_sent_to_provider(self):
        provider = FakeProvider()
        original = 'Mi correo es persona@example.test y mi código de acceso es 123456.'
        result = Engine(provider=provider, criteria_loader=catalogue).analyze(original)
        for sent, _, _ in provider.calls:
            self.assertNotIn('persona@example.test', sent)
            self.assertNotIn('123456', sent)
        self.assertTrue(result['datos_protegidos'])
        self.assertNotIn('persona@example.test', repr(result))

    def test_invalid_first_pass_stops_before_review(self):
        provider = FakeProvider([high('evidencia inexistente')])
        with self.assertRaises(TechnicalError):
            Engine(provider=provider, criteria_loader=catalogue).analyze('Recordatorio de clase.')
        self.assertEqual(len(provider.calls), 1)

    def test_review_is_validated_again(self):
        provider = FakeProvider([low(), high('evidencia inexistente')])
        with self.assertRaises(TechnicalError):
            Engine(provider=provider, criteria_loader=catalogue).analyze('Recordatorio de clase.')
        self.assertEqual(len(provider.calls), 2)

    def test_provider_failure_is_not_low(self):
        provider = FakeProvider(error=ProviderError('api_timeout'))
        with self.assertRaises(TechnicalError) as captured:
            Engine(provider=provider, criteria_loader=catalogue).analyze('Mensaje')
        self.assertEqual(captured.exception.code, 'api_timeout')

    def test_blank_input_does_not_invoke_provider(self):
        provider = FakeProvider()
        result = Engine(provider=provider, criteria_loader=catalogue).analyze(' \n ')
        self.assertEqual(result['estado_analisis'], 'evidencia_insuficiente')
        self.assertEqual(result['nivel_riesgo'], 'indeterminado')
        self.assertFalse(provider.calls)

    def test_public_recommendation_comes_from_controlled_catalogue(self):
        provider = FakeProvider([high(), high()])
        result = Engine(provider=provider, criteria_loader=catalogue).analyze('Envíame tu contraseña')
        expected = next(i['recomendacion'] for i in catalogue()['indicadores'] if i['id'] == 'I-01')
        self.assertEqual(result['hallazgos'][0]['recomendacion'], expected)
        self.assertIn(expected, result['recomendaciones'])
        self.assertTrue(result['hallazgos'][0]['fuentes'])

    def test_url_query_values_are_protected_without_visiting_destination(self):
        original = 'https://destino.example/acceso?email=persona%40example.test&token=secreto'
        protected = redact_sensitive(original)
        self.assertIn('destino.example/acceso', protected)
        self.assertNotIn('persona', protected)
        self.assertNotIn('secreto', protected)

    def test_literal_placeholder_like_input_does_not_turn_into_a_url(self):
        original = 'ZZURLTEMP0ZZ https://destino.example'
        self.assertEqual(redact_sensitive(original), original)


if __name__ == '__main__':
    unittest.main()
