"""Binary protocol regression fixtures: public Google test URLs, no secrets."""
import unittest
from unittest.mock import patch
import httpx
from sera_cuento.safe_browsing_wire import decode_response
from sera_cuento import link_reputation as reputation

EMPTY = bytes.fromhex('120308ac02')
PHISHING = bytes.fromhex('0a4c0a47746573747361666562726f7773696e672e61707073706f742e636f6d2f61706976342f414e595f504c4154464f524d2f534f4349414c5f454e47494e454552494e472f55524c2f120102120308ac02')
MIME = 'application/x-protobuf'


class WireTests(unittest.TestCase):
    def test_actual_v5_empty_fixture_keeps_provider_cache_duration(self):
        self.assertEqual(decode_response(EMPTY,MIME),{'threats':[],'cacheDuration':'300.000000000s'})

    def test_actual_v5_phishing_fixture_decodes_packed_enum(self):
        result=decode_response(PHISHING,MIME)
        self.assertEqual(result['threats'][0]['threatTypes'],['SOCIAL_ENGINEERING'])
        self.assertEqual(result['cacheDuration'],'300.000000000s')

    def test_unknown_fields_are_skipped_without_changing_outcome(self):
        for field in [b'\x18\x01', b'\x19'+b'\x00'*8, b'\x1d'+b'\x00'*4, b'\x1a\x02ab']:
            self.assertEqual(decode_response(EMPTY+field,MIME)['threats'],[])

    def test_zero_duration_is_valid_but_missing_duration_is_not(self):
        self.assertEqual(decode_response(b'\x12\x00',MIME)['cacheDuration'],'0.000000000s')
        with self.assertRaises(ValueError): decode_response(b'',MIME)

    def test_truncation_bad_tags_groups_overflows_and_duplicate_duration_rejected(self):
        cases=[b'\x12',b'\x12\x03\x08',b'\x00',b'\x1b',b'\x1c',b'\x0f',b'\x80'*11,b'\xff'*9+b'\x02',EMPTY+EMPTY,b'\x10\x01',b'\x12\x02\x08\x01\x19']
        for body in cases:
            with self.subTest(body=body), self.assertRaises(ValueError): decode_response(body,MIME)

    def test_bad_duration_types_range_and_duplicate_seconds_rejected(self):
        for message in [b'\x0a\x00',b'\x08\x01\x08\x02',b'\x08\x81\xa3\x05',b'\x10\x80\x94\xeb\xdc\x03']:
            with self.subTest(message=message),self.assertRaises(ValueError): decode_response(b'\x12'+bytes([len(message)])+message,MIME)

    def test_unpacked_enum_and_future_enum_are_supported(self):
        for enum, expected in [(2,'SOCIAL_ENGINEERING'),(99,'OTRA_AMENAZA')]:
            message=b'\x0a\x01x\x10'+bytes([enum])
            data=decode_response(b'\x0a'+bytes([len(message)])+message+EMPTY,MIME)
            self.assertEqual(data['threats'][0]['threatTypes'],[expected])

    def test_missing_url_empty_enum_invalid_enum_and_bad_utf8_rejected(self):
        for message in [b'\x12\x01\x02',b'\x0a\x01x',b'\x0a\x01x\x10\x00',b'\x0a\x01\xff\x10\x02']:
            with self.subTest(message=message),self.assertRaises(ValueError): decode_response(b'\x0a'+bytes([len(message)])+message+EMPTY,MIME)

    def test_content_type_and_length_limits_enforced(self):
        for body,mime in [(EMPTY,'text/html'),(EMPTY,'application/octet-stream'),(b'x'*65537,MIME)]:
            with self.subTest(mime=mime),self.assertRaises(ValueError): decode_response(body,mime)
        self.assertEqual(decode_response(b'{"cacheDuration":"60s"}','application/json; charset=UTF-8'),{'cacheDuration':'60s'})

    def test_binary_provider_response_works_through_http_boundary(self):
        for body,state in [(EMPTY,'sin_reportes'),(PHISHING,'amenaza_reportada'),(b'\x12','no_disponible')]:
            transport=httpx.MockTransport(lambda request:httpx.Response(200,content=body,headers={'Content-Type':MIME}))
            client=httpx.Client(transport=transport)
            with patch.object(reputation.httpx,'Client',return_value=client):
                result=reputation._lookup('https://example.test/','fake')
            self.assertEqual(result['estado'],state)
