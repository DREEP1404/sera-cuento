> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Reglas de negocio y restricciones

| ID | Regla | Estado / origen |
|---|---|---|
| RN-01 | El resultado es orientativo; no certifica que un mensaje sea legítimo ni confirma por sí solo una estafa. | Restricción expresa de Eric. |
| RN-02 | Mostrar riesgo bajo, medio, alto o indeterminado. | Etiquetas indicadas; asignación pendiente. |
| RN-03 | Cada hallazgo debe incluir indicador, evidencia del mensaje, explicación, limitaciones y recomendación. | Instrucción explícita de Eric H-018; redacción técnica por revisar. |
| RN-04 | Distinguir evidencia insuficiente de fallo técnico mediante estado y causa explícitos; ambos impiden evaluación concluyente. | Instrucción H-018; decisión D-03 / H-021: riesgo indeterminado con explicación explícita del fallo técnico de la herramienta. |
| RN-05 | Fallos técnicos o respuesta inválida no deben transformarse en riesgo bajo. | Propuesta del asistente; casos de prueba pendientes. |
| RN-06 | No guardar mensajes ni capturas por defecto. Historial requiere decisión independiente. | Restricción de Eric. |
| RN-07 | No abrir enlaces del mensaje ni ejecutar sus instrucciones automáticamente. | Propuesta de seguridad; validar alcance técnico. |
| RN-08 | Priorizar opciones gratuitas, accesibilidad y baja carga en el dispositivo del ciudadano. | Decisión de Eric H-013/H-014. |
| RN-09 | Un costo debe documentarse como decisión: alternativas, motivo, importe, recurrencia y aprobación. | Solicitud de trazabilidad y propuesta operativa. |

## Restricciones de análisis indicadas por Eric (H-018)

| ID | Regla | Estado |
|---|---|---|
| RN-10 | NIST Phish Scale mide dificultad de detección humana; no usarla como probabilidad de fraude. | Instrucción humana y alcance corroborado documentalmente. |
| RN-11 | No asignar porcentajes de certeza, puntuaciones arbitrarias ni sumas de palabras clave. | Instrucción humana. |
| RN-12 | Interpretar negaciones, citas, advertencias y la acción realmente solicitada; una advertencia no equivale a pedir un secreto. | Instrucción humana; evaluar contraejemplos y mensajes mixtos. |
| RN-13 | No confirmar identidad del remitente, autenticidad de captura o destino de enlaces ocultos con solo texto/imagen. | Restricción indicada; no simular verificaciones técnicas externas. |
| RN-14 | Riesgo bajo no significa mensaje seguro ni permiso para actuar. | Instrucción humana. |
| RN-15 | Distinguir indicadores respaldados por fuente, reglas propias e hipótesis pendientes de evaluación. | Instrucción humana; fuentes y catálogo enlazados abajo. |

## Decisión parcial sobre secretos de acceso (H-022)

Para una solicitud explícita y contextualizada de entregar contraseña o código de acceso a otra persona, Eric elige alto en S-01. No se extiende a toda mención de códigos, consejos de no compartir, citas educativas o ingreso en una sesión propia. No implica confirmar fraude ni evaluar identidad. Se conserva la necesidad de evidencia y validación empírica.

Eric también pide contemplar persuasión que podría pasar inadvertida. Se mantiene como límite de cobertura: no prometer detección total ni convertir intenciones no observadas en hallazgos. Eric también decide alto para S-06 (H-023): confianza familiar afirmada, pago urgente e intento de impedir verificación. No se generaliza a cualquier mensaje familiar o transferencia. Eric decide igualmente alto para S-02 (H-024), pago exigido para liberar un supuesto premio; no se extiende a todo precio o pago comercial. Las demás fronteras continúan pendientes.

## Reglas de clasificación en evaluación documental

Hay un [catálogo inicial y propuesta cualitativa](../docs/investigacion/criterios.md), con [fuentes verificadas y límites de consulta](../docs/investigacion/fuentes.md) y [24 casos sintéticos propuestos](../docs/investigacion/casos-evaluacion.md). Sustituye el estado anterior de investigación aún no recibida, sin convertir los criterios en validados.

