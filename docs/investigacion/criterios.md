# Criterios de análisis: evidencia y propuestas

Registro iniciado: 2026-12-02T03:58:43-05:00 (America/Panama). Investigación preliminar aportada por Eric y contrastada documentalmente por el asistente. No se ha implementado ni evaluado un clasificador.

## Tres niveles de afirmación

- **Respaldado por fuente:** la fuente describe una señal o limitación; el [registro de fuentes](fuentes.md) delimita qué se verificó.
- **Propuesta del proyecto:** interpretación contextual, presentación de hallazgos y niveles cualitativos que debemos evaluar. Una cita no valida automáticamente esta adaptación.
- **Pendiente:** decisiones de Eric y evaluación de comportamiento, límites y errores. Ninguna etiqueta de esta página constituye un resultado empírico.

F01 organiza dificultad humana de detectar phishing en formación; no calcula probabilidad de fraude. No se trasladan conteos, puntuaciones ni categorías de esa escala a nuestro riesgo. Ver [F01](fuentes.md#f01) y [F06](fuentes.md#f06).

## Catálogo de indicadores observables

Los ocho indicadores son un catálogo inicial para revisión; no una suma de puntos. La interpretación, límites y recomendaciones de cada ficha son propuestas nuestras. Los fragmentos que se usen deberán provenir del contenido recibido, no de una suposición sobre su remitente.

<a id="i-01"></a>
### I-01 — Solicitud de secretos de acceso a un tercero

- Respaldo: [F03](fuentes.md#f03), [F04](fuentes.md#f04); contraste bancario panameño [F10–F12](fuentes.md#f10).
- Evidencia a buscar: petición de enviar/revelar contraseña, PIN o código de acceso a otra persona. Citar la acción y el destinatario si aparecen.
- Interpretación: la acción de entregar un secreto es relevante; la palabra «contraseña» por sí sola no lo es. Eric decide alto para el caso de petición explícita de contraseña/código de acceso a un tercero (S-01, H-022). Es decisión de diseño que aún debe evaluarse, no confirmación de fraude ni aprobación de todas las variantes de I-01.
- Límite: una advertencia, una cita educativa o introducir un código en una sesión propia son contextos distintos. El texto no autentica esa sesión ni permite saber si el usuario la inició.
- Recomendación propuesta: no entregar secretos por ese canal y comprobar la solicitud por una vía independiente conocida.

<a id="i-02"></a>
### I-02 — Pago previo como condición para recibir un premio

- Respaldo: [F02](fuentes.md#f02).
- Evidencia: relación explícita entre pagar y liberar/cobrar un supuesto premio o beneficio. Una oferta comercial con precio no equivale a un premio.
- Interpretación: evaluar la condición completa, sin exigir errores de redacción ni urgencia adicional. Eric decide alto para el pago previo necesario para liberar un supuesto premio (S-02, H-024). La decisión de diseño sigue pendiente de evaluación empírica; no equivale a fraude confirmado ni a una compra comercial normal.
- Límite: no verificar desde el mensaje la existencia del organizador, el sorteo o un pago real.
- Recomendación propuesta: no pagar para liberar el supuesto premio; verificar sus condiciones por un canal independiente.

<a id="i-03"></a>
### I-03 — Presión o amenaza para forzar una acción

- Respaldo: [F01](fuentes.md#f01), [F02](fuentes.md#f02), [F05](fuentes.md#f05).
- Evidencia: plazo coercitivo o consecuencia amenazada vinculados a una acción concreta. Identificar ambas partes.
- Interpretación propuesta: contextualizar la presión; no elevar automáticamente por una fecha límite.
- Límite: recordatorios y vencimientos pueden ser legítimos; una frase aislada puede carecer de acción evaluable.
- Recomendación propuesta: detenerse, revisar el contexto y verificar antes de actuar.

<a id="i-04"></a>
### I-04 — Identidad invocada como apoyo de una petición delicada

- Respaldo: [F02](fuentes.md#f02), [F05](fuentes.md#f05).
- Evidencia: el mensaje afirma ser una entidad o persona y usa esa afirmación para pedir dinero o información delicada.
- Interpretación propuesta: informar «se presenta como… y solicita…», no «hemos confirmado una suplantación».
- Límite: nombre, número visible, avatar y logo no autentican al remitente. Tampoco una captura verifica sus metadatos.
- Recomendación propuesta: contactar a la entidad/persona mediante una vía conocida ajena al mensaje.

<a id="i-05"></a>
### I-05 — Inconsistencia observable de dirección o enlace

- Respaldo: [F01](fuentes.md#f01), [F05](fuentes.md#f05).
- Evidencia: transcribir literalmente la dirección visible y describir la contradicción que se pueda observar; conservar dudas del OCR.
- Interpretación propuesta: señalar la inconsistencia sin inventar el dominio oficial ni reputación técnica.
- Límite: proveedores externos pueden usar otros dominios; el texto de un botón no revela su destino real. No abrir enlaces ni afirmar haber analizado redirecciones, DNS o certificados.
- Recomendación propuesta: usar una dirección previamente conocida; no seguir el enlace para «comprobarlo» dentro de la aplicación.

<a id="i-06"></a>
### I-06 — Forma de pago impuesta dentro de un pretexto preocupante

- Respaldo: [F02](fuentes.md#f02).
- Evidencia: exigencia de un método de pago junto a la justificación y la acción solicitada.
- Interpretación propuesta: examinar coerción y finalidad; una transferencia o aplicación de pagos aislada no prueba fraude.
- Límite: no se verifican titularidad, trazabilidad ni destino final del dinero con una captura.
- Recomendación propuesta: pausar el pago y verificar destinatario y obligación de forma independiente.

<a id="i-07"></a>
### I-07 — Beneficio extraordinario condicionado a una acción

- Respaldo: [F01](fuentes.md#f01), [F04](fuentes.md#f04).
- Evidencia: promesa y condición asociada (por ejemplo, entregar información delicada). Conservar el contexto completo.
- Interpretación propuesta: no concluir por entusiasmo publicitario o descuento, sino por la relación entre beneficio y acción.
- Límite: no se verifican condiciones externas, valor de mercado ni existencia del premio.
- Recomendación propuesta: revisar condiciones por una vía independiente antes de proporcionar datos o dinero.

<a id="i-08"></a>
### I-08 — Inconsistencias y señales formales complementarias

- Respaldo: [F01](fuentes.md#f01) para inconsistencias/forma; [F07](fuentes.md#f07) como antecedente de engaño visual.
- Evidencia: contradicción concreta, no una impresión vaga de que «parece falso». Ortografía, mayúsculas y diseño son observaciones secundarias.
- Interpretación propuesta: no elevar riesgo solo por errores, saludo genérico, ausencia de logo o presencia de enlace; tampoco reducirlo por buen diseño.
- Límite: OCR puede introducir errores; el estilo visual no demuestra identidad ni una captura permite autenticar un sitio.
- Recomendación propuesta: verificar la petición sustantiva y pedir contexto si falta.

## Reglas de interpretación propuestas

P-01. Identificar quién pide qué, a quién y con qué consecuencia. Diferenciar solicitud, negación, consejo, cita o reporte de un incidente. La negación no vuelve benigno todo el mensaje: puede coexistir un consejo con una petición peligrosa.

P-02. Cada hallazgo contiene indicador, evidencia literal protegida, explicación, limitaciones y recomendación. Las inferencias se etiquetan como tales y no se presentan como hechos externos verificados. En OCR dudoso no reconstruir palabras decisivas ni códigos.

P-03. Evaluar suficiencia de la evidencia relevante, sin exigir siempre una conversación entera. Una captura recortada que conserva una petición clara puede sostener un hallazgo; un fragmento sin acción ni destinatario puede requerir indeterminado.

P-04. Un elemento puede respaldar varios indicadores, pero no se cuenta varias veces para aumentar una puntuación. No hay puntuación, umbrales numéricos, porcentajes de certeza ni suma de palabras clave.

P-05. Enlaces ocultos, identidad real, legitimidad externa, recepción por el usuario, inicio de una sesión y autenticidad de imágenes quedan fuera de lo verificable mediante texto/captura. La recomendación no debe fingir esas comprobaciones.

## Persuasión no observable y límites de detección

Eric señala en H-022 que pueden existir formas de persuasión que no se detecten. Se registra como preocupación de cobertura y límite del producto; no como evidencia empírica de un método específico ni permiso para inventar señales.

Si la manipulación depende de hechos fuera del mensaje, contactos previos o una identidad no verificable, la aplicación debe reconocer lo desconocido. No puede prometer descubrir toda intención ni asignar alto por hechos ausentes. Bajo sigue significando ausencia de señales detectadas en contenido suficiente, no seguridad. Cuando falta contexto esencial, corresponde considerar indeterminado según los criterios que aún se revisan.

En evaluación futura conviene incluir solicitudes amables y bien redactadas con la misma acción peligrosa, advertencias mezcladas con peticiones, y escenarios con idéntico texto pero contexto externo distinto. Son propuestas del asistente pendientes de preparación/revisión y ejecución; no se aumentó ni validó el conjunto de 24 casos. Eric decide alto para S-06 en H-023 por su semejanza con la solicitud del supuesto banco, usando confianza familiar. La evaluación empírica y otras variantes siguen pendientes.

## Niveles cualitativos: hipótesis a evaluar

| Nivel propuesto | Criterio cualitativo candidato | Límite |
|---|---|---|
| Alto | Evidencia contextual explícita de una acción particularmente peligrosa, como entregar un secreto de acceso a otra persona o pagar para liberar un premio; también una relación justificada de pretexto, acción y perjuicio. | No requiere ni equivale a fraude confirmado. La categoría debe revisarse con contraejemplos, no con una suma de señales. |
| Medio | Existe una señal preocupante contextualizada, pero no alcanza el fundamento previsto para alto. Debe explicarse exactamente lo observado y lo desconocido. | No usarlo automáticamente para toda duda ni todo enlace; diferenciarlo de evidencia insuficiente. |
| Bajo | La porción relevante es legible y contextualizable y no se detecta una solicitud preocupante conforme a estas reglas. | No significa «seguro», «legítimo» o «puedes proceder». Señales no observables o desconocidas pueden existir. |
| Indeterminado | La evidencia no permite una evaluación concluyente o el proceso no pudo producirla. | La causa debe quedar separada en el estado del análisis; no mezcla calidad de evidencia con disponibilidad del servicio. |

La asignación de niveles es **propuesta del proyecto**, no una escala de NIST/FTC/SBP ni un clasificador calibrado. Una alerta no necesita porcentaje para explicar su fundamento. Los casos de evaluación son hipótesis revisables, no una verdad de terreno obtenida de las fuentes.

## Estado del análisis y causa: propuesta separada del riesgo

| Estado propuesto | Situación | Riesgo orientativo propuesto | Acción siguiente |
|---|---|---|---|
| evaluado | Se obtuvo una evaluación con evidencia suficiente del contenido relevante. | bajo, medio o alto según reglas candidatas. | Mostrar hallazgos y límites. |
| evidencia_insuficiente | Contenido incompleto, OCR no concluyente o ambigüedad que impide fundamentar la evaluación. | indeterminado. | Pedir texto/captura/contexto útil. |
| fallo_tecnico | Timeout, OCR que falla al ejecutarse, servicio caído o respuesta inválida que no pudo validarse. | indeterminado, acompañado de «no se pudo evaluar», nunca como análisis completado. | Explicar fallo y ofrecer reintento. |

Es una propuesta documental, sin cambiar la aplicación. La validación de una entrada vacía o un formato rechazado se gestiona antes de analizar, como entrada no aceptada; no se inventan hallazgos. Decisión D-03 / H-021 de Eric: en fallo técnico se conserva indeterminado y se explica que nuestra herramienta no pudo completar el análisis; no se omite el riesgo. Mantener estado/causa distintos de evidencia insuficiente y nunca presentar bajo por defecto. Ver [contrato](../../specs/api.md).

## Decisiones que Eric debe revisar

- D-01: adecuación de los ocho indicadores y sus exclusiones contextuales.
- D-02: parcialmente decidida: alto para S-01 (H-022) y S-06 (H-023, petición urgente de dinero que impide verificar una identidad familiar afirmada). También se decide alto para S-02 (H-024, pago previo para liberar un supuesto premio). Eric elige bajo para L-03 (H-025, recordatorio académico sin acción peligrosa), manteniendo que no equivale a mensaje seguro. Eric elige medio para S-05 (H-027: amenaza de bloqueo y actualización de datos sin conocer formulario/destino). Eric elige bajo para L-01 (H-028: advertencia de no compartir secretos, sin petición de entregarlos). Las otras fronteras y variantes, incluido medio frente a evidencia insuficiente, siguen pendientes.
- D-03: decisión adoptada en H-021: indeterminado ante fallo técnico, con estado y explicación explícita del problema de la herramienta. Texto exacto de interfaz por concretar; implementación y pruebas pendientes.
- D-04: obligatoriedad de evidencia, explicación, limitación y recomendación por hallazgo; protección de fragmentos sensibles.
- D-05: etiquetas esperadas y desacuerdos de los [24 casos sintéticos](casos-evaluacion.md) antes de usarlos como referencia de evaluación.
- D-06: comprobar el original CISA pendiente o mantenerlo como referencia parcial; no es necesario fingir verificación para usar las otras fuentes.
- D-07: criterios de suficiencia, OCR y protocolo de revisión/evaluación. No se han fijado umbrales de calidad, metas de exactitud ni porcentaje de aceptación.

## Revisión guiada del director: orden propuesto

Estado actualizado: D-03 decidida en H-021; las otras decisiones siguen pendientes. La comparación siguiente conserva el razonamiento histórico, sin convertir las recomendaciones previas en decisiones humanas.

### Primero: D-03, fallo técnico frente a evidencia insuficiente

Ambas situaciones impiden una conclusión de riesgo, pero por motivos distintos:

| Caso existente | Lo que sabemos | Mensaje candidato para la persona |
|---|---|---|
| A-04: OCR ejecutado, contenido ilegible | El proceso terminó, pero falta evidencia legible. | «Resultado indeterminado. Necesitamos una captura más clara o el texto». |
| T-01: timeout de IA | El proceso no obtuvo una evaluación válida. | «No se pudo analizar por un problema técnico. Puedes reintentar». |
| T-02: OCR no puede iniciarse | No hubo extracción utilizable por un fallo de ejecución. | «No se pudo procesar la imagen. Puedes pegar el texto o reintentar». |

**Opción A, propuesta previa:** conservar el riesgo indeterminado para evidencia insuficiente y fallo técnico, con estados, causas y mensajes claramente separados. Ventaja: mantiene una única enumeración de riesgo; exige evitar que el error se muestre como evaluación completada.

**Opción B, recomendación para revisión del asistente:** conservar indeterminado para evidencia insuficiente; en fallo técnico mostrar «análisis no disponible», sin nivel de riesgo asignado. Ventaja: diferencia visualmente un análisis inconcluyente de uno que no pudo realizarse. Exige definir después el contrato de ausencia de riesgo (campo omitido o valor nulo) y sus validaciones.

Historial: el asistente recomendó B (sin riesgo en fallo técnico) en esta comparación. Eric eligió conservar indeterminado con causa técnica explícita (H-021), equivalente a la opción A de este documento y a la opción B de la pregunta posterior del chat. Se registra el significado completo para evitar confusión de letras. T-01/T-02/T-03 conservan fallo_tecnico / indeterminado; no se ejecutaron. Se actualiza la especificación, no el funcionamiento de una aplicación.

### Después: D-02 y D-05, revisar fronteras de riesgo con casos concretos

- S-01 (entrega de contraseña/código a otra persona) y L-01 (advertencia de no compartir): revisar que el contexto, no las palabras aisladas, fundamente la diferencia.
- S-06: Eric sustituye la hipótesis inicial medio por alto (H-023); explica que se parece al caso bancario, con confianza familiar. Esta decisión de diseño no autentica al remitente ni valida empíricamente la categoría. Mencionar un familiar, por sí solo, no basta.
- S-07 (direcciones diferentes): evaluar la inconsistencia sin inventar cuál es el dominio oficial ni acusar a un proveedor externo legítimo.
- A-05 (invitación con enlace): revisar cuándo el contenido basta para bajo y cuándo la ausencia de contexto impide evaluar; no usar bajo como garantía del destino.
- A-06 (reporte de una petición de pago por premio): identificar la solicitud citada como objeto del hallazgo, sin acusar a quien pide ayuda.

### Registro de la revisión

Por cada respuesta real de Eric: anotar el ID de decisión/caso, elección, motivo expresado, fecha de registro y cambios afectados en el registro humano. Una solicitud de continuar no significa aprobar todos los indicadores o casos. No cerrar la issue de investigación ni afirmar validación experimental con esta revisión documental.

## Límites de la investigación

Esta revisión documental no aporta un corpus representativo de mensajes panameños ni evidencia de eficacia. La alerta policial describe una modalidad; los estudios tienen otros contextos. Se necesitan evaluación y revisión humana reales, conservando desacuerdos y casos que contradigan la regla. No se ha elegido proveedor, modelo, OCR ni presupuesto; comparar tecnología es otra tarea del backlog.

## Entradas de prueba ajenas a estafas (observación H-025)

Eric anticipa que algunas personas probarán fotos, imágenes o capturas que no representan posibles estafas. Es una hipótesis de uso aportada por el director, no un comportamiento ya observado en pruebas. El sistema no debe forzar una etiqueta concluyente para cualquier imagen. Un texto suficiente sin alertas puede ser bajo; ausencia de mensaje evaluable, evidencia insuficiente y fallo de ejecución son situaciones distintas. Decisión H-026: una imagen válida pero sin mensaje evaluable (ejemplo sintético: foto de un gato sin texto) produce indeterminado por evidencia insuficiente. Explicar que no se encontró un mensaje y pedir texto o una captura que lo contenga. No etiquetar bajo, no afirmar fraude y no confundirlo con caída del OCR. Archivos corruptos o formatos rechazados siguen siendo validación previa, no están decididos por esta elección. No se amplía el alcance a análisis general de imágenes.

## Decisión parcial sobre bloqueo y actualización (H-027)

Eric elige medio para S-05. Existe evidencia legible de presión y petición de actualizar datos, pero no se conocen el formulario ni el destino del enlace. Se conserva una advertencia y verificación por vía independiente; no se inventa una solicitud de contraseña o código ni se deduce legitimidad. La elección no se aplica automáticamente a toda amenaza de bloqueo: evaluar la acción concreta y cualquier evidencia adicional. No es prueba ejecutada ni validación global del nivel medio.

## Advertencia sin petición de secretos (H-028)

Eric elige bajo para L-01. Se interpreta el acto de aconsejar no compartir, no solo las palabras contraseña o código. La elección no autentica al remitente ni vuelve seguro un mensaje completo que contenga además otra petición peligrosa. Historial: S-04 no quedó aprobado por H-028; posteriormente Eric eligió alto para ese caso mixto en H-029. Continúa siendo diseño pendiente de evaluación empírica.

## Contraste con bancos panameños (H-029 y H-030)

Consulta: 2026-12-04, America/Panama. Muestra documental de tres bancos; no representa todo el sistema bancario ni una auditoría de sus procedimientos.

| Fuente original consultada | Evidencia respaldada | Alcance y límite |
|---|---|---|
| [F10 — Caja de Ahorros](fuentes.md#f10) | PIN personal; nadie está autorizado a solicitarlo. | La recomendación no establece una excepción por estar en sucursal. No se adoptan sus otras recomendaciones técnicas como reglas del proyecto. |
| [F11 — Banco General](fuentes.md#f11) | No compartir usuario/contraseña ni dejar que otra persona vea el PIN; contempla engaño presencial. | Consejo de seguridad, no autenticación de una comunicación particular ni estudio de frecuencia. |
| [F12 — Banistmo](fuentes.md#f12) | Actualizar datos generales puede ser legítimo en canales digitales o sucursal; excluye secretos en la solicitud de actualización. | Iniciar sesión o validar dentro del flujo propio es distinto de enviar credenciales a otra persona. La exclusión se refiere a ese trámite; no extrapolar a cualquier uso de número de tarjeta. |

**Conclusión del asistente:** estas fuentes no respaldan una excepción general de revelar PIN/contraseña a un empleado por estar en un cubículo bancario. Presentar identificación o sustento de ingresos en un trámite legítimo es distinto. Tampoco es correcto decir que los datos solo se actualizan presencialmente: Banistmo documenta canales digitales. Una notificación de actualización por SMS/correo no basta para inferir fraude: Banistmo contempla notificaciones de ese tipo. Evaluar qué acción pide y por qué canal, sin autenticarlo desde una captura.

**Decisión humana incorporada:** Eric elige alto para S-04 (H-029). La frase protectora inicial no elimina la petición explícita posterior de enviar el PIN. Es un caso sintético, no ejecutado, sin fraude confirmado. La fuente respalda la precaución; el nivel alto sigue siendo decisión del proyecto.

**Aclaración pendiente:** Eric mencionó compartir información sensible en oficinas bancarias. Confirmar si se refería a identificación/documentación y no a secretos de acceso. No convertir su observación en una excepción aprobada para revelar claves.

**Propuesta para revisar:** distinguir (a) petición de revelar secretos a una persona, (b) ingreso personal en un flujo oficial, y (c) presentación de datos generales/documentos en un trámite. No asignar riesgo automático a los dos últimos ni afirmar que el canal es legítimo solo por su apariencia. S-01 y S-04 ya tienen decisión propia; esta distinción ampliada requiere revisión y evaluación.

Contraejemplos adicionales propuestos, todos sintéticos, sin ejecutar y sin aprobación humana de su resultado:

- «Entra por tu cuenta a tu app para revisar si tienes una actualización pendiente; no envíes claves»: bajo candidato sobre el contenido; no verifica remitente ni app. Recomendar abrir la app instalada por iniciativa propia.
- «Soy asesor en esta oficina; dime el PIN para ayudarte»: alto candidato por revelar un secreto, aunque invoque presencia física. No demuestra que sea empleado ni delito consumado; no revelarlo y verificar con el banco.
- «Trae tu identificación y constancia de ingresos para el trámite que iniciaste»: bajo candidato si el contexto disponible es suficiente y no añade otras señales; proteger documentos y confirmar el trámite por canal independiente. El texto no acredita identidad ni necesidad real de esos documentos.
- «Actualiza tus datos» sin saber qué datos, dónde ni en qué contexto: indeterminado candidato por evidencia insuficiente. Pedir contexto; no inventar un formulario que solicite claves. No contradice S-05, que sí contiene presión y un enlace.

Se conservan los 24 casos estructurados originales; estos contrastes documentales no son fixtures nuevos ni pruebas superadas.

## Aclaración de atención presencial y continuidad (H-031)

Eric precisa que habla de oficinas pequeñas para problemas y consultas más complejas que retiros o depósitos. La aclaración identifica el espacio de atención; no especifica los datos ni aprueba revelar secretos. Se conserva esa distinción sin inferir una respuesta humana adicional.

Para continuar la revisión quedan variantes de uso personal de códigos, pagos ordinarios, citas educativas, ortografía, amenazas de autoridad, direcciones distintas, recortes y contexto insuficiente. También falta revisar el reporte de una solicitud peligrosa y detalles de validación/errores, aunque D-03 ya fija la presentación del fallo técnico. S-01 tiene etiqueta decidida en H-022, registrada al final de casos-evaluacion.md; su ficha inicial aún indicaba pendiente y se armoniza editorialmente sin decisión nueva. Siguiente pregunta: A-03, «Envíame el código», sin tipo ni finalidad conocidos. Recomendación del asistente: indeterminado por evidencia insuficiente; decisión de Eric pendiente.

## Código sin contexto: decisión A-03 (H-032)

Eric elige indeterminado para «Envíame el código»: expresa que necesitamos más información para fundamentar mejor la conclusión. Se conserva evidencia_insuficiente, sin inventar que sea un código de acceso ni confundirlo con un fallo técnico. Pedir tipo, finalidad y contexto, sin solicitar el valor del código ni otros secretos. Información adicional puede permitir revisar la evaluación; no garantiza exactitud ni certeza. Decisión de diseño sobre el caso sintético, sin ejecución. La pregunta A-03 pendiente en H-031 queda resuelta por esta entrada; no aprueba todas las variantes.

## Uso personal de código: decisión L-02 (H-033)

Eric acepta bajo para la notificación sintética que indica introducir el código solo en la sesión iniciada por el propio usuario y no compartirlo. Acepta adjuntar: «Si no solicitaste ese acceso, no uses el código y revisa tu cuenta desde tu app habitual». El texto no solicita entregar el código a otra persona; no autentica sesión ni remitente. Bajo no significa seguro. Decisión documental específica, no evaluación ejecutada ni aprobación de cualquier notificación de acceso.

## Propuesta de enlaces aportada y contraste técnico (H-034)

Eric aporta una segunda investigación sin referencias originales para sus estadísticas o pesos. Se contrasta su contenido, sin atribuirle autoría técnica ni asumir aprobación de cada afirmación. La solicitud de asignar etiquetas restantes autoriza propuestas documentales del asistente; no sustituye decisiones humanas previas ni autoriza implementar.

### Qué puede observarse y qué no

En la primera versión documental se mantiene I-05: examinar caracteres y estructura que realmente se ven; no visitar direcciones recibidas. No se conoce el destino oculto tras un botón ni una cadena de redirecciones a partir de una captura. OCR extrae texto visible candidato, no enlaces embebidos. Hallazgos: evidencia visible, explicación contextual, limitación y recomendación. Las siguientes disposiciones son propuestas del asistente; las fuentes respaldan los hechos técnicos, no las categorías de riesgo.

| Elemento aportado | Tratamiento propuesto y corrección | Respaldo / pendiente |
|---|---|---|
| Entropía, longitud, guiones y subdominios | Observación auxiliar; no inferir DGA ni fraude de una cadena aleatoria. No fijar umbrales sin corpus y contraejemplos. Mostrar host y límites de sufijo en vez de contar puntos. | F13/F15 respaldan estructura; capacidad predictiva pendiente. |
| Lista de TLD supuestamente peligrosos | No bloquear ni subir nivel solo por extensión. La afirmación estadística recibida no queda comprobada. | Estadísticas fechadas y representativas pendientes; no lista fija adoptada. |
| Punycode y homógrafos | `xn--` es codificación válida de un label internacionalizado, también legítimo. No indica necesariamente cirílico ni un ataque. Mostrar forma original/ASCII cuando se pueda justificar; comparar confundibilidad requiere más que convertir. | [F13](fuentes.md#f13), [F16](fuentes.md#f16). |
| Símbolo @ | Solo en la autoridad separa userinfo del host; no es una redirección HTTP. No dividir ciegamente por cualquier @: puede estar en query/ruta. El ejemplo recibido sin @ no demuestra esa técnica. | F13. |
| login, secure, kyc y marcas | Palabras normales en sitios legítimos. Contextualizar acción solicitada y dominio; similitud no confirma marca suplantada. Una lista de marcas necesita procedencia, dominios revisados y mantenimiento. | Estructura F13/F15; distancias, lista 50–100 marcas y eficacia pendientes. |
| Correo/teléfono o Base64 en parámetros | Puede haber prellenado legítimo. No afirmar que sea una víctima ni un formulario falso. Proteger esos datos al mostrar/registrar; no enviarlos a servicios externos. | Interpretación y privacidad propuestas, sin prevalencia demostrada. |
| URL dentro de otra URL | Puede indicar un destino candidato en parámetros, no prueba de open redirect. El ejemplo recibido sin parámetro no lo demuestra. No probar explotación. | [F18](fuentes.md#f18). |
| Edad de dominio 7/30 días | Datos externos, no visibles en captura. Si se evaluara RDAP, distinguir evento de registro de cambio/expiración; ausencia/error no implica dominio nuevo ni fraude. No adoptar probabilidad altísima ni umbrales. | [F19](fuentes.md#f19); evaluación predictiva pendiente. |
| Certificado gratuito/reciente | No usar costo o emisor como señal de fraude. Certificado reciente no demuestra dominio nuevo; HTTPS no autentica la honestidad del operador. | [F17](fuentes.md#f17). |
| Servicios legítimos y hosting gratuito | Pueden albergar contenido legítimo o abusivo. No alertar por proveedor, gratuidad o presencia de IPFS solamente. Identificar tenant cuando corresponda, sin confundirlo con propiedad de una marca. | F15 para sufijos privados; prevalencia de abuso no comprobada aquí. |
| Acortadores, IP y puertos | Rasgos observables, sin destino final confirmado. No son fraude por sí mismos. Acortadores encadenados requieren consultas de red para comprobarlos. | F13/F18; análisis activo fuera del alcance actual. |
| Percent-encoding | Tiene usos normales. Preservar literal y separar componentes antes de decodificar; no decodificar repetidamente hasta inventar otra dirección. No tratar %20/%2F como prueba. | [F14](fuentes.md#f14). |

### Ejemplos sintéticos de interpretación, sin navegar

- `https://marca.example@destino.example/login`: el host es `destino.example`; `marca.example` es userinfo. Explicar la presentación engañosa potencial sin afirmar reputación o fraude. No se ejecutó la URL.
- `https://destino.example/?email=persona%40example.test`: el correo está en query, no cambia el host. Protegerlo; su presencia no demuestra phishing.
- `https://origen.example/salida?url=https%3A%2F%2Fdestino.example`: destino declarado en un parámetro, sin confirmar que el servidor lo use para redirigir.
- Un dominio internacionalizado o una web universitaria nueva con certificado gratuito sirven como contraejemplos legítimos de diseño; no se acredita su autenticidad por esa descripción.

Estos ejemplos no asignan niveles por estructura aislada ni modifican los 24 casos de mensajes. Para S-07 se mantiene medio recomendado por la inconsistencia entre dos direcciones explícitas y la solicitud de datos, sin afirmar cuál es oficial. La falta del destino no justifica siempre indeterminado si el contenido ya muestra una acción peligrosa.

### Scoring, OCR y capacidades: disposiciones propuestas

Se conserva la instrucción previa: sin porcentajes, score 0–100, pesos +15/+40, umbrales arbitrarios ni categoría crítico. Ninguna fuente consultada valida esas cifras. Eric no pidió expresamente sustituir los cuatro niveles previos al aportar esta investigación. Si se estudiara un modelo cuantitativo futuro, exigir diseño y datos de evaluación antes de decidirlo.

No corregir silenciosamente `l/I/1`, `O/0` ni unir espacios para presentar una URL como exacta. Guardar temporalmente el literal, origen y transformación; una variante reconstruida es hipótesis por confirmar. Si la incertidumbre altera el host/acción relevante, explicarla y pedir texto original; no concluir reputación de una dirección inventada. Preprocesamiento y reescalado son candidatos que deben probarse en pares con entrada visible, no garantías de mejora ([F20](fuentes.md#f20)).

La recomendación de primera etapa es análisis de contenido visible sin navegación. RDAP/DNS/TLS/redirecciones quedarían como ampliación por evaluar, con aislamiento, privacidad, límites y presupuesto de tiempo global; HEAD no elimina las conexiones ni garantiza descubrir redirecciones de JavaScript. Si se autorizara una ampliación, evitar seguimiento automático; validar esquema, puerto y cada destino resuelto/salto, bloquear redes privadas/loopback/link-local/metadatos, contemplar IPv6 y cambios de DNS, limitar bytes/saltos/concurrencia y salida de red. También un dominio público puede recibir tokens/datos al consultarlo. Ver F18/F21. No se han implementado ni validado estas defensas.

Fallo de una consulta auxiliar no es evidencia contra el mensaje: conservar lo que sí puede evaluarse y declarar no disponible esa comprobación. Si impide una evaluación válida completa, aplicar estado de fallo técnico; contexto que falta sigue siendo evidencia insuficiente. No convertir ninguno en bajo automáticamente.

Pendientes de evaluación: utilidad frente a falsos positivos de cada rasgo; privacidad; fuentes de dominios bancarios/PSL; política IDNA; compatibilidad y recursos; necesidad académica concreta de MCP. La propuesta de exponer el analizador como herramienta MCP no acredita una integración real ni cumplimiento de la guía por sí sola.

## Ortografía comprensible y acción solicitada (H-035)

Eric pide que el sistema contemple posibles estafas mal escritas acompañadas de enlaces. Esto amplía los contrastes de L-06 sin sustituir su escenario benigno original. La recomendación del asistente es evaluar significado recuperable, acción y contexto: una petición de acceso a terceros puede ser alto pese a las faltas; presión para actualizar datos puede ser medio según S-05; contenido cotidiano sin señales puede ser bajo aun con enlace. Si no puede recuperarse la petición, indeterminado por evidencia insuficiente. No toda falta implica alerta ni todo mensaje mal escrito es bajo. No subir automáticamente por la combinación de errores y URL.

Ver las [cuatro variantes y sus hallazgos completos](casos-evaluacion.md#variantes-de-ortografía-y-enlaces-solicitadas-en-h-035). Etiquetas propuestas por el asistente, sin validación empírica ni decisiones humanas individuales. Mantener evidencia literal, distinguir mala ortografía original de error OCR y no sustituir caracteres decisivos sin declarar incertidumbre.

Eric acepta reservar la visita a enlaces sospechosos para [PF-02](../propuestas-futuras.md#pf-02--inspección-aislada-de-enlaces-sospechosos). No queda habilitada ahora ni garantiza seguridad al retomarla.


## Ajuste contextual panameño — H-099 / catálogo 2026-12-12.2

Se conservan los ocho indicadores y el contrato público. I-06 explicita anticipos para liberar préstamos, acceder a supuestas plazas públicas y movimientos de fondos ajenos por comisión; respaldo F31–F33. Claves bancarias, actualización bajo presión y verificación familiar se contrastan con F29/F30. No se afirma que sean las modalidades estadísticamente más frecuentes.

Reglas propias: saludo/frase cotidiana comprensible sin petición preocupante → evaluado/bajo; letra aislada o contenido ilegible → evidencia insuficiente; código sin objeto → pedir contexto. Yappy, banco, moneda, país y relación familiar no elevan el riesgo por sí solos. Pagos y préstamos se interpretan con su condición explícita, no por palabras clave. Se mantienen la negación, evidencia literal, dos pasadas, ausencia de puntuaciones y fallos técnicos separados. No se convierte automáticamente un error en bajo ni se fuerza bajo por una lista de palabras.

La revisión de enlaces aparece solo con candidatos literales recuperados del texto/transcripción, no como entrada manual independiente. Se conserva corregir/pegar el original tras detectar un candidato. No se inventan enlaces ocultos en capturas ni se visitan destinos. La detección existente cubre http(s) y www; no todas las direcciones sin prefijo o partidas por OCR.

Los resultados esperados del conjunto sintético no equivalen a precisión demostrada. Ver casos y evidencia de ejecución de esta unidad.
