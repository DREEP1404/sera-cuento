# Evidencias de la primera versión local

Registro: 2026-12-04T21:00:48-05:00; America/Panama. Autor de integración: asistente principal. Desarrollo con agentes constructor/interfaz/revisor por petición H-039. Sin aprobación académica acreditada.

## Verificación automatizada

Comando real: .venv/Scripts/python.exe -W error::ResourceWarning -m unittest discover -s tests -q.
Resultado:50pruebas aprobadas,0.760s en la ejecución integrada.23HTTP,20coordinador y7OCR. Dobles de proveedor/OCR; no mide precisión de Gemini. El Revisor ejecutó también los archivos preparados antes de integrarlos.

Incluye CA01/05/07/08/11/14/15/16/18/19/21 a nivel de contrato y contraejemplos programados; Host/Origin/CSRF, límites, formatos, recuperación tras errores, protección de campos comunes, citas, recomendaciones y errores sin secretos. No acredita todos los criterios en todos sus contextos. No se midió cobertura porcentual.

## Integraciones reales observadas

- Clave Gemini: presencia y autenticación verificadas sin mostrar valor. Prueba inicial mínima respondió marcador esperado.
- MCP real: initialize y call_tool obtener_criterios devolvieron versión2026-12-04.1 y8indicadores.
- Texto L-01: estado evaluado/bajo,0hallazgos,10.1s en primera integración.
- S-05: primer intento HTTP503/fallo_tecnico/indeterminado,14.47s; no se considera coincidencia con el resultado medio. Diagnóstico posterior sin cambio de regla devolvió evaluado/medio en las dos pasadas. No se estableció la causa final del fallo inicial ni estabilidad entre repeticiones.
- A-03: HTTP200/evidencia_insuficiente/indeterminado,23.97s.
- OCR: captura sintética PNG, texto de advertencia L-01; extrajo el fragmento esperado en prueba real de Tesseract. Flujo completo captura→OCR→MCP→Gemini: HTTP200/evaluado/bajo,27.17s.
- Navegador: formulario local y captura visual inspeccionados con Playwright CLI; prueba adicional en curso al iniciar este registro, resultados posteriores añadidos abajo.

Se registran únicamente entradas sintéticas; no se subieron capturas del usuario ni claves. Las cifras de tiempo son observaciones individuales, no SLA. Los24casos principales no se ejecutaron todos y los resultados no prueban generalización o exactitud.

## Defectos encontrados y corregidos

- Función de configuración importada con nombre incorrecto.
- CSRF no ASCII y campos repetidos.
- Colisión de marcador de redacción.
- Bloqueo de porcentaje comercial legítimo como si fuera certeza.
- Recurso temporal de un test de cuerpo excesivo no cerrado.
- Evidencia enmascarada sin aviso y falta de explicación global en interfaz.
- OCR Windows: configuración con rutas acentuadas/entrecomilladas. Sustituida ejecución mediante wrapper por argumentos de subprocess y PNG en memoria. OCR real y7regresiones posteriores comprobados.

## Límites y pendientes

El enmascaramiento no garantiza anonimización: mantener datos sintéticos para demo. Tesseract puede perder negaciones o caracteres; validación estructural no demuestra comprensión ni legitimidad. Fallos de API siguen siendo posibles y se muestran como indeterminado técnico.

Faltan evaluación más amplia/repetida, capturas variadas, medición de recursos/concurrencia y prueba de retención del proveedor, además del bosquejo de Eric. El uso de MCP y las skills debe relacionarse con la guía del curso mediante revisión humana; no se declara cumplimiento académico total por estas pruebas.

## Comprobaciones posteriores

Playwright mostró S-01 bancario sintético con resultado alto, evidencia literal y recomendaciones. Se detectaron formulaciones generadas demasiado amplias (canal no oficial y generalización bancaria); se reforzó el prompt para no afirmar carácter oficial del canal ni universalidad. No se afirma eficacia de esta corrección sin repetir evaluación. La vista mostró aviso de texto preparado y explicación global.