Los niveles son propuesta del proyecto; no hay pesos, puntuación, calibración ni eficacia medida. La falta de señales no equivale a legitimidad. D-03 fue decidida por Eric en H-021. Permanecen pendientes D-01, D-02 y D-04 a D-07 y la revisión de los resultados esperados; aprobar el tratamiento del fallo no acredita pruebas superadas. No se implementa el clasificador en esta etapa.

## Decisión parcial sobre ausencia de alertas (H-025)

Eric elige bajo para el recordatorio académico L-03, agradeciendo y manteniendo la distinción entre ausencia de alertas y mensaje seguro. Anticipa usuarios que prueben entradas no relacionadas con estafas. No implica asignar bajo automáticamente a cualquier imagen sin texto: Eric decide indeterminado para la imagen válida sin mensaje evaluable (H-026), con explicación y solicitud de una entrada apropiada. Es evidencia insuficiente, no fallo técnico ni una evaluación de seguridad de la imagen. Archivos inválidos y formatos rechazados se mantienen como validación previa.

## Decisión parcial sobre actualización urgente de datos (H-027)

Eric elige medio para S-05, con amenaza de bloqueo y petición de actualizar datos mediante un enlace cuyo destino y formulario no están disponibles. Mantener advertencia y límites; no inferir secretos solicitados ni confirmar identidad o legitimidad. La clasificación debe revisarse si la evidencia disponible cambia. No implica aprobar todas las reglas del nivel medio ni pruebas superadas.

## Decisión S-04 y contraste bancario panameño (H-029/H-030)

