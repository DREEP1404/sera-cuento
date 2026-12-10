"""Extracción visual Gemini aislada: sin clave real, red ni archivos de captura."""
import base64
import io
import json
import unittest
from unittest.mock import MagicMock, patch

import httpx
from PIL import Image

from sera_cuento import ocr
from sera_cuento.provider import ProviderError


def image_bytes(format='PNG', exif=False):
    stream = io.BytesIO()
    with Image.new('RGB', (24, 16), 'white') as image:
        options = {}
        if exif:
            metadata = image.getexif()
            metadata[270] = 'private-test-metadata'
            options['exif'] = metadata
        image.save(stream, format=format, **options)
    return stream.getvalue()


def gemini_response(transcription=None, status=200, finish='STOP', raw=None):
    if raw is None:
        raw = json.dumps(transcription or {'texto': 'Texto extraído.', 'legible': True})
    response = MagicMock()
    response.status_code = status
    response.json.return_value = {'candidates': [{'finishReason': finish,
                                                 'content': {'parts': [{'text': raw}]}}]}
    return response


class VisionAdapterTests(unittest.TestCase):
    def setUp(self):
        key_patch = patch('sera_cuento.ocr.api_key', return_value='synthetic-key-for-tests')
        self.key = key_patch.start()
        self.addCleanup(key_patch.stop)
        client_patch = patch('sera_cuento.ocr.httpx.Client')
        self.client_class = client_patch.start()
        self.addCleanup(client_patch.stop)
        self.client = self.client_class.return_value.__enter__.return_value
        self.client.post.return_value = gemini_response()

    def test_png_and_jpeg_send_normalized_image_to_fixed_endpoint(self):
        for format in ('PNG', 'JPEG'):
            with self.subTest(format=format):
                self.assertEqual(ocr.extract_text(image_bytes(format)), 'Texto extraído.')
                args, kwargs = self.client.post.call_args
                self.assertEqual(args[0], 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent')
                self.assertNotIn('synthetic-key-for-tests', args[0])
                self.assertEqual(kwargs['headers']['x-goog-api-key'], 'synthetic-key-for-tests')
                parts = kwargs['json']['contents'][0]['parts']
                inline = next(part['inlineData'] for part in parts if 'inlineData' in part)
                self.assertEqual(inline['mimeType'], 'image/jpeg')
                with Image.open(io.BytesIO(base64.b64decode(inline['data'], validate=True))) as sent:
                    self.assertEqual(sent.format, 'JPEG')
                    self.assertEqual(sent.size, (24, 16))
                self.assertNotIn('tools', kwargs['json'])
                self.assertFalse(self.client_class.call_args.kwargs['follow_redirects'])
                self.assertFalse(self.client_class.call_args.kwargs['trust_env'])

    def test_exif_metadata_not_sent_to_provider(self):
        ocr.extract_text(image_bytes('JPEG', exif=True))
        payload = self.client.post.call_args.kwargs['json']
        inline = next(p['inlineData'] for p in payload['contents'][0]['parts'] if 'inlineData' in p)
        with Image.open(io.BytesIO(base64.b64decode(inline['data']))) as sent:
            self.assertFalse(sent.getexif())

    def test_timeout_becomes_unavailable_without_provider_details(self):
        self.client.post.side_effect = httpx.ReadTimeout('private-timeout-detail')
        with self.assertRaises(ocr.OCRUnavailable) as raised:
            ocr.extract_text(image_bytes())
        self.assertNotIn('private-timeout-detail', str(raised.exception))

    def test_rate_limit_and_auth_error_do_not_return_transcription(self):
        for status in (429, 401, 403, 500):
            with self.subTest(status=status):
                self.client.post.return_value = gemini_response(status=status)
                with self.assertRaises(ocr.OCRUnavailable):
                    ocr.extract_text(image_bytes())

    def test_invalid_json_is_not_usable_transcription(self):
        self.client.post.return_value = gemini_response(raw='this is not JSON')
        with self.assertRaises(ocr.OCRUnavailable):
            ocr.extract_text(image_bytes())

    def test_wrong_field_types_are_rejected(self):
        self.client.post.return_value = gemini_response({'texto': 123, 'legible': 'true'})
        with self.assertRaises(ocr.OCRUnavailable):
            ocr.extract_text(image_bytes())

    def test_extra_model_fields_are_rejected(self):
        self.client.post.return_value = gemini_response({'texto': 'Texto.', 'legible': True, 'certeza': 99})
        with self.assertRaises(ocr.OCRUnavailable):
            ocr.extract_text(image_bytes())

    def test_illegible_discards_any_proposed_text(self):
        self.client.post.return_value = gemini_response({'texto': 'Texto potencialmente inventado.', 'legible': False})
        self.assertEqual(ocr.extract_text(image_bytes()), '')

    def test_truncated_or_blocked_response_is_not_usable(self):
        for finish in ('MAX_TOKENS', 'SAFETY'):
            with self.subTest(finish=finish):
                self.client.post.return_value = gemini_response(finish=finish)
                with self.assertRaises(ocr.OCRUnavailable):
                    ocr.extract_text(image_bytes())

    def test_missing_key_does_not_send_image(self):
        self.key.side_effect = ProviderError('api_sin_clave')
        with self.assertRaises(ocr.OCRUnavailable):
            ocr.extract_text(image_bytes())
        self.client.post.assert_not_called()

    def test_corrupt_capture_is_rejected_before_http_client(self):
        with self.assertRaises(ocr.InvalidImage):
            ocr.extract_text(b'invalid-image')
        self.client_class.assert_not_called()

    def test_gif_is_rejected_before_http_client(self):
        with self.assertRaises(ocr.InvalidImage):
            ocr.extract_text(image_bytes('GIF'))
        self.client_class.assert_not_called()

    def test_decoded_pixel_limit_is_checked_before_upload(self):
        stream = io.BytesIO()
        with Image.new('L', (4000, 3001)) as image:
            image.save(stream, format='PNG')
        with self.assertRaises(ocr.InvalidImage):
            ocr.extract_text(stream.getvalue())
        self.client_class.assert_not_called()

    def test_availability_only_reports_key_presence(self):
        self.assertTrue(ocr.ocr_available())
        self.key.side_effect = ProviderError('api_sin_clave')
        self.assertFalse(ocr.ocr_available())
        self.client_class.assert_not_called()


if __name__ == '__main__':
    unittest.main()
