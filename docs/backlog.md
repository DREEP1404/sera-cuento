> Estado vigente (H-063, 10 de diciembre de 2026): el backlog de código #1–18 está cerrado según la comprobación remota. La siguiente planificación se conserva como historial y no significa que falte implementar cada fila. Los entregables académicos actuales y su evidencia están en [la matriz actual](requisitos-academicos.md); cerrar issues no acredita entrega docente.

# Backlog inicial e issues

Registro y comprobación: 2026-12-02T03:35:05-05:00 (America/Panama). Creado por el asistente principal por solicitud H-017 de Eric.

## Fuente de seguimiento

- [Tablero Kanban: Sera-Cuento_Proyecto final](https://github.com/users/DREEP1404/projects/2/views/1?system_template=kanban)
- [Issues del repositorio](https://github.com/DREEP1404/sera-cuento/issues)

GitHub es la fuente operativa del estado. Esta tabla es una instantánea inicial e índice de enlaces, no un segundo tablero que sustituya los cambios posteriores. Los detalles y listas de aceptación están en cada issue.

## Estado inicial comprobado

18 issues reales, todas creadas abiertas. El tablero las incorporó mediante su configuración existente. Cinco están en Ready y trece en Backlog; In progress, In review y Done están vacías. La PWA es propuesta futura, no parte de la entrega actual.

Las prioridades están en el **cuerpo de cada issue**; no se configuró el campo Priority del proyecto. P0 identifica trabajo esencial, P1 trabajo necesario para completar el producto y P2 una evolución futura. Los responsables son roles de planificación, no agentes ejecutándose ni usuarios asignados automáticamente. Las dependencias son enlaces explícitos; no se afirma haber configurado relaciones nativas de bloqueo.

## Índice

| Issue | Tarea | Prioridad propuesta | Estado inicial | Responsable por rol | Dependencias |
|---|---|---|---|---|---|
| [#1](https://github.com/DREEP1404/sera-cuento/issues/1) | [SC-01] Revisar y aprobar el alcance y los requisitos iniciales | P0 | Ready | Eric con apoyo de Guía | Ninguna |
| [#2](https://github.com/DREEP1404/sera-cuento/issues/2) | [SC-02] Investigar y documentar señales y niveles de riesgo | P0 | Ready | Eric con apoyo de Guía / Investigador | Ninguna |
| [#3](https://github.com/DREEP1404/sera-cuento/issues/3) | [SC-03] Evaluar framework web, OCR y requisitos de ejecución | P1 | Ready | Guía con apoyo técnico | Ninguna |
| [#4](https://github.com/DREEP1404/sera-cuento/issues/4) | [SC-04] Comparar opciones de IA gratuitas y de bajo costo | P0 | Ready | Guía con revisión de Eric | Ninguna |
| [#5](https://github.com/DREEP1404/sera-cuento/issues/5) | [SC-05] Definir y comprobar una integración MCP real | P0 | Backlog | Guía / Constructor | #3, #4 |
| [#6](https://github.com/DREEP1404/sera-cuento/issues/6) | [SC-06] Preparar el flujo Git y los roles de desarrollo con skills | P0 | Ready | Guía con dirección de Eric | Ninguna |
| [#7](https://github.com/DREEP1404/sera-cuento/issues/7) | [SC-07] Definir el modelo de datos y contrato de entrada y salida | P0 | Backlog | Guía con revisión de Revisor | #1, #3 |
| [#8](https://github.com/DREEP1404/sera-cuento/issues/8) | [SC-08] Construir la interfaz web de texto y captura | P1 | Backlog | Constructor / Interfaz | #1, #7 |
| [#9](https://github.com/DREEP1404/sera-cuento/issues/9) | [SC-09] Implementar recepción y validación de entradas en el backend | P0 | Backlog | Constructor / Backend | #3, #6, #7 |
| [#10](https://github.com/DREEP1404/sera-cuento/issues/10) | [SC-10] Integrar OCR local y manejar capturas ilegibles | P1 | Backlog | Constructor / OCR | #3, #9 |
| [#11](https://github.com/DREEP1404/sera-cuento/issues/11) | [SC-11] Aplicar y revisar privacidad, protección de datos y salida segura | P0 | Backlog | Constructor con revisión de Revisor / Seguridad | #7, #9 |
| [#12](https://github.com/DREEP1404/sera-cuento/issues/12) | [SC-12] Implementar el análisis de IA con criterios documentados | P0 | Backlog | Constructor con revisión de Revisor | #2, #4, #5, #7, #9, #11 |
| [#13](https://github.com/DREEP1404/sera-cuento/issues/13) | [SC-13] Presentar resultados y recuperación ante errores | P1 | Backlog | Constructor / Interfaz y Backend | #8, #10, #12 |
| [#14](https://github.com/DREEP1404/sera-cuento/issues/14) | [SC-14] Automatizar pruebas y evaluar falsos positivos y errores | P0 | Backlog | Revisor / Pruebas con apoyo de Constructor | #10, #11, #12, #13 |
| [#15](https://github.com/DREEP1404/sera-cuento/issues/15) | [SC-15] Preparar ejecución demostrable y comprobar ligereza | P1 | Backlog | Constructor con revisión de Revisor | #13, #14 |
| [#16](https://github.com/DREEP1404/sera-cuento/issues/16) | [SC-16] Completar documentación final y evidencias académicas | P0 | Backlog | Guía / Documentador con revisión de Eric | #6, #7, #14, #15 |
| [#17](https://github.com/DREEP1404/sera-cuento/issues/17) | [SC-17] Preparar demo, cinco diapositivas y entrega en Teams | P0 | Backlog | Eric con apoyo de Guía | #15, #16 |
| [#18](https://github.com/DREEP1404/sera-cuento/issues/18) | [SC-18] Futuro: evaluar evolución a PWA | P2 | Backlog | Guía y Eric | #15 |

## Uso del tablero

- Ready: puede empezar la tarea descrita; no prueba que ya esté en ejecución ni autoriza gastos o cambios de código.
- Backlog: trabajo pendiente, dependiente de decisiones o reservado para después.
- In progress: mover solo al comenzar trabajo real.
- In review: requiere una entrega concreta para revisar.
- Done: mover únicamente tras comprobar los criterios y registrar la revisión aplicable.

No activar todos los agentes a la vez por existir tarjetas. Eric mantiene la dirección y revisa alcance, decisiones y resultados.

El tablero conserva los límites visuales de la plantilla, incluido el aviso Backlog 13/5; no se modificaron esas preferencias. Es una advertencia de organización de la plantilla y no una declaración de tareas completadas ni un impedimento para conservar el backlog.

## Evidencia y pendientes

La búsqueda autenticada verificó 18 issues y sus títulos; la interfaz del proyecto mostró las 18 tarjetas y la distribución 5/13. No existían issues previas en la búsqueda inicial. No se cambiaron visibilidad, accesos, permisos, workflows, campos, ramas o commits. Los criterios de riesgo siguen pendientes de investigación.

## Actualización documental de SC-02 (investigación)

Eric aporta investigación preliminar en H-018; el asistente contrasta fuentes y prepara [criterios](investigacion/criterios.md), [registro de fuentes](investigacion/fuentes.md) y [24 casos sintéticos](investigacion/casos-evaluacion.md). Hay evidencia documental para revisión; no significa validación, ejecución de pruebas ni cierre de la issue #2. En esta intervención no se alteró el estado remoto de las issues ni se da por aprobada la issue #1. La tabla anterior conserva su carácter de instantánea inicial.


## Estado actualizado — 2026-12-06T01:20:12-05:00 — H-054

Esta actualización sustituye la instantánea inicial como estado de issues; no acredita modificación de columnas de Projects.

| Estado comprobado en GitHub | Issues |
|---|---|
| Cerradas, alcance técnico/inicial completado | #1–#5, #7–#11, #13, #15, #16 |
| Cerradas como no planificadas | #6, #17, #18 |
| Abierta: corregir afirmaciones de reputación no verificadas | [#12](https://github.com/DREEP1404/sera-cuento/issues/12) |
| Abierta: evaluar respuestas y registrar errores del analizador | [#14](https://github.com/DREEP1404/sera-cuento/issues/14) |

Las issues técnicas se reducen a problema, cambio esperado y comprobación. #10 refleja Gemini Vision; #16, README/instalación/ejecución/pruebas. #15 se cierra por arranque local y recuperación comprobados, sin afirmar benchmark formal ni SLA. Los cierres se apoyan en trabajo local sin nuevo commit, no en publicación o revisión académica.

**Retirada del Kanban pendiente de ejecutar/verificar:** #1, #2, #3, #4, #6, #17, #18. La credencial actual carece de permisos Projects y GraphQL devolvió INSUFFICIENT_SCOPES. No se solicitaron scopes automáticamente, no se cambiaron workflows y no se afirma haber retirado tarjetas ni conocer su columna actual. Ninguna issue fue eliminada permanentemente.


## Retirada del Kanban completada — 2026-12-06T01:34:48-05:00 — H-055

Resuelve el pendiente de Projects de H-054: con el acceso actualizado se retiraron las tarjetas #1, #2, #3, #4, #6, #17 y #18 del proyecto 2. Se verificaron 18 tarjetas antes y 11 después; los identificadores de las otras once coinciden exactamente. Las siete issues siguen existiendo y cerradas en el repositorio; no fueron eliminadas. Las tareas abiertas siguen siendo #12 y #14. No se modificaron filtros, campos, workflows ni otros proyectos.

## Cierre de #12 y #14 — 2026-12-06T02:36:49-05:00 — H-058

GitHub confirmó ambas issues cerradas como completed, con criterios y evidencia actualizados. Projects confirma #12 y #14 en Done; quedan 11 tarjetas, todas Done. La consulta de issues abiertas devuelve una lista vacía. No se eliminaron issues ni tarjetas adicionales; no se hicieron commits.

#12 contiene la prosa pública del proveedor mediante textos controlados, con citas y límites conservados. #14 registra 10 casos sintéticos: 8 coincidencias de estado/nivel y 2 fallos técnicos, más una comprobación única tras el ajuste editorial de I-05. Evidencia: docs/evidencias/primera-version.md y evaluacion-2026-12-06.json. El cierre verifica estas tareas acotadas; no acredita eficacia general ni ausencia de errores semánticos. La pertinencia de I-05 en R-12 y la disponibilidad del proveedor permanecen como limitaciones conocidas, sin ampliar este trabajo a una nueva función o evaluación general.

Servidor final reiniciado con el código actualizado, solo en127.0.0.1:8080; GET / y /api/estado devuelven HTTP200, clave configurada (no garantía de disponibilidad). Navegador de pruebas cerrado; servidor queda activo. Sin imágenes personales enviadas, nuevas dependencias, compras o publicación.
