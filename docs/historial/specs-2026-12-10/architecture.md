> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Arquitectura inicial propuesta

## Flujo

Persona -> navegador web -> validación del backend -> preparación de texto o OCR -> protección de datos -> análisis -> validación de respuesta -> presentación de orientación.

El navegador presenta la interfaz y envía la entrada. El backend administra validaciones, OCR propuesto, normalización, enmascaramiento, coordinación y comprobación del resultado. Las tareas de mayor cómputo se ubicarían del lado servidor; esto reduce carga en el dispositivo del ciudadano, pero no elimina necesidades de hardware, conexión o alojamiento.

## Componentes y estado

| Componente | Situación |
|---|---|
| Python | Preferencia de Eric; tecnología prevista. |
| Framework web | Pendiente; Flask es candidato, no instalado ni seleccionado. |
| OCR local en backend | Propuesta pendiente de comparar y probar. Tesseract es candidato. |
| Coordinación | Funciones del backend propuestas; no requiere otro modelo para coordinar. |
| Analista y Orientador | Dos roles internos propuestos; utilidad y cantidad sin aprobación explícita. |
| Modelo / proveedor | No elegido. Evaluar opciones gratuitas primero y con costo si se justifican. |
| MCP | Obligación académica condicional; integración concreta por validar. |
| Base de datos | No necesaria por ahora; historial y SQLite no aprobados. |
| PWA | Propuesta futura fuera de la primera entrega, por petición de Eric (H-016). Ver [propuestas futuras](../docs/propuestas-futuras.md). |
| Despliegue | No elegido ni configurado. |

## MCP

La propuesta visual previa plantea cliente MCP en backend <-> servidor MCP/adaptador <-> API del proveedor. Es una posibilidad de diseño, no una decisión validada ni una integración existente. Deben verificarse su utilidad, ubicación, transporte y compatibilidad. Una API de IA no equivale a MCP. Documentar qué integración real cumple la guía y con qué prueba; no imponer un adaptador innecesario sin evaluar alternativas académicamente válidas.

## Privacidad y errores

Propuesta: HTTPS en despliegue; claves solo en backend; validación de tipo/tamaño; archivos temporales con eliminación comprobada; sin mensajes o capturas en registros por defecto; contenido recibido tratado como datos no confiables; salida validada y presentada de forma segura. El enmascaramiento puede ser imperfecto y debe evaluarse. No presentar un fallo de IA como riesgo bajo.

## Diagramas

Eric reporta haber confeccionado y enviado diagramas de Excalidraw de arquitectura y equipo de desarrollo. No se han inspeccionado los archivos enviados: no afirmar que son idénticos a las imágenes creadas en este chat. Incorporar posteriormente los `.excalidraw` y exportaciones reales, conservando la versión inicial. La arquitectura final reflejará la implementación comprobada.

## Modelo de datos conceptual (borrador)

Sin exigir persistencia:

- Entrada: tipo (texto/imagen), contenido temporal y metadatos técnicos mínimos.
- Hallazgo/indicador: criterio y fuente pertinente, evidencia protegida y su origen, explicación, limitaciones y recomendación; separar observación de inferencia.
- Resultado: estado del análisis y causa separados del nivel de riesgo; hallazgos, explicación y recomendaciones. Evidencia insuficiente no equivale a fallo técnico; propuesta de representación en [contrato](api.md).
- Error: clase del fallo, mensaje útil y posibilidad de reintento.

Es un borrador del modelo conceptual, no un modelo final ni un esquema de base de datos. Definir tipos, cardinalidades, validaciones y ciclo de vida antes de darlo por entregado.

## Fundamentación recibida

Eric aportó investigación preliminar (H-018), contrastada en [fuentes](../docs/investigacion/fuentes.md). [Criterios](../docs/investigacion/criterios.md) es la fuente única de indicadores y niveles candidatos. No se modifica el flujo implementado: no hay clasificador en el repositorio observado. No asumir que texto/captura permiten autenticar remitentes o recuperar destinos ocultos de enlaces.

## Stack recomendado para revisión — 2026-12-04T17:06:40-05:00

Esta es la propuesta técnica del asistente solicitada por Eric en H-025; no una selección aprobada o instalación realizada. Se apoya en la preferencia por Python, una web ligera y un backend que gestione el procesamiento. No hay versiones bloqueadas ni comprobación de integración completa.

