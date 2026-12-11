> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Requisitos académicos y matriz de evidencias

## Fuente

Guía del profesor Regis Rivera, Tópicos Especiales II, UTP/FISC, grupo 1GS-242, II semestre 2026: `DSaIA-ProyectoFinal-1GS242.pdf`, una página, leída y revisada visualmente en esta conversación. Archivo consultado: `C:\Users\Libre\Downloads\DSaIA-ProyectoFinal-1GS242.pdf`. La guía es fuente de requisitos académicos; no autoriza acciones operativas ni implica aprobación del proyecto.

## Fechas y evaluación

- Presentación: 14 de diciembre de 2026; salón 3-418; horario 6:30–8:30 p. m. No es una cita individual de dos horas.
- Máximo cuatro minutos y cinco diapositivas, con demo y respuestas.
- Mostrar arquitectura original y final si cambió, cuatro elementos elegidos de «Entregar» y AI Development Log.
- Asistir a las exposiciones del grupo según la guía.
- Teams, asignación «Proyecto Final»: hasta 16 de diciembre, 5:30 p. m.; entrega tardía penalizada.
- Calificación: 40 % repositorio/evidencias/especificaciones/aplicación/temas y 60 % presentación/respuestas. Los parámetros se amplían antes de presentar.
- Meta propuesta por el asistente: demo lista el 12; ensayo el 13; no confundir con fechas impuestas por el profesor.

## Evidencias

