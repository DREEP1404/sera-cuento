"""Offline URL structure and a small documented entity catalogue; never navigates."""
import ipaddress
import re
import unicodedata
from urllib.parse import urlsplit

LINK_VERSION = '2026-12-12.1'
MAX_URL_LENGTH = 2048
ENTITIES = {
    'banco_general': ('Banco General', 'bgeneral.com', 'https://www.bgeneral.com/personas/seguridad/'),
    'banistmo': ('Banistmo', 'banistmo.com', 'https://www.banistmo.com/personas'),
    'caja_ahorros': ('Caja de Ahorros', 'cajadeahorros.com.pa', 'https://www.cajadeahorros.com.pa/'),
    'utp': ('Universidad Tecnológica de Panamá', 'utp.ac.pa', 'https://utp.ac.pa/inicio'),
}
LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z', re.I)
CANDIDATE = re.compile(r'(?<![\w@])(?:https?://|www\.)[^\s<>"\u201c\u201d]+', re.I)


class LinkInputError(ValueError):
    """A fixed public validation message, without echoing the supplied URL."""


def extract_candidates(text):
    """Keep literal candidates; never repair OCR, expand or truncate addresses."""
    seen = set()
    result = []
    for match in CANDIDATE.finditer(text):
        value = match.group(0)
        if len(value) <= MAX_URL_LENGTH and value not in seen:
            result.append(value)
            seen.add(value)
    return result[:8]


def _validate_address_text(address):
    if type(address) is not str or not 1 <= len(address) <= MAX_URL_LENGTH:
        raise LinkInputError('Introduce una dirección completa de hasta 2.048 caracteres.')
    if any(ord(char) < 33 or ord(char) == 127 or char.isspace() or unicodedata.category(char).startswith('C') for char in address) or '\\' in address:
        raise LinkInputError('La dirección contiene espacios, saltos o barras invertidas. Cópiala completa desde el mensaje original.')
    if any(marker in address for marker in ('...', '…', '[ilegible]')):
        raise LinkInputError('La dirección parece cortada o ilegible. Pega el enlace completo; no completaremos caracteres que faltan.')


def _parse_address(address):
    _validate_address_text(address)
    explicit = bool(re.match(r'^[a-z][a-z0-9+.-]*://', address, re.I))
    if not explicit and re.match(r'^[a-z][a-z0-9+.-]*:', address, re.I):
        prefix, remainder = address.split(':', 1)
        if '.' not in prefix or not re.match(r'^\d+(?:[/?#]|$)', remainder):
            raise LinkInputError('Solo se revisan direcciones web HTTP o HTTPS. Pega la dirección completa.')
    try:
        parsed = urlsplit(address if explicit or address.startswith('//') else '//' + address)
        if explicit and parsed.scheme.lower() not in {'http', 'https'}:
            raise ValueError('scheme')
        host = parsed.hostname
        port = parsed.port
        host, is_ip = _validate_host(parsed, host, explicit)
        return parsed, host.lower(), port, is_ip, explicit
    except ValueError as error:
        if isinstance(error, LinkInputError):
            raise
        raise LinkInputError('No pudimos interpretar una dirección web completa. Revisa dominio, protocolo y puerto; no adivinaremos el destino.') from None


def _validate_host(parsed, host, explicit):
    if not explicit and '@' in parsed.netloc:
        raise LinkInputError('La dirección puede confundirse con un correo. Incluye HTTP o HTTPS para revisar un enlace con información antes de @.')
    if not host or parsed.netloc.endswith(':') or '%' in host:
        raise ValueError('host')
    if not host.isascii():
        raise LinkInputError('Esta versión requiere el dominio en su representación ASCII. Copia la dirección original; no sustituiremos caracteres internacionales.')
    if host.endswith('.'):
        host = host[:-1]
    try:
        ipaddress.ip_address(host)
        return host, True
    except ValueError:
        labels = host.split('.')
        if len(host) > 253 or len(labels) < 2 or labels[-1].isdigit() or any(not LABEL.fullmatch(label) for label in labels):
            raise ValueError('host') from None
        return host, False


