"""Known-threat lookup at a fixed Google endpoint; never fetches the submitted URL."""
import copy
import hashlib
import os
import re
import threading
import time
from datetime import datetime, timezone

import httpx
from .link_structure import LinkInputError, _parse_address
from .safe_browsing_wire import decode_response

VERSION = '2026-12-12.2'
ENDPOINT = 'https://safebrowsing.googleapis.com/v5/urls:search'
PROVIDER = 'Google Safe Browsing'
THREAT_TYPES = {'MALWARE', 'SOCIAL_ENGINEERING', 'UNWANTED_SOFTWARE', 'POTENTIALLY_HARMFUL_APPLICATION', 'OTRA_AMENAZA'}
ERROR_CODES = {'sin_configurar', 'acceso_denegado', 'cuota_agotada', 'timeout', 'proveedor_no_disponible', 'respuesta_invalida', 'datos_caducados', 'cache_ocupada'}


def validate_address(address):
    parsed, _, _, _, explicit = _parse_address(address)
    if not explicit:
        raise LinkInputError('Pega la dirección completa con http:// o https://; no añadiremos un protocolo que no aparece en el original.')
    if '@' in parsed.netloc:
        raise LinkInputError('No envíes enlaces que incluyan usuario o contraseña antes de @. Consigue una dirección pública sin credenciales.')
    return address


def address_id(address):
    return hashlib.sha256(address.encode('utf-8')).hexdigest()


def api_key():
    key = os.environ.get('SAFE_BROWSING_API_KEY', '').strip()
    if not key and os.name == 'nt':
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as entry:
                key = winreg.QueryValueEx(entry, 'SAFE_BROWSING_API_KEY')[0].strip()
        except (OSError, AttributeError):
            key = ''
    return key


def unavailable(address, reason):
    return {'estado': 'no_disponible', 'version': VERSION, 'proveedor': PROVIDER,
            'direccion_sha256': address_id(address), 'tipos': [], 'consultado_en': None,
            'cache_segundos': 0, 'motivo': reason}


class ReviewCache:
    """Bounded transient cache, no raw URLs, no disk/history and no stale warnings."""
    def __init__(self):
        self.entries = {}
        self.lock = threading.Lock()

    def get(self, address):
        with self.lock:
            now = time.monotonic()
            self.entries = {key: item for key, item in self.entries.items() if item[0] > now}
            item = self.entries.get(address_id(address))
            if item:
                if now - item[1] >= 1800:
                    return unavailable(address, 'datos_caducados')
                return copy.deepcopy(item[2])
            if len(self.entries) >= 128:
                return unavailable(address, 'cache_ocupada')
        return None

    def put(self, address, result):
        if result['estado'] == 'no_disponible' or result['cache_segundos'] == 0:
            return
        with self.lock:
            now = time.monotonic()
            self.entries[address_id(address)] = (now + result['cache_segundos'], now, copy.deepcopy(result))


cache = ReviewCache()
lookup_lock = threading.Lock()


def _threat_types(threats):
    types = set()
    for threat in threats:
        if type(threat) is not dict or type(threat.get('url')) is not str:
            raise ValueError('threat')
        values = threat.get('threatTypes')
        if type(values) is not list or not values or len(values) > 32 or any(type(value) is not str for value in values):
            raise ValueError('types')
        # Unknown future enum values still represent a match, never a clean bill.
        types.update(value if value in THREAT_TYPES else 'OTRA_AMENAZA' for value in values)
    return types


def _parse_provider(data, address):
    if type(data) is not dict:
        raise ValueError('response')
    duration = data.get('cacheDuration')
    if type(duration) is not str or not re.fullmatch(r'\d+(?:\.\d{1,9})?s', duration):
        raise ValueError('duration')
    seconds = float(duration[:-1])
    if not 0 <= seconds <= 86400:
        raise ValueError('duration')
    threats = data.get('threats', [])
    if type(threats) is not list or len(threats) > 1000:
        raise ValueError('threats')
    types = _threat_types(threats)
    return {'estado': 'amenaza_reportada' if types else 'sin_reportes', 'version': VERSION,
            'proveedor': PROVIDER, 'direccion_sha256': address_id(address), 'tipos': sorted(types),
            'consultado_en': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'cache_segundos': seconds, 'motivo': None}


def _lookup(address, key):
    try:
        with (
            httpx.Client(timeout=httpx.Timeout(8, connect=4), follow_redirects=False, trust_env=False) as client,
            client.stream('GET', ENDPOINT, params={'urls': address}, headers={'x-goog-api-key': key, 'Accept': 'application/x-protobuf'}) as response,
        ):
            if response.status_code in (401, 403):
                return unavailable(address, 'acceso_denegado')
            if response.status_code == 429:
                return unavailable(address, 'cuota_agotada')
            if response.status_code != 200:
                return unavailable(address, 'proveedor_no_disponible')
            body = bytearray()
            for chunk in response.iter_bytes():
                body.extend(chunk)
                if len(body) > 65536:
                    return unavailable(address, 'respuesta_invalida')
            return _parse_provider(decode_response(body, response.headers.get('content-type', '')), address)
    except httpx.TimeoutException:
        return unavailable(address, 'timeout')
    except (httpx.HTTPError, ValueError, TypeError):
        return unavailable(address, 'respuesta_invalida')


def review_reputation(address, version=VERSION):
    validate_address(address)
    if type(version) is not str or version != VERSION:
        raise LinkInputError('La versión de revisión no está disponible.')
    with lookup_lock:
        cached = cache.get(address)
        if cached is not None:
            return cached
        key = api_key()
        if not key:
            return unavailable(address, 'sin_configurar')
        result = _lookup(address, key)
        cache.put(address, result)
        return result
