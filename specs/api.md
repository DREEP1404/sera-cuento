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

Servidor `sera-cuento-criterios`, subproceso `python -m sera_cuento.mcp_server`, transporte stdio. Herramienta `obtener_criterios(version: str = "2026-12-12.2") -> dict`: devuelve versión, ocho indicadores, reglas y advertencia. Otra versión produce error. El cliente comprueba coincidencia de versión. No acepta contenido del mensaje ni hace navegación. Este contrato MCP es distinto del HTTP del navegador.

## Preparación local de imagen (H-078)

El recorte no añade rutas ni campos: el navegador prepara un File PNG y lo utiliza como único campo `imagen` del mismo POST. No se adjunta el original junto al recorte. Se conservan CSRF, límite5MiB/12MP, validación y formato de respuesta; el servidor vuelve a validar y normalizar la imagen recibida. Restaurar original cambia el File activo antes de enviar, no un resultado ya obtenido.

## Consulta opcional de reportes de enlace (H-090; sustituye H-089)

POST /api/revisar-enlace recibe exactamente csrf_token, direccion y confirmado=si (una vez cada uno), sin archivos ni entidad. Confirmación significa envío de URL completa a Google Safe Browsing. Hasta2.048caracteres, cuerpo menor16KiB incluso sin Content-Length; HTTP/HTTPS explícito, sin credenciales en autoridad, espacios/controles, Unicode noASCII en host o truncamientos. No se repara OCR. Si falta protocolo, la interfaz propone HTTPS visible y editable antes de confirmar; el servidor sigue exigiendo la dirección HTTP/HTTPS completa.422 entrada inválida;403 CSRF/Host/Origin;413 tamaño;429 ocupada;503 configuración/acceso/cuota/timeout/respuesta inválida. No son resultados sin reportes. Semáforo separado del analizador.

HTTP200: {estado:amenaza_reportada|sin_reportes,version:"2026-12-12.2",proveedor:"Google Safe Browsing",direccion_sha256,tipos:list[str],consultado_en:ISO8601UTC,cache_segundos:number,motivo:null}. Tipos MALWARE, SOCIAL_ENGINEERING, UNWANTED_SOFTWARE, POTENTIALLY_HARMFUL_APPLICATION u OTRA_AMENAZA para enums futuros. Hash vincula respuesta a entrada, no garantiza anonimización. Sin score, porcentaje o nivel nuevo.

MCP revisar_reputacion_enlace(direccion:str,version:str="2026-12-12.2")->dict sustituye revisar_estructura_enlace; obtener_criterios mantiene contrato. Fallo del proveedor devuelve estado no_disponible con motivo controlado, tipos[], fecha null y caché0; HTTP lo traduce a503 y mensaje fijo. No se simula éxito. Transporte20s/lectura12s, navegador25s; entorno filtrado con solo la credencial necesaria SAFE_BROWSING_API_KEY, no clave Gemini. Se valida esquema, hash, fuente, enums, consistencia y antigüedad menor30min.

Solo se permite GET al endpoint fijo https://safebrowsing.googleapis.com/v5/urls:search, urls con la dirección confirmada y clave en cabecera x-goog-api-key. Timeout8s/connect4s, sin proxy del entorno, redirecciones, reintentos, logging de respuesta ni descarga de destino. Cuerpo proveedor máximo64KiB.200 con threats vacío es sin_reportes;404 del servicio es fallo, no página eliminada.

Caché técnica en memoria, hasta128claves SHA256 y respuestas sin URL en claro, sin disco/historial. Se respeta cacheDuration incluso con cero coincidencias; expiración por reloj monotónico. A partir de30min no se muestran alertas antiguas: si TTL del proveedor todavía no venció se informa no_disponible/datos_caducados. Capacidad llena no expulsa prematuramente entradas vigentes. Reiniciar elimina caché. No hay confirmación de disponibilidad o destinos ocultos; no se cambia el riesgo del mensaje.

/api/analizar conserva candidatos literales hasta8HTTP/HTTPS/www o dominios ASCII con sufijo de la raíz IANA local y todas las demás respuestas existentes. La revisión exige protocolo explícito antes de enviar; permite corregir/pegar original y ampliar captura. Se conserva no-store y CSP; dirección inspeccionada siempre texto.

H-091 — Formato real: v5 devuelve application/x-protobuf aunque su referencia muestre representación JSON; alt=json dio400 en diagnóstico y no se incorpora. safe_browsing_wire.py decodifica solo SearchUrlsResponse/ThreatUrl/Duration, con longitudes/varints/tipos/repeticiones/campos acotados, sin recursión o dependencias. Admite también application/json para compatibilidad; MIME ajeno o protobuf incompleto falla cerrado. Se preservan límites64KiB, enums futuros como otra amenaza y cacheDuration. API pública .2 permanece igual. Evidencia real MCP/HTTP200 para ensayo phishing y example.com, sin visitar destinos.
