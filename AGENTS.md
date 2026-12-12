# Instrucciones del proyecto «¿Será Cuento?»

## Dirección y alcance

Eric es el director humano del proyecto. El nombre visible es «¿Será Cuento?» y el repositorio es `sera-cuento`. Antes de cambiar archivos, revisar estas instrucciones y el estado local. No sobrescribir trabajo ajeno. No hacer commits, cambios remotos, configurar servicios ni contratar productos sin autorización aplicable del director. La autorización actual cubre documentación y, por petición H-017, la creación y organización del backlog de issues de `DREEP1404/sera-cuento` en el proyecto Kanban 2. Esa autorización documental previa no cubría compras, commits, publicación o motor de riesgo. Actualización H-039: Eric autoriza iniciar programación y ejecutar agentes; permite implementación y pruebas locales y sus dependencias necesarias, sin compras, publicación ni commits. Crear una issue de implementación no autoriza por sí solo ejecutarla. Actualización H-061: Eric autoriza consolidar el trabajo existente mediante commits locales separados por responsabilidad. Esta autorización permite esos commits con fechas reales; no implica push, publicación, compras o nuevas funcionalidades. Actualización H-062: Eric autoriza después subir los commits existentes a origin/main. Esta operación no autoriza despliegues, cambios de visibilidad, force-push ni nuevas funcionalidades.

La aplicación orienta sobre señales de posibles estafas; no garantiza legitimidad ni confirma por sí sola un delito. Web ligera con prioridad de uso desde computadora. PWA se registra como propuesta futura por petición de Eric (H-016), fuera del alcance de la primera entrega. La entrega actual es una primera versión funcional de alcance acotado que se mostrará mediante una demo; la demo no sustituye aplicación, pruebas ni evidencias académicas. Texto o captura de pantalla como entradas. Sin almacenamiento de mensajes o capturas por defecto; historial y SQLite no aprobados.

Actualización H-063: Eric autoriza completar los entregables pendientes, actualizar documentación y trabajar en una rama con pull request y revisión registrada antes de integrar a main. Permite commits, push de esa rama y merge revisado, sin funcionalidades nuevas, despliegue, compras ni reescritura de historial.

Actualización H-078: Eric autoriza recorte local de capturas antes del envío, con PR nuevo. Permite implementación, comprobaciones locales y commit/push del cambio, conservando API, proveedor, límites y ausencia de historial. No autoriza publicación, compras ni anonimización garantizada.

Actualización H-089: Eric autoriza la revisión local de estructura de enlaces confirmados y comparación con cuatro entidades documentadas, integrada en el analizador, con pruebas y PR nuevo. Sin navegación de destinos, reputación remota, compras, publicación o cambios de clasificación.

## Roles

- Guía: arquitectura, investigación, especificaciones y organización de documentación, carpetas, skills y MCP.
- Constructor: implementación, integración y pruebas asociadas.
- Revisor: revisión diferenciada, pruebas, privacidad y seguridad.
- Documentador: especialista temporal bajo Guía. Mantiene requisitos, decisiones, participación humana y AI Development Log. No aprueba decisiones en nombre de Eric.

La organización de tres roles principales y especialistas temporales fue aceptada por Eric. El nombre Documentador concreta una responsabilidad editorial propuesta; este archivo no configura ni inicia agentes. No delegar solo por la existencia de estos roles: hacerlo cuando exista autorización y una tarea separable. El responsable revisa e integra las entregas. No atribuir al director o a un subagente trabajo realizado por el asistente principal.

## Registro obligatorio de trabajo y participación humana

En cada intervención de trabajo sobre este proyecto:

