"""Literal URL extraction and conservative input validation; never navigates."""
import ipaddress
import re
import unicodedata
from urllib.parse import urlsplit

MAX_URL_LENGTH = 2048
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
