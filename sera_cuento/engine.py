"""Coordinator: redaction -> MCP -> two model passes -> grounded validation."""
import asyncio
import json
import os
import re
import sys
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from pydantic import ValidationError
from .criteria import VERSION, WARNING, INDICATORS
from .provider import GeminiProvider, ProviderError
from .schemas import ModelOutput

class TechnicalError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(code)

def _redact_plain(value):
    value = re.sub(r"AIza[A-Za-z0-9_-]{20,}", "[CLAVE_API]", value)
    value = re.sub(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", "[CORREO]", value, flags=re.I)
    value = re.sub(r"(?<!\w)(?:\+?\d[\d ()-]{6,}\d)(?!\w)", "[NUMERO]", value)
    return re.sub(
        r"(?i)\b((?:mi\s+)?(?:contrase[nñ]a|password|pin|c[oó]digo\s+de\s+acceso)\s*(?:es|:|=)\s*)(\S+)",
        lambda m: m.group(1) + "[SECRETO]", value)

def redact_sensitive(text):
    """Best-effort minimization, not guaranteed anonymization. No rewriting of OCR."""
    segments = []
    position = 0
    for match in re.finditer(r"https?://[^\s<>]+", text, flags=re.I):
        segments.append(_redact_plain(text[position:match.start()]))
        raw = match.group(0)
        try:
            u = urlsplit(raw)
            # Keep the host observable, but remove URL credentials and query values.
            netloc = u.netloc.rsplit("@", 1)[-1]
            if "@" in u.netloc:
                netloc = "[USUARIO]@" + netloc
            query = urlencode([(k, "[DATO]") for k, _ in parse_qsl(u.query, keep_blank_values=True)])
            value = urlunsplit((u.scheme, netloc, _redact_plain(u.path), query, "[DATO]" if u.fragment else ""))
        except ValueError:
            value = "[ENLACE_NO_INTERPRETABLE]"
        segments.append(value)
        position = match.end()
    segments.append(_redact_plain(text[position:]))
    return "".join(segments)

async def _mcp_catalogue():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    # The MCP child only needs Python/environment configuration, never the API key.
    child_env = {k: v for k, v in os.environ.items()
                 if not any(word in k.upper() for word in ("KEY", "TOKEN", "SECRET", "PASSWORD"))}
    params = StdioServerParameters(command=sys.executable,
                                  args=["-m", "sera_cuento.mcp_server"], env=child_env,
                                  cwd=str(Path(__file__).resolve().parent.parent))
    with open(os.devnull, "w") as errors:
        async with asyncio.timeout(20):
            async with stdio_client(params, errlog=errors) as (read, write):
                async with ClientSession(read, write, read_timeout_seconds=timedelta(seconds=10)) as session:
                    await session.initialize()
                    response = await session.call_tool("obtener_criterios", {"version": VERSION})
                    if response.isError:
                        raise ValueError("mcp_error")
                    data = response.structuredContent
                    if not data:
                        chunks = [c.text for c in response.content if getattr(c, "type", "") == "text"]
                        data = json.loads("".join(chunks))
                    if data.get("version") != VERSION:
                        raise ValueError("mcp_version")
                    return data

def load_criteria():
    try:
        return asyncio.run(_mcp_catalogue())
    except Exception:
        raise TechnicalError("mcp_no_disponible") from None

def validate_output(payload, text):
    try:
        parsed = ModelOutput.model_validate(payload)
        if len(parsed.hallazgos) > 8 or not parsed.explicacion.strip() or len(parsed.explicacion) > 1600:
            raise ValueError("invalid_size")
        for finding in parsed.hallazgos:
            if not finding.evidencia.strip() or finding.evidencia not in text:
                raise ValueError("ungrounded")
            if any(not getattr(finding, name).strip() for name in ("explicacion","limitaciones","recomendacion")):
                raise ValueError("missing_text")
            if any(len(getattr(finding, name)) > 1600 for name in ("evidencia","explicacion","limitaciones","recomendacion")):
                raise ValueError("invalid_size")
        # Reject numerical certainty in generated explanations, not numbers quoted in evidence.
        generated = " ".join([parsed.causa, parsed.explicacion] +
                             [getattr(f, name) for f in parsed.hallazgos
                              for name in ("explicacion","limitaciones","recomendacion")])
        if re.search(r"(?:certeza|confianza|probabilidad|score|puntuación)\s*(?:de|del|es|:|=)?\s*\d+(?:[.,]\d+)?\s*(?:%|por ciento)|\d+(?:[.,]\d+)?\s*(?:%|por ciento)\s*(?:de\s+)?(?:certeza|confianza|probabilidad)", generated, re.I):
            raise ValueError("unsupported_percentage")
        return parsed.model_dump()
    except (ValidationError, ValueError, TypeError):
        raise TechnicalError("respuesta_invalida") from None

class Engine:
    def __init__(self, provider=None, criteria_loader=None):
        self.provider = provider if provider is not None else GeminiProvider()
        self.criteria_loader = criteria_loader if criteria_loader is not None else load_criteria

    def analyze(self, text, origin="texto"):
        if origin not in ("texto", "imagen"):
            raise ValueError("origen_invalido")
        protected = redact_sensitive(text)
        if not protected.strip():
            return {"estado_analisis":"evidencia_insuficiente","nivel_riesgo":"indeterminado",
                    "causa":"No se encontró un mensaje legible para analizar.",
                    "explicacion":"Necesitamos texto o una captura con contenido legible.",
                    "hallazgos":[], "recomendaciones":["Pega el mensaje o envía una captura legible, sin secretos."],
                    "advertencia":WARNING,"origen":origin,"datos_protegidos":False}
        criteria = self.criteria_loader()
        try:
            draft = validate_output(self.provider.generate(protected, criteria), protected)
            final = validate_output(self.provider.generate(protected, criteria, draft=draft), protected)
        except ProviderError as error:
            raise TechnicalError(error.code) from None
        catalogue_by_id = {i["id"]: i for i in INDICATORS}
        recommendations = list(dict.fromkeys(catalogue_by_id[f["indicador"]]["recomendacion"]
                                             for f in final["hallazgos"]))
        if final["estado_analisis"] == "evidencia_insuficiente":
            recommendations.append("Aporta el mensaje completo o contexto útil sin contraseñas ni códigos.")
        elif final["nivel_riesgo"] == "bajo":
            recommendations.append("Si no esperabas el mensaje, verifica por tu app o contacto habitual antes de actuar.")
        # Model prose is useful to the review pass, but is not a verified fact.
        # Publish controlled descriptions with the original validated quotes instead.
        # This does not establish that the model selected the right indicator/level.
        if final['estado_analisis'] == 'evidencia_insuficiente':
            final['causa'] = 'Falta contexto esencial para interpretar la petición del mensaje.'
            final['explicacion'] = 'No hay información suficiente para ofrecer una evaluación concluyente.'
        elif final['nivel_riesgo'] == 'bajo':
            final['causa'] = ''
            final['explicacion'] = ('El análisis no identificó señales preocupantes en el contenido recibido. '
                                    'Esto no confirma que el mensaje o sus enlaces sean seguros.')
        else:
            final['causa'] = ''
            names = list(dict.fromkeys(('dirección citada que conviene verificar junto con la petición'
                                       if f['indicador'] == 'I-05' else catalogue_by_id[f['indicador']]['nombre'])
                                       for f in final['hallazgos']))
            final['explicacion'] = ('El análisis señala posibles alertas: ' + '; '.join(names) +
                                    '. Revisa las citas y verifica la petición por otra vía.')
        # Public advice and limitations are controlled, not generated instructions.
        for finding in final["hallazgos"]:
            finding['explicacion'] = ('Posible señal identificada en la cita: ' +
                                      catalogue_by_id[finding['indicador']]['nombre'] + '.')
            if finding['indicador'] == 'I-05':
                finding['explicacion'] = ('La dirección citada debe interpretarse junto con la petición del mensaje. '
                                          'Su presencia no demuestra una inconsistencia ni una mala reputación. '
                                          'Compárala con una dirección que ya conozcas.')
            finding['limitaciones'] = ('Interpretación del contenido recibido, susceptible de error. '
                                       'No verificamos identidad, propiedad o reputación de dominios, '
                                       'ni visitamos enlaces o comprobamos destinos ocultos. ' +
                                       catalogue_by_id[finding['indicador']]['exclusion'])
            finding["recomendacion"] = catalogue_by_id[finding["indicador"]]["recomendacion"]
            finding["fuentes"] = catalogue_by_id[finding["indicador"]]["fuentes"]
        final.update(recomendaciones=recommendations, advertencia=WARNING, origen=origin,
                     datos_protegidos=protected != text, version_criterios=criteria["version"])
        return final