Las 50 pruebas se repitieron tras la corrección de OCR e integración final; aprobadas. pip check informó sin dependencias rotas. git diff --check sin errores de espacios; no hubo commits. Vista inicial inspeccionada; no se acredita auditoría completa de accesibilidad ni todos los tamaños de pantalla.

Comprobación responsive puntual: viewport390px, ancho de documento390px; sin desbordamiento horizontal observado con resultado alto. La versión final se reinició en loopback y GET/api/estado respondió con clave configurada y ejecutable OCR localizado. No se enviaron nuevas solicitudes de IA para esta comprobación.

## Extracción visual remota y diseño

Cambio H-043: 57 pruebas (43 del flujo existente y14 del adaptador visión) pasaron en0.925s en integración. Una captura sintética fue transcrita por Gemini:82caracteres, incluido el fragmento esperado. No se afirma exactitud general ni se subió automáticamente la captura personal de H-042. La interfaz informa del envío visual sin enmascaramiento previo de píxeles. Esta actualización sustituye OCR local como ruta activa; las verificaciones Tesseract anteriores son históricas.

Adaptación H-045/H-046: pruebas de presentación se realizan con navegador local y, cuando se simula una respuesta para inspeccionar estados visuales, se identifica como prueba de interfaz, no resultado de la API. El bosquejo final y el logo ya fueron recibidos; los pendientes de recepción anteriores son históricos.

Verificación final del diseño Stitch:57regresiones aprobadas (1.289s); inicio, guía, funcionamiento, privacidad y logo HTTP200. Playwright comprobó resultado y borrado al cambiar entrada usando respuesta de interfaz explícitamente simulada, preview local y quitar imagen, navegación3páginas, escritorio1440px y móvil390px sin desbordamiento. Capturas inspeccionadas visualmente. Sin consumo de Gemini en estas pruebas. El logo coincide byte a byte con el original aportado. git diff --check y sintaxis JS sin errores.


## Flujo de interfaz por estados — H-049

- Registrado: 2026-12-05T22:56:42-05:00; America/Panama. Autor: asistente principal.
- Regresión existente: 57 pruebas aprobaron en 1.742s; node --check de app.js sin errores. No se añaden dependencias ni se ejecutan nuevas consultas Gemini.
- Playwright CLI, navegador local: secuencia completa de texto e imagen con solicitudes de análisis interceptadas. Respuestas etiquetadas como simuladas: alto, bajo, evidencia insuficiente, HTTP422, HTTP503 y fallo de red. No son resultados de evaluación del modelo.
- Comprobado: exclusión de vistas; carga según modalidad y foco; protección frente a doble envío; resultado arriba; evidencia HTML tratada literalmente; edición conserva texto/archivo; nuevo análisis los retira; seleccionar archivo no envía análisis; preview local; aviso antes del selector; tres páginas informativas e Inicio. Errores HTTP/red deliberadamente inyectados explican mensajes de recurso fallido; no hubo excepciones JavaScript en el recorrido final.
- Tamaños: escritorio 1440x900, móvil 390x844; sin desbordamiento horizontal comprobado en entrada/resultado móvil, acciones de resultado visibles al principio. Capturas de carga, resultado simulado, aviso y móvil inspeccionadas visualmente. El resumen de escritorio observado cabe; no garantiza ausencia de scroll con textos extensos, zoom u otros dispositivos.
- Artefactos de desarrollo fuera del repo: workspace Tarea/output/playwright/sera-flow (PNG) y tmp/sera-flow/comprobar-ui.js. Los intentos iniciales del guion se ajustaron a la etiqueta visible del radio y a texto sin transformación CSS; no se confunden esas correcciones del guion con defectos o eficacia del clasificador.
- No se usó ni reenvió la captura personal H-042. Este cambio no acredita cumplimiento legal integral o retención cero del proveedor.


