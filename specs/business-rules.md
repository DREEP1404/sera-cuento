# Reglas de análisis vigentes

Estado del código al 10 de diciembre de 2026. Catálogo ejecutable: [criteria.py](../sera_cuento/criteria.py), versión vigente 2026-12-12.2 (H-099). [Antecedentes](../docs/historial/specs-2026-12-10/business-rules.md).

## Indicadores respaldados y reglas propias

Las referencias F01–F15 se resuelven en [fuentes contrastadas](../docs/investigacion/fuentes.md). Respaldan patrones de precaución, no la eficacia del software ni probabilidades individuales. NIST Phish Scale describe dificultad de detección humana; no se utiliza como probabilidad de fraude.

| ID | Señal contextual del catálogo | Referencias del catálogo | Exclusión principal |
|---|---|---|---|
| I-01 | Solicitud de secretos a un tercero | F03, F04, F10, F11, F12 | No confundir «nunca compartas» con pedir una contraseña. |
| I-02 | Pago previo para liberar un premio | F02 | Una compra ordinaria no es un premio. |
| I-03 | Presión o amenaza y acción delicada | F01, F02, F05 | Un plazo cotidiano no basta. |
| I-04 | Identidad afirmada para sostener petición delicada | F02, F05 | Nombre o logo no prueban suplantación. |
| I-05 | Dirección que debe contrastarse con la petición | F01, F05, F13, F14, F15 | TLD, Punycode, guiones o enlace aislado no bastan. |
| I-06 | Método de pago impuesto con pretexto preocupante | F02 | Una transferencia ordinaria no prueba fraude. |
| I-07 | Beneficio extraordinario condicionado | F01, F04 | Un descuento o entusiasmo por sí solos no bastan. |
| I-08 | Contradicción contextual complementaria | F01, F07 | Mala ortografía o apariencia no elevan solas el nivel. |

El identificador I-05 conserva el nombre interno «Inconsistencia visible de dirección o enlace». Su texto público se neutralizó porque no se comprueba propiedad o reputación del dominio. Puede seguir habiendo selección indebida del indicador: el ajuste de redacción no resuelve por sí solo ese límite.

## Categorías propuestas por el proyecto

| Nivel | Interpretación esperada del diseño |
|---|---|
| Alto | Petición clara de secretos a otro, pago para liberar premio, o confianza familiar con pago urgente y bloqueo de verificación. |
| Medio | Presión para actualizar datos por enlace sin observar el formulario, o inconsistencia contextual que requiere contraste. |
| Bajo | Contenido suficiente sin petición preocupante identificada. No significa mensaje seguro. |
| Indeterminado | Falta contexto esencial o no se completó el análisis por fallo técnico; el estado distingue ambas causas. |

Estas etiquetas son decisiones del proyecto pendientes de validación amplia; no son una escala oficial, un cálculo numérico ni una probabilidad. Gemini selecciona nivel e indicadores siguiendo instrucciones: el backend no implementa una tabla exhaustiva determinista que garantice esas interpretaciones.

## Validaciones efectivamente implementadas

- Se admite como salida del modelo `evaluado` o `evidencia_insuficiente`. Esta última exige indeterminado y causa no vacía; indeterminado exige ese mismo estado.
- Medio/alto requieren hallazgos; bajo exige lista vacía. Máximo ocho hallazgos; evidencia literal no vacía contenida en el texto protegido. No se exige unicidad de indicador.
- Se rechazan campos extra, tipos incorrectos y patrones de porcentajes de certeza en la prosa generada. No se rechazan números legítimos citados como evidencia. Esto no es un detector exhaustivo de toda frase de certeza.
- Explicación global y textos de cada hallazgo están acotados a 1.600 caracteres por campo en la validación del motor. Causa no tiene ese mismo límite general.
- El backend publica explicación, límites y consejos controlados, con fuentes del catálogo. Las recomendaciones generales se deduplican.
- Entradas inválidas no reciben nivel; fallos técnicos nunca se presentan como bajo. El clasificador no visita enlaces ni calcula reputación, certificados, WHOIS, puntuaciones o porcentajes de fraude; la consulta opcional de reportes es un flujo separado H-090.

## Evaluación y decisiones aún pendientes

La [muestra sintética del 6 de diciembre](../docs/evidencias/evaluacion-2026-12-06.json) conserva respuestas y fallos. Casos propuestos legítimos, sospechosos y ambiguos en [casos de evaluación](../docs/investigacion/casos-evaluacion.md): son expectativas de diseño, no fraudes confirmados.

Queda por evaluar con un conjunto representativo la selección contextual de indicadores/niveles, la negación y persuasión indirecta, y la fidelidad visual. No se añade esa evaluación ni se cambia el clasificador en H-063. Identidad real, destino oculto y autenticidad no son deducibles de una captura. Un texto acabado en `index.html`, un país o prefijo telefónico, una mala redacción o un certificado gratuito no prueban una estafa por sí mismos.

## Consulta de reportes (H-090 sustituye H-088/H-089)

Se retira correspondencia de dominios. Una URL confirmada se consulta en Safe Browsing sin abrirla. Threats devueltos por el proveedor producen amenaza_reportada, con tipo y recomendación de no abrir ni entregar datos/pagar. Se usa lenguaje de posible amenaza, atribución y enlaces informativos requeridos por el proveedor.

Una respuesta válida sin coincidencias produce sin_reportes: no es enlace seguro ni autorización para entrar; verificar solicitudes sensibles por un canal conocido. No hay porcentajes o score ni cambia el riesgo del mensaje. Clave ausente, acceso denegado, cuota, red, respuesta inválida o caducada son no_disponible. No implican enlace inexistente/retirado ni ausencia de amenazas.

Confirmar permite enviar dirección completa a Google, incluidos posibles datos en parámetros; aviso desaconseja enlaces privados/de recuperación/con datos personales. No se envía captura o texto completo a Safe Browsing, ni se ocultan parámetros simulando que se consultó la URL original. Captura sigue requiriendo contraste/confirmación visual y original pegable; no reparar caracteres o destinos ocultos. No se visitan destinos ni redirecciones; contenido, disponibilidad e identidad no se verifican.


## H-099 — Reglas contextuales de cierre

Catálogo 2026-12-12.2. Se precisan I-06 y reglas regionales con F29–F33, sin nuevos indicadores/estados/porcentajes. Saludos y frases cotidianas completas sin petición delicada son bajo; letra aislada/texto no interpretable y petición esencialmente ambigua son indeterminado. Tokens bancarios a terceros, anticipos condicionantes y cuentas prestadas para fondos ajenos se valoran según evidencia explícita. No se fuerza resultado por marcas, país, longitud o lista de frases. Los fallos técnicos siguen separados, nunca bajo como respaldo.

La sección de consulta de enlaces se oculta completa si no hay candidatos http(s)/www o dominios ASCII con sufijo IANA extraídos. Reset/reintento elimina estado previo. Solo después de detectar puede corregirse/pegarse original y confirmarse el envío a Google, sin navegación.
