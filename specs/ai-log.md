> Registro cronológico: cada entrada describe el estado de su intervención. Las specs activas y la matriz académica describen el estado actual; las afirmaciones antiguas no se reinterpretan como estado vigente.

> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# AI Development Log

## Convenciones

Registro del trabajo de IA realmente realizado. Las decisiones humanas se conservan en [el registro único](../docs/decisiones-y-participacion.md). Las fechas de las actividades históricas no están disponibles: no se les asigna la fecha del registro retrospectivo. No hay revisiones de subagentes ni aprobaciones humanas acreditadas de estos archivos.

## AI-001 — Reconstrucción de planificación previa

- Registrado en: 2026-12-02T02:52:12-05:00 (America/Panama).
- Ocurrido en: no informado; secuencia anterior al mensaje actual de Eric.
- Autor: asistente principal de esta conversación; no subagentes separados.
- Petición: H-001 a H-008.
- Trabajo: leer solicitud pegada y guía académica; revisar repositorio en lectura; proponer roles, estructura, flujo, criterios de aceptación y calendario; generar PDF de dos láminas, PNG y SVG de arquitectura/equipo mediante script; entregar prompts para draw.io y después Excalidraw.
- Evidencias visibles: commit inicial `6f9395d` y archivos README/.gitignore observados; PDF de guía leído completo y renderizado; archivos generados en `C:\Users\Libre\OneDrive\Documentos\ChatGPT\Tarea\output\sera-cuento\` con prefijos `Sera_Cuento_Arquitectura_Inicial_v1` y `Sera_Cuento_Equipo_Desarrollo_v1`; script `generar_diagramas.py`.
- Verificación realizada entonces: inspección visual de ambas láminas y comprobación de dos páginas sin bloques de texto fuera de la página. No son pruebas funcionales del producto.
- Límites: no se inspeccionaron los archivos de Excalidraw que Eric reporta haber enviado; no se implementó aplicación ni se crearon agentes. Las propuestas no implican aprobación técnica global.
- Revisión humana o del profesor: no acreditada; decisiones concretas de Eric en el registro enlazado.

## AI-002 — Base documental y trazabilidad

- Inicio del registro: 2026-12-02T02:52:12-05:00 (America/Panama).
- Autor: asistente principal, en función de Guía/Documentación. No se inició un agente Documentador separado.
- Petición: H-009 a H-014; autorización de documentación en H-012.
- Estado previo: árbol limpio, `main`, commit `6f9395d`; sin código de aplicación visible. Sin consulta remota ni fetch.
- Trabajo: requisitos funcionales/no funcionales, reglas, arquitectura y modelo conceptual preliminares, contrato funcional, aceptación, investigación pendiente, matriz académica, decisiones/participación e instrucciones persistentes de registro.
- Archivos: `AGENTS.md`, `README.md`, seis archivos en `specs/` y tres documentos en `docs/` incluyendo `docs/investigacion/criterios.md`.
- Comprobaciones realizadas: 11 documentos instalados y comparados con el paquete preparado, sin diferencias; enlaces relativos locales resueltos; codificación UTF-8 y bloques de código comprobados; sin espacios sobrantes; `git diff --check` sin errores. Git muestra solo README modificado y diez documentos nuevos sin seguimiento. Una advertencia de conversión LF/CRLF no es un fallo. No se ejecutaron pruebas funcionales de aplicación.
- Resultado académico: borradores documentales, sin afirmar implementación, exactitud, cumplimiento completo ni evaluación superada.
- Pendientes: revisión de Eric, investigación, viabilidad de IA/OCR/MCP y costos, archivos enviados, laboratorios, modelo de datos final y métricas.
- Compras/servicios/instalaciones: ninguna. Commit, rama nueva, PR o publicación: ninguno.

## AI-003 — Primera entrega y PWA futura

- Registrado en: 2026-12-02T03:18:08-05:00 (America/Panama).
- Autor: asistente principal en función de Guía/Documentación; no agente separado.
- Peticiones: H-015 (consulta anterior) y H-016 (turno actual).
- Trabajo: aclarar primera versión funcional frente a demo, trasladar PWA a propuestas futuras y actualizar referencias activas sin borrar el historial H-014.
- Archivos: `AGENTS.md`, `README.md`, `specs/outcome.md`, `specs/architecture.md`, `docs/decisiones-y-participacion.md`, `docs/propuestas-futuras.md` y este AI Development Log.
- Comprobaciones: revisión del estado local antes de editar; enlaces locales, UTF-8, espacios y bloques de código; comparación del contenido guardado con el paquete preparado. Sin pruebas de aplicación por tratarse de documentación.
- Decisión del usuario: petición de aplazamiento incorporada; redacción pendiente de revisión humana. No atribuir al profesor la denominación MVP académico.
- Sin implementación, instalaciones, compras, commits ni cambios remotos.

## AI-004 — Creación y organización del backlog en GitHub

- Registrado en: 2026-12-02T03:35:05-05:00 (America/Panama).
- Autor material: asistente principal, función Guía/Documentación; sin subagentes separados.
- Petición: H-017. Eric corrige «canvas» a Kanban y proporciona su proyecto 2 como destino de issues.
- Verificación inicial: repositorio privado `DREEP1404/sera-cuento` accesible; búsqueda de issues vacía; tablero visible vacío con Backlog/Ready/In progress/In review/Done.
- Trabajo remoto: crear 18 issues con objetivos, prioridad propuesta, responsables por rol, dependencias enlazadas y criterios de cierre. Crear una issue no acredita la ejecución de su tarea.
- Resultado: configuración existente incorporó las issues automáticamente; mover #1, #2, #3, #4 y #6 a Ready y conservar las otras trece en Backlog. No se cerraron issues ni se atribuyeron pruebas o revisiones humanas inexistentes.
- Herramientas: conexión GitHub para lectura/creación y búsqueda final; habilidad Computer Use para operar el tablero en la sesión ya abierta de Opera. El navegador interno estaba sin sesión y CLI carecía de Projects; no se solicitaron permisos adicionales ni se renovaron credenciales.
- Evidencia: búsqueda final de 18 issues y lectura del tablero con 13 Backlog, 5 Ready y cero en las otras columnas. [Índice de enlaces](../docs/backlog.md).
- Actualización local: AGENTS, README, requisitos académicos, participación humana, este log e índice de backlog. Enlaces y contenido guardado comprobados por el instalador documental.
- Límites: prioridades en texto, no en campo Priority; dependencias como enlaces, no bloqueos nativos; responsables por rol, no asignaciones de agentes. Desglose y criterios pendientes de revisión de Eric.
- Sin implementación de la aplicación, compras, instalaciones, cambios de permisos, commits ni publicación de código.

## AI-005 — Verificación de investigación y preparación de criterios

- Inicio del registro: 2026-12-02T03:58:43-05:00 (America/Panama).
- Autor: asistente principal en función Guía/Documentación, sin subagentes ni revisor independiente.
- Aporte humano y petición: H-018; Eric suministra investigación preliminar y define restricciones explícitas. El asistente verifica fuentes y redacta documentación; no atribuir esa comprobación a Eric.
- Estado previo: documentación local sin commits; repositorio observado sin código de aplicación. Se leen AGENTS y specs antes de editar.
- Verificación externa: siete fuentes principales con originales consultados (NIST TN 2276, dos artículos FTC, Tu Balboa, alerta Policía 19/05/2025, artículo Phish Scale 2020 y Why Phishing Works 2006). SBP corrobora procedencia de Tu Balboa. DOI de 2020 y ficha Berkeley no accesibles: PDFs académicos alternativos consultados. CISA solo parcial por índice; aperturas directas fallaron. Ver [fuentes](../docs/investigacion/fuentes.md), con URLs y localizadores reales, sin atribuciones genéricas como prueba única.
- Trabajo: actualizar catálogo único, distinguir respaldo/reglas/pendientes, proponer nivel y estado separados, redactar 24 casos sintéticos con evidencia, explicación, limitación, recomendación y resultados esperados no ejecutados. Corregir la mezcla inicial entre evidencia insuficiente y fallo técnico del material aportado.
- Archivos: AGENTS, README, outcome, architecture, business-rules, api, acceptance-criteria, este log, participación humana, nota de backlog, criterios, fuentes y casos de evaluación (13 documentos).
- Comprobaciones documentales: enlaces y anclas locales, UTF-8, bloques Markdown, ausencia de espacios sobrantes y de identificadores internos de búsqueda; 24 casos contados; paquete preparado comparado con archivos guardados por el instalador. No son pruebas de aplicación.
- Resultado: hipótesis documentadas y pendientes D-01–D-07 para Eric; sin eficacia medida ni revisión humana acreditada de casos/reglas.
- Alcance respetado: no implementación, cambios de funcionamiento, dependencias, servicios, compras, commits, publicación de código o cambios remotos de issues.

## AI-006 — Revisión de coherencia y decisiones para el director

- Inicio del registro: 2026-12-02T20:51:02-05:00 (America/Panama).
- Autor: asistente principal, función Guía/Documentación. Sin agente revisor separado ni revisión humana atribuida.
- Solicitud: H-019. Se respetan las restricciones documentales de H-018.
- Estado observado: main, commit inicial 6f9395d; README modificado y documentación sin seguimiento. Sin código de aplicación visible. Sin fetch ni comprobación remota en esta intervención.
- Revisión: AGENTS, criterios, casos, contrato, registro humano y log. Se conserva el historial de decisiones y la limitación de CISA de la investigación previa; no se declara una nueva verificación de fuentes.
- Cambios: ordenar la revisión D-03 (estado/riesgo) y D-02/D-05 (fronteras con ejemplos); recomendar para revisión que el fallo técnico carezca de nivel de riesgo. Corregir A-06 a nivel alto con objeto del hallazgo separado, sin cambiar su hipótesis de riesgo.
- Comprobaciones documentales: enlaces/anclas locales, codificación, espacios y bloques Markdown; se conservan los 24 casos; comparación de los cuatro archivos guardados con el paquete preparado. No son ejecución del clasificador ni pruebas funcionales.
- Resultado: alternativas concretas pendientes de respuesta de Eric. No se aprueban niveles, contrato, algoritmo o proveedor por la mera continuación.
- Sin implementación, compras, configuración de servicios/agentes, commits ni modificaciones remotas.

## AI-007 — Registro y propagación de D-03

- Registrado: 2026-12-02T21:18:10-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Solicitudes: H-020 (preguntas una por una) y H-021 (indeterminado con reconocimiento del fallo técnico).
- Trabajo: registrar preferencia y motivo de Eric, resolver documentalmente la inversión de letras A/B entre comparación histórica y pregunta inmediata, y actualizar las referencias activas de D-03. No atribuir aprobación general a la lectura de documentos.
- Comprobaciones: estado local revisado; ocho documentos preparados, enlaces/anclas, UTF-8 y bloques Markdown comprobados; 24 casos conservados; archivos guardados comparados con el paquete. No se ejecuta software de análisis ni pruebas funcionales.
- Pendientes: redacción exacta de interfaz y resto de criterios. La elección de diseño no valida empíricamente las etiquetas.
- Sin código de aplicación, servicios, gastos, commits o modificaciones remotas.

## AI-008 — Decisión parcial de riesgo alto y límites de persuasión

- Registrado: 2026-12-02T21:22:05-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Petición: H-022. Eric elige alto para S-01 y pide contemplar persuasión que podría no detectarse.
- Trabajo: registrar la elección sin inventar su motivo, acotar su aplicación a solicitud real de secretos a tercero y conservar las exclusiones contextuales. Registrar persuasión no observable como límite, no como hallazgo o capacidad demostrada. No modificar la etiqueta pendiente de S-06.
- Comprobaciones: estado local revisado, cinco archivos comparados al guardar, codificación/Markdown/espacios y conservación de 24 casos comprobados. Sin pruebas funcionales ni revisión independiente.
- Resultado: S-01 revisado parcialmente por Eric; otras decisiones y evaluación empírica pendientes.
- Sin código, servicios, compras, commits ni acciones remotas.

## AI-009 — Decisión sobre S-06

- Registrado: 2026-12-02T21:25:01-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Petición/decisión: H-023. Eric elige alto y explica la semejanza con la autoridad bancaria mediante confianza familiar.
- Trabajo: sustituir la hipótesis medio de S-06 por alto, conservar historia y acotar la decisión al conjunto de acciones observadas.
- Comprobaciones: estado local revisado; cinco documentos preparados y comparados al guardar; UTF-8, bloques y espacios revisados; se conservan 24 casos. No se ejecutan pruebas del clasificador.
- Resultado: etiqueta S-06 revisada por Eric; no fraude o identidad confirmados ni eficacia medida.
- Sin código, compras, servicios, commits o acciones remotas.

## AI-010 — Decisión sobre S-02

- Registrado: 2026-12-04T16:56:02-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Decisión humana: H-024. Eric elige alto para pago previo como condición de recibir el supuesto premio.
- Trabajo: registrar sin inventar motivo; actualizar I-02, D-02, S-02 y reglas conservando límites y naturaleza sintética del ejemplo.
- Comprobaciones: estado local revisado; cinco archivos preparados y comparados al guardar; UTF-8, bloques y espacios comprobados; 24 casos conservados. Sin ejecución del clasificador.
- Resultado: etiqueta revisada por Eric; variantes y evaluación empírica pendientes.
- Sin código, servicios, compras, commits o cambios remotos.

## AI-011 — L-03, entradas exploratorias y propuesta de stack

- Registrado: 2026-12-04T17:06:40-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Aporte/petición: H-025; elección bajo, observación de usuarios probando imágenes arbitrarias, siguiente caso y stack.
- Trabajo: registrar la etiqueta revisada de L-03 sin declarar ejecución; distinguir ausencia de alertas de ausencia de mensaje evaluable. Añadir propuesta de stack en arquitectura, con referencias primarias.
- Verificación: Git local sin cambios funcionales visibles; Python 3.12.10 observado, comando Ollama disponible, Tesseract no localizado en PATH. No inferir ausencia de instalación fuera de PATH ni modelos utilizables de la mera presencia del comando.
- Fuentes: documentación oficial de Flask, Tesseract, Pillow, pytesseract, unittest y SDK MCP. No se investigaron precios ni se seleccionó proveedor/modelo.
- Comprobaciones documentales: seis archivos preparados y comparados al guardar; UTF-8, espacios, bloques y 24 casos conservados. No hay pruebas de aplicación u OCR ejecutadas.
- Límites: stack recomendado por el asistente, no aprobado por Eric; sin instalaciones, compras, código, commits o cambios remotos.

## AI-012 — Entrada sin mensaje evaluable

- Registrado: 2026-12-04T17:09:58-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Decisión: H-026, indeterminado para foto válida sin texto/mensaje evaluable.
- Trabajo: documentar evidencia insuficiente y solicitud de entrada útil, sin confundir archivo inválido, fallo técnico o ausencia de alertas en un mensaje suficiente.
- Comprobaciones: estado local revisado; cuatro documentos preparados y comparados al guardar; UTF-8, bloques y espacios comprobados. Los 24 casos estructurados no se modificaron; no hubo pruebas de OCR o clasificador.
- Resultado: decisión de producto incorporada. Sin código, compras, servicios, commits o cambios remotos.

## AI-013 — Decisión de riesgo medio para S-05

- Registrado: 2026-12-04T17:33:12-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Decisión: H-027; Eric selecciona medio para la amenaza de bloqueo con actualización de datos.
- Trabajo: registrar etiqueta y alcance, sin inventar motivo humano ni información del enlace/formulario.
- Comprobaciones: estado local revisado; cinco archivos preparados y comparados al guardar; UTF-8, espacios, bloques y conservación de 24 casos comprobados. No se ejecutan pruebas funcionales.
- Resultado: S-05 revisado por Eric; evaluación empírica y resto de criterios pendientes.
- Sin código, instalaciones, compras, commits o cambios remotos.

## AI-014 — L-01: advertencia y contexto

- Registrado: 2026-12-04T17:35:44-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Decisión: H-028; Eric elige bajo para la advertencia de no compartir contraseñas/códigos.
- Trabajo: registrar elección sin motivo inventado y conservar límites de contexto; no aprobar automáticamente mensajes mixtos.
- Comprobaciones: estado local revisado; cuatro documentos preparados y comparados al guardar; UTF-8, bloques, espacios y 24 casos conservados. Sin pruebas funcionales.
- Resultado: etiqueta L-01 revisada por Eric; S-04 y otras variantes pendientes.
- Sin código, compras, instalaciones, servicios, commits ni acciones remotas.

## AI-015 — Investigación de seguridad bancaria panameña

- Registrado: 2026-12-04T17:42:33-05:00 (America/Panama). Autor: asistente principal, sin subagentes.
- Participación humana: H-029, alto S-04 y observación presencial; H-030, fuentes bancarias panameñas.
- Trabajo: fuentes F10–F12 en fuentes.md; síntesis contextual y contraejemplos en criterios.md; actualización puntual de S-04, business-rules.md y registro humano. Banco Nacional documentado como verificación parcial, sin asumir lectura directa.
- Comprobaciones documentales: estado local revisado; preparación y comparación al guardar de seis documentos; UTF-8, bloques, espacios y conservación de los 24 casos estructurados. No son pruebas del clasificador ni de la aplicación.
- Pendiente: aclaración humana sobre información presencial; evaluación empírica y decisiones restantes. Sin código, instalaciones, compras, commits ni cambios remotos.

## AI-016 — Aclaración presencial y siguientes casos

- Registrado: 2026-12-04T17:45:59-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Participación: H-031. No atribuir a Eric una excepción de credenciales ni una respuesta sobre el tipo de dato.
- Trabajo: revisar pendientes, armonizar la ficha S-01 con su decisión H-022 ya documentada y preparar A-03 como siguiente pregunta. Criterios, casos, registro humano y este log actualizados.
- Comprobaciones: lectura de instrucciones y documentos; cuatro archivos preparados y comparados al guardar, UTF-8, bloques, espacios y 24 casos conservados. Sin pruebas funcionales ni implementación.
- Resultado: aclaración registrada; A-03 y demás revisiones pendientes. Sin compras, commits ni cambios remotos.

## AI-017 — Decisión A-03: falta de contexto

- Registrado: 2026-12-04T17:47:49-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Participación: H-032, indeterminado y motivo expresado de necesitar información adicional.
- Trabajo: actualizar ficha A-03, criterios, registro humano y este log. Preparar L-02 como siguiente contraste de uso personal del código, pendiente de respuesta.
- Comprobaciones: lectura de instrucciones y documentos; cuatro archivos preparados y comparados al guardar; UTF-8, bloques, espacios y 24 casos conservados. Sin pruebas funcionales.
- Límites: decisión documental, sin prometer exactitud, implementar, instalar, comprar, hacer commits ni cambios remotos.

## AI-018 — L-02: bajo con recomendación aceptada

- Registrado: 2026-12-04T17:49:52-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Participación: H-033, bajo y aceptación expresa de recomendación.
- Trabajo: ficha L-02, criterios, registro humano y este log; preparar L-04 como siguiente pregunta sin atribuir decisión anticipada.
- Comprobaciones: instrucciones y documentos consultados; cuatro archivos preparados y comparados al guardar; UTF-8, bloques, espacios y 24 casos conservados. Sin pruebas funcionales.
- Límites: no autenticar sesión ni inferir seguridad. Sin implementación, compras, instalaciones, commits ni cambios remotos.

## AI-019 — Contraste de enlaces y asignación de propuestas restantes

- Registrado: 2026-12-04T17:56:24-05:00 (America/Panama). Autor: asistente principal, sin subagentes.
- Participación: H-034; investigación recibida y petición de avanzar sin revisión individual de cada caso.
- Trabajo: F13–F21 en fuentes; tabla de correcciones, límites OCR/red y propuestas en criterios; matriz de 15 casos pendientes en casos-evaluacion; alcance/librerías en architecture; consistencia en business-rules; registro humano y este log.
- Evidencia: originales RFC/WHATWG, Python, tldextract, Unicode/idna, Let's Encrypt, OWASP, ICANN/RDAP, Tesseract y HTTPX. La consulta de estadísticas Spamhaus no aportó contenido legible; no se validaron rankings, probabilidades ni umbrales 7/30 días.
- Comprobaciones previstas al guardar: siete archivos preparados, comparados con hashes antes/después; UTF-8, bloques, espacios, 24 casos y coherencia de la matriz. Estado Git revisado; no pruebas funcionales ni de latencia/OCR.
- Resultado: propuestas documentales completas, sin atribuir aprobación de cada etiqueta a Eric. Preservar nueve decisiones individuales y D-03. No se implementó clasificador, instalaron dependencias, visitaron URLs de ejemplo, hicieron compras/commits ni modificaciones remotas.

## AI-020 — Ortografía, enlaces y propuesta futura de inspección

- Registrado: 2026-12-04T18:02:17-05:00 (America/Panama). Autor: asistente principal; sin subagentes.
- Participación: H-035, incluida aclaración posterior de que habla de links sospechosos.
- Trabajo: PF-02 en propuestas-futuras; cuatro variantes sintéticas asociadas a L-06 en casos-evaluacion, sin sustituir sus 24 fichas; criterios y business-rules coherentes; registro humano y este log.
- Comprobaciones: seis documentos preparados y comparados al guardar; UTF-8, bloques, espacios y 24 casos principales conservados. No pruebas de modelo/OCR ni navegación.
- Resultado: propósito humano registrado, niveles de variantes propuestos por asistente, no validación ni garantía de seguridad. Sin código, instalaciones, compras, commits ni cambios remotos.

## AI-021 — Primera versión programada con agentes

- Registrado: 2026-12-04T21:00:48-05:00; America/Panama. Autor: asistente principal, con agentes constructor/interfaz/revisor explícitamente solicitados por Eric.
- Participación: H-036–H-040 reconstruyen solicitudes/decisiones posteriores a la última documentación sin inventar hora de ocurrencia. La evaluación de skills se mantuvo sin cambios entonces.
- Trabajo: Flask/Waitress local, entrada validada, OCR, Gemini, cliente/servidor MCP, esquema y fundamentación de resultados, interfaz provisional y50pruebas. Integración por asistente principal, módulos Gemini/MCP por Constructor, UI por Interfaz, pruebas/revisión por Revisor.
- Defectos y verificaciones: [evidencias](../docs/evidencias/primera-version.md). No declarar pruebas simuladas como respuestas de IA. Se conserva el fallo técnico inicial S-05 y su reintento.
- Instalaciones: .venv del proyecto; Tesseract Windows terminó en Program Files pese a ubicación pedida. Idiomas guardados en .tools/tessdata. No claves impresas/guardadas en repo.
- Comprobaciones:50pruebas integradas aprobadas; OCR/MCP/Gemini reales parciales; revisión de interfaz en navegador. Documentación preparada con comparación de contenido previo para preservar cambios ajenos.
- Pendientes: bosquejo de diseño H-040, evaluación extensa, rendimiento y revisión académica. Sin compras, publicación, commits ni cierre de issues.

## AI-022 — Evaluación supervisada de correo real reportado

- Registrado: 2026-12-05T19:46:23-05:00; America/Panama. Autor: asistente principal; sin delegación nueva.
- Participación: H-041/H-042. OCR local, minimización adicional específica de la prueba y dos entradas a Engine real/MCP/Gemini. Enlace no visitado.
- Resultado: texto medio en13.64s; captura respuesta_invalida en5.95s. Fallo conservado sin forzar resultado ni convertirlo en bajo. El escritor de resultados guardó solo salida minimizada y metadatos, no captura/correo completos.
- Hallazgo semántico: la explicación del modelo califica el dominio como no estándar/reconocido sin una verificación de reputación. No se adopta como hecho ni nueva regla. Pendientes diagnóstico y evaluación de robustez; no se modificó código de producción.
- Comprobación: resultados reales en docs/evidencias/correo-reportado-01.json; no se atribuye certeza/identidad al OCR o a la experiencia reportada. No hubo compras, commits, publicación o navegación del enlace.

## AI-023 — Extracción de imagen por visión

- Registrado: 2026-12-05T19:59:03-05:00; America/Panama. Actor: asistente principal con Revisor para pruebas del adaptador.
- Solicitud: H-043. Adaptador de visión y mensajes de privacidad/interfaz, sin instalar dependencias ni desinstalar el OCR previo. Modelo Gemini3.1FlashLite.
- Pruebas:43regresiones HTTP/coordinador aprobadas tras integración; las nuevas pruebas visuales y prueba sintética real se registran en docs/evidencias/primera-version.md al completar. Sin subir la captura personal original ni repetirla automáticamente.
- Límite: visión no garantiza extracción correcta y no corrige por sí sola fallos semánticos o validación del analizador. No compras/commits/publicación.

## AI-024 — Adaptación del boceto Stitch

- Registrado: 2026-12-05T21:46:37-05:00; America/Panama. Integración por asistente principal; Interfaz adapta HTML/CSS/JS mediante agente existente.
- Participación: H-044–H-047. Referencia ZIP seis pantallas y logo original. No ejecución de scripts del archivo, no dependencias nuevas, fuentes ni CDNs remotos.
- Cambios: inicio/contexto y tarjeta, resultados dinámicos, previsualización temporal de captura, cabecera gris oscuro, logo, guía/funcionamiento/privacidad. Se conservan rutas API y tipos del analizador.
- Comprobaciones: suite de regresión, sintaxis JavaScript y controles HTTP/UI locales; resultados del navegador en evidencias. No se consumen llamadas Gemini para verificar cambios visuales. Ningún resultado estático se presenta como real.
- Límites: no óvalos de evidencias por falta de coordenadas, fuentes tipográficas de sistema, no clon exacto de seis HTML exportados. Privacidad conserva aviso de imagen enviada al proveedor antes del enmascaramiento del texto. Sin commits/publicación ni movimiento remoto de issues.


## AI-025 — Investigación de privacidad panameña

- Registrado: 2026-12-05T22:22:30-05:00; America/Panama. Autor: asistente principal, sin delegación nueva. Participación: H-048.
- Trabajo: consulta de ANTAI/Gaceta y términos oficiales Gemini; cuatro PDF oficiales descargados a temporal fuera del repo, OCR local con herramientas existentes y revisión visual de páginas pertinentes. La extracción local de documentos legales no modifica la extracción remota de la aplicación ni utiliza la API de Gemini.
- Archivos: fuentes.md (F22–F26), business-rules.md (investigación, correspondencia con código, borrador y pendientes), decisiones-y-participacion.md y este log. No se añade una política duplicada ni un PDF generado.
- Comprobaciones: lectura de rutas de privacidad/extracción/enmascaramiento; comparación del contenido previo al guardar y verificación documental. Sin pruebas funcionales nuevas: no se modifica código. No se consume cuota Gemini ni se envían capturas personales.
- Límites: no auditoría jurídica completa, revisión humana ni cumplimiento certificado; búsqueda de novedades no exhaustiva, anexos de cláusulas modelo no revisados íntegramente, facturación actual no inspeccionada. El texto de pantalla sigue pendiente. Sin compras, instalaciones, commits, publicación ni cambios remotos.


## AI-026 — Aviso de capturas y flujo visual sustituible

- Registrado: 2026-12-05T22:56:42-05:00; America/Panama. Autor real: asistente principal, sin delegación nueva. Solicitud y corrección humana: H-049.
- Archivos de aplicación: templates/index.html, templates/info.html, static/app.js, static/app.css y texto de privacidad en __init__.py. Documentación: architecture, business-rules, acceptance-criteria, evidencias/primera-version, registro humano y este log.
- Resultado: Inicio visible, aviso antes del selector/envío, marco legal de referencia sin afirmar cumplimiento; entrada/carga/resultado se sustituyen; acciones arriba y evidencia desplegable. El usuario debe ocultar datos, no se implementa anonimización visual automática.
- Verificación: 57 regresiones aprobadas, sintaxis JS, recorrido de navegador con respuestas interceptadas y revisión visual de PNG; detalle y límites en evidencias. Se usó skill playwright y CLI ya disponible. El intento de npx sin instalación no resolvió registro por red; se utilizó el ejecutable existente en caché, sin instalar paquetes.
- Operación: servidor loopback reiniciado para recargar cambios; sin llamadas a Gemini, capturas personales, compras, commits, publicación ni cambios remotos. Estado legal/proveedor pendiente según H-048.


## AI-027 — Guía, Cómo funciona y privacidad con agentes

- Registrado: 2026-12-06T00:26:44-05:00; America/Panama. Solicitud: H-050, con delegación explícita.
- Autoría real: agente Interfaz diseña guia.html/css/js y prueba carrusel con DOM simulado; Constructor diseña como_funciona.html/como.css; Revisor investiga presentación y redacta privacidad.html/css. Asistente principal coordina, revisa e integra base/rutas, prepara siete recortes con navegador, mueve controles a izquierda, ajusta privacidad sin columna lateral y ejecuta verificación integrada/documentación.
- Cambios: info_base.html, info.css, tres templates dedicados, estilos aislados, guia.js, rutas informativas en __init__.py y recursos guide/how. Los agentes trabajaron en staging separado; instalación con comparación del contenido previo preserva cambios ajenos.
- Investigación: ICO/W3C agregados como F27/F28 de diseño, sin imponer jurisdicción extranjera ni afirmar cumplimiento. Fuentes legales/contrato F22–F26 se mantienen; no se aceptan promesas del ZIP como hechos.
- Verificación: 57 pruebas, sintaxis JS, render por agentes, navegador real en cuatro anchos, capturas locales inspeccionadas; ver evidencias. Respuesta didáctica simulada, cero consultas Gemini y sin enlaces sospechosos abiertos. Intento file: del navegador fue bloqueado; presentación temporal interceptada localmente sin crear ruta pública.
- Documentos actualizados: fuentes, architecture, business-rules, acceptance-criteria, primera-version, registro humano y este log. Pendientes legales conservados, sin nuevas aprobaciones humanas inventadas. Sin instalaciones/dependencias, pagos, commits, publicación o cambios remotos.


## AI-028 — Correcciones finales e issues centradas en código

- Registrado: 2026-12-06T01:20:12-05:00; America/Panama. Participación: H-051–H-054. Interfaz prepara guía/privacidad; Revisor realiza auditoría de solo lectura de código/issues; asistente principal integra, verifica y actualiza GitHub/documentación.
- Aplicación:4archivos (guía, privacidad HTML/CSS, PNG garantía). No cambios en Cómo funciona, clasificador, API, contratos o dependencias. Copia original y15referencias comparadas por hash.
- Verificación:57pruebas aprobadas, recorrido real en navegador con3respuestas simuladas, inspección visual. Cero llamadas Gemini. No pruebas de eficacia nuevas ni corrección del motor fuera del alcance aprobado.
- GitHub:18issues actualizadas y estados confirmados,16cerradas/2abiertas. Historial conservado, no eliminación. Projects denegado por scopes: retirada de7tarjetas pendiente y explícita en backlog. No se amplió acceso ni configuraron workflows.
- Registros/especificaciones existentes actualizados brevemente, sin crear documentos duplicados. Investigación legal previa queda histórica. Sin compras, instalaciones, commits o publicación; servidor local sigue activo.


## AI-029 — Retirar tarjetas tras habilitar acceso a Projects

- Registrado: 2026-12-06T01:34:48-05:00; America/Panama. Autor: asistente principal; sin delegación. Participación: H-055, continuando H-052/H-054.
- GitHub CLI: lectura del proyecto/IDs y estado cerrado; retirada exclusiva de siete elementos con item-delete, seguida de comparación exacta de los once IDs restantes. Consulta separada confirmó que las siete issues siguen cerradas y existentes. Sin eliminación de issues, cambios de filtros/workflows o ampliación automática de permisos.
- Resultado: bloqueo de acceso resuelto y pendiente de Kanban completado. Evidencias temporales kanban-before.json y kanban-after.json en workspace Tarea/tmp/sera-final. Tres documentos existentes actualizados; sin código, pruebas de aplicación, llamadas Gemini, compras, commits o publicación.


## AI-030 — Relacionar laboratorios y aplicación

- Registrado: 2026-12-06T02:11:12-05:00; America/Panama. Autor: asistente principal, sin delegación. Participación: H-056/H-057.
- Trabajo: inventario/texto local de 32 PDF (304 páginas, incluidos duplicados), lectura focal de objetivos/pasos/entregables/reflexiones, cuatro páginas inspeccionadas visualmente; comparación con código, pruebas, instrucciones, historial y skills disponibles. No auditoría de todas las capturas ni ejecución de los proyectos de los informes.
- Resultado: matriz de 16 temas y prioridades propuestas en requisitos-academicos.md; enunciado original 7 no localizado, informe MCP duplicado identificado por hash. Informes previos no se presentan como integración actual. No se afirma RAG, inferencia offline, agente cloud, n8n, Jev o CI inexistentes.
- Cambios: solo tres documentos existentes (matriz, registro humano y este log). Sin código, issues nuevas, instalaciones, llamadas Gemini, commits ni publicación. Originales/textos temporales fuera del repo; sin copiar identificadores personales.

## AI-031 — Corregir #12 y evaluar #14

- Registrado: 2026-12-06T02:34:32-05:00; America/Panama. Solicitud: H-058. Autor: asistente principal; sin agentes delegados en esta unidad.
- Cambios de código: sera_cuento/engine.py y tests/test_engine.py; tres pruebas nuevas. Regresión roja antes del cambio (11 subfallos), suite final 60/60 con ResourceWarning como error. Se preservan contratos/citas/estados y se limita la prosa pública; no se afirma corrección semántica completa.
- Evaluación: 10 textos sintéticos, Gemini y MCP reales; 8 coincidencias y 2 fallos técnicos conservados. Una comprobación adicional tras neutralizar la explicación pública I-05. 21 llamadas totales, sin imágenes personales, reintento de casos fallidos ni cambios de facturación. Datos y hashes en docs/evidencias/evaluacion-2026-12-06.json; no se guardan claves ni respuestas internas crudas.
- Revisión: contratos/consumidores y tests por el asistente principal con las dos skills Python; navegador con Playwright y respuesta real guardada interceptada, sin consulta adicional. El defecto de selección I-05 y los fallos técnicos se registran como límites, sin inventar porcentajes de exactitud.
- Documentación existente: registro humano, API, reglas y evidencias; nueva evidencia estructurada de esta ejecución, sin duplicar investigación. El cierre remoto/Kanban y el estado final del servidor se registran en la actualización de backlog de esta unidad. Sin commits, compras, nuevas dependencias, cambios en Cómo funciona o publicación.

## AI-032 — Limpiar textos visibles y ajustar renglones

- Registrado: 2026-12-06T03:13:11-05:00; America/Panama. Solicitud: H-059. Autor: asistente principal, sin delegación. Skill Playwright para revisión visual.
- Archivos: index.html, info_base.html, guia.html, como_funciona.html y privacidad.html; app.css, guia.css y app.js; tres PNG how/paso-1/2/3; __init__.py modifica únicamente «Esta demo» por «Esta aplicación» en el rechazo de host. Sin cambios en clasificación, API, dependencias, capturas de la guía, investigación histórica o facturación.
- Se quitan distintivos superiores y pies académicos; se reformulan ejemplos, leyendas, avisos de carga/resultados y disponibilidad sin prometer seguridad. El título inicial queda en dos renglones a1440/1024/768/390/320. La ayuda de guía y su introducción aprovechan su ancho; saltos naturales según pantalla. Cómo funciona conserva diseño/pasos; Privacidad conserva sus tres explicaciones y condiciones del proveedor.
- Imágenes de ayuda: se inspeccionaron los PNG anteriores y se regeneraron recortes de la aplicación, sin editar conversaciones. Resultado S-02 de la evidencia existente reproducido con POST interceptado; no se presenta como nueva ejecución real. PNG finales694x513,1084x440,1084x467. Capturas y hashes temporales en workspace Tarea/tmp/sera-copy; no imágenes personales enviadas ni llamadas nuevas a Gemini.
- Verificación: node --check app.js, 60 pruebas existentes con ResourceWarning como error, OK en0.956s. Navegador: cuatro rutas a cinco anchos sin desbordamiento; título de inicio con frase sin partir; cinco imágenes/contador del carrusel correctos; pregunta de ayuda en un renglón a1440; introducción final en un renglón a1440 y ajuste natural a390. Cero errores JS y cero peticiones a otros orígenes. Inspección visual de inicio, guía, Cómo funciona, privacidad móvil y los tres recortes. No se añadieron tests que repliquen textos estáticos.
- Servidor recargado y mantenido en127.0.0.1:8080; navegador de pruebas cerrado. Registros existentes actualizados sin documentos duplicados ni cambios remotos/issues/commits/publicación. Las afirmaciones de privacidad se mantienen; no se infiere anonimización o autenticidad por simplificar textos.

## AI-033 — Comprobar agentes internos existentes

- Registrado: 2026-12-06T05:38:02-05:00; America/Panama. Solicitud: H-060. Autor: asistente principal, sin delegación.
- Lectura de engine.py, provider.py, mcp_server.py y arquitectura/historial. Se comprueban coordinación Python, dos pasadas secuenciales con el mismo proveedor y orientaciones de catálogo; no hay cuatro agentes autónomos, subagentes del producto ni revisión independiente por otro modelo. MCP entrega criterios estáticos.
- Solo registro documental de la consulta/comprobación; sin cambios de código, ejecución de análisis, llamadas Gemini, pruebas funcionales, compras, issues o commits. Los agentes de desarrollo previos se distinguen del funcionamiento del aplicativo.

## AI-034 — Consolidar trabajo acumulado en commits temáticos

- Registrado: 2026-12-10T18:40:36-05:00; America/Panama. Solicitud: H-061. Operación: asistente principal. Se usa la identidad de Git ya configurada por el usuario, sin modificarla; main y el commit inicial 6f9395d permanecen intactos. Fechas reales de creación de commits, sin retrodatación ni reconstrucción histórica.
- Revisión de los 352 archivos candidatos: no se detectan coincidencias de la credencial configurada/patrones comprobados, archivos mayores de10MiB o artefactos locales excluidos. No equivale a una auditoría universal de secretos ni añade verificación de autenticidad de capturas. Entorno, claves y temporales no se incorporan.
- Validación integrada antes de comitear: 60 pruebas con ResourceWarning como error, aprobadas en1.444s; node --check app.js y guia.js correcto. Sin Gemini, cambios funcionales, compras, publicación o push. No se ejecutaron pruebas en checkouts de cada commit parcial.
- Siete commits comprobados: 7074e0f chore: preparar dependencias y arranque local; c5123cd docs: definir criterios, escenarios y especificaciones del proyecto; ed93004 feat: implementar analisis Gemini y catalogo MCP con pruebas; b36177b feat: integrar API Flask y lectura de capturas con Gemini Vision; f603707 assets: incorporar logo, capturas y tipografia Poppins local; a1cd3a8 feat(ui): incorporar analizador responsive y paginas informativas; abc78fd chore: incorporar skills locales y pautas de desarrollo.
- Esta entrada, decisiones, backlog y evidencias existentes se incorporan en el octavo commit documental. README y AGENTS reflejan la autorización y la consolidación. Los registros anteriores conservan fechas y afirmaciones históricas; no significan que todo se haya desarrollado el día del commit.
- git diff --check señaló formato heredado (incluido un espacio al final de línea en OFL de Poppins). Se preservan los originales y las skills instaladas; no se reescribe código ni licencias por motivos cosméticos. El archivo temporal de revisión conserva los avisos. Las agrupaciones separan entorno, criterios/especificaciones, motor/MCP, API/visión, recursos, interfaz, herramientas y evidencias.


## AI-035 — Publicar la consolidación en origin/main

- Registrado: 2026-12-10T18:51:01-05:00; America/Panama. Solicitud: H-062. Autor de operación: asistente principal.
- Índice limpio antes de operar; remoto https://github.com/DREEP1404/sera-cuento.git comprobado. Fetch previo: cero commits remotos exclusivos y ocho locales. Push normal confirmado de6f9395d a711d572, sin reescribir historial ni cambiar fechas, identidad de Git, ramas o permisos.
- Se actualizan únicamente README, AGENTS y registros H-062/AI-035 en un commit documental adicional. Los registros anteriores se conservan como hechos históricos. No se modificó código, no se hicieron llamadas Gemini ni despliegues; las60pruebas ya verificadas en AI-034 no se presentan como repetidas ahora.
- Las ramas y pull requests se explican como mecanismo de revisión, no se simula su uso retroactivo. La publicación del repositorio no implica publicar un servidor web. La sincronización final se comprueba por hash remoto y estado de Git al finalizar la operación.

## AI-036 — Completar entregables y flujo de revisión

- Registrado: 2026-12-10T19:16:46-05:00; America/Panama. Solicitud H-063. Autor material: asistente principal Codex, sin delegación en esta unidad.
- Rama real docs/entregables-finales desde main a5d4e2c. Copias exactas de cinco specs y matriz inicial conservadas en docs/historial antes de actualizar; investigación y registros previos preservados.
- Entregables: specs actuales, modelo de datos transitorios, arquitectura Mermaid/SVG/PNG e imagen original de propuesta, CHANGELOG, trazabilidad, README e índice académico. No se modifica código de aplicación, tests ni dependencias.
- Verificaciones, hashes de código, límites y enlace de PR en docs/evidencias/cierre-entregables.md. Se ejecutan pruebas existentes y revisión documental; no se envían capturas personales ni se consulta Gemini.
- La revisión previa a merge se registra por el asistente principal como COMMENT en el PR, anclada al commit revisado. No se presenta como revisión independiente ni aprobación humana. El estado real de merge queda en GitHub; las verificaciones concretas se consignan al concluir, no se anticipa éxito en este registro.
- Pendientes externos: revisión humana del contenido, preparación de la exposición y envío al profesor por Eric. No se crean nuevas tareas funcionales, PPT ni despliegues.

- Actualización de esta misma unidad: [PR #19](https://github.com/DREEP1404/sera-cuento/pull/19) abierto desde la rama; [revisión inicial COMMENT](https://github.com/DREEP1404/sera-cuento/pull/19#pullrequestreview-6290730475) sobre eaecdbd, sin bloqueantes y con ajuste editorial de enlaces realizado después. El head final se revisa antes de integrar, con guardia SHA. Pruebas: 60 OK en 1.096 s, sintaxis JS correcta, 76 enlaces y 38 referencias a funciones comprobados; 42 hashes de aplicativo/tests iguales. No se repite la suite por cambios exclusivos de enlaces.

## AI-037 — Trasladar aviso de orientación al inicio

- Registrado: 2026-12-10T19:32:22-05:00; America/Panama. Solicitud H-064. Autor: asistente principal Codex, sin delegación. Rama ui/aviso-orientacion-inicio desde main 9752b13; PR solicitado, sin merge incluido en esta autorización.
- index.html elimina la sección estadística y mueve el bloque existente de pasos, límites y disponibilidad a examples-support, sin duplicarlo; mantiene la aclaración de identidad/enlaces. ui.css retira estilos exclusivos del estudio y adapta pasos/límites a una columna. No se cambia Python, JavaScript, API, clasificador, dependencias, Cómo funciona, privacidad ni guía.
- Verificación: 60 pruebas existentes OK en 0.869 s. Playwright a 1920/1440/1024/980/768/390/320 px: sin desbordamiento horizontal; un único aviso y tres pasos dentro del bloque trasladado. Inspección visual de escritorio y móvil. Disponibilidad abre; selector de captura funciona sin subir imagen.
- Flujo entrada → carga → resultado → reinicio comprobado mediante respuesta explícitamente interceptada/simulada en navegador, sin Gemini: aviso oculto durante carga/resultado y visible al reiniciar; cero errores JS. No equivale a nueva evaluación del modelo.
- Detector de diseño ejecutado una vez: no resuelve CSS de url_for en Jinja y reporta jerarquía tipográfica con valores por defecto; comprobación visual usa CSS real. Dos imágenes sin src son vistas previas dinámicas ocultas hasta seleccionar archivo, no imágenes rotas visibles. No se alteran esos componentes para silenciar avisos estáticos. Guías de distribución adaptable consultadas; sin nuevas dependencias del aplicativo.
- Servidor local recargado en 127.0.0.1:8080 y conservado en ejecución; navegador de comprobación cerrado. git diff --check correcto. Capturas en docs/evidencias/inicio-orientacion-1440.png y -390.png. Los registros anteriores mantienen el estudio como antecedente; README refleja su retirada de la interfaz.

## AI-038 — Privacidad en dos columnas y aviso celeste

- Registrado: 2026-12-10T19:39:51-05:00; America/Panama. Solicitudes H-065/H-067; aplazamiento H-066. Autor: asistente principal Codex, sin delegación. Rama ui/privacidad-split sobre ui/aviso-orientacion-inicio (64343af), conservando el PR #20 abierto; nuevo PR con esa rama base para separar ambos cambios.
- Único archivo de aplicación cambiado: static/privacidad.css. CSS Grid usa el ancho disponible en dos mitades sobre 900 px; título y retorno abarcan ambas columnas. El wrapper genérico privacy-explanations usa display:contents: mantiene secciones, encabezados y orden DOM, sin clonar texto. Una columna hasta 900 px. Se restaura el recuadro celeste del proveedor conforme a H-067; contenido, HTML, enlaces, Poppins y avisos no cambian.
- Playwright a 1920/1440/1024/901/900/768/390/320 px: columnas esperadas, secciones alineadas, tres apartados presentes y cero desbordamientos horizontales/errores JS. Se repite tras la corrección del recuadro celeste. Inspección visual de escritorio/móvil y retorno al inicio conservando el cambio anterior.
- Fondo del aviso comprobado rgb(237,246,250), borde 1 px y radio 10 px. Detector de diseño sobre el CSS: sin hallazgos; git diff --check correcto. No se ejecutan otra vez tests Python por un cambio exclusivo de CSS; las 60 pruebas de AI-037 corresponden a la unidad anterior. Sin Gemini, imágenes personales, dependencias ni cambios de backend/API.
- Capturas finales en docs/evidencias/privacidad-split-1440.png y -390.png. Servidor local conservado; navegador de comprobación cerrado al concluir. La animación entre páginas sigue pendiente de otro PR; no se añaden transiciones ni cambios tipográficos aquí. PR abierto para revisión, sin merge a main en esta unidad.

## AI-039 — Fundido entre páginas y estabilidad de métricas tipográficas

- Registrado: 2026-12-10T19:52:42-05:00; America/Panama. Solicitud H-068, retoma H-066. Implementador: asistente principal Codex. Revisor visual separado: /root/impeccable_motion_reviewer, sin historial heredado; disposición final ship únicamente para Inicio → Privacidad a 1000x760. No se atribuye aprobación humana.
- ui.css activa View Transitions entre documentos, fundido de salida 140 ms/entrada 180 ms por opacidad y sin interpolar geometría del root; movimiento reducido desactiva la transición. Navegadores sin soporte conservan navegación normal. scrollbar-gutter reserva espacio y font-size-adjust se fija en .548, valor observado de Poppins, en vez de recalcular desde fallback.
- index.html/info_base.html precargan los cuatro pesos locales ya existentes, esperan el parseo de contenido mediante rel=expect y cargan navigation.js. El script solo consume rechazos esperados de ready en pageswap/pagereveal cuando una transición se cancela; no intercepta clics, no modifica rutas ni añade esperas o navegación AJAX.
- Diagnóstico previo con WOFF2 demorado 450 ms: título a 38 px, ancho 176.92→194.78→199.03 px y ajuste .5→.548. Después el ajuste permanece .548; aún puede variar el ancho 194.78→199.03 por sustitución de glifos en carga fría artificial. La captura de navegación real muestra título de destino con dimensiones constantes; no se afirma eliminar todo posible intercambio de fuentes.
- 60 pruebas existentes OK en 1.202 s, sin Gemini. Después del manejador de cancelación: node --check navigation.js y navegador en 1440/390, normal/reducido, cuatro rutas + atrás/adelante + Enter + enlaces sin JS, sin pageerrors. Flujo del analizador y siete anchos verificados con respuesta interceptada identificada como simulada, sin API real.
- motion-capture falló al cruzar documentos; se capturó por CDP Page.startScreencast: 25 fotogramas normales/3 reducidos finales y métricas. Revisión inicial y confirmación final del agente sobre filmstrips/reportes: ship para ese alcance, sin certificar rendimiento. Evidencia, diagnóstico y límites en docs/evidencias/transiciones. Detector estático tiene las limitaciones Jinja/vistas previas ocultas ya descritas en AI-037; no se alteran esos componentes para silenciarlo.
- Sin Python/API/clasificador/dependencias nuevos. Los textos y el layout split/celeste se conservan. git diff --check correcto; servidor local mantenido y navegador de pruebas cerrado al concluir. Nuevo PR sobre la rama del #21 para separar el diff; sin merge en esta unidad.

- Nota histórica AI-040: entrada recuperada del PR #22, ahora cerrado sin merge por H-069. Sus resultados describen aquella propuesta descartada; no se incorpora su implementación a main.

## AI-040 — Esqueleto inicial y raya móvil en navegación

- Registrado: 2026-12-10T20:25:21-05:00; America/Panama. H-069. Implementador: asistente principal Codex. Revisor visual separado: /root/skeleton_motion_review, sin historial heredado. Rama ui/esqueleto-navbar desde main 34adea1, con los cambios #20/#21 comprobados. #22 cerrado sin borrar rama ni evidencias; comentario remoto explica rechazo.
- Archivos del aplicativo: nuevas page-shell.css/page-shell.js y head/estado accesible de index.html/info_base.html. Sin Python, clasificador, API o dependencias nuevos. No se incorporan View Transitions, fundido global ni spinner inicial del PR descartado.
- Skeleton estiliza los elementos semánticos reales de main con aria-busy/inert/aria-hidden temporales y anuncio de estado fuera del contenido. Espera fuentes/imágenes visibles; presentación mínima de 160 ms normal, ninguna espera mínima con movimiento reducido. Fuentes que no responden dejan de bloquear tras 2.5 s; salida general de seguridad 3 s. No hay progreso porcentual ficticio. Con JS ausente se mantiene contenido accesible.
- Navbar conserva aria-current, cambia fondo activo por raya pseudo-elemento y recorre el ancho entre etiquetas en 280 ms. Se inicializa en el origen antes de pintar; espera métricas de fuentes para el recorrido. sessionStorage usa únicamente ruta de origen/destino y hora de un salto, se consume al llegar y expira a 5 s; no guarda mensajes, capturas ni historial de consultas. Si storage falla hay indicador estático y enlaces normales; no se interceptan clics, nuevas pestañas ni historial.
- Revisión de agente: primera ronda fix por flash de destino antes del viaje, diferencia de altura, logo parcial y timestamps fuera de orden; corregidos en un lote. Captura final CDP ordenada: 19 fotogramas normales/4 reducidos. Segunda ronda ship solo para Inicio→Privacidad a1440x1000; límites de pintura/rendimiento conservados. El límite de fuentes que nunca responden se añadió después, sin cambiar movimiento normal, y se verificó funcionalmente.
- Versión final: 60 pruebas existentes OK en0.773s, node --check correcto y git diff --check. Navegador: 4 rutas ×5anchos (1440/1024/768/390/320), sin desbordamiento, errores JS o fondos activos; barra alineada. Carga lenta comprueba busy/inert/aria-hidden y posterior liberación. Atrás/adelante/Enter, JS ausente, storage bloqueado, error de fuentes y fuente que nunca resuelve: OK. Flujo del analizador a7anchos con respuesta interceptada/simulada, sin Gemini ni capturas personales.
- Evidencias/revisión en docs/evidencias/esqueleto-navbar. Detector estático conserva limitaciones Jinja y avisos sobre vistas previas ocultas descritos en AI-037; no se cambia el producto para silenciarlos. Servidor local mantenido; navegador de comprobación cerrado al concluir. Nuevo PR abierto para revisión de Eric, sin merge.

## AI-041 — Sexta tarjeta de cierre y pregunta íntegra en negrita

- Registrado: 2026-12-10T20:51:14-05:00; America/Panama. H-070. Autor y revisor: asistente principal Codex, sin delegación. Rama ui/guia-recordatorio sobre ui/esqueleto-navbar (PR #23 pendiente), conservando su trabajo.
- guia.html envuelve toda la pregunta en strong y añade una tarjeta de cierre con texto calmado sobre tácticas cambiantes y pausa/verificación/apoyo. Cinco capturas reales intactas; ninguna imagen ni caso inventado para el aviso. Contador, seis indicadores y etiquetas de posición coherentes. guia.js anuncia «Tarjeta», para distinguir cinco ejemplos de un cierre de orientación; CSS nuevo solo afecta la sexta tarjeta.
- Verificación: 60 pruebas existentes OK en1.252s, node --check guia.js y git diff --check correctos. Navegador1440/1024/768/390/320: seis tarjetas/seis controles, una visible, contador6/6, Siguiente desactivado al final, Anterior vuelve a5/6, Home/End operativos y anuncio «Tarjeta6de6». Pregunta íntegra en strong y peso computado700; sin desbordamientos ni errores JS; enlace Revisar vuelve al inicio. Capturas de escritorio/móvil inspeccionadas.
- Detector conserva aviso de border-left heredado de guia.css y limitación para resolver url_for; no se modifica ese estilo ajeno al ajuste. Reglas CSS previas conservadas byte a byte; se añade únicamente el bloque del recordatorio. Evidencias docs/evidencias/guia-sexta. Sin Gemini ni cambios de API/Python/clasificador/dependencias, otras páginas o imágenes de casos.
- Registros, contrato de /guia e índice de cambios actualizados; PR separado sobre el #23, sin merge. Servidor local mantenido y navegador de comprobación cerrado al concluir. La redacción propuesta no se atribuye a una aprobación humana todavía no recibida.

## AI-042 — Corrección semántica de los tres avisos SonarCloud del PR #24

- Registrado: 2026-12-10T21:19:56-05:00; America/Panama. H-071. Autor/revisor: asistente principal Codex, sin delegación. Rama ui/guia-recordatorio, mismo PR #24.
- Fuente comprobada: check-run GitHub149674989952 para cb02595, SUCCESS pero annotations_count3. Las anotaciones piden HTML nativo en vez de role=group: dos líneas de artículos y agrupación de marcadores. El API público de Sonar no expone las issues de este proyecto privado; las anotaciones autenticadas de GitHub permiten identificar las tres ubicaciones sin solicitar credenciales nuevas.
- guia.html retira los overrides group de artículos (mantiene nombres/roledescription diapositiva), sustituye wrapper de botones por fieldset/legend y conserva identificadores/eventos. guia.css elimina borde/margen/mínimo propios del fieldset para conservar el aspecto. Semántica contrastada con MDN article/fieldset y guías existentes. Sin cambios de reglas/configuración de Sonar, exclusiones, NOSONAR, backend, datos o dependencias.
- Validación local: 60 pruebas existentes OK en0.809s. Mismo recorrido de seis tarjetas a1440/1024/768/390/320: contador, Siguiente/Anterior, Home/End, anuncios, pregunta700, retorno, una visible, cinco imágenes, sin desbordamiento/errores JS. Navegador identifica un group nativo «Elegir una tarjeta», un artículo visible de seis en DOM y cero roles group explícitos. Inspección visual de escritorio/móvil sin cambios de diseño; git diff --check correcto.
- Se publica corrección en el PR #24 y se contrasta el nuevo check contra el SHA subido. El resultado remoto final se registra en la conversación del PR, sin anticiparlo aquí. El anterior Quality Gate aprobado no se confunde con cero avisos. No se hacen llamadas Gemini ni merge; servidor mantenido y navegador de comprobación cerrado al concluir.

## AI-043 — Manual documental y explicación previa de dos propuestas

- Registrado: 2026-12-10T21:53:32-05:00; America/Panama. H-072. Autor/revisor: asistente principal Codex, sin delegación. Rama docs/trasladar-como-funciona sobre el trabajo del #24 (integrado en #23, todavía abierto), sin funciones de recuperación o URL nuevas.
- Manual de tres pasos y límites en docs/guia-de-uso.md enlazado desde README; tres PNG trasladados sin alterar sus bytes. Plantilla/CSS originales archivados en texto plano bajo docs/historial/como-funciona, fuera de los recursos ejecutables. Navegadores nuevos muestran Inicio/Guía/Privacidad; ruta histórica /como-funciona redirige302a/. Ajustado conjunto de rutas del indicador, documentación activa y menús, incluida plantilla genérica antigua.
- Una prueba HTTP de compatibilidad comprueba redirección, destino válido y ausencia de llamadas al motor. Suite final61tests OK en1.102s; node --check page-shell.js y git diff --check correctos. Navegador tres rutas×cuatro anchos1440/768/390/320, raya activa y redirección correctas, sin desbordamiento/errores JS. Cinco recursos conservados contrastados con el commit padre; vínculos locales del manual comprobados. Evidencia en docs/evidencias/traslado-manual.json.
- Consulta de fuentes originales para explicar las propuestas, no para ampliar el clasificador: FTC de phishing/respuesta, Banco General Panamá y documentación de VirusTotal. Se mantiene la distinción revisión estática/reputación/visita aislada y se documenta PF-03 como guía por situaciones pendiente de decisión. No se importan leyes o números de ayuda extranjeros para el público panameño ni se contrata proveedor.
- Sin Gemini ni envío de URLs/capturas personales; sin cambios de análisis o formatos JSON. Solo cambia la navegación de ayuda y su redirección. Servidor local mantenido y navegador de comprobación cerrado al concluir; PR separado para revisión, sin integrar.

## AI-044 — Captura integrada, visor nativo y títulos alineados

- Registrado: 2026-12-11T00:16:00-05:00; America/Panama. H-073. Implementador y revisor: asistente principal Codex, sin delegación ni aprobación humana atribuida. Rama ui/visor-capturas sobre el contenido de #25; base del PR ui/esqueleto-navbar después de comprobar su integración.
- index.html y app.js mantienen una sola zona de subida, muestran archivo/imagen y permiten cambiar, quitar y ampliar antes/después del análisis. Dialog nativo con nombre accesible, X mediante form method=dialog, Escape y retorno de foco del navegador; fondo oscuro/borroso. Sin animación adicional ni foco atrapado manualmente. capture-viewer.css limita dimensiones, mantiene el cierre visible y permite desplazar una imagen alta. Íconos SVG de ampliar/cerrar en el sistema existente.
- Se reutiliza el object URL local, sin otra copia persistente ni petición al abrir el visor; al cambiar/quitar se libera y el visor se limpia al cerrar. Una imagen ilegible localmente muestra un error recuperable. Se conservan archivo original, límites, POST y contrato JSON. Editar contenido enfoca Cambiar captura cuando corresponde.
- ui.css comparte separación superior y elimina el margen extra de la guía/primera línea del inicio. Medición de los tres títulos relativa al header en cinco anchos, con diferencias inferiores a1px; tipografía y carrusel conservados. No se modifica Cómo funciona documental.
- 61 pruebas existentes OK en1.555s; node --check app.js y git diff --check correctos. Navegador Chromium a1440/1024/768/390/320: selección en el mismo cuadro, archivo, visor modal, X/Escape, foco, dimensiones, entrada→carga→resultado simulado, ampliación posterior, edición/quitar, ausencia de overflow, movimiento reducido y recuperación ante imagen corrupta. Prueba adicional: cambio de archivo, revocación del URL anterior, cambio de modalidad, Limpiar y seis tarjetas del carrusel. Evidencias en docs/evidencias/visor-capturas/checks.json; capturas de escritorio/móvil inspeccionadas. Solo fixture sintético y respuestas interceptadas: ninguna llamada Gemini ni envío de capturas personales.
- Guías de plataforma consultadas mediante Modern Web Guidance: dialog y contención de scroll. Mejora progresiva de overscroll/backdrop: Safari u otros navegadores no comprobados pueden conservar scroll de fondo; la X/Escape y la modalidad son nativas. Detector estático ejecutado una vez: conserva avisos por Jinja no resuelto, fuentes no calculadas, img sin src dentro de vistas ocultas/dialog cerrado y borde lateral heredado; no se cambian componentes ajenos para silenciarlos. Verificación funcional y visual distingue estos avisos de imágenes rotas visibles.
- PF-04 registra recorte como propuesta pendiente, no como función existente. Servidor local se mantiene; PR abierto para revisión, sin integración a main. El estado de Sonar remoto se informa en el PR cuando esté disponible, sin anticiparlo en este registro.

- Cierre AI-044: primera ejecución Sonar del PR #26 (check149762193175) aprobó Quality Gate pero emitió dos avisos. Se conserva el nombre accesible de la X con texto sr-only en lugar de aria-label y se incorpora margin-block-start al selector existente, eliminando la repetición. No se cambian reglas ni se aceptan/silencian issues. Resultado final remoto y revisión del SHA corregido registrados en el PR.

## AI-045 — Título directo sobre el historial

- Registrado: 2026-12-11T00:32:36-05:00; America/Panama. H-074. Autor/revisor: asistente principal Codex. Solo se sustituye el texto de privacy-history-title; permanece su identificador accesible, párrafo, estilos y comportamiento. La propuesta abreviada conserva «como historial» para no contradecir los temporales técnicos ni las condiciones externas explicadas debajo.
- Verificación: renderizado local de GET /privacidad con Flask y diff sin errores; no se añaden pruebas para este ajuste de texto ni se llama Gemini. Rama/PR propios desde main; aplicación local reiniciada para servir la plantilla actual. Sin merge.

## AI-046 — Footer gris común con enlaces y límites del análisis

- Registrado: 2026-12-11T00:43:23-05:00; America/Panama. H-075. Implementador/revisor: asistente principal Codex, sin delegación ni aprobación humana atribuida. Rama ui/footer-gris; #27 abierto se usa como base para conservar el título abreviado pendiente de integrar.
- Plantilla compartida _footer.html incluida por index.html e info_base.html; footer.css limita estilos al pie, con gris oscuro, Poppins existente, tres columnas en escritorio, dos en tamaño intermedio y una en móvil. Enlaces a Inicio/Guía/Privacidad con objetivos táctiles mínimos44px, foco visible y contraste medido mínimo10.61:1. Mención del proveedor y límites ya existentes, sin promesas nuevas. Privacidad conserva exactamente sus tres pautas y el recuadro de Gemini; no se toca su plantilla.
- 61 pruebas existentes aprobadas en0.833s; git diff --check correcto. Chromium: tres rutas×cinco anchos1440/1024/768/390/320, un footer semántico, tres enlaces correctos, gris computado, sin overflow, tres pautas conservadas, navegación por clic y teclado y ausencia de errores JS. Ningún análisis ni consulta Gemini. Capturas de escritorio/móvil inspeccionadas; evidencia en docs/evidencias/footer-gris/checks.json.
- Modern Web Guidance consultada para CSS Layouts: Grid/Flex con minmax(0,fr), orden DOM constante y sin ocultar overflow para disimularlo. Detector ejecutado una vez; persisten limitaciones conocidas para Jinja, jerarquía tipográfica calculada sin hojas resueltas e imágenes dinámicas ocultas sin src inicial, ajenas al footer. No se silencian reglas ni se cambian esos componentes.
- Sin Python, APIs, motor, dependencias o funciones nuevas. Se mantiene el servidor local; PR abierto y revisión técnica registrada antes de cualquier integración. Resultado Sonar remoto se documenta en el PR tras comprobar el SHA correspondiente.

## AI-047 — Logo existente en el footer

- Registrado: 2026-12-11T00:52:28-05:00; America/Panama. H-076. Autor/revisor: Codex, asistente principal. Sustituye el nombre escrito por el logo existente en _footer.html, conserva enlace al inicio/nombre accesible y tamaño proporcional en footer.css. Sin modificar la imagen original ni añadir dependencias.
- Comprobación del recurso y renderizado en escritorio/móvil; navegación y adaptación del footer comprobadas de nuevo con el mismo recorrido de tres páginas/cinco anchos de AI-046. Sin consultas Gemini ni pruebas nuevas para este ajuste visual. Evidencias del footer actualizadas; cambio publicado en el mismo PR #28 para revisión, sin merge.

## AI-048 — Aviso de privacidad descartable por borrador

- Registrado: 2026-12-11T01:09:20-05:00; America/Panama. H-077. Implementador/revisor: asistente principal Codex, sin delegación ni aprobación humana atribuida. index.html incorpora botón X nativo con SVG existente/texto accesible y separa el párrafo descriptivo del botón. ui.css distribuye título/X sin afectar el resto del formulario.
- app.js mantiene el cierre solo en hidden del aviso, sin persistencia/timers. showCaptureNotice restaura descripción accesible y visibilidad. setView la restablece al volver a entrada desde resultado; Limpiar lo hace explícitamente. Las actualizaciones del mismo borrador no lo restauran. pageshow cubre visitas nuevas/restauraciones de historial y sincroniza modalidad/preview únicamente en la vista de entrada, conservando un resultado cuando corresponda.
- Al cerrar, se retira el párrafo del aria-describedby del archivo para no seguir recitándolo oculto; se enfoca el selector de archivo o Cambiar captura, según la selección. Al volver se restaura la relación descriptiva. No se abre modal, solicita confirmación, registra consentimiento ni modifica tratamiento de datos.
- Verificación: 61 pruebas existentes OK en0.941s, node --check app.js y git diff --check correctos. Chromium a1440/1024/768/390/320: primer aviso, X/Enter/foco, referencias accesibles, cierre no persistido, selección/reemplazo/quitar/visor/modos sin repetición, entrada→carga→resultado interceptado, Editar/nuevo análisis/Limpiar/validación/navegación/Atrás/recarga y sin overflow/errores JS. Quince POST simulados (diez resultados y cinco rechazos de validación) con fixture sintético, ninguna llamada Gemini. Historial real observado con persisted=false; rama pageshow persisted=true comprobada mediante evento sintético, no se afirma haber probado una restauración real de bfcache. Capturas escritorio/móvil inspeccionadas; evidencia en docs/evidencias/aviso-captura/checks.json.
- Modern Web Guidance consultada para mensajes no bloqueantes/reducción de ruido; no se adopta una ventana emergente ni cambios de navbar. Detector ejecutado una vez, con límites conocidos de resolución Jinja/fuentes e imágenes dinámicas ocultas sin src inicial; no se alteran esas piezas para silenciarlo. Sin Python, API, motor ni dependencias nuevos. Servidor local mantenido; PR separado para revisión, sin merge. Resultado Sonar remoto se registra en el PR tras comprobar el SHA.

## AI-049 — Recorte local y archivo activo único

- Registrado: 2026-12-11T01:55:44-05:00; America/Panama. H-078. Implementador/revisor: Codex, asistente principal, sin delegación ni aprobación humana atribuida. Nueva CaptureCropper en capture-crop.js, modal nativo/controles en index.html y estilos específicos capture-crop.css. Selección por Pointer Events con captura y límites en píxeles intrínsecos; campos numéricos etiquetados permiten la misma operación sin arrastrar. X/Escape/Cancelar descartan cambios pendientes; Aplicar exporta PNG mediante Canvas drawImage/toBlob. No hay edición mediante IA ni red durante el recorte.
- app.js mantiene File original y File activo temporalmente; vista previa, nombre, ampliación, POST y captura revisada usan el mismo archivo activo. El original no se añade al FormData cuando existe recorte aplicado. Restaurar recupera el archivo original exacto; reemplazar/quitar/Limpiar/nuevo análisis eliminan el estado de edición. Alternar modalidades conserva el borrador. Aplicar invalida resultados anteriores; el resultado conserva la imagen evaluada hasta editar y repetir análisis. El aviso descartable no se repite al recortar.
- Validaciones: coordenadas enteras dentro de la imagen, área mínima1×1, selección de la imagen completa no habilita aplicar, fuente≤12MP y salida≤5MiB. Cancelación/versionado de operaciones asíncronas impide que una exportación tardía reemplace otra entrada. Fallo/null de toBlob, salida excesiva o error de decodificación no aplican una imagen distinta ni generan un envío. Canvas y object URLs se liberan; original/recorte local siguen en memoria solo para la revisión/restauración, sin historial.
- 61 pruebas existentes aprobadas en1.028s; node --check app.js/capture-crop.js y git diff --check correctos. Chromium a1440/1024/768/390/320: cancelar/X/Escape, campos inválidos, arrastre, aplicar, modos, visor, resultado, edición, restauración y nuevo análisis; sin overflow ni errores JS. Receptor Flask de pruebas aislado en127.0.0.1:8081 recibió multipart real con fixture sintético: diez envíos de la matriz (cinco recortes450×400 sin píxeles rojos excluidos y cinco originales600×400 con hash exacto). Se intercepta la ruta en ese receptor antes del motor; ninguna consulta Gemini ni imagen personal. El servidor normal en8080 no se sustituye por ese receptor.
- Comprobaciones adicionales: JPEG EXIF Orientation6 y recorte200×200 coherente con la región visible, gesto táctil real mediante CDP, límite12MP, salida superior5MiB simulada, error de codificación y cancelación con exportación tardía mientras otro editor ya está abierto. Simulaciones de fallo identificadas; no se presentan como respuestas reales de Gemini. Evidencias/capturas en docs/evidencias/recorte.
- Modern Web Guidance dialog/drag y MDN drawImage/toBlob/setPointerCapture consultados para modalidad nativa, cancelación, dimensiones intrínsecas y tratamiento de Blob nulo. No se añaden animaciones. Detector ejecutado una vez, con límites conocidos de Jinja/fuentes e imágenes ocultas sin src inicial; sin suprimir reglas ni cambios ajenos. Privacidad solo cambia «antes de seleccionarlas» a «antes de enviarlas»; mantiene tres pautas y condiciones del proveedor.
- PF-04/manual/arquitectura/criterios de aceptación actualizados, con historial conservado. PR nuevo contra main incluye los commits anteriores #28/#29 todavía presentes solo en ramas intermedias. No se integra automáticamente; revisión final del SHA y resultado Sonar se registran en el PR. Receptor de pruebas se detiene y app8080 queda ejecutándose al cierre.

- Cierre AI-049: SonarCloud check149804744843 detectó una promesa no gestionada en la apertura del editor. El llamador incorpora catch con cierre/limpieza y error recuperable, sin alterar el archivo activo. La prueba adicional fuerza un fallo de showModal, verifica aviso y captura intacta y permite reintentar después. No se ignora la promesa con void ni se silencian reglas. Resultado final remoto registrado en el PR.

## AI-050 — Movimiento y ajuste por esquinas del marco de recorte

- Registrado: 2026-12-11T02:13:12-05:00; America/Panama. H-079. Autor/revisor: asistente principal Codex. Mismo PR #30 abierto y rama ui/recortar-capturas. capture-crop.js distingue crear área, mover el marco y redimensionar desde cada esquina, conservando el punto de agarre; se fija la esquina opuesta y se limita a imagen/1×1 para impedir inversión. Pointer capture continúa fuera del marco; cancel/lostcapture restaura el rectángulo previo y libera el puntero.
- Cuatro botones nativos con controles visuales y botón central de movimiento en index.html/capture-crop.css. Cursor según acción, foco visible y nombres/descripciones accesibles. Flechas1px/Mayús10px utilizan las mismas restricciones geométricas; anuncio discreto al terminar un gesto o usar teclado. Campos numéricos se conservan para ajuste preciso y selecciones visualmente pequeñas. Sin animaciones nuevas ni cambios de exportación/enmascaramiento.
- La prueba en390px detectó que un clic fuera del área podía crear1px por redondeo de coordenadas. Se añadió umbral4px de movimiento físico antes de modificar el marco; clics/toques sin arrastrar conservan la selección. El teclado mantiene ajustes de1px.
- Validación: 61 pruebas Python existentes OK en0.910s y seis pruebas nuevas Node nativas para anclajes de las cuatro esquinas, movimiento/límites y offsets extremos, sin instalar frameworks. node --check y git diff --check correctos. Navegador Chromium1440/1024/768/390/320: cuatro esquinas con punto opuesto fijo/sin salto, movimiento conservando tamaño, topes de imagen, teclado/Mayús, anuncio accesible, clic sin modificación, límite1px y sin overflow/errores JS. CDP táctil real: esquina, mover y cancelar restaurando estado.
- Receptor local aislado8081 comprobó cinco multipart reales de450×400 creados con el gesto de esquina y ajuste de teclado: un archivo por envío y cero píxeles del marcador rojo excluido. Solo fixture sintético; proveedor sustituido por respuesta local, ninguna consulta Gemini. Evidencia adicional en docs/evidencias/recorte/esquinas.json y capturas escritorio/móvil inspeccionadas. El informe anterior de H-078 se conserva como historia de aquel estado.
- Modern Web Guidance drag ya consultada en H-078 y búsqueda focal de este ajuste aplicada: captura del puntero, alternativa de teclado, límites y umbral de gesto. Detector ejecutado una vez; conserva limitaciones Jinja/fuentes e imágenes dinámicas ocultas ya descritas, sin alterar componentes ajenos ni silenciar reglas. Test geométrico ejecutable con node --test documentado en README; no es dependencia de ejecución de la app.
- API, motor, archivo activo, restauración original, condiciones de datos y dependencias conservados. Receptor de pruebas se detiene al cerrar y app8080 sigue ejecutándose. Se publica en #30 con revisión del SHA correspondiente y comprobación Sonar, sin merge automático.

## AI-052 — Carga breve y resultado con citas visibles

- Registrado: 2026-12-12T04:18:17-05:00; America/Panama. H-082/H-083. Autor material y revisor: asistente principal Codex, sin delegación en esta unidad ni aprobación humana atribuida. Rama ui/resultado-claro desde origin/main para separar esta presentación del PR #31 de orientación posterior aún abierto. Los IDs H-080/H-081 y AI-051 permanecen reservados en ese PR; no se renumeran para aparentar otra historia.
- index.html y analysis-result.css distribuyen nivel/explicación y recomendaciones en dos columnas superiores; señales y entrada/límites ocupan ancho inferior. Orden del DOM constante en móvil, texto de lectura16px, sin alturas fijas de tarjetas ni contenedor exterior de tarjeta anidado. Se retiran los rótulos en mayúsculas del resultado y la carga, junto a la advertencia repetida de la espera. Título «Resultado del análisis» y encabezado explícito del motivo del nivel; se muestran los textos recibidos, sin inventar razones ni cambiar el clasificador.
- app.js muestra artículo, título, cita, explicación y recomendación por señal. Solo límites/fuentes quedan en details nativo cerrado. Referencias de IDs conocidos enlazan destinos fijos ya documentados en investigacion/fuentes.md; entradas desconocidas nunca producen URLs. textContent preserva citas como texto. Las fuentes fundamentan criterios, no verifican casos. Advertencia de riesgo bajo sin repetición cuando ya viene incluida. Edición/nuevo análisis, archivo activo, recorte y visor conservados.
- 61 pruebas Python existentes aprobadas en1.382s; seis Node del recorte aprobadas. Una aserción antigua falló por buscar la subcadena «orientativ» retirada del título: se cambia para comprobar el aviso real de ausencia de garantía, manteniendo CSRF. node --check y git diff --check correctos. No se añaden dependencias, rutas ni cambios de contrato/motor.
- Chromium: seis anchos1440/1024/768/740/390/320, alineación/columnas, evidencia visible sin desplegar, fuentes/teclado, alto/medio/bajo, falta de información/fallo técnico, recomendaciones vacías, referencias desconocidas y cita con HTML literal sin ejecución. Entrada de captura sintética→carga→resultado, ampliar/Escape y editar conservando imagen. Ocho respuestas interceptadas para comprobar interfaz, ninguna consulta Gemini ni captura personal. Evidencias y capturas inspeccionadas en docs/evidencias/resultado-claro; no acreditan eficacia de clasificación.
- Consultadas las guías locales de diseño y CSS Layouts mediante Modern Web Guidance; Poppins, identidad y movimiento existentes conservados. Detector ejecutado una vez: imágenes dinámicas sin src en vistas ocultas y jerarquía no resuelta porque no interpreta enlaces Jinja. No se silencian reglas ni se cambian esas piezas para esconder avisos; navegador verifica las imágenes visibles. Esta comprobación no sustituye Safari/Firefox o evaluación con usuarios.
- Revisar enlaces permanece en planificación: no se abre página sospechosa ni se agrega revisión de URL. PR nuevo para revisión, sin merge automático. Resultado remoto de Sonar y revisión del SHA final se registrarán en el PR después de comprobarlos.

## AI-053 — Resultado en un único cuadro

- Registrado: 2026-12-12T04:31:53-05:00; America/Panama. H-084. Autor/revisor: Codex principal, sin delegación. Refinamiento en el PR #32 abierto: analysis-result.css devuelve un contenedor blanco único y elimina bordes/fondos de tarjetas internas, raya del encabezado, separadores entre señales y raya de entrada/límites. Conserva composición adaptable, lectura, fuentes desplegables y lógica. No se cambia carga, backend o planificación de enlaces.
- Verificación visual en Chromium y evidencia actualizada en docs/evidencias/resultado-claro. El historial Git conserva las capturas y distribución anteriores; CA-22 refleja la presentación vigente. No se añaden pruebas unitarias para un ajuste CSS; se reutiliza el recorrido de navegador. Estado remoto final se registra en el PR tras comprobarlo.

## AI-054 — Cuadros informativos y señales exclusivas

- Registrado: 2026-12-12T04:39:27-05:00; America/Panama. H-085. Autor/revisor: Codex principal, sin delegación. Se mantienen cuadro principal y ausencia de rayas; nivel/acciones recuperan fondos y bordes suaves. Cada señal usa details/summary nativos con name compartido; primera abierta, se permite cerrar todas, fuentes anidadas independientes. Fallback de exclusividad solo si el navegador carece de name; sin teclado inventado, roles redundantes ni dependencias.
- Sustituye la decisión previa de mostrar todas las citas simultáneamente por petición posterior. No cambia texto de evidencia, nivel, API o motor. Consultada guía Accordion de Modern Web Guidance; sin animaciones nuevas. Comprobación y capturas actualizadas en docs/evidencias/resultado-claro, con respuestas sintéticas interceptadas y sin Gemini. Revisión y resultado Sonar del SHA final se registran en el PR.

## AI-055 — Apertura y cierre progresivos de señales

- Registrado: 2026-12-12T04:57:08-05:00; America/Panama. H-086. Autor: Codex principal. analysis-result.css añade transición nativa ::details-content/block-size con interpolate-size;220ms apertura/180ms cierre y easing existente. Se desactiva la entrada anterior del cuerpo para evitar doble animación. Sin modificaciones JS, API o motor. Con reduced-motion/teclado y falta de soporte, estado inmediato accesible.
- Modern Web Guidance Accordion y procedimientos locales de movimiento consultados. motion-capture ejecutado normal/reducido en apertura/cierre; su enumeración no ve la transición del pseudoelemento. Se documenta la limitación y se aporta CDP real con PNG/tiempos antes y después, sin reloj simulado. Capturas1000×900 y muestreo móvil390px, clics rápidos/exclusividad y teclado sin transición. Fixtures sintéticos con motor local8081, sin Gemini. No se repiten unitarias Python por cambio exclusivamente CSS; las comprobaciones anteriores del PR se mantienen.
- Revisor fresco /root/motion_review_result (sin historial heredado), solo evidencia: ship para secuencia visual capturada normal/reducida, sin fixes materiales. Su alcance no acredita móvil/teclado/interrupciones ni60fps; root comprueba los tres primeros por separado, sin atribuirlos al revisor. Evidencia en docs/evidencias/resultado-claro/movimiento. Sin comparación física Safari/Firefox.
- Servidor de pruebas y navegador de comprobación se cierran;8080 continúa. Mismo PR #32 para revisión, sin merge. Sonar del SHA publicado se comprobará y registrará en el PR.

## AI-056 — Indeterminado legible y color del cuadro completo

- Registrado: 2026-12-12T12:11:17-05:00; America/Panama. H-087. Autor/revisor: Codex principal, sin delegación. app.js asigna nivel al cuadro completo y elimina encabezados redundantes; index.html retira el estado duplicado. analysis-result.css da fondo/borde/colores de texto por nivel y devuelve peso400 a la causa. Etiqueta adaptable, sin una pastilla que compita con el cuadro. No se modifican criterios, API, animaciones ni dependencias.
- Reproducción del fallo de visión mostrado por Eric mediante respuesta sintética, sin enviar su imagen a Gemini. Chromium: cinco casos×cuatro anchos,20intercepciones, cero errores/overflow, etiqueta dentro de límites, cuatro fondos distintos, contraste explicativo mínimo6.84:1 y reset de color correcto. Falta de información y fallo siguen distintos; motivo en un solo encabezado y párrafo normal. Capturas y JSON en docs/evidencias/resultado-claro/niveles. Revisión de enlaces permanece en planificación.
- Restricción previa de uso impidió ejecutar el primer intento; la reanudación autorizada usa la misma revisión automática con éxito. No se eludieron permisos. Comprobaciones unitarias/sintaxis/diff y revisión del SHA final se registran en el PR; servidor local continúa sin publicación.

- Cierre AI-056: primer Sonar del SHA34a6d40 aprobó Quality Gate con una observación de uso de dataset. Se limpia el nivel mediante delete dataset.risk en ambos nodos, sin cambiar el estado resultante ni suprimir reglas. Sintaxis/diff comprobados; resultado del SHA corregido se registra en el PR.

## AI-057 — Revisar direcciones confirmadas por MCP

- Registrado: 2026-12-12T13:11:38-05:00; America/Panama. H-088/H-089. Autor material/revisor: Codex principal, sin delegación ni aprobación humana atribuida. Rama feat/revision-estructura-enlaces desde origin/main tras comprobar #32 MERGED; #31 sigue abierto y no se incorpora. Implementación, pruebas, fuentes, especificaciones y PR propio, sin merge automático.
- link_structure.py interpreta direcciones y compara límites de host con cuatro referencias; sin red, reputación, PSL o score. link_client.py ejecuta MCP real, filtra entorno y valida resultado íntegro, sin fallback. mcp_server.py conserva criterios y añade revisar_estructura_enlace. Nueva API con CSRF/Host/Origin, campos/confirmación estrictos,2.048caracteres y cuerpo menor16KiB, incluso streams sin Content-Length. Semáforo independiente y errores sin detalles del transporte. La captura usa su transcripción existente; engine/proveedor/ocr/dependencias no cambian.
- LinkReview integra elección/corrección/pegar original, entidad explícita y visor en el resultado. No vuelve clicable el enlace revisado. Fuentes fijas; textContent y validación de salida. Editar/nuevo análisis invalida estado; secuencia/AbortController descartan respuestas tardías. Detalles secundarios desplegables; no nueva animación o navbar. Contexto/guías locales y validación de formularios consultados, detector una vez con limitaciones conocidas. Capturas escritorio/móvil inspeccionadas.
-89tests Python aprobados (28nuevos), seis Node del recorte y sintaxis/diff correctos. Casos adversariales: límites de dominio, userinfo, IP/puertos, esquemas no web, Unicode/controles, truncamiento, referencias/versión/CSRF/body, MCP alterado/timeout y concurrencia. Stream sin longitud corregido con cota antes del parseo. Fuente de parámetros/fragmento no se repite en estructura, sin prometer anonimización de la dirección original.
- MCP stdio real y cliente comprobados; navegador con revisiones reales en cinco anchos, análisis interceptado y fallos503/respuesta tardía simulados. Ninguna solicitud a dominios inspeccionados, Gemini o capturas personales. Evidencia en docs/evidencias/revision-enlaces. Un probe inicial suponía structuredContent para el catálogo anterior y falló; se corrige el probe para admitir contenido textual, sin modificar el protocolo/producto para esconder el error.
- Fuente oficial confirma solo referencias documentadas, no seguridad. Unicode requiere representaciónASCII; host ajeno se muestra completo sin inventar dominio registrable; detección limitada a HTTP/HTTPS/www y8candidatos. No se comprueban disponibilidad, eliminación, redirecciones, identidad, certificados ni reputación. Advertencia previa de pydantic_settings/lifespan sin fallo. App local se mantiene; Sonar se verificará sobre SHA publicado.

- Cierre de revisión AI-057 (2026-12-12T13:18:49-05:00, America/Panama): PR #33 abierto. Primer Sonar aprobó el gate pero señaló cinco mejoras; se separan validación textual/host, observaciones y comparación, se elimina captura redundante de UnicodeError (subclase de ValueError), y se sustituyen dos ternarios anidados por estados explícitos. Sin suprimir reglas ni cambiar contratos. Repetidas 89 pruebas Python correctas, sintaxis/diff, MCP stdio/cliente reales y recorrido Chromium en cinco anchos sin errores, overflow o peticiones externas. Los fallos503 y respuesta tardía son simulados; análisis interceptado, sin Gemini o capturas personales. Resultado de Sonar sobre SHA final se registra en PR.

## AI-058 — Sustituir comparación por reputación (H-090)

- Registrado: 2026-12-12T13:45:37-05:00; America/Panama. Autor/revisor: Codex principal, sin delegación. Eric rechaza comparación y elige reportes sin abrir destinos; pide ayuda para habilitar API. Se conserva PR #33 y su historial, no merge. No se atribuye consulta real/clave configurada o aprobación humana.
- Se eliminan catálogo/comparación de código activo y herramienta anterior. link_reputation.py consulta endpoint fijo Google v5 con httpx existente, sin redirects/proxies/retries, timeouts/cota64KiB y estados distintos. MCP real revisar_reputacion_enlace, validación de salida/hash/vigencia, credencial específica sin Gemini. Caché acotada por SHA en memoria y TTL incluso ausencia, sin advertencia antigua. API elimina entidad y exige confirmación del envío. LinkReview conserva candidatos/corrección/visor y descarte de respuestas tardías; presenta amenazas/acción o ausencia honesta, no color verde. Privacidad conserva tres pautas y explica proveedor nuevo; no se añade historial.
- Pruebas anteriores de comparación quedan sustituidas porque esa función fue retirada, no para ocultar defectos. Casos de entrada conservados;90unitarias Python y seis Node correctas. Proveedor simulado por httpx MockTransport, sin afirmar respuesta Google real. Pendientes de cierre: browser, stdio real sin clave, Sonar y revisión sobre SHA final, evidencias y configuración/prueba real del proveedor por Eric. No cambios de Gemini, clasificador, dependencias, compras o visitas de destinos.

- Cierre de verificación AI-058 (2026-12-12T13:49:25-05:00):90Python/seisNode aprobadas; MCP stdio real con proveedor deshabilitado y ruta HTTP real sin clave devuelven no_disponible, no ausencia de reportes. Browser cinco anchos sin overflow/errores/peticiones externas; amenaza/no reportes/cuota/race simulados. Capturas inspeccionadas y aviso acortado. Clave y prueba Google reales siguen pendientes. Detector una vez con límites Jinja/preview ya conocidos. Sonar y autorrevisión final se registran en PR tras push.

- Revisión Sonar AI-058 (2026-12-12T13:50:52-05:00): primer análisis del cambio reputación aprueba gate con tres mejoras; se combinan contextos HTTP sin cambiar cierre de recursos, se elimina selector CSS duplicado y se usa Set para enums JS. No se suprimen reglas. Pruebas/sintaxis posteriores y Sonar del SHA corregido se registran en PR.

## AI-059 — Configuración y corrección del formato real (H-091)

- Registrado: 2026-12-12T14:05:58-05:00; America/Panama. Autor/revisor: Codex principal, sin delegación. Clave detectada sin valor en registros. Primer MCP real con clave devolvió respuesta_invalida: adaptación inicial esperaba JSON. Diagnóstico encontró protobuf200; alt=json produjo400. No es fallo de configuración del usuario. Se implementa safe_browsing_wire.py específico, acotado y sin dependencias, MIME explícito; se añade a link_reputation, sin modificar interfaz, endpoint, riesgo o proveedor.
-100Python aprobadas (10nuevas de formato real y errores); fixtures observados públicos, no secretos. MCP y POSTlocal reales ahora devuelven amenaza_reportada/SOCIAL_ENGINEERING para ensayo oficial y sin_reportes para example.com, ambosHTTP200, TTL300s. No se abrieron destinos ni se enviaron capturas o consultas Gemini. Fallo inicial y éxito conservados por separado; no se afirma eficacia/exhaustividad ni seguridad absoluta. App8080 continúa. README/especificaciones/evidencia actualizados y pendientes iniciales resueltos; Sonar y autorrevisión del SHA final en PR #33, sin merge o compras.

## AI-060 — Simplificar textos de revisión (H-092)

- Registrado: 2026-12-12T14:41:05-05:00; America/Panama. Codex principal, sin delegación. link-review.js/index.html: encabezado contextual, instrucción breve, retiro de explicación operativa redundante, resultado/acción prioritarios, detalle sin información de caché innecesaria. Se conserva envío de URL/privacidad, ausencia de reportes sin garantía y atribución/advertencia de precisión. No cambian motor/API/proveedor ni condiciones. Comprobación de sintaxis y navegador con respuestas sintéticas, sin Gemini/capturas personales o nuevas consultas externas; resultados de revisión/Sonar se registran en PR.

- AI-060 verificado: sintaxis JS/diff y Chromium1440/390/320 sin overflow/errores/peticiones externas; títulos1/varios/ninguno/fallo, consentimiento y dos resultados. Primera comprobación del aviso falló porque la plantilla de Waitress seguía cacheada; reinicio y repetición correctos. Primer acceso inmediatamente tras reiniciar dio conexión rechazada por arranque, repetición correcta. Captura sintética inspeccionada, evidencia textos.json/textos-390.png. Detector una vez con limitaciones Jinja/preview oculto conocidas, sin suprimir reglas. Sin pruebas unitarias nuevas o repetir100Python por cambio de textos; funcionalidad previa permanece. App8080 continúa. Sonar/autorrevisión del SHA final en PR.

## AI-061 — Contenido revisado contextual (H-093)

- Registrado: 2026-12-12T15:14:54-05:00; America/Panama. Autor/revisor Codex principal, sin delegación. index.html/app.js/analysis-result.css: sección/summary nuevos, texto original desde FormData con textContent y saltos conservados, imagen/visor existentes. Retira protección/origen técnicos y advertencia API de esa sección; aclaración breve y nota de bajo condicional junto al nivel. details cerrado en render y reset, contenido/nota limpiados. Sin cambios API, clasificador o proveedores. Guía nativa accordion consultada; sin nuevas animaciones/dependencias. Verificación y estado Sonar del SHA final en PR #33, sin merge.

- AI-061 comprobado: sintaxis JS/diff limpios; Chromium1440/390/320, cinco variantes nivel/estado y captura sintética, cero errores/overflow/solicitudes externas. Desplegable cerrado antes de apertura por teclado, nota solo bajo, advertencia API no renderizada, texto multilineal/HTML literal seguro, reset limpia y visor funciona. Capturas abiertas a propósito inspeccionadas y JSON en docs/evidencias/resultado-claro/contenido-revisado. Sin consultas Google/Gemini o capturas personales. Detector una vez con limitaciones Jinja/preview dinámico ya conocidas; sin supresiones. No pruebas Python repetidas porque cambio es de presentación; comportamiento nuevo verificado en navegador. App8080 continúa.

## AI-062 — Limpieza global de textos (H-094)

- Registrado: 2026-12-12T15:39:25-05:00; America/Panama. Codex principal sin delegación. Rama fix/textos-claros-aplicacion sobre PR #33; PR independiente con esa base para diff de limpieza. Se revisan superficies activas, mensajes JS/backend y prosa final controlada. Elimina plantilla info.html no referenciada de versiones antiguas, sin tocar historia. Se mantienen catálogo/prompts, dos pasadas/validación, niveles, evidencia, fuentes/recomendaciones, forma de respuesta y comportamiento. Cambian solo cadenas/presentación; test de descripción de límite actualizado al texto específico en lugar de aviso genérico. No se aceptan acusaciones/garantías ni se omiten envíos Google/privacidad. Pruebas y revisión en navegador/Sonar por verificar.

- AI-062 comprobado:100Python/seisNode correctas; dos aserciones dependientes de texto actualizadas manteniendo sus exigencias. Prosa se aplica después de las dos pasadas/validación, sin tocar catálogo/prompts. Comparación con baseline740e72e en10casos conserva llamadas/entradas/borrador y todo campo no narrativo; evidencia/repro en docs/evidencias/textos-globales. Browser18combinaciones de rutas/ancho correctas tras dos frames de resize, cero errores/solicitudes externas. Carrusel6tarjetas/5capturas, aviso/recorte/visor, niveles y privacidad comprobados; respuestas sintéticas desde Engine real/proveedor falso. Primer script corregido por cerrar un desplegable abierto y medición inmediata320 no persistente; sin cambios CSS/funcionales. Capturas inspeccionadas, detector una vez con limitaciones Jinja/preview oculto conocidas. Sintaxis JS/diff limpios; advertencia previa pydantic_settings/lifespan permanece sin fallos. Sonar/revisión del SHA final en PR nuevo sobre #33.

- AI-062 autorrevisión: fallo del servicio de visión no pide una imagen más clara (podría ser acceso/cuota); ahora ofrece reintentar o pegar texto. Timeout en lenguaje común. Primer Sonar de PR #34 aprueba gate con dos mejoras: ternario de error previo expandido conservando prioridad causa/error/default, y estado con output nativo dentro del mismo párrafo. Sin cambios de decisiones, valores o disposición. Se repiten verificaciones pertinentes; Sonar del SHA corregido se registra en PR.

## AI-063 — Base main, issues y estado de cierre (H-095/H-096)

- Registrado: 2026-12-12T17:30:42-05:00; America/Panama. Codex principal, sin delegación. Confirmado merge de #33, retarget #34 a main y estado CLEAN/MERGEABLE; diff conserva solo limpieza. Sonar del head0fbbef5 SUCCESS con0nuevas incidencias/aceptadas/hotspots/anotaciones. Creación retrospectiva #35/#36 (etapa previa interrumpida por límite de uso, ambas verificadas antes de continuar para evitar duplicados), #35 cerrada completed y #36 abierta. #37 para PR #31 pendiente con conflictos, sin alterar su código. Descripciones de PRs33/34/31 enlazan las issues con Closes y estado actual. No se atribuye movimiento Projects o trabajo técnico a Eric.
- Se aclara que no está terminado el cierre de integración: #34 y #31 pendientes, después comprobación completa. No se proponen funciones nuevas. Este commit solo actualiza registros/trazabilidad; no se repiten100unitarias por cambios documentales. Verificación final de conflictos, vínculos y Sonar tras push se registra en PR #34; no merge automático.

## AI-064 — Asociaciones retrospectivas de issues iniciales (H-097)

- Registrado: 2026-12-12T18:00:06-05:00; America/Panama. Codex principal, sin delegación. Auditoría de las issues1–18 y PRs existentes/commits directos.15issues completadas con commit inicial/PR de documentación o seguimiento, vínculos bidireccionales explícitos y confirmados en closingIssuesReferences.3descartadas conservadas sin implementación inventada. Bases intermedias26/29 no mostraban relación en Desarrollo; se utilizan23/33 como principales con referencia secundaria. Estados no cambiados;35–37 ya vinculadas se conservan.
- Docs/trazabilidad y registro actualizados en la rama del PR #34 abierto. No cambios de aplicativo o pruebas nuevas; no se repiten100unitarias por metadatos/documentación. Verificación final de Sonar sobre SHA publicado se registra en PR; sin merge automático o trabajo de orientación31.


## AI-065 — Registro del alcance final (H-098)

- Registrado: 2026-12-12T18:16:26-05:00; America/Panama. Autor/revisor: Codex principal, sin delegación.
- PR #31 conservado abierto y sin merge; comentario y descripción distinguen implementación histórica de integración descartada. #37 cerrada not_planned. Verificación mediante GitHub del estado y motivo; sin resolver conflictos, modificar código o borrar ramas.
- Documentos: registro humano, outcome, propuestas futuras y trazabilidad. Rama documental separada de PR #34 ya integrado. Se consulta documentación oficial de Safe Browsing v5 para explicar reportes conocidos, no navegación por el destino. No llamadas Gemini, URLs personales, cambios funcionales ni repetición de pruebas de aplicación por documentación/metadatos. La revisión documental no acredita una prueba funcional.

## AI-066 — Criterios panameños y visibilidad contextual (H-099)

- Registrado: 2026-12-12T18:44:18-05:00; America/Panama. Codex principal sin delegación. Fuentes originales panameñas consultadas F29–F33, separadas de reglas propias y resultados esperados sintéticos.
- Catálogo/prompts, explicación I-06, referencias de interfaz y panel condicional. Ocho indicadores y contrato conservados, sin dependencias, navegación, claves nuevas o funciones de orientación posterior.
- Se añaden 13 casos sintéticos. Pruebas de contrato/regresión, evaluación Gemini y navegador pendientes en esta entrada inicial; los resultados se agregarán antes del cierre. No se atribuye una causa retrospectiva al fallo del arroz con pollo, que no conserva diagnóstico interno.


- AI-066 comprobado (2026-12-12T18:55:53-05:00):100Python/10Node correctas; un test fijaba la versión previa y se actualizó a la nueva, manteniendo la exigencia de versión. MCP stdio real recuperó el catálogo;13casos con Gemini real:12coinciden inicialmente, PA-01 agotó tiempo. Único reintento dirigido de PA-01 devuelve bajo; ambas respuestas se conservan. No se simula éxito ni se atribuye el timeout a los criterios. No hay evaluación representativa.
- Chromium320/390/1440:18combinaciones, panel sin candidatos ausente y fuera del foco, texto/imagen con dirección editable y visor, reset/cambio de resultado sin residuos. Cero errores/overflow/consultas al proveedor en esa prueba; HTTP de análisis simulado solo para interfaz. Capturas inspeccionadas. Dos procesos previos de la app sirvieron plantillas distintas en la primera comprobación; se detuvieron solo procesos identificados de esta app y se dejó una instancia actualizada, sin error JS en la comprobación final. Detector no resuelve CSS Jinja e identifica imágenes dinámicas ocultas; sin supresiones ni cambio de estilo por falsos positivos.
- Autorrevisión de Python y JS contra requisitos: sin defectos accionables nuevos identificados, no revisión independiente. Fuente/criterios/reglas/contratos conservan ocho indicadores y separación de fallo técnico. Auditoría solicitada por Eric de lista de entregables detecta diagrama anterior sin reportes externos; se actualizan las tres representaciones y referencias vigentes, sin alterar la arquitectura implementada. Advertencia previa pydantic_settings/lifespan permanece sin fallo en pruebas. Sonar remoto se verificará en el PR.


- H-100: chequeo de lista de entrega sobre archivos reales; se actualiza matriz académica y diagrama SVG/PNG/Mermaid del renderizador propio para incluir Safe Browsing y catálogo vigente. No imagen de referencia recreada, sin datos personales. Se preserva propuesta inicial. No se garantiza aprobación del profesor ni requisitos de autoría humana no acreditados.

- Cierre de rama: incorporado el commit documental de #38 conservando historial; cuatro conflictos de anexos documentales resueltos colocando H-098/AI-065 antes de H-099/H-100/AI-066. Sin merge a main. Consulta remota posterior encuentra #31 CLOSED con mergedAt=null, a diferencia del estado OPEN comprobado al comenzar; no se modifica ese estado externo ni se atribuye autor o motivo desconocido. El requisito de no integrar/eliminar su historial se conserva.


- H-101 (2026-12-12T19:00:07-05:00): se añade arquitectura-final.excalidraw v2 con elementos nativos derivados del diseño SVG propio, sin imagen incrustada, compatible con edición de cuadros/textos/flechas. IDs únicos y JSON comprobados; contenido Gemini/MCP/Safe Browsing. Apertura visual por verificar. No colaboración/publicación de lienzo.


- H-101/H-102 comprobados (2026-12-12T19:15:30-05:00): archivo nativo77elementos, sin imágenes incrustadas; redibujado con fuente manuscrita, regiones y colores de referencia. Auto-review rechazó importación externa inicial; se explicó y se recibió autorización expresa antes de importar. El selector de archivos del navegador de pruebas falló; se importó por arrastre de archivo nativo autorizado. Tras recarga, importación correcta, ajuste de textos con métrica Virgil y exportaciones PNG/SVG del editor. Se inspecciona PNG final 2590×2001, SVG XML válido y JSON/IDs comprobados; evidencia excalidraw-editor.png. No se activó colaboración ni publicación. Planteamiento inicial copiado idéntico por hash, sin tocar el antecedente anterior.
- Sonar b839362 falló solo por el script de comprobación visual: expresión sin uso, complejidad y awaits en bucles. Se refactoriza en helpers/cola secuencial (las acciones comparten una página y no pueden paralelizarse), asignación explícita y new Error. Las18combinaciones se repiten correctas sin suprimir reglas. Commit1813604 recibe SUCCESS en Sonar. Se verificará también el SHA documental final en la revisión del PR #40. No se repiten100unitarias tras cambios exclusivamente documentales/diagrama; código funcional sin cambios desde su ejecución aprobada.


## AI-067 — Dominios sin protocolo (H-103)

- Registrado: 2026-12-14T17:21:17-05:00; America/Panama. Codex principal, sin delegación. Reproducido el fallo con nuevas regresiones antes de modificar producción: extracción vacía y filtro de UI ocultaban el dominio sin prefijo.
- link_structure.py reconoce dominios con lista local IANA, orden/deduplicación y límite de ocho, sin DNS/red, reparación de OCR o reconstrucción de direcciones. Se conservan candidatos explícitos. tlds.txt es una instantánea de datos, no dependencia ejecutable ni consulta automática.
- link-review.js admite esos candidatos y www, muestra una propuesta HTTPS antes de confirmar y permite editarla. Cambiar candidato/manual/reset conserva cancelación y procedencia. El endpoint sigue exigiendo HTTP/HTTPS explícito y confirmación; Gemini, Safe Browsing y riesgo sin cambios.
- Pruebas: regresiones del mensaje reportado, mayúsculas, dominios panameños, Punycode ASCII, puerto/ruta/query/fragmento, múltiples direcciones/límites y negativos de correo, archivos, versiones, esquemas no admitidos y OCR partido. Se corrigió la ubicación de tres pruebas HTTP para que unittest las descubra; no se cuentan pruebas no ejecutadas.
- Navegador Edge 1440/390: HTTP/extracción reales, análisis/transcripción/reportes simulados, texto sin protocolo, ausencia de enlaces, captura y propuesta editable, confirmación y ausencia de overflow/errores. Cero solicitudes externas. Primer intento de conexión falló por aislamiento del receptor; segundo guion conservaba modalidad de captura entre anchos y se corrigió seleccionando Texto explícitamente. No son fallos de Gemini ni resultados reales del proveedor.
- La revisión automática rechazó descargar/ejecutar modern-web-guidance mediante npx. No se reintentó ni eludió; se consultó MDN URL y se usaron herramientas instaladas. Fuente de datos: https://data.iana.org/TLD/tlds-alpha-by-domain.txt (versión 2026121400). Validación final y PR se registrarán al cerrar esta unidad.

- Cierre local AI-067: 110 pruebas Python y 16 Node aprobadas, sintaxis JS y git diff --check correctos. Advertencia preexistente pydantic_settings/lifespan sin fallo. Autorrevisión del diff sin otro defecto accionable identificado; sin revisor independiente. Issue #42 creada con problema, cambio y aceptación. Evidencia del navegador en revisión-enlaces/dominios-sin-protocolo; datos IANA con versión y SHA registrados. La revisión inicial detectó que www con puntuación literal podía ocultarse por el filtro nuevo: se conservó editable y se añadió regresión específica.

- PR #43 contra main enlaza y cerrará #42 al integrarse. Sonar del primer SHA aprobó el gate pero notificó cinco observaciones JS: cuatro inicializaciones constantes y una clase de dígitos. Se convierten en campos de instancia (no estáticos ni compartidos) y se usa \d equivalente ASCII en JS; sin suprimir reglas. Resultado del nuevo SHA por comprobar. Servidor local actualizado identificado por módulo y título HTTP antes de reiniciarlo; sin detener procesos ajenos.