## Nuevas páginas informativas — H-050

- Registrado: 2026-12-06T00:26:44-05:00; America/Panama. Guía por Interfaz; Cómo funciona por Constructor; privacidad/investigación por Revisor; integración, recursos y pruebas de navegador por asistente principal.
- Referencia: ZIP new_design_SeraCuento.zip (tres HTML) inspeccionado como datos de diseño, sin ejecutar scripts. No se copian fuentes/CDN/garantías de sus maquetas. Cuatro imágenes distintas aportadas: empleo, premio, inversión y correo. La imagen de empleo repetida no genera una copia duplicada.
- Preparación de guía: capturas nativas de una presentación temporal local, con recortes y omisión de cabeceras/contactos/identificadores. Correo sin nombre del remitente, destinatario ni ID de caso; oferta sin teléfono/avatar; inversión sin cuenta de contacto; premio sin IP. Se inspeccionaron visualmente los cuatro PNG. Son recortes, no autenticación ni anonimización garantizada de cualquier imagen. No se usó IA para transcribirlos/modificarlos ni se visitaron sus URLs.
- Cómo funciona: captura del formulario 695x505, carga 1084x440 y resultado 1084x454, mediante Playwright sobre la app local. Entrada sintética; respuesta de análisis interceptada y simulada, rotulada dentro del PNG final y en la página. No consultas Gemini. PNG revisados visualmente, sin cabecera/navegador.
- Regresión: 57 pruebas existentes aprobaron en0.985s; sintaxis de guia.js válida. Jinja/IDs comprobados por los agentes; carrusel adicional con DOM simulado por Interfaz, sin confundirlo con prueba real.
- Navegador integrado: cinco slides, puntos, extremos/teclado, una activa, contador; ayuda debajo/controles izquierda; tres imágenes y dimensiones, ampliación local; privacidad sin cards, resumen/condiciones visibles, tres desplegables e índice; navegación Inicio y página activa. Cero excepciones JS y cero solicitudes a otros orígenes durante el recorrido. Anchos320/390/768/1440 sin desbordamiento horizontal en las tres páginas.
- El primer guion de navegador esperaba un número decorativo aria-hidden dentro del nombre accesible de una ancla; se corrigió el selector del guion y terminó todo el recorrido. No se registró como fallo del producto.
- Artefactos fuera del repositorio: workspace Tarea/output/playwright/sera-new, capturas escritorio/móvil de las tres páginas. Inspección visual: los siete recursos PNG y las seis páginas capturadas. El ajuste final de privacidad elimina el índice lateral y utiliza filas/columnas sin tarjetas; desarrollado por raíz tras revisar la entrega de Revisor.
- Límites: sin auditoría legal ni accesibilidad integral; los ejemplos no validan niveles de riesgo. No se cambió el motor, no hay compras/commits/publicación ni solicitudes de análisis reales. Los PNG estáticos minimizados son material educativo explícito; no indican persistencia de nuevas capturas del analizador.


## Correcciones finales — H-054

