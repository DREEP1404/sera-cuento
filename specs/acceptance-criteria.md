# Criterios de aceptación y evidencia actual

Estado al 10 de diciembre de 2026. Los nombres de tests son funciones reales de la suite; no equivalen a aprobación humana ni a eficacia de clasificación. [Historial](../docs/historial/specs-2026-12-10/acceptance-criteria.md).

| ID | Condición de aceptación | Evidencia verificable |
|---|---|---|
| CA-01 | Texto aceptado dentro del límite y exceso rechazado sin truncar. | test_app: test_text_runs_without_image, test_text_boundary_is_accepted, test_text_limit_rejected_without_truncation |
| CA-02 | Vacío, doble modalidad y campos repetidos rechazados. | test_app: test_empty_input_rejected_before_engine, test_two_modalities_rejected, test_duplicate_text_fields_rejected_without_choosing_one |
| CA-03 | Host externo, Origin ajeno y CSRF incorrecto no llegan al motor. | test_app: test_external_host_is_rejected, test_cross_origin_request_does_not_reach_engine, test_csrf_is_required, test_wrong_csrf_is_rejected, test_unicode_csrf_is_rejected_without_server_error |
| CA-04 | Imagen válida normalizada; formato, corrupción, píxeles y tamaño excesivos rechazados. | test_ocr: test_png_and_jpeg_send_normalized_image_to_fixed_endpoint, test_corrupt_capture_is_rejected_before_http_client, test_gif_is_rejected_before_http_client, test_decoded_pixel_limit_is_checked_before_upload; test_app: test_oversized_request_rejected_before_engine |
| CA-05 | EXIF no se envía; el contenido visible sí puede enviarse. | test_ocr: test_exif_metadata_not_sent_to_provider; lectura del payload de ocr.py |
| CA-06 | Ilegibilidad es insuficiencia, no bajo ni fallo técnico. | test_app: test_empty_ocr_is_insufficient_evidence_not_low_or_technical_failure; test_ocr: test_illegible_discards_any_proposed_text |
| CA-07 | Timeout y errores técnicos no se presentan como bajo ni revelan detalles internos. | test_app: test_timeout_is_explicit_technical_failure, test_unexpected_exception_does_not_expose_internal_details; test_engine: test_provider_failure_is_not_low |
| CA-08 | Hallazgos con evidencia literal y niveles coherentes; no puntuaciones añadidas. | test_engine: test_invented_evidence_is_rejected, test_visible_evidence_is_preserved_exactly, test_risk_requires_evidence, test_insufficient_evidence_requires_indeterminate, test_low_cannot_include_danger_finding, test_arbitrary_score_field_is_rejected, test_generated_percentage_is_rejected |
| CA-09 | Dos pasadas sobre la misma entrada protegida; revisión validada de nuevo. | test_engine: test_two_passes_review_same_protected_input, test_review_is_validated_again, test_invalid_first_pass_stops_before_review |
| CA-10 | Minimización del texto y consejos públicos de catálogo. | test_engine: test_known_sensitive_data_is_not_sent_to_provider, test_url_query_values_are_protected_without_visiting_destination, test_public_recommendation_comes_from_controlled_catalogue, test_all_indicators_keep_quotes_and_do_not_publish_model_prose |
| CA-11 | Estado no expone la clave y resultados no se cachean. | test_app: test_status_does_not_expose_key, test_api_result_not_cached |
| CA-12 | Inicio, guía y privacidad adaptables; cinco imágenes de casos y flujo entrada/carga/resultado. Ayuda trasladada a docs/guia-de-uso.md. Footer gris compartido con navegación y límites del análisis, sin añadir pautas de privacidad. Evidencia: docs/evidencias/footer-gris/checks.json. | Evidencias visuales históricas AI-031/AI-032 y primera-version.md; sin cambios de interfaz en H-063. |
| CA-13 | Integración real de Gemini/MCP documentada con fallos conservados. | evaluacion-2026-12-06.json; evidencia histórica de MCP en primera-version.md. No se ejecuta Gemini en este cierre documental. |
| CA-14 | Modelo de datos, arquitectura final, specs, cambios, trazabilidad y PR revisado disponibles. | Matriz académica y evidencia de cierre de entregables. |

