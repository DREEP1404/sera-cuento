> Estado: documentación inicial en elaboración. Registro iniciado: 2026-12-02T02:52:12-05:00 (America/Panama). No acredita implementación, pruebas superadas ni aprobación del profesor.

# Criterios de aceptación propuestos

Todos están **sin ejecutar**. Su redacción documental no implica aprobación explícita de Eric ni prueba superada. Los criterios deben revisarse antes de cerrar la implementación correspondiente.

| ID | Requisito | Dado / cuando / resultado esperado |
|---|---|---|
| CA-01 | RF-01 | Dado texto permitido, al analizarlo se procesa sin exigir una captura. |
| CA-02 | RF-02 | Dada una captura admitida y legible, se extrae texto y continúa el mismo flujo de análisis. |
| CA-03 | RF-03, RF-04 | Ante análisis válido, se muestran riesgo admitido, indicadores, explicación y recomendaciones en español. |
| CA-04 | RF-05, RN-01 | Todo resultado de orientación muestra la advertencia y evita garantizar legitimidad. |
| CA-05 | RF-06 | Ante entrada vacía, formato rechazado o límites excedidos, se explica cómo corregir; límites por definir. |
| CA-06 | RF-06 | Ante OCR vacío/ilegible, se pide otra captura o texto sin inventar contenido extraído. |
| CA-07 | RF-07 | Ante evidencia insuficiente, se permite indeterminado con explicación de la incertidumbre. |
| CA-08 | RF-07, RN-05 | Ante fallo de IA o respuesta inválida, se informa fallo y riesgo indeterminado; nunca se degrada a bajo. |
| CA-09 | RNF-03 | Al finalizar y ante errores se verifica el tratamiento temporal y que el contenido no quede en archivos, registros o base de datos por defecto. No es una prueba de retención del proveedor externo. |
| CA-10 | RNF-04 | Se comprueba que las claves no llegan al navegador y que el envío externo utiliza el contenido protegido previsto. |
| CA-11 | RN-03 | Cada indicador comunicado se puede relacionar con evidencia y criterio; no se inventan fragmentos. |
| CA-12 | RNF-02 | El flujo básico funciona en el entorno de referencia con objetivos de carga y respuesta que aún deben definirse. |
| CA-13 | RNF-06 | Una petición o decisión humana relevante se registra con actor, hora de registro, hora real si consta, motivo y estado, sin atribuciones falsas. |

## Criterios derivados de la investigación recibida (sin ejecutar)

| ID | Regla | Resultado esperado propuesto |
|---|---|---|
| CA-14 | RN-03 | Cada hallazgo incluye evidencia presente, explicación, limitaciones y recomendación; cualquier transformación protectora del fragmento se declara. |
| CA-15 | RN-12 | No tratar «nunca compartas tu contraseña» ni una cita educativa como petición de entrega; detectar la solicitud explícita posterior de un mensaje mixto. |
| CA-16 | RN-11 | No devolver porcentajes de certeza, puntos arbitrarios ni usar conteos de NIST como riesgo de fraude. |
| CA-17 | RN-13 | Reconocer identidad y enlaces ocultos como no verificables desde esta entrada; no afirmar navegación, autenticación o reputación no realizadas. |
| CA-18 | RN-14 | Bajo se acompaña de límite claro; no se presenta como seguro, legítimo o autorización para proceder. |
| CA-19 | RN-04 | Diferenciar OCR ejecutado pero ilegible de motor OCR caído/timeout y de entrada rechazada. Estado, causa y recuperación deben reflejarlo. |
| CA-20 | RN-15 | Hallazgos trazables a un indicador y a una fuente pertinente; reglas y etiquetas esperadas identificadas como propias. |
| CA-21 | RN-12 | No elevar automáticamente por fecha límite, transferencia, enlace, ortografía o diseño; no rebajar una petición peligrosa por logo o buena redacción. |
| CA-22 | RN-04 | Una captura incompleta puede conservar evidencia relevante; no inventar contenido ausente ni exigir indeterminado si la acción peligrosa visible ya está clara. |

CA-03 aplica a evaluaciones obtenidas; CA-07/CA-08 deben leerse con el estado/causa separados del riesgo. D-03 / H-021 fija indeterminado para fallos técnicos, con causa explícita de que no se pudo completar el análisis. No equivale a evidencia insuficiente ni a evaluación exitosa; estos casos siguen sin ejecutar. Los escenarios y la justificación están en [casos de evaluación](../docs/investigacion/casos-evaluacion.md); no se duplican aquí.

