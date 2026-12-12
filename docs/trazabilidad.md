# Trazabilidad de contribuciones y revisión

## Cómo interpretar la autoría

Eric define el problema, aporta experiencias, capturas/diseño e instrucciones, decide el alcance y autoriza las operaciones. El asistente y los agentes documentados implementan/redactan según esos pedidos. La identidad de Git configurada es la cuenta de Eric: el campo Author por sí solo no demuestra quién escribió materialmente el código.

No se alteran autores ni fechas pasadas. Los commits de esta rama añaden `Requested-by: Eric` y `Implemented-by: Codex (assistant)` al mensaje. Una revisión del asistente se identifica como tal, sin atribuir aprobación humana o independencia de otra cuenta. La publicación de una revisión con la cuenta conectada no la convierte en una revisión material de Eric.

| Evidencia | Participación humana / autorización | Trabajo asistido registrado | Límite de atribución |
|---|---|---|---|
| H-001–H-060, AI-001–AI-033 | Solicitudes y decisiones de Eric, capturas, correcciones, alcance. | Investigación, programación, diseño, pruebas y participación diferenciada cuando el AI log la identifica. | No se infieren fechas de acciones ni revisiones humanas ausentes. |
| H-061 / AI-034; commits 7074e0f–711d572 | Autoriza commits temáticos. | El asistente principal organiza y crea commits del trabajo acumulado. | Consolidación el 10 de diciembre, sin commits retroactivos. |
| H-062 / AI-035; a5d4e2c | Autoriza push a main. | El asistente publica y verifica remoto. | No hubo PR ni revisión previa de aquella consolidación; no se inventan ahora. |
| H-063 / AI-036; rama docs/entregables-finales | Autoriza completar entregables con rama, PR y revisión antes de main; sin funciones nuevas. | Documentación, diagramas, comprobaciones y revisión del asistente principal. | La revisión humana del contenido sigue pendiente de Eric. |

## Flujo de esta entrega

1. Crear rama desde main sincronizada a5d4e2c y preservar documentación anterior.
2. Actualizar artefactos vigentes y ejecutar verificaciones existentes sin Gemini.
3. Publicar rama y abrir PR con alcance, comprobaciones y limitaciones.
4. Revisar el diff y los contratos; registrar revisión COMMENT anclada al commit exacto. Resolver hallazgos antes de integrar. No se solicita APPROVE a la misma cuenta autora.
5. Integrar mediante merge normal con comprobación del SHA revisado; conservar rama y PR como evidencia. No hacer squash/force-push ni simular un flujo anterior.

El [PR #19](https://github.com/DREEP1404/sera-cuento/pull/19) registra el flujo. El detalle de comprobación se mantiene en [cierre de entregables](evidencias/cierre-entregables.md). GitHub conserva fecha, commit revisado y resultado real de integración. Este documento describe el procedimiento; el registro remoto acredita su ejecución.

## H-088/H-089 — Revisión estructural confirmada

| Comportamiento | Código | Comprobación |
|---|---|---|
| Estructura/comparación sin navegación | link_structure.py y catálogo de entidades | tests/test_link_review.py StructureTests |
| MCP real, validación y límites HTTP | link_client.py, mcp_server.py, __init__.py | ClientTests, LinkHttpTests y mcp-real.json |
| Confirmar/corregir/original, entidad y captura ampliable | link-review.js/css, index.html y app.js | navegador.json y capturas |

RF-09, CA-23 y AI-057; no se modifica RF-03 ni se añade un porcentaje de seguridad.

## Actualización H-090 — Reportes en lugar de comparación

La comparación de dominios/cuatro entidades descrita previamente queda sustituida. Dentro del análisis, confirmar/corregir/pegar URL con HTTP/HTTPS y pulsar «Confirmar y consultar reportes» envía la dirección completa a Google Safe Browsing por MCP, sin abrirla. Captura ampliable y sin reparación de transcripción. Amenaza reportada/sin reportes/fallo separados, fecha, acción y atribución; no garantía de seguridad. SAFE_BROWSING_API_KEY y activación del servicio por Eric pendientes; ver README/specs/api.md. La visita/contenido/redirecciones siguen futuras, no implementadas. RF-09/CA-23/AI-058; tests/test_link_reputation.py y evidencia actual.

H-091: después de la configuración de Eric se comprueban respuestas reales en dos direcciones públicas de prueba, por MCP y HTTP local, sin visitarlas. El pendiente anterior de activación/prueba inicial queda resuelto; no acredita exhaustividad/eficacia o seguridad de otros enlaces. Evidencias en reputacion/consulta-real-mcp.json y consulta-real-http.json.

## H-095/H-096 — Issues vinculadas y cierre pendiente

| Issue | Cambio | Estado comprobado |
| --- | --- | --- |
| #35 | PR #33: reportes de enlaces y presentación asociada | Cerrada/completada, PR integrado por Eric |
| #36 | PR #34: textos globales | Abierta, PR con base main sin conflictos; integración pendiente |
| #37 | PR #31: orientación Ya respondí | Abierta, implementación existente con conflictos de integración |

Registro retrospectivo, sin fingir que las issues precedían al trabajo. No se reabren tareas previas cerradas ni se afirma gestión de Projects. Prioridad de cierre: integrar limpieza, actualizar/verificar orientación existente y comprobar demo completa; sin funciones nuevas o aprobación académica atribuida.