## Alcance de las comprobaciones

La suite automatizada usa dobles para HTTP/modelo, sin credenciales ni consultas reales. Son 60 pruebas unitarias/de integración local; el resultado de esta ejecución y su contexto están en [cierre de entregables](../docs/evidencias/cierre-entregables.md). La muestra real anterior consta de diez textos sintéticos: ocho coincidencias con expectativas y dos fallos técnicos; la comprobación adicional R-12 conserva un límite de selección contextual I-05. No se publica un porcentaje de eficacia ni se interpreta el fallo técnico como falso positivo/negativo.

No están acreditadas una auditoría exhaustiva, calidad visual para toda captura, resistencia universal a instrucciones maliciosas, conformidad legal certificada, aceptación docente o entrega en Teams. La revisión de este PR se identifica como revisión del asistente, no como aprobación independiente de Eric.

## CA-15 — Preparación por esqueleto y ubicación en navbar (H-069)

Al preparar una página, el contenido real se representa con placeholders de su propia estructura; sin fundido de pantalla completa ni spinner inicial. aria-busy, inert y aria-hidden temporales se retiran conjuntamente y el estado se anuncia fuera del área. Los fallos no dejan el contenido bloqueado; sin JS se mantiene la navegación habitual.

La opción actual conserva aria-current y se identifica con raya inferior, sin fondo celeste. En navegación normal la raya parte del origen y viaja hasta la opción elegida, pasando por debajo de las intermedias sin abrirlas. Movimiento reducido elimina el viaje y el barrido del esqueleto; almacenamiento restringido conserva una raya estática. No se almacenan datos de análisis para este efecto.

Comprobación, capturas, revisión separada y límites en [evidencias](../docs/evidencias/esqueleto-navbar/checks.json) y [revisión visual](../docs/evidencias/esqueleto-navbar/revision.json). Sustituye la propuesta visual del PR #22, cerrado sin merge.

## CA-17 — Manual de uso documental

La ayuda de tres pasos y sus capturas se conserva en docs/guia-de-uso.md, enlazada desde README. No aparece en los menús activos. GET /como-funciona redirige al inicio sin evaluar contenido ni perder sus recursos documentales. Las propuestas de recuperación y revisión de enlaces no se implementan con este cambio.

## CA-18 — Captura integrada y ampliación (H-073)

La captura seleccionada y su archivo sustituyen el contenido de la misma zona de subida; no aparece un segundo recuadro ni «Vista previa local». Se puede cambiar/quitar la selección y ampliar antes del envío y desde «Captura revisada». El visor oscurece y desenfoca el fondo, mantiene una X accesible, cierra con Escape y devuelve el foco al botón de origen mediante dialog nativo. No carga ni envía archivos por abrirlo. Reemplazo/quitar liberan la vista local anterior; una imagen no decodificable permite seleccionar otra.

Inicio, Guía y Privacidad comparten separación superior en escritorio/móvil. Se conserva el carrusel de seis tarjetas y el flujo entrada/carga/resultado. Evidencias: [comprobaciones de navegador](../docs/evidencias/visor-capturas/checks.json). El recorte aún es propuesta PF-04.

## CA-19 — Aviso de captura descartable (H-077)

El aviso celeste tiene X accesible. Cerrarlo lo oculta durante la preparación de la misma revisión; no reaparece por seleccionar/cambiar/quitar/ampliar la imagen, alternar modalidades o mostrar un error de validación. Se muestra de nuevo al regresar del resultado, iniciar otro análisis, Limpiar o volver a Inicio desde otra página/recargar. En modalidad texto permanece fuera de la vista. No hay repetición por temporizador ni almacenamiento de la decisión de cierre.

Cerrar mueve el foco a un control de captura disponible y retira su descripción oculta del selector; mostrar de nuevo restaura la descripción. Se conserva la advertencia de que Gemini recibe el contenido visible y las tres pautas de Privacidad. [Evidencias](../docs/evidencias/aviso-captura/checks.json), con comprobación sintética de la rama bfcache identificada.

