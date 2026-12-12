# Modelo de datos de la aplicación local

Versión contrastada con `__init__.py`, `schemas.py`, `engine.py`, `ocr.py` y `criteria.py` el 10 de diciembre de 2026. Es un modelo de intercambio y de objetos temporales; **no existe una base de datos**. No se propone añadirla para cumplir el entregable.

## Objetos, cardinalidades y duración

| Objeto | Campos / tipos | Relación y ciclo de vida |
|---|---|---|
| Sesión Flask | csrf_token: string aleatorio | Una sesión de navegador; cookie firmada HttpOnly/SameSite Strict. No contiene mensajes. La clave de firma se genera al crear la app. |
| Solicitud | csrf_token: string; texto?: string; imagen?: archivo | Exactamente una entrada no vacía. Una solicitud produce una respuesta. Recepción HTTP puede usar temporales administrados por la biblioteca. |
| Captura original local (H-078) | File PNG/JPEG seleccionado | Memoria del navegador para la revisión/restauración; se descarta al quitar/reemplazar/Limpiar/nuevo análisis. No es historial. |
| Captura activa local (H-078) | File original o PNG del recorte aplicado | Exactamente un archivo activo en preview, ampliación, POST y captura revisada. Canvas exporta solo el área conservada; el original no se adjunta al recorte. Cancelar mantiene el archivo activo previo. |
| Captura normalizada | bytes JPEG; orientación aplicada, RGB, sin EXIF | 0..1 por solicitud; memoria del proceso y envío remoto. No hay archivo de historial propio. |
| Transcription | texto: string; legible: bool | 0..1 salida de Gemini Vision, schema estricto sin campos extra. Si legible=false, se descarta texto propuesto. |
| Texto protegido | string | 0..1 entrada al análisis. Minimiza patrones comunes, no anonimiza garantizadamente; imágenes ya se enviaron completas. |
| Catálogo | version: string; indicadores: list; reglas: list[string]; advertencia: string | Una versión solicitada por análisis; ocho indicadores fijos compartidos, sin datos del usuario. |
| Borrador y revisión ModelOutput | estado_analisis, nivel_riesgo, causa, explicacion, hallazgos | Dos objetos sucesivos si el flujo termina; temporales. Revisión usa el mismo texto y borrador como datos no confiables. |
| Hallazgo Finding | indicador: enum I-01..I-08; evidencia, explicacion, limitaciones, recomendacion: string | 0..8 por salida válida; múltiples hallazgos pueden usar el mismo indicador. |
| Respuesta pública | Tabla siguiente | Un resultado/error por solicitud; se representa en navegador, no se añade a historial propio. |

## Campos públicos de POST /api/analizar

| Campo | Tipo / presencia | Regla |
|---|---|---|
| estado_analisis | string, siempre | evaluado / evidencia_insuficiente / fallo_tecnico / entrada_invalida |
| nivel_riesgo | string o null, siempre | bajo / medio / alto / indeterminado; null solo para entrada_invalida |
| causa | string, siempre | Puede estar vacía en evaluado; descripción controlada en errores/insuficiencia. |
| hallazgos | list[objeto], siempre | Vacía en bajo y errores; cada hallazgo contiene los seis campos Finding y, en análisis normal, fuentes. |
| recomendaciones | list[string], siempre | Consejos de catálogo deduplicados y consejo general cuando corresponde; vacía en result_error. |
| advertencia | string, siempre | Resultado orientativo; los textos exactos varían entre motor y errores HTTP. |
| origen | string, siempre | texto / imagen; el manejador global 413 usa texto por defecto. |
| explicacion | string, opcional | Salida normal del motor, incluida su rama interna de texto vacío. No se promete en result_error. |
| datos_protegidos | bool, opcional | Señala que el texto cambió; no que todos los datos sensibles fueron detectados. |
| version_criterios | string, opcional | Se añade al completar las dos pasadas. No está en errores ni en la rama interna vacía del motor. |
| extraccion_imagen | string, opcional | gemini_vision tras análisis normal de imagen. No aparece en salida temprana ilegible. |
| limitacion_visual | string, opcional | Advertencia de error de transcripción en esa misma rama normal de imagen. |
| hallazgos[].fuentes | list[string], añadida por backend | IDs Fxx del catálogo, resueltos en documentación; no son fuentes consultadas en vivo sobre el mensaje. |

## Restricciones y validación

El esquema del modelo es estricto y rechaza campos extra. `evaluado` admite bajo/medio/alto; `evidencia_insuficiente` exige indeterminado y causa no vacía. Medio/alto requieren al menos un hallazgo; bajo exige ninguno. El esquema permite hallazgos en evidencia insuficiente: no se documenta una prohibición inexistente. El motor limita a ocho y comprueba citas literales contenidas en el texto protegido; no compara la cita con los píxeles originales. Los textos de cada hallazgo y explicación global se limitan a 1.600 caracteres; no es un límite general de causa.

El frontend recibe hallazgos con prosa controlada y referencias añadidas por backend; el borrador interno contiene prosa generada que no se publica directamente. No hay ID de usuario, ID persistente de análisis, fecha guardada del mensaje ni tabla de historial.

## Retención y exposición

La aplicación no escribe mensajes/capturas como historial ni registra respuestas crudas del proveedor. Esto no garantiza borrado inmediato de memoria, ausencia de temporales del servidor o ausencia de retención por Gemini. La imagen se envía normalizada por inlineData, no mediante Files API. Los ejemplos/evidencias del repositorio son archivos seleccionados previamente, no un sistema que guarde cada consulta. El registro documental evita nuevas copias de información sensible.

Véanse [API](../specs/api.md), [arquitectura](../specs/architecture.md) y [pruebas](../tests/test_engine.py). No se ha añadido almacenamiento ni se ha cambiado el contrato al documentarlo.

## Enlace confirmado y reportes (H-090)

Entrada HTTP: csrf_token/direccion/confirmado. No entidad, archivos o mensajes adicionales. MCP direccion/version, respuesta estado/version/proveedor/direccion_sha256/tipos/consultado_en/cache_segundos/motivo. Esquema completo en specs/api.md. Dirección literal permanece en UI/memoria del procesamiento; hash de caché no es anonimización garantizada.

No base de datos o historial. Caché transitoria acotada de hash y respuesta sin URL en claro hasta TTL proveedor, desaparece al cerrar. Google recibe dirección completa y tiene sus propias condiciones. Las evidencias de comparación previa son historia, no salida actual.


## H-099 — Candidatos y visibilidad

`enlaces_detectados`: lista de hasta ocho candidatos literales http(s)/www, extraídos del texto original o transcripción disponible; ausente en algunos errores y vacía si no se detecta. La UI oculta toda la sección en ausencia de candidatos; no abre un formulario manual independiente. Candidatos y dirección editable viven en la sesión de vista, se borran al reiniciar; no se añaden a historial. Los contratos de reportes y estados permanecen iguales. Catálogo vigente2026-12-12.2 con ocho indicadores.