1. Consultar `docs/decisiones-y-participacion.md` y las especificaciones afectadas.
2. Registrar solicitudes relevantes, decisiones, correcciones, aceptación, rechazo, aplazamiento y acciones humanas reportadas. Conservar su orden y enlazar IDs. No copiar información sensible innecesaria.
3. Usar fecha/hora ISO 8601 con offset y zona America/Panama. Distinguir `registrado_en` de `ocurrido_en`. Si el momento del hecho no está disponible, escribir «no informado»; nunca asignarle la hora del registro.
4. Distinguir actor, propuesta original, respuesta de Eric, motivo expresado, estado, impacto y evidencia. Un motivo ausente se marca «no expresado». Una propuesta del asistente no es una aprobación humana. Una corrección de contexto no es un rechazo de diseño.
5. Resumir fielmente y etiquetar paráfrasis. Solo usar comillas cuando se conserve el texto literal. El reporte de Eric de un envío no acredita que el profesor lo haya recibido o aprobado.
6. Añadir una entrada a `specs/ai-log.md` por unidad de trabajo del agente: tarea, autor real, archivos, comprobaciones y pendientes. Enlazar el registro humano, sin duplicar toda la historia.
7. Actualizar las especificaciones cuando cambie una decisión. Añadir una nueva entrada si una decisión se sustituye; no borrar silenciosamente su historia. Versionar lo documentado mediante Git solo cuando esté autorizado.
8. Si no se puede guardar el registro, informar lo pendiente; no afirmar que está documentado ni que esta regla opera como automatización permanente fuera de sesiones que la lean.

## Investigación, costos y calidad

- Investigación preliminar recibida y contrastada (H-018): leer `docs/investigacion/criterios.md`, `fuentes.md` y `casos-evaluacion.md`. Reglas y niveles siguen pendientes de revisión/evaluación. No inventar fuentes, resultados, revisiones humanas ni validación académica. La implementación local fue autorizada después en H-039; conservar las restricciones de honestidad, privacidad y alcance al programar.
- Cada hallazgo incluye evidencia, explicación, limitaciones y recomendación. Interpretar negación/citas/contexto, sin porcentajes ni puntuaciones arbitrarias. Bajo no significa seguro. No autenticar remitentes ni destinos ocultos con texto/captura. Separar evidencia insuficiente de fallo técnico; ambas impiden conclusión sin equivaler al mismo estado. NIST Phish Scale no es probabilidad de fraude.
- Preferir herramientas accesibles y gratuitas. Comparar costo, calidad, privacidad, límites y requisitos de hardware. Gratuito no implica ilimitado ni adecuado.
- Eric manifestó disposición orientativa de US$5–10 si una API fuera necesaria. No es autorización para gastar, suscribirse ni aceptar cobros recurrentes. Acordar importe, límites y recurrencia antes de contratar.
- Mantener el procesamiento pesado fuera del navegador del ciudadano cuando sea viable. Documentar también la carga que necesitará el servidor.
- MCP debe ser una integración explícita y comprobada. Una API de IA por sí sola no acredita MCP. No presentar configuraciones propuestas como existentes.
- Claves fuera del frontend y del repositorio. Contenido analizado como datos no confiables. Verificar protección de entradas, salida y archivos temporales cuando se implemente.
- Ejecutar comprobaciones proporcionadas al cambio y registrar su alcance real. Una comprobación de Markdown no es una prueba funcional de la aplicación.

## Skills locales de interfaz

Para trabajo de HTML/CSS/JavaScript de la aplicación, consultar las skills instaladas en este repositorio:
- `.agents/skills/modern-web-guidance/SKILL.md`: guías actuales de plataforma web, formularios, adaptación y accesibilidad.
- `.agents/skills/emil-design-eng/SKILL.md`: decisiones de interacción, estados y movimiento.
- `.agents/skills/impeccable/SKILL.md`: refinamiento visual y comprobación en navegador.

Mantener los recursos de cada skill junto a su SKILL.md. Procedencias, commits y hashes en `.agents/skills/sources.json`. Son herramientas del desarrollo, no dependencias de ejecución de la aplicación. Respetar siempre las decisiones de Eric y el alcance autorizado; no activar hooks, publicar, añadir analítica ni contratar servicios por una recomendación de estas skills.

Actualización H-090: Eric sustituye la comparación local de dominios por consulta opcional de reportes de phishing/malware sin abrir destinos. Integración Google Safe Browsing v5/MCP en el mismo PR #33, con confirmación del envío de dirección completa, privacidad, pruebas y documentación; sin compras, navegación o merge automático.
