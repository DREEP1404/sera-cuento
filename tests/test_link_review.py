"""Input and extraction regression tests; no target lookup."""
import unittest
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