## CA-20 — Recorte local antes del envío (H-078)

Desde una captura seleccionada, Recortar permite mover el área desde el centro y ajustar sus cuatro esquinas con ratón/dedo; también con flechas/Mayús o campos numéricos. El movimiento conserva dimensiones y cada esquina mantiene fija la opuesta, sin salir de la imagen ni invertir el marco. Un clic sin arrastre no sustituye el área; cancelar el gesto restaura el estado previo. Evidencias adicionales H-079: docs/evidencias/recorte/esquinas.json. Aplicar genera una imagen real de esa área y actualiza nombre, preview y ampliación; X/Escape/Cancelar mantienen el archivo activo anterior. Restaurar original recupera sus bytes, y quitar/reemplazar/Limpiar/nuevo análisis eliminan el recorte anterior. No se envía nada durante la edición.

Analizar adjunta solo el File activo; el resultado muestra esa misma captura. Se rechazan coordenadas negativas/fraccionarias, área vacía/fuera de imagen, fuente>12MP y salida>5MiB, sin aplicar un recorte fallido. Una exportación cancelada no puede aplicarse después ni cerrar otro editor. Editar un resultado exige otro análisis; recortar no anonimiza los datos conservados.

Evidencias de multipart real, dimensiones/píxeles, restauración exacta, JPEG orientado, gesto táctil y fallos simulados: [comprobaciones](../docs/evidencias/recorte/checks.json). El receptor de pruebas es local y sustituye el motor solo en esa ejecución; ninguna consulta Gemini.

## CA-22 — Carga breve y resultado legible (H-083)

Carga de texto/captura muestra el encabezado correspondiente y un único mensaje de espera, sin «Análisis en curso» ni la advertencia inferior repetida. El resultado se titula «Resultado del análisis» y se presenta en un único cuadro exterior, sin rayas divisorias internas (H-084). Nivel/explicación y recomendaciones conservan dos columnas equivalentes; señales y entrada/límites ocupan el ancho inferior. En móvil se conserva el orden del DOM, sin desbordamiento.

H-085 refina la presentación: nivel/explicación y acciones se agrupan en cuadros suaves. Las señales son recuadros desplegables exclusivos: al abrir una se cierra la anterior; la primera aparece abierta y se pueden cerrar todas. Cita, explicación y recomendación están dentro del desplegable. «Límites y fuentes» está cerrado inicialmente, admite teclado y contiene referencias conocidas del catálogo; no crea enlaces desde el mensaje ni desde IDs desconocidos. Son fuentes del criterio, no prueba de autenticidad del caso. Se conserva la advertencia general y la distinción entre bajo, evidencia insuficiente y fallo técnico. Editar/nuevo análisis, vista ampliada y recorte siguen disponibles. API, motor y dependencias permanecen iguales; revisar enlaces sigue sin implementarse.

H-086: las señales abren por altura en220ms y cierran en180ms donde exista soporte CSS. No escalan ni desvanecen el texto; conservan exclusividad durante interacciones repetidas. Movimiento reducido y teclado no animan. Sin soporte, el desplegable sigue funcional de forma inmediata. Evidencias en docs/evidencias/resultado-claro/movimiento.

H-087: todo el cuadro de riesgo lleva su color (alto rojo, medio ámbar, bajo verde, indeterminado gris), con nivel textual siempre presente. En indeterminado no se acumulan encabezados duplicados ni se presenta la causa como otro título; se distingue falta de información de fallo técnico. Etiqueta y texto caben desde320px, con contraste suficiente; el color se limpia al comenzar otro análisis.

## CA-23 — Reportes de amenazas dentro del análisis (H-090)

Elegir/corregir candidato o pegar original y ampliar captura. No consulta antes de confirmar envío a Google, no selección de entidad. Aviso previo explica URL completa/posibles datos, no captura/texto completo, falsos positivos/negativos y privacidad. HTTP/HTTPS explícito, validación y controles previos preservados. Las respuestas tardías no sustituyen entrada nueva y nuevo análisis limpia estado.

