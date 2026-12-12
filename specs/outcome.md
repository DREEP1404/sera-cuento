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

## Ampliación autorizada H-080/H-081 — orientación posterior

RF-08: «Ya respondí, ¿qué hago?» permite elegir una o varias de seis situaciones y consultar un plan de acciones con fuentes y fecha. Se sirve desde una segunda herramienta MCP local, sin Gemini, campos libres, archivos ni historial de selecciones. Evidencia: tests/test_recovery.py, tests/test_recovery_app.py y docs/evidencias/orientacion-posterior.

Esta autorización sustituye la exclusión anterior únicamente para esta función; no habilita visitas de enlaces, diagnósticos de malware, garantías de recuperación ni agentes autónomos en ejecución. La eficacia de las recomendaciones y la comodidad del flujo aún requieren evaluación con usuarios.
