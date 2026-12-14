"""Input and extraction regression tests; no target lookup."""
import unittest
from unittest.mock import patch
from sera_cuento.link_structure import LinkInputError, extract_candidates
from sera_cuento.link_reputation import validate_address


class InputTests(unittest.TestCase):
    def test_candidates_preserve_literal_spelling_and_do_not_repair_ocr(self):
        self.assertEqual(extract_candidates('Visita https://utp.ac.pa/ruta. y https://utp.ac.pa/ruta. o www.bgeneral.com;'), ['https://utp.ac.pa/ruta.', 'www.bgeneral.com;'])
        self.assertEqual(extract_candidates('https://utp. ac.pa'), ['https://utp.'])
        self.assertEqual(extract_candidates('Verificar cuenta'), [])
        self.assertEqual(extract_candidates('https://utp.ac.pa/' + 'x'*2048), [])

    def test_invalid_ambiguous_unsupported_or_truncated_input_rejected(self):
        cases = ['', None, 1, True, ' https://utp.ac.pa', 'https://utp.ac.pa ',
                 'https://utp.ac.pa\t.evil.example', 'javascript:alert(1)', 'mailto:x@utp.ac.pa',
                 'ftp://utp.ac.pa', 'https:///utp.ac.pa', 'https://utp.ac.pa:abc/',
                 'https://utp.ac.pa:65536/', 'https://utp.ac.pa:/', 'https://utp..ac.pa/',
                 'https://%75tp.ac.pa/', 'https://utp.ac.pa…', 'https://utp.ac.pa/[ilegible]',
                 'https://utp.ac.pa/...', 'https://utp.ac.pa../', 'http://2130706433/', 'http://127.1/',
                 'https://banıstmo.com/', 'https://utp.ac.pa/\u202etxt', 'https://utp.ac.pa/'+'x'*2048]
        for address in cases:
            with self.subTest(address=address), self.assertRaises(LinkInputError): validate_address(address)

    def test_different_domains_and_private_ips_are_data_not_network_destinations(self):
        for address in ['https://www.utp.ac.pa/', 'https://validatpanautp.gt.tc/', 'http://127.0.0.1:8080/', 'https://[::1]/']:
            with self.subTest(address=address): self.assertEqual(validate_address(address),address)


    def test_reported_bare_domain_with_arrow(self):
        self.assertEqual(extract_candidates('entra aquí para mas informacion->>> xnxx.com'), ['xnxx.com'])

    def test_bare_domains_keep_original_spelling_and_components(self):
        cases = {
            'Más información: UTP.ac.pa': ['UTP.ac.pa'],
            'Ve a example.com:8443/ruta?a=1#parte': ['example.com:8443/ruta?a=1#parte'],
            'Abre (example.com), luego example.org.': ['example.com', 'example.org'],
            'example.com example.com https://example.org/ www.example.net': ['example.com', 'https://example.org/', 'www.example.net'],
            'Revisa xn--bcher-kva.de': ['xn--bcher-kva.de'],
            'Consulta tienda.online o ayuda.com.pa': ['tienda.online', 'ayuda.com.pa'],
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(extract_candidates(text), expected)

    def test_non_links_are_not_promoted_to_bare_domains(self):
        cases = ['Hola hermano', 'Hoy comí arroz con pollo.', 'A',
                 'persona@example.com', 'persona.nombre@example.com',
                 'captura.png documento.pdf estilos.css script.js',
                 'versión 1.2.3 e IP 127.0.0.1', 'example . com',
                 'example.c0m', 'example..com', '-example.com', 'example-.com',
                 'example.com.invalidtld', 'ftp://example.com', 'mailto:example.com',
                 '/carpeta/example.com', 'example.com@otro.org', 'banco.cоm']
        for text in cases:
            with self.subTest(text=text):
                self.assertEqual(extract_candidates(text), [])

    def test_bare_domains_do_not_duplicate_explicit_urls(self):
        text = 'https://example.com/a?next=example.org www.example.net/ruta example.edu'
        self.assertEqual(extract_candidates(text), ['https://example.com/a?next=example.org', 'www.example.net/ruta', 'example.edu'])

    def test_bare_domains_respect_candidate_and_address_limits(self):
        self.assertEqual(len(extract_candidates(' '.join(f'sitio{i}.com' for i in range(12)))), 8)
        boundary = 'example.com/' + 'x' * (2040 - len('example.com/'))
        self.assertEqual(extract_candidates(boundary), [boundary])
        self.assertEqual(extract_candidates(boundary + 'x'), [])

    def test_discovering_bare_domain_does_not_relax_submission_validation(self):
        with self.assertRaises(LinkInputError):
            validate_address('xnxx.com')
        self.assertEqual(validate_address('https://xnxx.com'), 'https://xnxx.com')


    def test_bare_domain_detection_never_resolves_dns(self):
        with patch('socket.getaddrinfo', side_effect=AssertionError('Unexpected DNS lookup')):
            self.assertEqual(extract_candidates('Visita example.com'), ['example.com'])
