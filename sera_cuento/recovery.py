"""Versioned, local MCP orientation. Categories only; never calls a model."""
import asyncio
import json
import os
import sys
from datetime import timedelta
from pathlib import Path

from .recovery_catalogue import RECOVERY_VERSION, build_orientation

MAX_RESPONSE_CHARS = 100_000
_CHILD_ENV_NAMES = frozenset({
    'PATH', 'SYSTEMROOT', 'WINDIR', 'TEMP', 'TMP', 'PATHEXT', 'COMSPEC',
    'HOME', 'USERPROFILE', 'APPDATA', 'LOCALAPPDATA', 'PYTHONIOENCODING',
})


class RecoveryUnavailable(Exception):
    """The fixed MCP tool could not provide the expected versioned plan."""


def child_environment():
    """Pass only Python/OS startup paths, not application credentials."""
    env = {name: value for name, value in os.environ.items() if name.upper() in _CHILD_ENV_NAMES}
    env['PYTHONUTF8'] = '1'
    return env


def _canonical_json(value):
    encoded = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
    if len(encoded) > MAX_RESPONSE_CHARS:
        raise ValueError('respuesta_excesiva')
    return encoded


def validate_orientation(payload, situaciones):
    """Integrity check, not a fallback: output must match the fixed catalogue."""
    expected = build_orientation(situaciones, version=RECOVERY_VERSION)
    try:
        if type(payload) is not dict or _canonical_json(payload) != _canonical_json(expected):
            raise ValueError('respuesta_mcp_distinta')
    except (TypeError, ValueError, RecursionError):
        raise RecoveryUnavailable('respuesta_mcp_invalida') from None
    return payload


def _decode_response(response):
    if response.isError:
        raise RecoveryUnavailable('herramienta_mcp_fallo')
    if response.structuredContent is not None:
        return response.structuredContent
    chunks = [item.text for item in response.content if getattr(item, 'type', '') == 'text']
    if not chunks or sum(map(len, chunks)) > MAX_RESPONSE_CHARS:
        raise RecoveryUnavailable('respuesta_mcp_invalida')
    return json.loads(''.join(chunks))


async def _request_orientation(situaciones):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    params = StdioServerParameters(
        command=sys.executable, args=['-m', 'sera_cuento.mcp_server'],
        env=child_environment(), cwd=str(Path(__file__).resolve().parent.parent),
    )
    with open(os.devnull, 'w', encoding='utf-8') as errors:
        async with asyncio.timeout(20):
            async with stdio_client(params, errlog=errors) as (read, write):
                async with ClientSession(read, write, read_timeout_seconds=timedelta(seconds=10)) as session:
                    await session.initialize()
                    response = await session.call_tool('obtener_orientacion_posterior', {
                        'situaciones': situaciones, 'version': RECOVERY_VERSION,
                    })
                    return _decode_response(response)


def load_orientation(situaciones):
    # Invalid selections are rejected before starting a subprocess.
    normalized = build_orientation(situaciones, version=RECOVERY_VERSION)['situaciones']
    try:
        payload = asyncio.run(_request_orientation(normalized))
        return validate_orientation(payload, normalized)
    except Exception:
        # Never expose transport output or substitute a local success on failure.
        raise RecoveryUnavailable('mcp_no_disponible') from None