- Registrado: 2026-12-06T01:20:12-05:00; America/Panama. Interfaz preparó los templates/CSS, Revisor auditó código y criterios de cierre, asistente principal integró, probó y actualizó GitHub/documentación.
- 57 pruebas existentes aprobadas en0.902s con ResourceWarning como error. Sin nuevas dependencias ni llamadas a Gemini. PNG garantía original528x857 copiado byte a byte; cuatro capturas existentes preservadas. Cómo funciona (HTML/CSS/3PNG), motor, proveedor, visión, esquemas, catálogo, entrada operativa, API y dependencias:15 referencias comparadas por hash sin cambios.
- Navegador:5imágenes cargadas, una diapositiva visible, contador/teclado y ayuda inferior/controles izquierda preservados; procedencia3internet/2personales; privacidad3secciones sin bloque legal; sin desbordamiento observado a390/768/1440 en privacidad y390 en guía. Recorrido entrada/carga/resultado, edición/reinicio, fallo técnico e insuficiencia con3respuestas simuladas y PNG sintético. Cero excepciones JS y cero solicitudes a otros orígenes. No se enviaron capturas personales.
- PNG de garantía y privacidad escritorio/móvil inspeccionados visualmente; artefactos fuera del repo en workspace Tarea/output/playwright/sera-final. Servidor local reiniciado en127.0.0.1:8080.
- GitHub confirmó18issues actualizadas:16cerradas y2abiertas (#12/#14). No se eliminaron issues. Retirada de7tarjetas autorizadas no ejecutada/verificada: GraphQL rechazó Projects por ausencia de read:project; tampoco hay permiso de escritura project. No se amplió acceso. No se infiere su columna actual.
- No se modificó ni se declaró corregido el defecto de fundamentación de #12; evaluación pendiente en#14. Sin compras, commits o publicación.

## Fundamentación y muestra acotada — H-058 / AI-031

- Registrado: 2026-12-06T02:34:32-05:00; America/Panama. Autor real: asistente principal, sin delegación en esta unidad. Skills python-test-designer y python-code-review, más Playwright para el recorrido de navegador.
- #12: entrada derivada sintética con acceso-campus.example y respuesta falsa del proveedor reproduce la afirmación histórica sin reenviar el correo personal. Antes del cambio fallan las tres nuevas pruebas (11 fallos contando subcasos); después pasan 60 pruebas, incluidas las 57 existentes. Última ejecución: `.venv/Scripts/python.exe -W error::ResourceWarning -m unittest discover -s tests -q`, 60 pruebas, 0.917s, OK.
- Corrección: engine.py construye la explicación pública, causa, límites y consejos con texto controlado, conservando las citas y las decisiones del modelo. Se prueba la contención en los ocho indicadores, bajo e insuficiencia. I-05 no afirma una reputación o inconsistencia verificada. Revisión del asistente sobre motor, esquemas, proveedor y consumidores HTTP/JS; no auditoría independiente. Sin cambios en API, formatos, dependencias, visión o Cómo funciona.
- #14: [resultados completos](evaluacion-2026-12-06.json), 10 textos sintéticos distintos mediante POST real en Flask test_client, MCP y Gemini reales. 8 coincidencias de estado/nivel: L-03, L-05, L-06, S-01, S-02, R-12, A-01 y A-03. L-01 agotó el tiempo (HTTP504); A-05-variante recibió fallo técnico genérico (HTTP503), sin causa interna demostrada. No se reintentaron esos dos casos. 0 falsos positivos y 0 falsos negativos **de nivel observados entre las evaluaciones obtenidas**, no una medida de eficacia ni ausencia de errores.
- Observación semántica: el modelo asigna I-05 a R-12 aunque no hay una comparación visible entre dominios. No se valida esa asignación. Tras revisar el primer resultado se afina solo su presentación pública para no aseverar inconsistencia; una comprobación adicional real devuelve medio con el hash final. La muestra inicial queda intacta con su hash anterior. 19 llamadas en la muestra y 2 en esa comprobación; ninguna compra ni cambio de facturación.
- Navegador: reproducción de esa respuesta real guardada mediante POST interceptado (sin otra llamada a Gemini); entrada → carga → resultado → editar, textos correctos, 0 errores JS y sin desbordamiento horizontal a1440/390. No equivale a otra ejecución integral con Gemini. Pruebas HTTP/modelo reales y recorrido visual se distinguen expresamente.
- Límites pendientes: disponibilidad y salidas inválidas del proveedor, selección semántica de indicadores, generalización y visión no evaluadas en esta muestra. No se compensa un fallo técnico con bajo; tampoco se presenta insuficiencia esperada como error de clasificación. Sin porcentajes, datos personales, navegación de enlaces, publicación o commits. La contención de prosa no demuestra que el modelo razone correctamente.