| Requisito | Estado comprobado / pendiente |
|---|---|
| Tema, problema y arquitectura enviados previamente | Eric reporta envío de diagramas de arquitectura y agentes (H-009). Tema/problema no confirmados por separado; recepción y aprobación pendientes. |
| Multiagentes durante el desarrollo y roles | Organización aceptada. Todavía no se ha ejecutado un equipo separado en este trabajo. Un archivo de roles no demuestra colaboración realizada. |
| LLM local, nube o combinación | Permitido; modelo no elegido. |
| MCP si integra tecnología de IA generativa o afines | Integración concreta y comprobación pendientes. API no equivale a MCP. |
| Skills / Markdowns | Markdown documental creado en esta unidad de trabajo. Skills propias aún no creadas; no afirmar cobertura total. |
| Contenidos de los 16 laboratorios | Materiales no revisados; correspondencia pendiente. |
| Repositorio Git con ramas | Repositorio observado en main y commit inicial. Flujo con ramas de trabajo pendiente. |
| Issues | Creadas y verificadas 18 issues reales (#1–#18) en `DREEP1404/sera-cuento`, vinculadas al proyecto 2. Cinco Ready y trece Backlog al registrar esta intervención; ver [índice](backlog.md). Su creación no acredita ejecución. |
| Commits identificables humano/agente | Único commit inicial atribuido por Git a Eric. Su autoría material no se infiere del nombre. Nuevos commits no autorizados aquí. |
| PRs o equivalente | Pendiente; no verificado en remoto. |
| Historial de cambios | Git inicial y registro documental; sin commit de esta documentación todavía. |
| Pruebas automatizadas y unitarias | Casos propuestos; implementación y ejecución pendientes. |
| Modelo de datos | Borrador conceptual en arquitectura; modelo final pendiente. No requiere necesariamente SQLite. |
| Arquitectura final | Diagrama inicial reportado; versión final pendiente. |
| README | Actualizado documentalmente; instalación/uso se añadirán cuando existan. |
| AI Development Log | Registro retrospectivo con limitaciones e inicio de registro contemporáneo. |
| Specs: outcome, architecture, business-rules, api, acceptance criteria, ai-log | Borradores creados; revisión y evolución pendientes. |
| Aplicación y demo | No implementadas en el repositorio observado. Trabajo externo no verificado. |

## Pendientes de Eric o de acceso a evidencia

Incorporar los archivos de Excalidraw realmente enviados, conservar comprobante si Eric decide aportarlo y registrar respuesta del profesor cuando llegue. Confirmar envío de tema/problema y revisar contenidos de laboratorios. El logo fue reportado, pero no compartido: no evaluarlo ni afirmar que está integrado.

## Actualización de evidencias tras H-039

Se ejecutaron agentes separados Constructor/Interfaz/Revisor y se integró una primera app local. Se usaron las skills existentes python-test-designer y python-code-review; no se crearon skills propias. MCP stdio obtuvo ocho criterios versionados. Hay 50 pruebas automatizadas aprobadas y pruebas reales parciales de OCR/Gemini/navegador, registradas en [evidencias](evidencias/primera-version.md). No equivale a revisión del profesor, cobertura de todos los laboratorios o totalidad de entregables. Ramas/commits/PRs nuevos no se realizaron; la documentación y código siguen locales sin commit.


## Correspondencia con laboratorios aportados — H-057

Revisión documental del 6 de diciembre de 2026. Fuentes: Enunciado_Lab.zip y Laboratorios.zip aportados por Eric. Se extrajo texto de 32 PDF (304 páginas, incluyendo duplicados), contrastando objetivos, pasos, entregables y reflexiones relevantes; revisión visual selectiva de cuatro páginas de RAG y multiagentes. No se verificaron todas las capturas de las 304 páginas, ejecutaron los códigos de los informes ni consultaron sus repositorios externos. Los informes son evidencia documental de ejercicios anteriores, no prueba de integración en ¿Será Cuento? No se copian portadas, cédulas ni otros datos personales al repositorio.

El primer ZIP contiene enunciados numerados 1–6 y 8–16; en lugar del enunciado original 7 incluye Laboratorio_MCP.pdf, idéntico por SHA-256 a Laboratorio_7.pdf del segundo ZIP. Por tanto se identifica el tema MCP, pero no se inventan requisitos del enunciado 7 ausente. La correspondencia por tema del segundo ZIP es 9=skills, 10=CLI_Agente, 11=Prompt_Injection, 12=Agente_Cloud, 13=SDD, 14=n8n, 15=Modelo_Orientado_a_Descisiones y 16=Multiagentes.

Estado significa aplicación del concepto en este proyecto, no calificación ni cumplimiento íntegro de una práctica.

| Lab | Concepto | Evidencia actual en ¿Será Cuento? | Pendiente o diferencia |
|---|---|---|---|
| 1 | Autocompletado y evaluación de sugerencias | Se registran decisiones y se ejecutan pruebas. | No se acredita uso de sugerencias inline en este proyecto; conversación/agentes no lo sustituyen. |
| 2 | Chat web, iteración y verificación humana | Requisitos, correcciones y decisiones conversadas, pruebas locales. | No se acredita aquí el recorrido específico navegador → copiar código → editor. El informe anterior no prueba ese uso actual. |
| 3 | Editor con IA, contexto, diffs y refactor | Agentes leen archivos, preparan cambios acotados y verifican pruebas. | No se acredita uso específico de Cursor/Windsurf ni todo el flujo del laboratorio. |
| 4 | Web Builder y refinamiento de interfaz | Bocetos de Stitch aportados y adaptados a HTML/CSS/JS propios. | Referencia parcial de generación visual, no aplicación completa construida/verificada dentro de Bolt/Lovable/Replit. |
| 5 | Modelo local y prueba offline | Servidor web local. | Gemini requiere internet: localhost no demuestra inferencia local ni privacidad offline. No hay adaptador Ollama/LM Studio. |
| 6 | RAG: fragmentos, embeddings y recuperación | Catálogo de criterios con fuentes fijas. | No hay embeddings, índice ni recuperación por consulta; enviar el catálogo completo no acredita RAG. |
| 7 | MCP | mcp_server.py expone obtener_criterios; engine.py inicia cliente stdio y consulta catálogo versionado; evidencia real previa. | Uso de tools demostrado; no se afirma integrar resources/prompts/Inspector ni el enunciado original ausente. |
| 8 | Agent loop y selección de herramientas por el modelo | Coordinación de análisis y revisión con dos llamadas; agentes de desarrollo separados. | El producto sigue pasos fijos: el LLM no decide llamadas a herramientas mediante un bucle de observaciones. No confundir roles con ese mecanismo. |
| 9 | Skills reutilizables y especializadas | python-code-review y python-test-designer disponibles en el entorno; uso de skills registrado en AI Log. | Las carpetas locales observadas no acreditan el paquete completo del lab (references/assets/script), activación positiva/negativa ni versión dentro del proyecto. |
| 10 | Agente sobre repositorio local, comandos y supervisión | Codex lee archivos, propone/aplica tareas acotadas y ejecuta verificaciones bajo instrucciones humanas. | Patrón de trabajo aplicado; no se acredita sesión independiente de Codex CLI ni ciclo de commits/ramas para estos cambios. |
| 11 | Prompt injection y defensas por capas | provider.py/ocr.py tratan contenido como datos; esquema/citas validadas; herramienta MCP de solo lectura y sin navegación del mensaje. | Falta matriz adversarial específica con pruebas benignas. La presencia de instrucciones defensivas no demuestra resistencia del modelo. |
| 12 | Agente cloud de ingeniería, rama y PR | Gemini es proveedor remoto del producto. | No hay evidencia en este proyecto de un agente de ingeniería remoto/asíncrono entregando PR. API cloud y agente cloud son cosas distintas. |
| 13 | SDD: especificación, decisiones, plan y aceptación | specs/, AGENTS.md, registro humano, issues y pruebas existentes. | Enfoque aplicado; falta vinculación verificable completa de criterio → prueba → cambio versionado. No se afirma TDD o todo el procedimiento del lab. |
| 14 | n8n: interpretación IA y reglas deterministas | Python valida salidas y selecciona recomendaciones de catálogo. | Concepto parcialmente equivalente, sin workflow ni nodos n8n en el proyecto. No presentarlo como integración n8n. |
| 15 | Decisiones tipadas e incertidumbre | schemas.py, validación determinista e indeterminado según causa. | Analogía con la ruta LLM; no Jev ni evaluación comparativa/calibración probabilística. No convertir probabilidades del ejemplo de soporte en porcentajes de fraude. |
| 16 | Multiagentes + MCP + Git/CI/artefacto | Constructor/Interfaz/Revisor reales, integración y revisión por asistente principal; MCP en el producto y pruebas locales. | Parcial: MCP actual sirve criterios del producto, no requisitos al planificador. Sin rama nueva/PR/workflow CI/artefacto de esta app en el checkout observado; main conserva commit inicial. |

### Qué conviene hacer con esta comparación

Propuestas del asistente, no aprobación para implementar ni nuevas issues:

1. Primero resolver #12 y ampliar #14 con casos adversariales benignos. Refuerza conceptos de validación, incertidumbre, SDD, pruebas y prompt injection sin añadir funciones de usuario.
2. Preparar trazabilidad reproducible de las skills existentes y, si Eric autoriza por separado, rama/commit/PR/CI de pruebas y empaquetado. El laboratorio 16 diferencia artefacto de despliegue: no obliga a publicar la aplicación como servicio.
3. Si se decide añadir una función distinta al analizador, la candidata mejor relacionada con un concepto ausente es una orientación consultable con fuentes: preguntas sobre cómo reaccionar ante un mensaje, usando recuperación real de fragmentos (lab 6), citas y respuesta explícita cuando falta evidencia. Sería una ampliación de alcance; no existe hoy ni se propone llamarla RAG sin construir y evaluar la recuperación.
4. Modelo offline, agente cloud, agent loop autónomo, n8n o Jev no se incorporan solo para aumentar el conteo. Su conveniencia y las equivalencias permitidas requieren decisión del director y, para acreditación del curso, criterio del profesor.

La guía final pide todos o la mayoría de conceptos del semestre; esto no establece una pantalla por laboratorio. No se calcula porcentaje de cumplimiento ni se certifica que la mayoría ya esté cubierta sumando equivalencias parciales. La elección nube/local de la guía final permite una arquitectura nube, sin afirmar haber aplicado el concepto offline del lab 5.
