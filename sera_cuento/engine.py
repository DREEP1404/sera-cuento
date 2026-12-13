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

PUBLIC_LABELS = {
    'I-01': 'solicitud de contraseñas o códigos', 'I-02': 'pago previo para recibir un premio',
    'I-03': 'presión para actuar con urgencia', 'I-04': 'identidad que conviene verificar',
    'I-05': 'enlace que conviene revisar junto con la solicitud', 'I-06': 'pago condicionado o movimiento de fondos preocupante',
    'I-07': 'beneficio extraordinario condicionado', 'I-08': 'contradicciones en el mensaje',
}
PUBLIC_EXPLANATIONS = {
    'I-01': 'Se pide entregar a otra persona contraseñas o códigos que permiten acceder a una cuenta.',
    'I-02': 'Se condiciona la entrega de un premio a que pagues primero.',
    'I-03': 'La presión para responder deprisa puede dificultar que compruebes lo que te piden.',
    'I-04': 'El mensaje se apoya en una identidad que conviene confirmar por otra vía.',
    'I-05': 'La presencia de un enlace no demuestra una inconsistencia ni confirma que sea peligroso. Revisa también qué te pide hacer el mensaje.',
    'I-06': 'Se condiciona un beneficio a un pago previo o se solicita mover fondos ajenos de una forma que conviene verificar antes de actuar.',
    'I-07': 'Se promete un beneficio extraordinario a cambio de una acción o de información.',
    'I-08': 'Hay afirmaciones que no encajan entre sí y conviene aclarar antes de actuar.',
}
PUBLIC_NOTES = {
    'I-01': 'Una recomendación de no compartir claves o el uso de tu propia cuenta no equivalen a pedir que entregues tus claves a otra persona.',
    'I-02': 'Una compra con un precio acordado es distinta de un premio que exige un pago previo.',
    'I-03': 'Una fecha de entrega o un recordatorio cotidiano no bastan para considerar peligrosa una solicitud.',
    'I-04': 'El nombre, la foto o el logo del remitente no confirman su identidad.',
    'I-05': 'El aspecto o la terminación de un enlace no bastan para identificar un engaño; importa también qué te piden hacer.',
    'I-06': 'Un Yappy, un abono de compra o recibir tu salario no demuestran una estafa. Importan la condición impuesta y el motivo del movimiento de dinero.',
    'I-07': 'Un descuento o el entusiasmo de un anuncio no bastan para identificar un engaño.',
    'I-08': 'La ortografía o la apariencia no bastan para evaluar la intención del mensaje.',
}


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
            final['causa'] = 'Necesitamos más contexto para entender lo que pide el mensaje.'
            final['explicacion'] = 'Puedes añadir de qué conversación viene o qué ocurrió antes.'
        elif final['nivel_riesgo'] == 'bajo':
            final['causa'] = ''
            final['explicacion'] = 'No encontramos solicitudes o señales preocupantes en el mensaje.'
        else:
            final['causa'] = ''
            names = list(dict.fromkeys(PUBLIC_LABELS[f['indicador']] for f in final['hallazgos']))
            final['explicacion'] = ('Señales a revisar: ' + '; '.join(names) +
                                    '.')
        # Public advice and limitations are controlled, not generated instructions.
        for finding in final["hallazgos"]:
            finding['explicacion'] = PUBLIC_EXPLANATIONS[finding['indicador']]
            finding['limitaciones'] = PUBLIC_NOTES[finding['indicador']]
            finding["recomendacion"] = catalogue_by_id[finding["indicador"]]["recomendacion"]
            finding["fuentes"] = catalogue_by_id[finding["indicador"]]["fuentes"]
        final.update(recomendaciones=recommendations, advertencia=WARNING, origen=origin,
                     datos_protegidos=protected != text, version_criterios=criteria["version"])
        return final
