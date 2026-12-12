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

## Revisión estructural de dirección (H-089)

- POST /api/revisar-enlace: FormData con exactamente csrf_token, direccion, entidad y confirmado=si, cada uno una sola vez. Sin archivos ni campos extra. Dirección de 1 a 2.048 caracteres; solicitud menor de 16 KiB, también sin Content-Length. Espacios/controles/barras invertidas, esquemas ajenos a HTTP/HTTPS, puertos inválidos y marcas de truncamiento se rechazan. Un dominio sin protocolo puede separarse sin inventar HTTPS; correo ambiguo requiere dirección web completa. Host noASCII se rechaza sin corregirlo.
- entidad: banco_general, banistmo, caja_ahorros, utp u otra. Se confirma por el usuario, no se infiere de un logo o del modelo.
- HTTP 200: {estado:revisado,version:2026-12-12.1,estructura:{host,protocolo,puerto,ruta,cantidad_parametros,tiene_fragmento,es_ip,subdominio_de_referencia},comparacion:{estado,entidad_id,referencia,explicacion},observaciones:[{codigo,titulo,explicacion}],advertencia}. Comparación: coincide, no_coincide o sin_referencia. Referencia, cuando existe: entidad, dominio, fuente y revisado_en. Sin puntuación, probabilidad o nivel de riesgo nuevo.
- HTTP 422 selección/dirección/confirmación inválida;403 Host/Origin/CSRF;413 cuerpo excesivo: {estado:entrada_invalida,mensaje}.429 concurrencia o503 transporte/timeout/respuesta MCP inválida: {estado:no_disponible,mensaje}. El error no se presenta como falta de información sobre el destino y no afirma que fue eliminado. Semáforo independiente del analizador.
- MCP revisar_estructura_enlace(direccion:str,entidad:str="otra",version:str="2026-12-12.1")->dict; versión inválida produce error de herramienta. Se valida contra el resultado determinista esperado; nunca se sustituye un fallo MCP por un éxito local. Entorno del subproceso limitado y sin claves; timeout20s/lectura10s, navegador25s.

/api/analizar añade únicamente enlaces_detectados:list[str] a una respuesta normal: hasta 8candidatos HTTP/HTTPS/www de la entrada o transcripción, sin deduplicados repetidos ni reparación de caracteres. No se consulta el nuevo MCP para detectarlos. Errores pueden omitir esa lista; pegar la dirección original sigue disponible. La transcripción y clasificación mantienen sus llamadas actuales.

La ruta/revisión se procesa en memoria. La dirección escrita permanece visible en el formulario/resultado local; puede contener datos personales y no se promete anonimización. Valores de query/fragmento no se repiten en el desglose, pero eso no modifica el original confirmado. Fuentes clicables solo de catálogo fijo; dirección inspeccionada siempre texto. No-store/CSP/CSRF y acceso loopback se conservan.
