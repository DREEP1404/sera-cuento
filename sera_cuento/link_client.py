"""Local MCP transport for optional, explicitly confirmed reputation lookups."""
import asyncio
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from .link_reputation import (VERSION, PROVIDER, THREAT_TYPES, ERROR_CODES, ReviewCache,
                              address_id, api_key, validate_address)


class LinkReviewUnavailable(RuntimeError):
    pass


cache = ReviewCache()


def _child_environment():
    allowed = {'PATH', 'SYSTEMROOT', 'WINDIR', 'TEMP', 'TMP', 'PATHEXT', 'COMSPEC',
               'HOME', 'USERPROFILE', 'APPDATA', 'LOCALAPPDATA'}
    env = {**{key: value for key, value in os.environ.items() if key.upper() in allowed}, 'PYTHONUTF8': '1'}
    key = api_key()
    if key:
        env['SAFE_BROWSING_API_KEY'] = key
    return env


def _valid_outcome(payload):
    state, types = payload['estado'], payload['tipos']
    if type(types) is not list or any(type(value) is not str or value not in THREAT_TYPES for value in types):
        return False
    if state == 'no_disponible':
        return not types and payload['consultado_en'] is None and payload['cache_segundos'] == 0 and payload['motivo'] in ERROR_CODES
    if payload['motivo'] is not None or (state == 'amenaza_reportada') != bool(types):
        return False
    stamp = datetime.fromisoformat(payload['consultado_en'])
    if stamp.utcoffset() is None:
        return False
    return -5 <= (datetime.now(timezone.utc) - stamp).total_seconds() < 1800


def validate_review(payload, address):
    try:
        fields = {'estado', 'version', 'proveedor', 'direccion_sha256', 'tipos', 'consultado_en', 'cache_segundos', 'motivo'}
        if type(payload) is not dict or set(payload) != fields:
            raise ValueError('fields')
        if payload['version'] != VERSION or payload['proveedor'] != PROVIDER or payload['direccion_sha256'] != address_id(address):
            raise ValueError('identity')
        if payload['estado'] not in {'amenaza_reportada', 'sin_reportes', 'no_disponible'}:
            raise ValueError('state')
        if type(payload['cache_segundos']) not in (int, float) or not 0 <= payload['cache_segundos'] <= 86400 or not _valid_outcome(payload):
            raise ValueError('outcome')
    except (TypeError, ValueError, KeyError, OverflowError):
        raise LinkReviewUnavailable('respuesta_invalida') from None
    return payload


async def _request_review(address, errors):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable, args=['-m', 'sera_cuento.mcp_server'],
                                  env=_child_environment(), cwd=str(Path(__file__).resolve().parent.parent))
    async with (
        asyncio.timeout(20),
        stdio_client(params, errlog=errors) as (read, write),
        ClientSession(read, write, read_timeout_seconds=timedelta(seconds=12)) as session,
    ):
        await session.initialize()
        response = await session.call_tool('revisar_reputacion_enlace', {'direccion': address, 'version': VERSION})
        if response.isError:
            raise LinkReviewUnavailable('herramienta_no_disponible')
        if response.structuredContent is not None:
            return response.structuredContent
        chunks = [item.text for item in response.content if getattr(item, 'type', '') == 'text']
        if not chunks or sum(map(len, chunks)) > 12000:
            raise LinkReviewUnavailable('respuesta_invalida')
        return json.loads(''.join(chunks))


def load_link_review(address):
    validate_address(address)
    cached = cache.get(address)
    if cached is not None:
        return cached
    try:
        with open(os.devnull, 'w', encoding='utf-8') as errors:
            payload = asyncio.run(_request_review(address, errors))
        result = validate_review(payload, address)
        cache.put(address, result)
        return result
    except Exception:
        raise LinkReviewUnavailable('mcp_no_disponible') from None