## Estrategia de pruebas pendiente

Unitarias para validación, protección de datos y esquema de resultado; integración para texto/OCR/modelo/MCP; recorrido completo en navegador. Evaluar criterios con ejemplos sintéticos etiquetados y casos documentados autorizados, incluyendo falsos positivos y falsos negativos. No fijar exactitud ni declarar eficacia antes de ejecutar una evaluación.

Ver requisitos académicos para la obligación de entregar pruebas automatizadas y unitarias. Aún no hay código de pruebas de la aplicación.

## Primera ejecución parcial — H-039

La implementación existe y la suite de50pruebas pasó. El encabezado histórico de «todos sin ejecutar» describía el estado documental inicial. Ver [evidencias y alcance real por verificación](../docs/evidencias/primera-version.md). No se declaran todos los criterios satisfechos: evaluación empírica completa, privacidad del proveedor, recursos y revisión humana siguen pendientes.


## Flujo por estados y aviso previo — H-049

Estos criterios corresponden al cambio de interfaz, no a eficacia del clasificador. Comprobados puntualmente con respuestas simuladas en navegador; ver evidencias.

| ID | Resultado esperado |
|---|---|
| CA-23 | Inicio es visible en la navegación del analizador, guía, funcionamiento y privacidad, y vuelve al formulario. |
| CA-24 | Entrada, carga y resultado se sustituyen; nunca se presentan formulario y resultado uno debajo del otro. El resultado comienza arriba con acciones visibles. |
| CA-25 | La carga identifica texto/captura sin porcentaje o progreso inventado ni afirmar autenticación externa; una petición en curso no se duplica. |
| CA-26 | Aviso visible antes de seleccionar/enviar captura: retirar datos propios/de terceros, envío visual completo a Gemini al analizar, sin ocultación automática garantizada. Seleccionar solo genera preview local. |
| CA-27 | Editar conserva texto o captura seleccionada; analizar otro restablece el formulario y retira resultado/preview anterior. |
| CA-28 | Error de entrada devuelve el formulario conservando contenido; fallo de servicio/red e insuficiencia muestran resultados indeterminados con causas diferenciadas. Evidencia se representa como texto literal. |
| CA-29 | En escritorio el resumen usa dos columnas; en móvil una, sin desbordamiento horizontal. Detalles expandibles mantienen acceso a evidencia, explicación, límites y recomendaciones. El contenido extenso puede requerir desplazamiento; no se recorta. |


## Páginas informativas nuevas — H-050

| ID | Resultado esperado y alcance comprobado |
|---|---|
| CA-30 | Guía con cinco ejemplos, solo uno visible; anterior/siguiente y puntos cambian contador, Home/End permiten ir a extremos. Sin autoplay. Verificación real en navegador. |
| CA-31 | En escritorio controles/contador están a la izquierda y rectángulo de ayuda a la derecha, ambos debajo de la tarjeta. En móvil se apilan sin desbordamiento. |
| CA-32 | Cómo funciona muestra tres PNG recortados de entrada/carga/resultado; resultado simulado rotulado; ampliación abre un recurso local. No captura completa del navegador. |
| CA-33 | Privacidad no usa cards; resumen y envío de imagen a Gemini visibles, tres desplegables utilizables y enlaces de índice funcionan. Sin atribución ficticia de responsable ni cumplimiento integral. |
| CA-34 | Las tres páginas mantienen Inicio y página activa; imágenes y recursos locales cargan sin solicitudes externas automáticas. Sin desbordamiento horizontal observado a 320/390/768/1440 px. |

Estas verificaciones de presentación no acreditan eficacia del análisis, anonimización completa, conformidad jurídica ni auditoría total de accesibilidad.


## Actualización final — H-054

CA-33 queda sustituido, para esta versión, por tres explicaciones breves de privacidad, aviso de envío completo a Gemini y condiciones propias del proveedor, sin cards, referencias legales ni bloque de pendientes. La guía tiene cinco capturas reales aportadas y procedencia reportada 3 internet/2 personales, sin representación inventada. Comprobado en navegador junto al carrusel, navegación, recuperación y exclusión de vistas. CA-32 se conserva: Cómo funciona no cambia. La ausencia de cambios del clasificador no resuelve los defectos abiertos #12/#14.