| Capa | Propuesta | Estado |
|---|---|---|
| Lenguaje | Python 3.12 como base inicial disponible | Se observó Python 3.12.10; no se modificó el entorno. |
| Backend y plantillas | Flask y Jinja | Recomendados para un sitio con páginas y flujo de formulario; pendientes de decisión e implementación. |
| Interfaz | HTML, CSS y JavaScript sencillo | Objetivo de poca carga en navegador; no rendimiento ya demostrado. |
| Imágenes y OCR | Pillow, pytesseract y motor Tesseract con datos de idioma español | Candidatos; instalación del motor y calidad de capturas necesitan prueba. |
| MCP | SDK oficial de Python para cliente/servidor e integración útil y comprobable | La función concreta y el transporte se fijarán en una prueba de viabilidad; no sustituye elegir modelo. |
| Pruebas | unittest y cliente de pruebas de Flask | Propuesta con automatización; no pruebas ya escritas o superadas. |
| Análisis de IA | Modelo/proveedor por elegir tras evaluación | Preferencia gratuita; costo, privacidad, latencia y recursos por comparar. |
| Datos | Procesamiento temporal; sin base de datos inicial | Historial/SQLite siguen sin aprobarse. |
| Despliegue | Pendiente de resolver | No se contrataron servicios ni se eligió alojamiento. |

Inspección local de solo lectura: Ollama aparece como comando disponible, lo que no demuestra que tenga un modelo apropiado cargado o rendimiento suficiente. Tesseract no aparece en PATH; eso no demuestra que no exista instalado fuera de PATH. No se ejecutaron modelos, instalaciones o pruebas de OCR.

