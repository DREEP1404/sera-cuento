> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Contrato funcional de entrada y salida (borrador)

Este documento describe necesidades de intercambio, no una API implementada. No se han elegido rutas, librerías, serialización definitiva ni códigos HTTP específicos.

## Entrada propuesta

Elegir una de las dos modalidades: texto o imagen. Definir qué sucede si llegan ambas. Quedan pendientes longitud máxima, formatos de imagen, peso, resolución, codificación y tiempos de espera. La validación del backend será la autoridad aun si existe validación en navegador.

## Respuesta de orientación propuesta

| Campo conceptual | Necesidad |
|---|---|
| Estado de procesamiento | Distinguir análisis obtenido, falta de evidencia y fallo técnico. |
| Riesgo | Enumeración: bajo, medio, alto, indeterminado. |
| Indicadores / hallazgos | Cada uno con indicador, fragmento de evidencia protegido, explicación, limitaciones y recomendación; referencias a criterios y fuentes pertinentes. |
| Explicación | Texto claro en español, coherente con la evidencia. |
| Recomendaciones | Acciones comprensibles y proporcionales al resultado. |
| Advertencia | Carácter orientativo; sin garantía de legitimidad. |
| Reintento / corrección | Información útil cuando no pueda analizarse. |

## Dos dimensiones y trazabilidad por hallazgo (propuesta documental)

Separar `estado_analisis` de `nivel_riesgo` y de la causa. La propuesta de estados es `evaluado`, `evidencia_insuficiente` y `fallo_tecnico`; no es una API implementada. Para indeterminado, especificar si falta evidencia útil o si falló el proceso, con una acción siguiente distinta.

Decisión de Eric D-03 / H-021: conservar indeterminado ante evidencia insuficiente y ante fallo técnico, distinguiendo siempre estado, causa y acción siguiente. En fallo técnico, informar expresamente que la herramienta no pudo completar el análisis; no atribuirlo a una señal del mensaje ni presentarlo como evaluación exitosa. Ejemplo editorial: «Riesgo indeterminado. No pudimos completar el análisis por un problema técnico. Puedes reintentar». No se omite el nivel de riesgo para ese fallo ni se transforma en bajo. Una entrada rechazada por validación sigue siendo un caso previo al análisis; su representación se revisará aparte.

Por hallazgo: identificador de indicador, evidencia que realmente aparece, origen (texto/captura/OCR), explicación, limitaciones y recomendación. Si el fragmento se enmascara, declarar la transformación sin inventar una cita literal del original. La evidencia que no se puede leer se marca no disponible, no se reconstruye. Distinguir datos observados de inferencias; sin campos de probabilidad o puntuación por defecto.

Definiciones y decisiones pendientes en [criterios](../docs/investigacion/criterios.md); escenarios de comprobación en [casos](../docs/investigacion/casos-evaluacion.md). Estas son especificaciones, no cambios de funcionamiento.

## Errores por especificar

Entrada vacía, entrada excesiva, formato no permitido o archivo inválido; OCR vacío o ilegible; modelo no disponible; timeout; respuesta no estructurada o incoherente. Distinguir el estado técnico del nivel de riesgo para no presentar un error como una evaluación exitosa.

## Seguridad propuesta

No devolver claves, trazas internas ni datos originales innecesarios. Validar el esquema recibido del modelo antes de utilizarlo. No utilizar HTML del contenido analizado directamente en la interfaz. Los ejemplos de solicitudes y respuestas se añadirán al fijar el contrato; todavía no existen ejemplos ejecutados.

## Contrato de la primera implementación — H-039

- GET /: formulario Jinja y token CSRF en sesión firmada.
- GET /api/estado: gemini_configurada (presencia, no garantía de autenticación), ocr_disponible (ejecutable localizado), modelo.
- POST /api/analizar: multipart/form-data; csrf_token obligatorio y exactamente una modalidad texto o imagen. Rechaza campos repetidos. Se admiten PNG/JPEG reales, sin depender del nombre o MIME declarado. Límites6000caracteres/5MiB/12MP; cuerpo total5MiB+100000bytes. OCR excesivo se rechaza sin truncar.
- Respuesta JSON: estado_analisis, nivel_riesgo, causa, hallazgos, recomendaciones, advertencia, origen. Evaluaciones válidas agregan explicacion, datos_protegidos y version_criterios; cada hallazgo agrega fuentes del catálogo.
- estado evaluado solo con bajo/medio/alto; evidencia_insuficiente o fallo_tecnico con indeterminado. Nivel medio/alto requiere hallazgos con evidencia; bajo no contiene hallazgos preocupantes. Validar ambas llamadas; salida rechazada no se muestra como evaluación.
- HTTP200: resultado evaluado o evidencia insuficiente. HTTP422: entrada inválida;413:tamaño;403:CSRF/Host/Origin;429:análisis local ya en curso;503:fallo técnico;504:timeout reconocido.
- Para entrada_invalida, nivel_riesgo es null: no se analizó el contenido. Los fallos técnicos conservan indeterminado con causa pública genérica, sin excepción interna ni clave.
- La causa pública no revela datos del proveedor. No confundir falta de disponibilidad/configuración con información insuficiente del mensaje.
- La interfaz elimina el resultado previo al cambiar contenido/modalidad o iniciar otra solicitud. Evidencia enmascarada se identifica como texto preparado, no copia literal del original sin transformación.

Ejemplo mínimo de resultado no concluyente (ilustrativo, no salida de una prueba):

```json
{"estado_analisis":"evidencia_insuficiente","nivel_riesgo":"indeterminado","causa":"Falta saber qué código se solicita.","hallazgos":[],"recomendaciones":["Aporta contexto sin revelar el código."],"advertencia":"Resultado orientativo.","origen":"texto"}
```

## Actualización H-043 — imagen a texto mediante Gemini

Sustituye el adaptador Tesseract por visión remota con Gemini3.1FlashLite. Pillow valida PNG/JPEG y12MP; normaliza a JPEG sin EXIF en memoria; se envía inlineData por HTTPS al endpoint fijo, sin Files API ni navegación. Esquema de transcripción: texto y legible; si no es legible, evidencia insuficiente. Si hay error/timeout/salida inválida, fallo técnico indeterminado. Se conserva límite6000caracteres después de extracción.

La captura completa es accesible al proveedor antes de proteger texto: UI advierte retirar datos personales. No se afirma anonimización previa. La transcripción puede alterar caracteres; las citas se validan contra esa transcripción, sin garantía de fidelidad a la imagen. /api/estado incluye extraccion_imagen=gemini_vision y mantiene ocr_disponible como alias de compatibilidad para clave presente. Respuestas de imagen agregan extraccion_imagen y limitacion_visual. Nombre interno ocr.py conservado, sin dependencia activa de Tesseract. Timeout45s por operación visual, sin reintentos automáticos.

[Documentación oficial de imágenes Gemini](https://ai.google.dev/gemini-api/docs/image-understanding).

## Salida pública controlada — H-058

Se conserva el contrato JSON y la validación de ambas pasadas. La prosa libre del modelo queda en el análisis/revisión internos: explicación general, causa de insuficiencia, explicación y límites de cada hallazgo se redactan mediante textos controlados. Las citas literales validadas, nivel, estado e identificadores siguen seleccionados por el modelo. Recomendaciones y fuentes siguen viniendo del catálogo. I-05 no se presenta como inconsistencia/reputación comprobada. Esta medida impide publicar prosa arbitraria del proveedor en esos campos, pero no acredita que la clasificación o la selección del indicador sean correctas. Una cita es contenido del mensaje, no una afirmación verificada de la aplicación.