Eric decide alto para S-04: la advertencia inicial no anula pedir que se envíe el PIN. Caso sintético no ejecutado. Ver [evidencias bancarias y distinción pendiente](../docs/investigacion/criterios.md#contraste-con-bancos-panameños-h-029-y-h-030). No queda aprobada una excepción de revelar claves a otra persona por estar en sucursal; aclarar identificación/documentación frente a secretos. La investigación apoya precauciones, no valida nuestros niveles.

## Continuidad documental y enlaces (H-034)

A petición de Eric, el asistente completa [15 resultados esperados restantes](../docs/investigacion/casos-evaluacion.md#propuestas-completadas-por-el-asistente-a-petición-de-eric-h-034), distinguiéndolos de las decisiones humanas anteriores. Se mantienen bajo/medio/alto/indeterminado y la separación de causas; entrada vacía se rechaza sin evaluación. No se crean score, porcentajes, categoría crítico ni pesos arbitrarios a partir del material aportado.

El [contraste técnico de enlaces](../docs/investigacion/criterios.md#propuesta-de-enlaces-aportada-y-contraste-técnico-h-034) propone interpretación visible contextual, sin navegación y sin alertas automáticas por TLD, hosting, Punycode, certificado gratuito o edad de dominio. Red y heurísticas adicionales necesitan evaluación antes de ampliar alcance. Son disposiciones documentales del asistente, no funcionamiento implementado ni aprobación humana global.

## Escritura defectuosa y enlaces (H-035)

La mala ortografía no determina bajo ni alto. Evaluar el significado comprensible de la petición, incluso si contiene enlace. La pareja faltas+URL no es una regla automática de fraude. Ver [variantes de L-06](../docs/investigacion/casos-evaluacion.md#variantes-de-ortografía-y-enlaces-solicitadas-en-h-035): niveles recomendados por asistente y evaluación pendiente. No completar contenido ilegible; distinguirlo de fallo técnico. Visitar enlaces sospechosos queda registrado como PF-02 futura, sin ampliar la primera entrega.


## Privacidad: investigación panameña y propuesta de aviso (H-048)

Estado: investigación y redacción propuestas el 2026-12-05. No cambia el funcionamiento ni el texto de la pantalla. Fuentes canónicas: [F22–F26](../docs/investigacion/fuentes.md#f22). No se declara cumplimiento integral, certificación de ANTAI ni exención por tratarse de una demo local.

### Marco y aplicación propuesta

La Ley 81 de 26 de marzo de 2019 es la referencia principal y el Decreto Ejecutivo 285 de 28 de mayo de 2021 la reglamenta. La ley establece finalidad, proporcionalidad, seguridad, transparencia, confidencialidad y licitud (art. 2); define tratamiento y transferencia (art. 4), condiciones de licitud (art. 6), confidencialidad (art. 9) y derechos de acceso, rectificación, cancelación, oposición y portabilidad (art. 15). Protege personas naturales según su ámbito, no solo ciudadanos panameños. Las transferencias deben evaluarse conforme a arts. 5/33 y reglamentación; la Resolución de 2026 aporta un mecanismo, no una aprobación del proveedor seleccionado.

El Decreto permite aviso por capas (art. 16). Recomendación del asistente: explicación breve accesible desde el formulario, detalle en Privacidad y referencias legales al final. La información requerida (art. 14) incluye responsable/contacto, finalidad, base jurídica, destinatarios, transferencias internacionales, conservación y ejercicio de derechos. El consentimiento, cuando sea la base elegida, debe ser previo, informado, inequívoco y demostrable (arts. 17–18). Las medidas de seguridad y respuesta/documentación de incidentes requieren procedimiento (arts. 36–38), no solo una promesa visual.

### Comprobación técnica limitada al código actual

| Aspecto | Hecho observado y límite del aviso |
|---|---|
| Persistencia propia | No hay base de datos ni historial propio de mensajes/capturas/resultados en el flujo de análisis. No equivale a no recibir ni tratar datos. La recepción HTTP puede usar archivos temporales; no se afirma borrado forense ni ausencia absoluta de escritura a disco. |
| Imágenes | ocr.py normaliza y remite píxeles a Gemini antes del enmascaramiento textual. Eliminar metadatos no oculta nombres, caras, códigos o datos bancarios visibles. |
| Texto | engine.py intenta enmascarar ciertos datos antes del análisis/revisión. Es heurístico, no anonimización garantizada ni protección de todo el contenido de una imagen. |
| Proveedor | Textos, imágenes y respuestas se someten a las condiciones de Google. No existe verificación de residencia exclusiva en Panamá, retención cero ni garantía de que nadie los vea. |
| Acceso | La demo escucha localmente y no conecta cuentas de correo/mensajería ni visita enlaces. Eso no elimina el tratamiento por API externa. |

### Borrador corto para la pantalla, aún no incorporado

> Tu contenido se utiliza para analizar posibles señales de estafa. Esta demo no crea un historial propio de tus mensajes, capturas ni resultados. El análisis utiliza Gemini por internet; las imágenes se envían con el contenido que se vea en ellas. Para esta demo, utiliza ejemplos sintéticos y evita datos personales o confidenciales. El proveedor aplica sus propias condiciones de tratamiento y conservación.
>
> Marco legal de referencia en Panamá: Ley 81 de 26 de marzo de 2019 sobre Protección de Datos Personales y Decreto Ejecutivo 285 de 28 de mayo de 2021. Estamos evaluando su aplicación al proyecto.

Este borrador es un resumen provisional, no sustituye los campos informativos pendientes. Debe enlazar normas y condiciones del proveedor. No escribir «no recopilamos ningún dato», «100 % seguro», «nadie ve tus capturas» ni «cumplimos plenamente la Ley 81» sin sustento verificable. Una referencia legal informa; no acredita aprobación ni vuelve seguro el envío.

### Decisiones y trabajo pendientes

1. Eric debe definir quién será responsable del tratamiento y un contacto apropiado para solicitudes; no se atribuye esa responsabilidad a la UTP por el solo carácter académico del proyecto.
2. Verificar modalidad actual de Gemini y finalidad/condiciones contractuales. Mientras se use la modalidad gratuita, propuesta del asistente: demo con contenido sintético sin información personal/confidencial. No reenviar el correo/captura personal H-042. Pasar a pago requiere aprobación independiente y tampoco demuestra cumplimiento por sí mismo.
3. Si se plantea usar datos reales, evaluar licitud y evidencia del consentimiento cuando corresponda, tratamiento de datos de terceros que aparezcan en mensajes, transferencias, proveedor, conservación y atención de derechos. Una casilla del usuario que sube una captura no acredita autorización de todas las personas que aparecen en ella.
4. Definir público de la demo, especialmente menores, contrastándolo con ley y términos de Gemini; pendiente, sin introducir restricciones automáticas nuevas en esta investigación.
5. Completar inventario de datos/temporales/registros y procedimiento de incidentes antes de afirmar garantías más amplias. La ausencia de almacenamiento propio no elimina la atención de solicitudes según la orientación F26.

Propuestas del asistente pendientes de aceptación/evaluación; no son nuevas decisiones humanas ni asesoramiento que acredite conformidad legal integral. No se cambia motor, proveedor, facturación o pantalla en esta unidad de trabajo.


## Actualización de presentación y aviso — H-049

Eric pide advertir antes de compartir capturas y sustituir el formulario por carga/resultado en el mismo espacio; rechaza apilar el resultado debajo de la entrada por el desplazamiento innecesario. Se implementa Inicio explícito y acciones superiores para nuevo análisis/edición. No cambia la clasificación ni se promete que toda longitud de resultado quepa en cualquier pantalla.

La finalidad del análisis es buscar señales de estafa, pero eso no limita técnicamente al proveedor a ver solo ciertos píxeles: recibe la imagen visible completa. Aviso previo sin consentimiento ficticio ni afirmación de anonimización. Seleccionar imagen mantiene preview local; se envía al pulsar Analizar. Para demo se conservan ejemplos sintéticos sin información personal/confidencial. Avisar no resuelve por sí mismo las condiciones legales o contractuales del proveedor, ni acredita autorización de terceros.

Se incorpora a Privacidad el aviso de revisión y las referencias F22/F23/F25, explicando que su evaluación sigue en curso; esto actualiza parcialmente el borrador histórico H-048. Responsable/contacto, licitud, transferencias y modalidad de proveedor continúan pendientes. No se atribuye cumplimiento integral ni se cambia facturación.


## Reorganización de guía, funcionamiento y privacidad — H-050

La guía sigue la nueva referencia aportada con cinco situaciones educativas. Las capturas aportadas no autentican identidades ni confirman fraude; se omiten identificadores visibles y no se abren sus enlaces. La quinta situación que no tiene captura distinta aportada se ilustra con texto sintético rotulado. No se adoptan como reglas de clasificación afirmaciones del ZIP sobre prefijos extranjeros, TLD, buena apariencia o index.html.

Cómo funciona explica las vistas efectivas del producto usando recortes de la aplicación; la respuesta del resultado es simulada para ilustrar, sin presentarla como análisis real. La pantalla operativa del analizador conserva la sustitución entrada/carga/resultado de H-049.

Privacidad deja la cuadrícula de cards y el formato de documento extenso, usando explicación por capas con aviso importante siempre visible (F27/F28 como referencias de presentación). Se mantienen limitaciones de imágenes, texto, historial propio y proveedor, así como pendientes legales de H-048. No se afirma que el ZIP sea evidencia de esas promesas ni se copian garantías incompatibles con Gemini.


## Corrección y reducción de alcance — H-051–H-054

Sustituye la representación sintética del segundo ejemplo de la guía por screen.png, original aportado por Eric y copiado sin cambios de píxeles/cantidades. Cinco capturas: premio/garantía/inversión encontrados en internet y empleo/correo experiencias personales, según su reporte; no se atribuye verificación independiente a la aplicación. Los cuatro recortes anteriores conservan sus omisiones de identificadores.

Privacidad pasa a tres explicaciones: envío a Gemini, datos que retirar y ausencia de historial propio. Se quitan las referencias legales y Qué falta definir de la pantalla; investigación previa conservada como historia, sin generar tareas legales nuevas. Permanece el aviso de imagen completa, enmascaramiento parcial, temporales y condiciones del proveedor. Informar no garantiza anonimización ni retención cero. Cómo funciona, clasificador, API y dependencias permanecen intactos.

## Fundamentación pública — H-058

La aplicación no convierte explicaciones libres del proveedor en hechos sobre identidad, autenticidad o reputación de dominios. Devuelve las citas y una descripción controlada de la señal sugerida, con límites y consejo del catálogo. Para enlaces explica que su presencia no demuestra inconsistencia ni mala reputación; no se autentica ni visita el dominio. El costo de esta contención es una explicación menos personalizada. El modelo puede seguir seleccionando un indicador o nivel incorrecto: la evaluación registra esa limitación por separado de la corrección de redacción.
