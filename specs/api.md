# Contrato HTTP y MCP actual

Descripción del código al 10 de diciembre de 2026; no introduce una nueva versión de API. [Modelo de datos](../docs/modelo-de-datos.md). [Contrato histórico](../docs/historial/specs-2026-12-10/api.md).

## Rutas

| Método / ruta | Respuesta |
|---|---|
| GET / | Inicio y formulario con token CSRF en sesión. |
| GET /guia | Carrusel de cinco capturas reales aportadas por Eric y una sexta tarjeta de orientación general. |
| GET /como-funciona | Redirección HTTP 302 a / por compatibilidad. La ayuda está en docs/guia-de-uso.md, fuera del menú. |
| GET /privacidad | Explicación del envío, datos a evitar y ausencia de historial propio. |
| GET /favicon.ico | HTTP 204. |
| GET /api/estado | JSON de configuración, sin prueba remota ni exposición de la clave. |
| POST /api/analizar | Formulario de análisis, JSON de resultado/error. |

Solo se admiten Host `localhost` o `127.0.0.1`. En POST, Origin si existe debe coincidir con el origen del servidor; se exige `csrf_token` de la sesión obtenida en GET /. No se admiten campos texto/csrf duplicados ni varias imágenes bajo `imagen`.

## Entrada de análisis

Formulario `multipart/form-data` para imagen; texto también puede usar formulario URL encoded. Campos: `csrf_token` obligatorio y exactamente uno de `texto` no vacío tras strip o archivo `imagen` con nombre. Texto máximo 6.000 caracteres; imagen PNG/JPEG hasta 5 MiB y 12.000.000 píxeles. Límite global del cuerpo: 5 MiB + 100.000 bytes. Nombre y extensión no sustituyen la validación de Pillow. Una transcripción de más de 6.000 caracteres se rechaza; no se recorta silenciosamente.

## Respuesta y variantes

Todas las respuestas del endpoint incluyen `estado_analisis`, `nivel_riesgo`, `causa`, `hallazgos`, `recomendaciones`, `advertencia` y `origen`. Campos y opcionalidad exactos en el [modelo](../docs/modelo-de-datos.md).

| Estado | Nivel | HTTP | Interpretación |
|---|---|---|---|
| evaluado | bajo / medio / alto | 200 | Se completó una interpretación orientativa. |
| evidencia_insuficiente | indeterminado | 200 | Falta información legible o contexto esencial. |
| entrada_invalida | null | 403 / 413 / 422 | Solicitud rechazada sin clasificar el mensaje. |
| fallo_tecnico | indeterminado | 429 / 503 / 504 | Instancia ocupada, fallo de integración o timeout de análisis. |

403: Host/Origin/CSRF. 413: cuerpo o archivo excesivo. 422: modalidad, duplicados, formato, texto o píxeles inválidos. 429: ya hay un análisis. 503: extracción visual/integración/respuesta inválida/fallo genérico. 504: `TechnicalError` cuyo código contiene timeout. Los timeouts de visión se convierten en indisponibilidad 503, no en 504. Se omiten detalles internos sensibles.

Un análisis normal añade `explicacion`, `datos_protegidos` y `version_criterios`; cada hallazgo añade `fuentes`. Un resultado normal de imagen añade `extraccion_imagen: gemini_vision` y `limitacion_visual`. La salida temprana de imagen sin texto legible no contiene esos campos opcionales. Los errores tampoco prometen explicación ni versión del catálogo. En el manejador global de tamaño excesivo, `origen` queda en su valor por defecto `texto` incluso si el cuerpo era una imagen.

Ejemplo sintético de estructura para una solicitud inválida, no una nueva consulta a Gemini:

```json
{"estado_analisis":"entrada_invalida","nivel_riesgo":null,"causa":"Introduce texto o una captura, una modalidad por análisis.","hallazgos":[],"recomendaciones":[],"advertencia":"Resultado orientativo: no confirma una estafa ni garantiza que el mensaje sea seguro.","origen":"texto"}
```

Todas las respuestas reciben Cache-Control no-store, X-Content-Type-Options nosniff, Referrer-Policy no-referrer y CSP de recursos propios. No hay autenticación de cuentas; el acceso es local y el token protege el formulario. No se promete HTTPS en loopback.

## Estado de configuración

`/api/estado` devuelve `gemini_configurada: bool`, `ocr_disponible: bool`, `modelo: "gemini-3.1-flash-lite"` y `extraccion_imagen: "gemini_vision"`. Los booleanos solo reflejan presencia de clave, no validez/cuota/conectividad. `ocr_disponible` es un nombre conservado por compatibilidad; no detecta Tesseract. `modelo` es literal fijo y no refleja un posible override GEMINI_MODEL del adaptador de análisis.

## MCP

Servidor `sera-cuento-criterios`, subproceso `python -m sera_cuento.mcp_server`, transporte stdio. Herramienta `obtener_criterios(version: str = "2026-12-04.1") -> dict`: devuelve versión, ocho indicadores, reglas y advertencia. Otra versión produce error. El cliente comprueba coincidencia de versión. No acepta contenido del mensaje ni hace navegación. Este contrato MCP es distinto del HTTP del navegador.

## Preparación local de imagen (H-078)

El recorte no añade rutas ni campos: el navegador prepara un File PNG y lo utiliza como único campo `imagen` del mismo POST. No se adjunta el original junto al recorte. Se conservan CSRF, límite5MiB/12MP, validación y formato de respuesta; el servidor vuelve a validar y normalizar la imagen recibida. Restaurar original cambia el File activo antes de enviar, no un resultado ya obtenido.

## Orientación posterior (H-080/H-081)

- GET /ya-respondi: formulario de situaciones; inicializa CSRF.
- POST /api/orientacion-posterior: FormData con csrf_token único y situaciones repetido entre 1 y 6 veces, sin duplicados. IDs: abri_enlace, comparti_acceso, comparti_datos, envie_dinero, descargue_archivo, instale_aplicacion. Rechaza campos extra, texto libre y archivos; límite total4 KiB, incluso recepción sin Content-Length.
- HTTP 200: estado=orientacion, version=2026-12-12.1, situaciones canónicas, pasos[{id,prioridad,titulo,descripcion,fuentes}], fuentes[{id,titulo,url,revisado_en}], advertencia. Las prioridades ordenan pasos; no son puntuaciones de riesgo.
- HTTP 422: selección inválida; 403: Host/Origin/CSRF; 413: tamaño. Devuelven {estado:entrada_invalida,mensaje}.
- HTTP 429: otra orientación en curso; 503: MCP falló, agotó tiempo o devolvió datos distintos de lo esperado. Devuelven {estado:no_disponible,mensaje}; no hay plan de respaldo presentado como éxito. El frontend conserva las selecciones para corregir/reintentar.

Segunda herramienta del mismo servidor stdio: obtener_orientacion_posterior(situaciones:list[str], version:str="2026-12-12.1")->dict, con la misma estructura de éxito. Lista inválida/versión desconocida produce error MCP. obtener_criterios conserva su contrato y versión 2026-12-04.1. La nueva API no modifica /api/analizar. Se mantienen no-store, CSP y demás cabeceras comunes.
