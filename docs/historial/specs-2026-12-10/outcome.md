> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Resultado esperado y alcance

## Problema y objetivo

Ayudar a personas en Panamá a reconocer señales de posibles estafas digitales y elegir acciones de seguridad comprensibles. La aplicación ofrece orientación; no certifica identidad, legitimidad ni la existencia jurídica de un fraude.

## Naturaleza de la primera entrega

Primera versión funcional de alcance acotado, que puede denominarse MVP académico como término interno de planificación. El PDF no fija esa denominación: pide entregar la aplicación y las evidencias, y presentar una demostración. No basta una maqueta o resultados simulados presentados como análisis real. Texto, captura, orientación y tratamiento de errores siguen en el alcance previsto; su funcionamiento aún está pendiente de implementar y evaluar.

## Requisitos del producto

| ID | Requisito | Procedencia / estado |
|---|---|---|
| RF-01 | Introducir o pegar texto para analizar. | Alcance indicado por Eric. |
| RF-02 | Cargar una captura de pantalla y extraer su texto para el análisis. | Alcance indicado; OCR por evaluar. |
| RF-03 | Devolver riesgo bajo, medio, alto o indeterminado. | Etiquetas acordadas; criterios pendientes. |
| RF-04 | Mostrar indicadores en español; cada hallazgo incluye evidencia, explicación, limitaciones y recomendación. | Alcance precisado por Eric H-018. |
| RF-05 | Presentar advertencia de resultado orientativo. | Alcance indicado por Eric. |
| RF-06 | Explicar entradas inválidas y permitir corrección o reintento. | Propuesta funcional pendiente de revisión explícita. |
| RF-07 | Diferenciar evidencia insuficiente de fallo técnico sin emitir evaluación concluyente; mantener causa y acción siguiente. | Instrucción H-018 y decisión D-03 / H-021: indeterminado con causa técnica explícita cuando falla la herramienta. |
| RNF-01 | Primera versión web; prioridad de computadora. | Alcance indicado. |
| RNF-02 | Mantener una experiencia ligera para dispositivos del ciudadano. | Solicitud actual de Eric; métricas por definir. |
| RNF-03 | No guardar mensajes ni capturas por defecto. | Restricción indicada. |
| RNF-04 | Proteger datos antes de servicios externos y credenciales fuera del navegador. | Diseño propuesto; comprobar al implementar. |
| RNF-05 | Preferir herramientas gratuitas y tecnológicamente accesibles. | Decisión de Eric; ver H-013. |
| RNF-06 | Conservar trazabilidad de decisiones y participación humana/agente. | Solicitud explícita H-012. |

## Fuera de alcance inicial

Integraciones con mensajería, SMS o correo; lectura automática de conversaciones; monitoreo permanente; integraciones bancarias; denuncias automáticas; aplicación móvil nativa y garantía absoluta de detección. Historial y SQLite no aprobados. Cuentas de usuario no solicitadas; no añadirlas sin revisar el alcance.

## Pendientes

Por petición de Eric (H-016), PWA pasa a [propuestas futuras](../docs/propuestas-futuras.md) y queda fuera de la primera entrega. Esto sustituye su anterior estado de alternativa para evaluar dentro de la planificación actual; no es un rechazo definitivo. Cantidad definitiva de agentes internos, límites de archivos y texto, métricas de rendimiento, despliegue y costos requieren decisiones posteriores.

## Indicadores de éxito por concretar

Recorrido completo demostrable con ambas entradas; recomendaciones comprensibles; manejo de errores; trazabilidad entre señal y evidencia. No se fijan porcentajes de exactitud ni se declara eficacia sin un conjunto de evaluación documentado.

## Base de investigación y estado

La investigación preliminar ya fue aportada por Eric (H-018) y contrastada en originales accesibles. Ver [catálogo y decisiones pendientes](../docs/investigacion/criterios.md). No se ha evaluado la propuesta cualitativa ni implementado el clasificador. No mostrar porcentajes o puntuaciones arbitrarias; bajo no equivale a seguro. La consulta de fuentes no constituye aprobación de todos los requisitos ni eficacia demostrada.

## Estado posterior al inicio de programación (H-039)

Existe una primera versión local funcional con texto, captura, OCR local y Gemini por internet, y catálogo MCP real. [Evidencias](../docs/evidencias/primera-version.md) separa pruebas automatizadas de ejemplos reales sintéticos. Las secciones anteriores conservan el origen de requisitos/propuestas: no significan que la aplicación siga ausente. La evaluación completa, aprobación académica, bosquejo y ajustes de diseño siguen pendientes.


## Alcance de cierre aprobado — H-054

Finalizar la demo local de texto/captura y orientación útil con evidencia, explicación y recomendaciones. Sin funciones, investigaciones o entregables nuevos; Cómo funciona se conserva. Las tareas activas corresponden a defectos y evaluación del código; se retiran presentación, gestión y PWA del tablero activo. No se cambia el clasificador en esta corrección ni se promete verificar la seguridad de enlaces que la app no visita.
