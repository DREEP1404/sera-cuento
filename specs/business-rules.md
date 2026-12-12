# Reglas de análisis vigentes

Estado del código al 10 de diciembre de 2026. Catálogo ejecutable: [criteria.py](../sera_cuento/criteria.py), versión 2026-12-04.1. [Antecedentes](../docs/historial/specs-2026-12-10/business-rules.md).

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
- Entradas inválidas no reciben nivel; fallos técnicos nunca se presentan como bajo. No se visitan enlaces ni se calculan reputación, certificados, WHOIS, puntuaciones o porcentajes de fraude.

## Evaluación y decisiones aún pendientes

La [muestra sintética del 6 de diciembre](../docs/evidencias/evaluacion-2026-12-06.json) conserva respuestas y fallos. Casos propuestos legítimos, sospechosos y ambiguos en [casos de evaluación](../docs/investigacion/casos-evaluacion.md): son expectativas de diseño, no fraudes confirmados.

Queda por evaluar con un conjunto representativo la selección contextual de indicadores/niveles, la negación y persuasión indirecta, y la fidelidad visual. No se añade esa evaluación ni se cambia el clasificador en H-063. Identidad real, destino oculto y autenticidad no son deducibles de una captura. Un texto acabado en `index.html`, un país o prefijo telefónico, una mala redacción o un certificado gratuito no prueban una estafa por sí mismos.

## Correspondencia de direcciones (H-088/H-089)

Son observaciones de estructura, no clasificación de fraude. El usuario confirma dirección y entidad. La transcripción visual nunca se trata como enlace original acreditado; no se completan truncamientos, caracteres ilegibles o destinos ocultos. Los candidatos preservan incluso puntuación adyacente: puede requerir corrección manual. Solo se detectan automáticamente prefijos HTTP/HTTPS/www; un dominio suelto puede pegarse manualmente.

Coincide significa host exacto o bajo el dominio documentado, sin comprobar identidad, integridad de un subdominio o legitimidad del mensaje. No coincide permite que sea proveedor externo u otro dominio legítimo. Sin referencia corresponde a «Otra/no se menciona», no a consulta remota fallida. No usar coincidencia para rebajar automáticamente el riesgo del mensaje.

Se muestran HTTP/HTTPS/@/IP/puerto/prefijo xn-- como hechos con límites; ninguno es una prueba aislada de fraude. Normalizar mayúsculas o un único punto DNS final no modifica la dirección original mostrada; el punto final genera una observación explícita. No se decodifican nombres Unicode hacia una referencia que podría ser distinta. Sin consultas de disponibilidad, no se afirma que una página fue retirada, cambió o es accesible.
