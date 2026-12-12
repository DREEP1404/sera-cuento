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

## H-097 — Issues iniciales con PR relacionado

La implementación inicial se publicó directamente en main durante la consolidación, antes del primer PR. Esta asociación se añade ahora, sin crear PRs retroactivos ni atribuir la introducción del código a PRs posteriores. Cada issue enlaza su commit y el papel del PR relacionado (documentación, verificación o seguimiento). Los estados y fechas de cierre anteriores no se cambian.

| Issue | PR relacionado | Commit inicial | Papel del PR |
| --- | --- | --- | --- |
| #1 | #19 | c5123cd | documentación del alcance |
| #2 | #19 | c5123cd | documentación de criterios |
| #3 | #19 | c5123cd | arquitectura y tecnologías |
| #4 | #19 | c5123cd | decisiones y proveedores |
| #5 | #33 | ed93004 | seguimiento MCP |
| #7 | #19 | b36177b | documentación del contrato API |
| #8 | #23 | a1cd3a8 | interfaz/vista ampliada de #26 integrada en main |
| #9 | #30 | b36177b | validación y preparación de capturas |
| #10 | #19 | b36177b | documentación de Gemini Vision |
| #11 | #33 | b36177b | seguimiento de seguridad; aviso secundario #29 |
| #12 | #34 | ed93004 | seguimiento de textos públicos controlados |
| #13 | #32 | a1cd3a8 | presentación de carga/resultados |
| #14 | #19 | 711d572 | documentación de evaluaciones |
| #15 | #19 | 7074e0f | verificación del arranque local |
| #16 | #19 | 7074e0f | README y documentación técnica |

Los 15 vínculos se comprobaron en closingIssuesReferences de GitHub. Las referencias inicialmente añadidas a #26/#29 no aparecían en Desarrollo por dirigirse a ramas intermedias; #8 se vincula a #23 (integración main de #26) y #11 a #33 (seguimiento de seguridad), conservando las referencias secundarias. No se alteran aquellos PRs cerrados para simular bases distintas.

#6, #17 y #18 siguen descartadas/no planificadas; se documenta que no existe un PR de implementación de sus criterios, sin inventarlo ni marcarlas completadas. Las issues nuevas #35–#37 conservan sus vínculos #33/#34/#31, respectivamente.


## Actualización de alcance final — H-098

PR #34 ya integrado según GitHub al registrar esta unidad. PR #31 se conserva abierto sin merge por decisión de Eric: orientación posterior fuera de la entrega final. #37 cerrada not_planned, no completada; sus criterios anteriores de integración dejan de ser pendientes obligatorios. Se conservan las asociaciones e historia anteriores. Google Safe Browsing sigue consultando reportes sin visitar destinos.

## H-099/H-100 — Ajuste de cierre

Issue #39: catálogo2026-12-12.2 y panel condicional; fuentes F29–F33,13casos sintéticos con un timeout conservado/reintento separado,100Python/10Node y18combinaciones de navegador. Documentación y diagrama final sincronizados. Revisión material por Codex principal, no independiente. PR y Sonar pendientes de publicación/comprobación; sin merge automático.
