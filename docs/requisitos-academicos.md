# Matriz actual de entrega

Actualizada el 10 de diciembre de 2026 a partir del enunciado y la lista «Entregar» aportados por Eric. Este índice distingue archivos/evidencias de una aprobación académica. [Matriz inicial y relación con laboratorios](historial/requisitos-academicos-planificacion.md).

| Entregable | Evidencia actual |
|---|---|
| Repositorio Git con branch | Rama real `docs/entregables-finales`, base a5d4e2c; [ramas en GitHub](https://github.com/DREEP1404/sera-cuento/branches). |
| Issues | [Issues #1–18](https://github.com/DREEP1404/sera-cuento/issues?q=is%3Aissue); historial conservado, tareas de código cerradas. Cierre de issues no equivale a entrega docente. |
| Commits identificables humano/agente | [Trazabilidad y límites de atribución](trazabilidad.md), Git y registros humanos H-001 en adelante. |
| PR / equivalente y revisión | [PR #19](https://github.com/DREEP1404/sera-cuento/pull/19) y [evidencia de cierre](evidencias/cierre-entregables.md); revisión del asistente registrada antes de integrar. |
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


## Auditoría de la lista «Entregar» — 2026-12-12T18:55:53-05:00 / H-100

Se contrastan los11renglones de la captura reenviada por Eric: Git con ramas, issues, commits atribuibles, PR/revisión, pruebas automatizadas, historial, unitarias, modelo de datos, arquitectura final, README y AI log/specs. Todos tienen artefactos/evidencias en este índice. El diagrama estaba desfasado respecto de la consulta de reportes ya implementada; PNG/SVG/Mermaid se actualizan en el PR de H-099 junto con la versión del catálogo. Modelo de datos sin base de datos sigue siendo válido como contrato/ciclo de vida.

Pendiente antes de dar por cerrado: revisar e integrar este PR, que incorpora el commit documental de #38 y no requiere repetir esos cambios, verificar Sonar del SHA final y ejecutar comprobación local de la rama integrada. #31 no debe integrarse, por decisión de exclusión de Eric; #37 no planificada. La falta de PR original de la consolidación temprana sigue declarada, sin inventar commits humanos o revisiones independientes. La autoría técnica asistida y la dirección/decisiones humanas están separadas; si el profesor exige commits de código escritos por una persona, eso no se sustituye afirmando autoría humana ficticia.

La existencia de archivos no acredita aprobación docente, exposición o envío a plataforma. Este chequeo cubre la lista aportada, no una garantía de calificación ni un requisito adicional inferido. No se añaden funcionalidades o presentaciones.


[Diagrama final editable en Excalidraw](diagramas/arquitectura-final.excalidraw). Contiene elementos nativos, sin incluir orientación posterior ni navegación por destinos sospechosos (H-101).


## Referencia visual definitiva de la presentación — H-102

Usar [planteamiento inicial de Excalidraw](diagramas/arquitectura-inicial-excalidraw.png) y [final exportado desde Excalidraw](diagramas/arquitectura-final.png). El [archivo final editable](diagramas/arquitectura-final.excalidraw) contiene77elementos nativos. Ambos diagramas de presentación conservan el mismo lenguaje visual; SVG/PNG son exportaciones de la escena final, no diseños distintos. La propuesta anterior y la representación Mermaid se conservan como antecedentes/soporte técnico.
