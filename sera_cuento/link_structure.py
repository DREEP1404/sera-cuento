"""Literal URL extraction and conservative input validation; never navigates."""
import ipaddress
import re
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

MAX_URL_LENGTH = 2048
LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z', re.I)
CANDIDATE = re.compile(r'(?<![\w@])(?:https?://|www\.)[^\s<>"\u201c\u201d]+', re.I)


SPLIT_ADDRESS_PREFIX = re.compile(r'(?:https?://|www\.)[a-z0-9-]+\.\s+\Z', re.I)
HOST_LABEL = r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?'
BARE_CANDIDATE = re.compile(
    rf'(?<![\w@./:\\-])(?P<host>{HOST_LABEL}(?:\.{HOST_LABEL})+)'
    r'(?::[0-9]{1,5})?(?:[/?#][^\s<>"\u201c\u201d]*)?'
    r'(?![\w@:-]|\.[\w.-])', re.I)
ROOT_TLDS = frozenset(line.lower() for line in Path(__file__).with_name('tlds.txt').read_text(encoding='ascii').splitlines()
                      if line and not line.startswith('#'))


def _bare_candidates(text, occupied):
    for match in BARE_CANDIDATE.finditer(text):
        if SPLIT_ADDRESS_PREFIX.search(text[:match.start()]):
            continue
        if any(match.start() < end and match.end() > start for start, end in occupied):
            continue
        value = match.group(0)
        if len(value) > MAX_URL_LENGTH - len('https://') or match.group('host').rsplit('.', 1)[-1].lower() not in ROOT_TLDS:
            continue
        try:
            _parse_address('https://' + value)
        except LinkInputError:
            continue
        yield match.start(), value


class LinkInputError(ValueError):
    """A fixed public validation message, without echoing the supplied URL."""


def extract_candidates(text):
    """Keep literal candidates; never repair OCR, expand or truncate addresses."""
    explicit = list(CANDIDATE.finditer(text))
    candidates = [(match.start(), match.group(0)) for match in explicit]
    candidates.extend(_bare_candidates(text, [match.span() for match in explicit]))
    seen = set()
    result = []
    for _, value in sorted(candidates, key=lambda item: item[0]):
        if len(value) <= MAX_URL_LENGTH and value not in seen:
            result.append(value)
            seen.add(value)
    return result[:8]


def _validate_address_text(address):
    if type(address) is not str or not 1 <= len(address) <= MAX_URL_LENGTH:
        raise LinkInputError('Introduce una dirección completa de hasta 2.048 caracteres.')
    if any(ord(char) < 33 or ord(char) == 127 or char.isspace() or unicodedata.category(char).startswith('C') for char in address) or '\\' in address:
        raise LinkInputError('El enlace contiene espacios o caracteres que no podemos interpretar. Cópialo completo desde el mensaje original.')
    if any(marker in address for marker in ('...', '…', '[ilegible]')):
        raise LinkInputError('La dirección parece cortada o ilegible. Pega el enlace completo; no completaremos caracteres que faltan.')


def _parse_address(address):
    _validate_address_text(address)
    explicit = bool(re.match(r'^[a-z][a-z0-9+.-]*://', address, re.I))
    if not explicit and re.match(r'^[a-z][a-z0-9+.-]*:', address, re.I):
        prefix, remainder = address.split(':', 1)
        if '.' not in prefix or not re.match(r'^\d+(?:[/?#]|$)', remainder):
            raise LinkInputError('Pega un enlace que comience con http:// o https://.')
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
        raise LinkInputError('El enlace parece incompleto o mal escrito. Cópialo de nuevo desde el mensaje original.') from None


def _validate_host(parsed, host, explicit):
    if not explicit and '@' in parsed.netloc:
        raise LinkInputError('La dirección puede confundirse con un correo. Incluye HTTP o HTTPS para revisar un enlace con información antes de @.')
    if not host or parsed.netloc.endswith(':') or '%' in host:
        raise ValueError('host')
    if not host.isascii():
        raise LinkInputError('Copia el enlace original desde el mensaje. No pudimos interpretar algunos caracteres de su dirección.')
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