def _structure_observations(parsed, host, port, is_ip, explicit):
    observations = []

    def note(code, title, description):
        observations.append({'codigo': code, 'titulo': title, 'explicacion': description})

    if not explicit:
        note('sin_esquema', 'No se indicó el protocolo', 'Se separó la dirección sin añadir ni comprobar HTTP o HTTPS.')
    elif parsed.scheme == 'http':
        note('http', 'La dirección indica HTTP', 'No indica HTTPS. Esta revisión no establece conexión ni comprueba certificados.')
    else:
        note('https', 'La dirección indica HTTPS', 'El texto HTTPS no demuestra legitimidad; no se comprobó la conexión ni su certificado.')
    if '@' in parsed.netloc:
        note('usuario', 'Hay información antes de @', 'Dentro de la autoridad del enlace, el servidor está después de @. Lo anterior no determina el destino.')
    if parsed.hostname.endswith('.'):
        note('punto_final', 'Nombre de servidor con punto final', 'Se comparó el nombre sin su punto final de dominio completo; la dirección introducida se conserva sin corregir.')
    if is_ip:
        note('ip', 'El servidor es una dirección IP', 'No es uno de los dominios documentados. Usar una IP por sí solo no confirma fraude.')
    if port is not None:
        note('puerto', 'La dirección incluye un puerto', 'El puerto forma parte de la conexión solicitada; no se probó ningún servicio ni su seguridad.')
    if any(label.startswith('xn--') for label in host.split('.')):
        note('punycode', 'Dominio con representación internacional', 'El prefijo xn-- representa caracteres internacionales y no demuestra suplantación por sí solo.')

    return observations


def _compare_reference(address, entity, host, is_ip, observations):
    reference = None
    subdomain = None
    if entity == 'otra':
        status = 'sin_referencia'
        explanation = 'No tenemos una referencia para la entidad indicada. Se muestra únicamente la estructura de la dirección.'
    else:
        name, domain, source = ENTITIES[entity]
        reference = {'entidad': name, 'dominio': domain, 'fuente': source, 'revisado_en': '2026-12-12'}
        matches = not is_ip and (host == domain or host.endswith('.' + domain))
        status = 'coincide' if matches else 'no_coincide'
        if matches:
            subdomain = host[:-(len(domain) + 1)] if host != domain else ''
            explanation = 'El host coincide con el dominio documentado o está bajo él. Esto no autentica el mensaje ni garantiza que una página o subdominio sean seguros.'
        else:
            explanation = 'No coincide con el dominio documentado para la entidad seleccionada. Podría tratarse de otro dominio legítimo o de un proveedor externo; confírmalo por un canal conocido.'
            if domain in address.lower():
                observations.append({'codigo': 'nombre_en_otro_lugar', 'titulo': 'El nombre de referencia aparece en otra parte', 'explicacion': 'Que una dirección contenga el nombre de la entidad no significa que su servidor pertenezca a ella.'})

    return reference, subdomain, status, explanation


def review_structure(address, entity='otra', version=LINK_VERSION):
    if type(version) is not str or version != LINK_VERSION:
        raise LinkInputError('La versión de revisión no está disponible.')
    if type(entity) is not str or entity not in {*ENTITIES, 'otra'}:
        raise LinkInputError('Selecciona una entidad de la lista u «Otra / no se menciona».')
    parsed, host, port, is_ip, explicit = _parse_address(address)
    observations = _structure_observations(parsed, host, port, is_ip, explicit)
    reference, subdomain, status, explanation = _compare_reference(address, entity, host, is_ip, observations)

    return {
        'estado': 'revisado', 'version': LINK_VERSION,
        'estructura': {'host': host, 'protocolo': parsed.scheme if explicit else None,
                       'puerto': port, 'ruta': parsed.path or '/',
                       'cantidad_parametros': len(parsed.query.split('&')) if parsed.query else 0,
                       'tiene_fragmento': bool(parsed.fragment), 'es_ip': is_ip,
                       'subdominio_de_referencia': subdomain},
        'comparacion': {'estado': status, 'entidad_id': entity, 'referencia': reference, 'explicacion': explanation},
        'observaciones': observations,
        'advertencia': 'Revisión de la dirección escrita, sin abrirla. No confirma identidad, legitimidad, disponibilidad ni ausencia de fraude. No comprueba redirecciones, enlaces ocultos o reputación.',
    }
