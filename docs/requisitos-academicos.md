# Matriz actual de entrega

Actualizada el 10 de diciembre de 2026 a partir del enunciado y la lista «Entregar» aportados por Eric. Este índice distingue archivos/evidencias de una aprobación académica. [Matriz inicial y relación con laboratorios](historial/requisitos-academicos-planificacion.md).

| Entregable | Evidencia actual |
|---|---|
| Repositorio Git con branch | Rama real `docs/entregables-finales`, base a5d4e2c; [ramas en GitHub](https://github.com/DREEP1404/sera-cuento/branches). |
| Issues | [Issues #1–18](https://github.com/DREEP1404/sera-cuento/issues?q=is%3Aissue); historial conservado, tareas de código cerradas. Cierre de issues no equivale a entrega docente. |
| Commits identificables humano/agente | [Trazabilidad y límites de atribución](trazabilidad.md), Git y registros humanos H-001 en adelante. |
| PR / equivalente y revisión | [PRs del repositorio](https://github.com/DREEP1404/sera-cuento/pulls?q=is%3Apr) y [evidencia de cierre](evidencias/cierre-entregables.md); revisión del asistente registrada antes de integrar. |
| Pruebas automatizadas y unitarias | [tests](../tests), comando reproducible en README y [resultado de cierre](evidencias/cierre-entregables.md). |
| Historial de cambios | [CHANGELOG](../CHANGELOG.md), historial Git y [registro humano](decisiones-y-participacion.md). |
| Modelo de datos | [Objetos, contratos, cardinalidades y ciclo de vida](modelo-de-datos.md); sin base de datos. |
| Arquitectura final | [Especificación](../specs/architecture.md), [PNG](diagramas/arquitectura-final.png), [SVG](diagramas/arquitectura-final.svg), [Mermaid editable](diagramas/arquitectura-final.mmd). |
| Arquitectura original | [Imagen aportada de planificación](diagramas/arquitectura-inicial-propuesta.png); diferencias documentadas, no se presenta como implementación. |
| README | [Instalación, ejecución, pruebas e índice](../README.md). |
| AI Development Log | [AI log cronológico](../specs/ai-log.md); distingue trabajo asistido de aprobación humana. |
| Specs | [outcome](../specs/outcome.md), [architecture](../specs/architecture.md), [business-rules](../specs/business-rules.md), [api](../specs/api.md), [acceptance-criteria](../specs/acceptance-criteria.md), [ai-log](../specs/ai-log.md). |
| IA y MCP | Gemini REST + herramienta real `obtener_criterios` stdio; [contrato](../specs/api.md) y evidencia histórica en primera-version.md. |
| Skills y participación de agentes | Skills locales en `.agents/skills`; procedencia y hashes en sources.json. Roles de desarrollo en AGENTS y registros AI; no equivalen a agentes autónomos del producto. |

## Lo que esta entrega no acredita

La documentación no sustituye aceptación del profesor, envío en Teams ni exposición. Según el enunciado previamente leído: presentación el 14 de diciembre de 2026, salón 3-418, ventana de grupo 6:30–8:30 p. m.; máximo cuatro minutos/cinco diapositivas; mostrar arquitectura original/final si cambió, cuatro elementos de entrega y AI log. Teams «Proyecto Final»: 16 de diciembre de 2026, 5:30 p. m. Eric debe confirmar que no haya avisos posteriores del profesor.

No se crean PPT, tareas de publicación ni nuevas funcionalidades en esta unidad. Los 16 laboratorios tienen una correspondencia histórica ya documentada; no se afirma que todos sus mecanismos estén implementados. La aplicación usa nube y MCP local; no usa RAG, n8n, modelos locales o agentes autónomos solo por aparecer en un laboratorio.

Para revisar primero: [alcance real](../specs/outcome.md), [limitaciones de análisis](../specs/business-rules.md) y [atribución honesta](trazabilidad.md). La investigación legal anterior se conserva como antecedente, no como certificación ni requisito añadido a la interfaz.
