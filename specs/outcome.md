# Resultado y alcance vigentes

Estado contrastado con el código el 10 de diciembre de 2026. Solicitud H-063. [Planificación anterior](../docs/historial/specs-2026-12-10/outcome.md).

## Problema y resultado

¿Será Cuento? ayuda a interpretar la intención de mensajes recibidos y elegir una acción prudente. Recibe texto o una captura PNG/JPEG y muestra señales observadas, citas, explicación breve, limitaciones y recomendaciones en español. Es orientación sobre posibles estafas; no acredita un delito ni garantiza legitimidad.

La primera entrega es una aplicación local funcional para demostrar el flujo completo. La API de Gemini requiere internet; «local» se refiere al servidor y al acceso de la aplicación, no a la inferencia. La clasificación sigue siendo experimental y no cuenta con eficacia general demostrada.

## Requisitos y evidencia

| ID | Comportamiento actual | Evidencia |
|---|---|---|
| RF-01 | Pegar texto de hasta 6.000 caracteres; rechazar vacío o exceso. | tests/test_app.py |
| RF-02 | Una captura PNG/JPEG de hasta 5 MiB y 12 millones de píxeles; transcripción por Gemini Vision. | tests/test_ocr.py y test_app.py |
| RF-03 | Bajo, medio, alto o indeterminado; entrada inválida sin nivel. | schemas.py y tests/test_engine.py |
| RF-04 | Hallazgos con citas literales, explicación, límites y recomendación. | engine.validate_output y catálogo criteria.py |
| RF-05 | Aviso de orientación y de que bajo no significa seguro. | engine.py, plantillas y app.js |
| RF-06 | Corregir, reintentar o iniciar otro análisis; vistas entrada → carga → resultado. | static/app.js; comprobación visual histórica en evidencias |
| RF-07 | Separar evidencia insuficiente, fallo técnico y entrada inválida. | tests/test_app.py y test_engine.py |
| RNF-01 | Servidor en loopback; sin debug; navegación adaptable. | __main__.py, CSS y evidencias de interfaz |
| RNF-02 | No hay historial propio ni base de datos de mensajes. | modelo de datos y revisión de código |
| RNF-03 | Credencial en backend; minimización heurística del texto. | provider.py, engine.py y pruebas |
| RNF-04 | Decisiones humanas y trabajo asistido trazables. | registro humano, AI log y trazabilidad |

## Límites del producto

Gemini recibe los píxeles de la captura antes de minimizar el texto transcrito. El aviso al usuario y el enmascaramiento no garantizan anonimización. El proveedor aplica sus propias condiciones. No visitamos enlaces, verificamos remitentes ni comprobamos destinos ocultos.

No se incluyen cuentas, historial, SQLite, PWA, publicación, lectura de correo/WhatsApp, navegación de enlaces, nuevas funciones educativas ni agentes autónomos. Las ideas previas permanecen en propuestas futuras. El trabajo H-063 completa documentación y revisión sin ampliar funciones.

## Validación pendiente de alcance científico

No hay conjunto representativo ni medición de precisión general. La muestra sintética real y sus fallos están en [evaluación del 6 de diciembre](../docs/evidencias/evaluacion-2026-12-06.json). Las pruebas unitarias comprueban contratos y errores; no certifican que Gemini interprete correctamente cualquier mensaje. La entrega y aprobación del profesor son acciones externas aún no acreditadas.

## RF-09 — Consulta de reportes de enlaces (H-090 sustituye H-088/H-089)

Dentro del resultado, elegir/corregir/pegar URL y confirmar envío a Google Safe Browsing. Sin entidad ni comparación de dominios. MCP devuelve amenaza reportada, sin reportes o consulta no disponible; evidencia del proveedor, fecha y acción clara, sin prometer seguridad. No nueva llamada Gemini ni cambio del riesgo. No abrir destinos, comprobar disponibilidad, redirecciones o contenido. H-091: configuración reportada por Eric, clave detectada y respuestas reales del proveedor comprobadas en dos direcciones públicas mediante MCP y POST local; sin abrirlas ni medir eficacia general.


## Alcance vigente de entrega final — H-098

Presentación prevista por Eric para el 14 de diciembre de 2026. Se conserva análisis de texto/capturas y consulta opcional de reportes de enlaces mediante Google Safe Browsing. No se abre la página sospechosa ni se inspecciona su contenido. «Ya respondí, ¿qué hago?» queda fuera del alcance final: implementación conservada en PR #31 abierto, sin merge; #37 cerrada como no planificada. Integrar esa rama ya no es un requisito de cierre. Esta decisión sustituye propuestas anteriores de integración, sin borrar su historia.

## Ajuste H-099 para cierre de entrega

Se conserva la funcionalidad existente; el catálogo contextual panameño distingue conversación cotidiana de ambigüedad esencial y peticiones delicadas. La consulta de reportes se ofrece solo cuando se detecta un candidato literal en el texto o transcripción. La confirmación sigue siendo obligatoria; no se navega por el destino. La nueva muestra sintética comprueba expectativas concretas, no precisión general.