Respuesta con amenazas muestra tipo, posible amenaza y acción no abrir/entregar datos/pagar; atribución Advisory provided by Google enlazada y detalles informativos. Respuesta válida vacía muestra sin reportes y no garantiza seguridad; no hay color verde o etiqueta seguro. Fallos/configuración/cuota/caducidad no producen sin_reportes ni afirman página eliminada. Tipos futuros producen otra amenaza, no resultado limpio. No persiste dirección en caché en claro ni en disco, se respeta TTL incluso vacío, se acota capacidad y no se muestra respuesta mayor30min.

No existe comparación/cuatro entidades en código activo ni herramienta MCP vieja. Obtener criterios conserva contrato. Pruebas de transporte usan proveedor simulado y lo identifican; H-091 incorpora consulta real tras configurar clave: phishing de prueba y ausencia de reportes, mediante MCP/HTTP sin abrir destinos. No pruebas con capturas personales o envío Gemini. Evidencias actuales y anteriores distinguidas en docs/evidencias/revision-enlaces.

H-092: título anuncia enlace(s) solo si existen candidatos; sin candidatos pregunta «¿Quieres revisar un enlace?». Instrucción comprueba dirección completa/escritura, sin explicación operativa adicional. Resultado prioriza amenaza/tipo/acción o ausencia de reportes con una sola aclaración de no seguridad; detalles/fecha/alcance desplegables. Se mantienen transferencia y advertencia breve de errores antes de confirmar y atribución/precisión en alertas. Sin cambios funcionales.

H-093: sección Contenido revisado, aclaración breve sobre identidad y details nativo Ver el mensaje analizado cerrado inicialmente/en cada resultado. Muestra texto original del envío como texto literal o captura activa con ampliación; sin recuadro de protección automática/advertencia genérica repetida. Nota Riesgo bajo no significa que el mensaje sea seguro solo junto a riesgo bajo en estado evaluado. Cambios de nivel/entrada/reset limpian nota y contenido; sin API, motor o privacidad previa alterados.

H-094: textos globales con instrucciones de acción, sin jerga de HTTP/caché/formatos internos o avisos de demo en rutas activas; advertencias de envío/privacidad, límites de señales, atribución y resultado no concluyente conservados. Prosa final de señales se aplica después de validación sin alterar entrada del modelo, criterios, niveles o contratos. Guía conserva capturas/atribución y seis tarjetas; privacidad conserva tres pautas. PR separado dependiente de #33, sin nuevas funcionalidades.


## H-099 — Comprobaciones del ajuste final

- Sin candidato en texto, transcripción vacía/imagen sin texto o fallo sin candidatos: no existe panel visible ni controles de enlaces accesibles por teclado; tampoco un cuadro vacío.
- Con uno/varios candidatos: título, selección, edición y confirmación existentes. Cambiar a un análisis sin enlaces o reiniciar elimina panel y consulta previa.
- Catálogo real MCP entrega versión nueva, fuentes trazables y reglas de contexto panameño. Proveedor conserva dos pasadas y validación literal.
- Evaluar matriz sintética de 13 casos con Gemini, registrando resultados y fallos reales sin presentarla como medición representativa. Un fallo de cuota no se maquilla como clasificación correcta.


H-103: una dirección sin protocolo, incluso junto a flechas, activa la revisión aunque el riesgo del mensaje sea bajo. El texto/transcripción conserva escritura, ruta y orden. Correos, archivos sin TLD reconocido y versiones numéricas no activan el panel. El formulario propone HTTPS visible y editable, sin cambiar un HTTP explícito ni enviar nada antes de confirmar. Reiniciar o analizar contenido sin enlaces oculta y limpia el panel. No se completan caracteres de OCR ni se unen dominios partidos. Hasta ocho candidatos; sin protocolo, máximo 2.040 caracteres para admitir la propuesta HTTPS dentro del límite de 2.048. Una extensión registrada como .zip puede ser ambigua con un archivo: se presenta como candidata, no como amenaza ni dominio registrado comprobado.