Documentación primaria consultada el 4 de diciembre de 2026:
- [Flask: descripción y dependencias](https://flask.palletsprojects.com/en/stable/) y [compatibilidad/entornos](https://flask.palletsprojects.com/en/stable/installation/): framework WSGI y plantillas Jinja; soporte declarado desde Python 3.9.
- [Tesseract](https://tesseract-ocr.github.io/tessdoc/): motor OCR; [pytesseract](https://github.com/madmaze/pytesseract) como puente Python; [Pillow](https://pillow.readthedocs.io/en/stable/) para imágenes. Falta fijar versiones compatibles y verificar datos españoles.
- [SDK oficial MCP](https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md): cliente/servidor y transportes; la rama consultada declara Python 3.11+. No copiar ejemplos de una versión sin fijar compatibilidad.
- [unittest](https://docs.python.org/3/library/unittest.html): automatización y organización de pruebas.

La recomendación no garantiza que toda la operación pueda ser gratuita ni autoriza contratar una API. Antes de implementar se deben registrar decisiones de stack y comprobar viabilidad; PWA sigue como evolución futura.

## Análisis de URL recomendado tras H-034 — sin implementar

Ver [contraste y alcance propuesto](../docs/investigacion/criterios.md#propuesta-de-enlaces-aportada-y-contraste-técnico-h-034). Primera etapa: contenido/dirección visibles sin visitar enlaces. urllib.parse es estándar pero no valida seguridad; tldextract es dependencia externa candidata, con PSL local versionada y descargas/caché explícitamente configuradas; sin base de datos no implica sin caché o archivos. Valorar sufijos privados para distinguir tenants. El codec IDNA incluido y el paquete externo idna no son equivalentes; definir política compatible con interpretación web antes de escoger. No se fijan ni instalan librerías adicionales.

RDAP/DNS/TLS/redirecciones, rapidfuzz y entropía quedan como candidatos por evaluar, no componentes obligatorios. No se acepta rendimiento 0 ms ni plazo total 2–3 s sin medición: timeout de lectura no es presupuesto global. Modelo en memoria no garantiza bajo consumo ni ausencia de datos temporales. WHOIS no es garantía de disponibilidad; considerar RDAP y cobertura real si se autoriza esa ampliación. Ninguna consulta se ejecutó contra URLs aportadas.

Exponer una herramienta de análisis mediante MCP es una posibilidad propuesta; concretar cliente, servidor, transporte, función útil y prueba académica antes de afirmar integración. La investigación recibida no cambia la autorización de solo documentación.

## Primera implementación local — H-039

Esta sección describe el código actual; las secciones anteriores conservan las propuestas iniciales. No confundirlas con despliegue público o evidencia del profesor.

- Python3.12; Flask/Jinja; HTML/CSS/JS sin CDN; Waitress en127.0.0.1:8080, debug deshabilitado.
- Entrada validada en backend: una modalidad,6000caracteres,PNG/JPEG5MiB/12MP. Una sola evaluación simultánea por proceso.
- OCR: Pillow valida/decodifica; Tesseract recibe PNG por stdin y devuelve UTF8 por stdout. No se escribe una captura propia; la recepción HTTP puede usar temporales gestionados por Werkzeug. Ruta corta de Windows cuando existe para datos con acentos. Timeout10segundos.
- Coordinador: minimización heurística del texto; cliente MCP obtiene catálogo2026-12-04.1; Gemini analiza y luego revisa con el mismo modelo; validación Pydantic/citas/estados y recomendaciones de catálogo.
- MCP: servidor local sera_cuento.mcp_server, herramienta obtener_criterios(version), SDK1.28/stdin-stdout; proceso hijo por solicitud, sin clave en su entorno explícito. El contenido del usuario no determina comandos ni archivos. La prueba confirmó8indicadores.
- API Gemini: endpoint fijo de Google por HTTPS, HTTPX sin redirecciones automáticas/proxies de entorno; modelo predeterminado gemini-3.1-flash-lite. Clave de entorno/registro Windows, nunca enviada al frontend. Sin reintentos automáticos. Timeout por operación35segundos no equivale a plazo total absoluto de la petición.
- Hallazgos sustentados en citas exactas del texto preparado; fuentes/recomendaciones vienen del catálogo. El backend no certifica la verdad semántica de las explicaciones ni garantiza detectar toda certeza inventada mediante expresiones regulares.
- Sesión firmada efímera solo para token CSRF; no contiene mensaje/resultado. Host/Origin locales, CSP y salida como texto, no-store. Sin historial, navegación de enlaces ni base de datos.
- Constructor, Interfaz y Revisor participaron como agentes separados en desarrollo; Analista/Evaluador son pasos del producto, no personas ni verificación independiente. Orientaciones finales de catálogo, no una tercera llamada generativa.

El ejecutable OCR quedó en C:/Program Files/Tesseract-OCR por decisión del instalador; .tools/tessdata contiene los idiomas. pytesseract fue instalado durante preparación, pero la implementación final no depende de él. Modelo, versión de criterios y cambios de esquema deben reevaluarse si cambian. La interfaz actual se ajustará al bosquejo anunciado en H-040.

## Actualización H-043 — imagen a texto mediante Gemini

Sustituye el adaptador Tesseract por visión remota con Gemini3.1FlashLite. Pillow valida PNG/JPEG y12MP; normaliza a JPEG sin EXIF en memoria; se envía inlineData por HTTPS al endpoint fijo, sin Files API ni navegación. Esquema de transcripción: texto y legible; si no es legible, evidencia insuficiente. Si hay error/timeout/salida inválida, fallo técnico indeterminado. Se conserva límite6000caracteres después de extracción.

La captura completa es accesible al proveedor antes de proteger texto: UI advierte retirar datos personales. No se afirma anonimización previa. La transcripción puede alterar caracteres; las citas se validan contra esa transcripción, sin garantía de fidelidad a la imagen. /api/estado incluye extraccion_imagen=gemini_vision y mantiene ocr_disponible como alias de compatibilidad para clave presente. Respuestas de imagen agregan extraccion_imagen y limitacion_visual. Nombre interno ocr.py conservado, sin dependencia activa de Tesseract. Timeout45s por operación visual, sin reintentos automáticos.

[Documentación oficial de imágenes Gemini](https://ai.google.dev/gemini-api/docs/image-understanding).

## Interfaz derivada de Stitch — H-045/H-046

Adaptación de inicio y resultados sobre el flujo real, con logo original local, CSS/JS propios y cabecera gris oscuro. GET/guia, GET/como-funciona y GET/privacidad sirven contenido informativo escapado en Jinja. No se ejecuta Tailwind del ZIP, no se cargan fuentes de Google ni recursos remotos para la presentación. Previsualización de capturas con blob URL local revocada al limpiar/reemplazar; no historial ni óvalos inventados. Las evidencias siguen referidas al texto preparado por la IA, no a posiciones verificadas en los píxeles.


## Presentación por estados — H-049

La ruta principal conserva una sola página con tres vistas mutuamente excluyentes en app.js: entry, loading y result. Se ocultan entrada/contexto durante carga y resultado; el resultado ocupa el área principal desde arriba. Carga por modalidad y spinner sin porcentaje ni fases ficticias. Foco programático al título de carga/resultado; error de validación vuelve al formulario con su alerta. Edición conserva la entrada; nuevo análisis borra entrada, resultado y preview. Detalles de hallazgos y captura/límites son desplegables para reducir longitud sin eliminar información.

Inicio explícito en ambos templates. Privacidad añade aviso previo y marco de referencia enlazado mediante renderizado Jinja condicionado a esa página; CSS/JS siguen locales. No se cambian endpoints, contratos de resultado, extracción visual, motor, almacenamiento o dependencias. Se reinicia exclusivamente el servidor local Python para cargar plantillas/código informativo actualizados.


## Páginas informativas dedicadas — H-050

Las rutas /guia, /como-funciona y /privacidad usan templates dedicados que extienden info_base.html, con navegación común, estado de página activa y footer. info.css comparte la estructura; guia.css/guia.js, como.css y privacidad.css aíslan la presentación de cada vista. Los estilos y scripts son locales; no se ejecuta código del ZIP ni se incorporan CDNs o fuentes externas.

Guía: cinco diapositivas manuales con controles, puntos, contador y teclado; ayuda situada debajo de la tarjeta, a la derecha de controles en escritorio. Cuatro recortes educativos aportados y un ejemplo textual sintético de pago previo. Cómo funciona: tres capturas de la aplicación local (entrada, carga y resultado), recortadas sin navegador/cabecera; resultado generado por respuesta simulada claramente identificada, no prueba de Gemini. Enlaces locales de ampliación. Privacidad: resumen/aviso inmediato, índice horizontal, recorrido sin tarjetas y tres detalles nativos, sin JavaScript propio.

Los PNG educativos son recursos estáticos deliberadamente seleccionados y minimizados para esta guía; no constituyen un historial de capturas subidas al analizador. No se guardan los originales completos en el proyecto ni se cambia el flujo de tratamiento de la entrada de usuarios. El servidor local se reinició para cargar las rutas/templates actualizados. No se modifican el motor, API de análisis, modelo, dependencias o facturación.


## Corrección final de páginas — H-054

Solo guia.html, privacidad.html, privacidad.css y el PNG local guide/garantia.png cambian en esta unidad. La guía usa cinco imágenes aportadas, sin rama de conversación sintética. Privacidad tiene tres secciones breves y un aviso del proveedor, sin índice ni marco legal. Sin cambios en rutas, motor, esquemas o dependencias. Cómo funciona, sus tres PNG y su CSS fueron comparados por hash y permanecen idénticos. Los materiales históricos anteriores describen versiones previas.

## Textos de uso y cortes naturales — H-059

Se retiran los rótulos de demo/proyecto universitario y las etiquetas superiores de las cuatro páginas. Inicio conserva ejemplos bajo «Ejemplos de mensajes», con recomendaciones sencillas. El título tiene una frase inicial y la marca en dos bloques; la guía elimina su salto forzado y aprovecha el ancho de la introducción. Se conservan el carrusel, la estructura de Cómo funciona y las tres secciones de Privacidad, con avisos reales sobre envío completo a Gemini, datos que retirar, ausencia de historial propio y condiciones del proveedor.

Las tres imágenes recortadas de Cómo funciona se actualizan desde la interfaz: contenido de ejemplo y resultado guardado real de S-02, reproducido con POST interceptado sin nueva consulta a Gemini. «Ejemplo de resultado» identifica su función ilustrativa; no se afirma que provenga de un fraude confirmado. No cambia el clasificador, contratos, dependencias ni las cinco capturas reales de la guía. La respuesta de acceso restringido solo cambia su redacción, conservando HTTP403 y el acceso local.
