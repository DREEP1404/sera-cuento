"""Local MCP boundary for URL structure, with no remote lookup or success fallback."""
import asyncio
import json
import os
import sys
from datetime import timedelta
from pathlib import Path
from .link_structure import LINK_VERSION, review_structure


class LinkReviewUnavailable(RuntimeError):
    pass


def _child_environment():
    allowed = {'PATH', 'SYSTEMROOT', 'WINDIR', 'TEMP', 'TMP', 'PATHEXT', 'COMSPEC',
               'HOME', 'USERPROFILE', 'APPDATA', 'LOCALAPPDATA'}
    return {**{key: value for key, value in os.environ.items() if key.upper() in allowed}, 'PYTHONUTF8': '1'}


def validate_review(payload, address, entity):
    expected = review_structure(address, entity)
    try:
        actual = json.dumps(payload, ensure_ascii=False, sort_keys=True, allow_nan=False)
        if type(payload) is not dict or len(actual) > 40_000 or actual != json.dumps(expected, ensure_ascii=False, sort_keys=True, allow_nan=False):
            raise ValueError('unexpected_response')
    except (TypeError, ValueError, RecursionError):
        raise LinkReviewUnavailable('respuesta_invalida') from None
    return payload


async def _request_review(address, entity, errors):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    params = StdioServerParameters(command=sys.executable, args=['-m', 'sera_cuento.mcp_server'],
                                  env=_child_environment(), cwd=str(Path(__file__).resolve().parent.parent))
    async with (
        asyncio.timeout(20),
        stdio_client(params, errlog=errors) as (read, write),
        ClientSession(read, write, read_timeout_seconds=timedelta(seconds=10)) as session,
    ):
        await session.initialize()
        response = await session.call_tool('revisar_estructura_enlace', {'direccion': address, 'entidad': entity, 'version': LINK_VERSION})
        if response.isError:
            raise LinkReviewUnavailable('herramienta_no_disponible')
        if response.structuredContent is not None:
            return response.structuredContent
        chunks = [item.text for item in response.content if getattr(item, 'type', '') == 'text']
        if not chunks or sum(map(len, chunks)) > 40_000:
            raise LinkReviewUnavailable('respuesta_invalida')
        return json.loads(''.join(chunks))


def load_link_review(address, entity):
    review_structure(address, entity)  # Invalid input must not start a child process.
    try:
        with open(os.devnull, 'w', encoding='utf-8') as errors:
            payload = asyncio.run(_request_review(address, entity, errors))
        return validate_review(payload, address, entity)
    except Exception:
        raise LinkReviewUnavailable('mcp_no_disponible') from None
