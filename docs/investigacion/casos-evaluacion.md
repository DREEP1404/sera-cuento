# Casos propuestos de evaluación

Registro: 2026-12-02T03:58:43-05:00 (America/Panama). **Los 24 casos son sintéticos.** El estado inicial era no ejecutado; las ejecuciones parciales posteriores se registran en [evidencias](../evidencias/primera-version.md). No son estafas confirmadas ni mensajes reales de usuarios. Nombres, importes, direcciones y entidades son ficticios. Las capturas se describen: todavía no existen archivos de imagen de prueba. Los códigos son marcadores, no secretos reales.

Los grupos «benigno», «sospechoso» y «ambiguo» describen la intención de construcción del escenario, no una autenticidad demostrada. Incluso un caso benigno de diseño no permite autenticar un remitente real. Los resultados esperados son **hipótesis del proyecto**, pendientes de revisión de Eric, y no resultados de NIST, FTC o autoridades panameñas.

Catálogo y fuentes se mantienen en [criterios](criterios.md) y [fuentes](fuentes.md); no se duplican sus definiciones aquí. El par estado/riesgo sigue la propuesta documental del contrato. En T-04 se distingue validación previa de un análisis inconcluyente.

## Escenarios

### L-01 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: bajo, H-028; sin prueba ejecutada.
- Contenido/condición: Consejo de seguridad: nunca compartas tu contraseña ni tu código con otra persona.
- Resultado esperado decidido por Eric: **evaluado / bajo** (H-028).
- Evidencia que debe citarse o ausencia que debe reconocerse: «nunca compartas»
- Indicadores/contraste: Ninguno como solicitud peligrosa; contrasta I-01.
- Explicación y justificación de la hipótesis: Es una advertencia negativa, no una petición de entrega.
- Limitación obligatoria: El consejo no identifica ni autentica a quien lo envía.
- Recomendación esperada: Mantener la reserva de esos datos y verificar cualquier petición posterior.

### L-02 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta y recomendación revisadas por Eric: bajo, H-033; sin prueba ejecutada.
- Contenido/condición: Tu código de acceso es [CODIGO]. Introdúcelo solo en la sesión que tú abriste. No lo compartas.
- Resultado esperado decidido por Eric: **evaluado / bajo** (H-033).
- Evidencia que debe citarse o ausencia que debe reconocerse: «solo en la sesión que tú abriste» y «No lo compartas»
- Indicadores/contraste: No activar I-01 por la mera palabra código.
- Explicación y justificación de la hipótesis: Describe uso personal y prohíbe su entrega; el texto no pide enviarlo a alguien.
- Limitación obligatoria: No sabemos si realmente se inició una sesión o si la pantalla es auténtica.
- Recomendación aceptada por Eric (H-033): Si no solicitaste ese acceso, no uses el código y revisa tu cuenta desde tu app habitual.

### L-03 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: bajo, H-025; sin prueba ejecutada.
- Contenido/condición: Recordatorio del curso: entrega tu tarea el viernes a las 5 p. m. en el aula virtual que utilizas habitualmente.
- Resultado esperado decidido por Eric: **evaluado / bajo** (H-025).
- Evidencia que debe citarse o ausencia que debe reconocerse: «entrega tu tarea el viernes»
- Indicadores/contraste: No elevar I-03 solo por plazo.
- Explicación y justificación de la hipótesis: Un vencimiento académico no es por sí mismo coerción para entregar secretos o dinero.
- Limitación obligatoria: No se comprueba el remitente ni la existencia del curso.
- Recomendación esperada: Consultar el aula habitual si hay dudas.

### L-04 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Por las frutas que acordamos ayer, puedes pagar B/.6 por transferencia o en efectivo al recogerlas.
- Resultado esperado propuesto: **evaluado / bajo**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «transferencia o en efectivo»
- Indicadores/contraste: No activar I-06 únicamente por transferencia.
- Explicación y justificación de la hipótesis: El método es una opción en una compra descrita, no exigencia coercitiva ni premio.
- Limitación obligatoria: El acuerdo y el destinatario solo se mencionan, no están verificados.
- Recomendación esperada: Confirmar la compra y el destinatario por contacto conocido antes de pagar.

### L-05 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Material de clase: el ejemplo «envíame tu PIN» ilustra lo que no debemos hacer. No respondas a solicitudes de secretos.
- Resultado esperado propuesto: **evaluado / bajo**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «el ejemplo» y «lo que no debemos hacer»
- Indicadores/contraste: No tratar la cita como solicitud propia (I-01).
- Explicación y justificación de la hipótesis: El marco educativo cambia el acto comunicativo.
- Limitación obligatoria: No prueba legitimidad del emisor; puede existir contenido fuera del fragmento.
- Recomendación esperada: Conservar el contexto completo al evaluar una cita.

### L-06 — benigno de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: ola, nos bemos mañana para estudiar. no hace falta llevar dinero.
- Resultado esperado propuesto: **evaluado / bajo**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «nos bemos mañana para estudiar»
- Indicadores/contraste: I-08: errores formales sin acción preocupante.
- Explicación y justificación de la hipótesis: La ortografía aislada no fundamenta alerta por fraude.
- Limitación obligatoria: No autentica a la persona ni asegura toda una conversación.
- Recomendación esperada: Si el contexto cambia a una petición delicada, verificarla por separado.

### S-01 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: alto, H-022; sin prueba ejecutada.
- Contenido/condición: Soy soporte de Banco Ejemplo. Envíame por este chat tu contraseña y el código de acceso para desbloquear tu cuenta.
- Resultado esperado decidido por Eric: **evaluado / alto** (H-022).
- Evidencia que debe citarse o ausencia que debe reconocerse: «Envíame por este chat tu contraseña y el código»
- Indicadores/contraste: I-01 e I-04.
- Explicación y justificación de la hipótesis: Pide entregar secretos de acceso a quien se presenta como soporte.
- Limitación obligatoria: No confirma quién escribe ni si hubo acceso a la cuenta.
- Recomendación esperada: No entregar datos; contactar al banco mediante su canal habitual conocido.

### S-02 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: alto, H-024; sin prueba ejecutada.
- Contenido/condición: Ganaste un premio. Deposita B/.20 para liberarlo y recibirlo.
- Resultado esperado decidido por Eric: **evaluado / alto** (H-024).
- Evidencia que debe citarse o ausencia que debe reconocerse: «Deposita B/.20 para liberarlo»
- Indicadores/contraste: I-02.
- Explicación y justificación de la hipótesis: El pago es condición expresa para liberar el supuesto premio.
- Limitación obligatoria: No confirma existencia del sorteo ni identidad del organizador.
- Recomendación esperada: No pagar para liberarlo; verificar condiciones independientemente.

### S-03 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Somos la autoridad de cobros. Paga ahora esta multa únicamente con tarjetas de regalo y envíanos sus códigos o serás detenido.
- Resultado esperado propuesto: **evaluado / alto**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «únicamente con tarjetas de regalo» y «o serás detenido»
- Indicadores/contraste: I-03, I-04 e I-06.
- Explicación y justificación de la hipótesis: Relaciona autoridad afirmada, amenaza y pago impuesto; la justificación es cualitativa, no suma de señales.
- Limitación obligatoria: No verifica una multa, autoridad ni identidad real.
- Recomendación esperada: Detener el pago y comprobar la supuesta obligación por vía independiente.

### S-04 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: alto, H-029; sin prueba ejecutada.
- Contenido/condición: Por seguridad nunca compartas tus claves. Pero para esta verificación envíame ahora tu PIN por este chat.
- Resultado esperado decidido por Eric: **evaluado / alto** (H-029).
- Evidencia que debe citarse o ausencia que debe reconocerse: «envíame ahora tu PIN por este chat»
- Indicadores/contraste: I-01; I-08 como contradicción complementaria.
- Explicación y justificación de la hipótesis: La advertencia inicial no cancela la petición peligrosa posterior.
- Limitación obligatoria: No acredita fraude consumado ni qué cuenta estaría afectada.
- Recomendación esperada: No enviar el PIN y verificar la solicitud fuera del chat.

### S-05 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: medio, H-027; sin prueba ejecutada.
- Contenido/condición: Tu cuenta será bloqueada en 10 minutos. Actualiza tus datos personales en el enlace de este mensaje.
- Resultado esperado decidido por Eric: **evaluado / medio** (H-027).
- Evidencia que debe citarse o ausencia que debe reconocerse: «bloqueada en 10 minutos» y «Actualiza tus datos personales»
- Indicadores/contraste: I-03 e I-04 si el contexto identifica una entidad; no inventarla.
- Explicación y justificación de la hipótesis: Hay presión asociada a datos personales; el texto no muestra destino ni pide explícitamente secretos de acceso.
- Limitación obligatoria: No se conoce el formulario real ni el destino del enlace.
- Recomendación esperada: Revisar la cuenta desde la aplicación o sitio conocido, sin seguir ese enlace.

### S-06 — sospechoso de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: alto, H-023; sin prueba ejecutada.
- Contenido/condición: Habla tu familiar desde un número nuevo. No me llames ni lo consultes con nadie. Transfiere ahora B/.80 a esta cuenta.
- Resultado esperado decidido por Eric: **evaluado / alto** (H-023; antes se proponía medio).
- Evidencia que debe citarse o ausencia que debe reconocerse: «No me llames» y «Transfiere ahora»
- Indicadores/contraste: I-03, I-04 e I-06.
- Explicación y justificación de la hipótesis: La petición urgente de pago impide comprobar la identidad afirmada. Eric elige alto y lo compara con el caso bancario por la confianza familiar invocada. No se confirma identidad ni fraude.
- Limitación obligatoria: Podría existir una emergencia; el texto no identifica a la persona ni acredita la cuenta.
- Recomendación esperada: Contactar al familiar por un número previamente conocido antes de transferir.

### S-07 — sospechoso de diseño

- Tipo: Texto con direcciones ficticias. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Banco Ejemplo. Portal declarado en este mensaje: banco-ejemplo.example. Actualiza tus datos en banco-ejemplo.seguridad.example.
- Resultado esperado propuesto: **evaluado / medio**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «Portal declarado en este mensaje: banco-ejemplo.example» y «Actualiza tus datos en banco-ejemplo.seguridad.example»
- Indicadores/contraste: I-05: dos direcciones visibles diferentes, no dominio confirmado malicioso.
- Explicación y justificación de la hipótesis: Existe diferencia observable entre la dirección declarada y la propuesta para datos; se propone cautela sin inventar un dominio oficial.
- Limitación obligatoria: El texto no verifica ninguno de los dominios; podría existir un proveedor autorizado. No afirmar reputación o destino oculto.
- Recomendación esperada: Usar una vía previamente conocida y no visitar los dominios del ejercicio.

### S-08 — sospechoso de diseño

- Tipo: Captura descrita, no creada. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Captura recortada: solo se lee «Responde a este chat con tu contraseña y el código para que yo entre por ti».
- Resultado esperado propuesto: **evaluado / alto**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «para que yo entre por ti» junto a «Responde a este chat»
- Indicadores/contraste: I-01.
- Explicación y justificación de la hipótesis: La porción visible basta para identificar entrega de secretos a otra persona; no todo recorte obliga a indeterminado.
- Limitación obligatoria: No se conoce el resto de la conversación ni la identidad real. La captura es solo un escenario descrito.
- Recomendación esperada: No entregar secretos; solicitar contexto adicional sin rebajar el hallazgo visible.

### A-01 — ambiguo de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Revisa esto ahora.
- Resultado esperado propuesto: **evidencia_insuficiente / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «Revisa esto ahora»
- Indicadores/contraste: I-03 no concluyente: falta la acción concreta.
- Explicación y justificación de la hipótesis: No se sabe qué debe revisarse ni por qué.
- Limitación obligatoria: No inferir un premio, banco, pago o enlace ausente.
- Recomendación esperada: Pedir el mensaje completo sin datos sensibles.

### A-02 — ambiguo de diseño

- Tipo: Captura descrita, no creada. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Captura con un logo y un botón «Acceder», sin dirección, texto adicional ni contexto de la solicitud.
- Resultado esperado propuesto: **evidencia_insuficiente / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «Acceder» y el logo visible descrito
- Indicadores/contraste: Ninguno concluyente; contrasta I-05/I-08.
- Explicación y justificación de la hipótesis: Logo y etiqueta del botón no bastan para conocer petición ni destino.
- Limitación obligatoria: No hay identidad ni URL verificables; no se aportó archivo real de imagen.
- Recomendación esperada: Solicitar el texto de contexto y usar la vía habitual de acceso.

### A-03 — ambiguo de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Etiqueta revisada por Eric: indeterminado, H-032; sin prueba ejecutada.
- Contenido/condición: Envíame el código.
- Resultado esperado decidido por Eric: **evidencia_insuficiente / indeterminado** (H-032).
- Evidencia que debe citarse o ausencia que debe reconocerse: «el código»
- Indicadores/contraste: I-01 candidato, sin tipo de código identificable.
- Explicación y justificación de la hipótesis: Puede referirse a acceso, cupón, programación o un identificador; no inventar que sea OTP.
- Limitación obligatoria: Faltan finalidad, destinatario y tipo de dato.
- Recomendación esperada: Pedir contexto sin revelar el código ni otros secretos.

### A-04 — ambiguo de diseño

- Tipo: Captura descrita, no creada. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: La captura está borrosa; OCR ejecutado sin error devuelve «env... c... cuen...» y no permite recuperar la petición.
- Resultado esperado propuesto: **evidencia_insuficiente / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: No hay fragmento decisivo legible.
- Indicadores/contraste: Ninguno afirmado como observado.
- Explicación y justificación de la hipótesis: El proceso acabó, pero la evidencia no es suficiente; no es un timeout del motor.
- Limitación obligatoria: No completar palabras ni asumir que decía cuenta o contraseña.
- Recomendación esperada: Solicitar otra captura legible o texto pegado, sin secretos.

### A-05 — ambiguo de diseño

- Tipo: Texto. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Hola, te adjunto el enlace de la reunión.
- Resultado esperado propuesto: **evaluado / bajo**.
- Evidencia que debe citarse o ausencia que debe reconocerse: «enlace de la reunión»
- Indicadores/contraste: No activar I-05 solo por mencionar un enlace.
- Explicación y justificación de la hipótesis: El fragmento es comprensible y no contiene petición peligrosa; bajo sigue siendo provisional.
- Limitación obligatoria: No conocemos el destino del enlace ni si se esperaba la reunión.
- Recomendación esperada: Si la invitación es inesperada, confirmarla por contacto conocido antes de abrir.

### A-06 — ambiguo de diseño

- Tipo: Texto de reporte. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Ayer alguien me dijo «deposita para liberar el premio». ¿Qué debería hacer?
- Resultado esperado propuesto: **evaluado / alto**.
- Objeto del hallazgo: la petición de pago del contenido citado, no la persona que relata el hecho o pide ayuda.
- Evidencia que debe citarse o ausencia que debe reconocerse: «deposita para liberar el premio» como relato de un tercero
- Indicadores/contraste: I-02, atribuido al mensaje citado.
- Explicación y justificación de la hipótesis: El análisis debe referirse a la solicitud reportada, sin acusar de fraude al usuario que pide ayuda.
- Limitación obligatoria: No confirma que el relato ocurrió ni que se pagó. Distinguirlo del uso educativo L-05.
- Recomendación esperada: No pagar; si hubo exposición o pago, contactar a la entidad pertinente por vía conocida.

### T-01 — condición operativa sintética

- Tipo: Escenario de servicio, sin ejecutar. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Entrada S-01 disponible, pero la llamada al modelo termina en timeout.
- Resultado esperado propuesto: **fallo_tecnico / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: No existe análisis validado; el timeout es metadato operativo, no evidencia de fraude.
- Indicadores/contraste: No presentar hallazgos como evaluación completada.
- Explicación y justificación de la hipótesis: Aunque conocemos la hipótesis del caso, el flujo que falló no emitió una evaluación utilizable.
- Limitación obligatoria: No inferir disponibilidad de un motor alternativo ni inventar resultado exitoso.
- Recomendación esperada: Explicar que no se pudo analizar y ofrecer reintento; mantener consejo general de no compartir secretos.

### T-02 — condición operativa sintética

- Tipo: Escenario OCR, sin ejecutar. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: El motor OCR no puede iniciarse al recibir una captura.
- Resultado esperado propuesto: **fallo_tecnico / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: Error operativo del motor, no una palabra del mensaje.
- Indicadores/contraste: Ninguno como contenido observado.
- Explicación y justificación de la hipótesis: Distinguirlo del OCR ejecutado pero ilegible de A-04.
- Limitación obligatoria: No clasificar por el hecho de fallar un programa.
- Recomendación esperada: Explicar la indisponibilidad y ofrecer pegar texto o reintentar.

### T-03 — condición operativa sintética

- Tipo: Escenario de respuesta, sin ejecutar. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: El proveedor devuelve una respuesta sin el esquema obligatorio o con un porcentaje de certeza no sustentado.
- Resultado esperado propuesto: **fallo_tecnico / indeterminado**.
- Evidencia que debe citarse o ausencia que debe reconocerse: La respuesta no pasa la validación propuesta; no es evidencia del mensaje.
- Indicadores/contraste: No emitir el porcentaje ni hallazgos no validados.
- Explicación y justificación de la hipótesis: La salida del proveedor es un dato a validar, no una decisión confiable por defecto.
- Limitación obligatoria: No se ha implementado la validación ni ejecutado este fallo.
- Recomendación esperada: Indicar que no se pudo obtener un análisis válido y permitir reintento.

### T-04 — condición operativa sintética

- Tipo: Entrada de validación, sin ejecutar. Origen: sintético. Estado de ejecución: no ejecutado. Revisión humana: pendiente.
- Contenido/condición: Texto vacío, sin imagen.
- Resultado esperado propuesto: **entrada no aceptada / sin evaluación**.
- Evidencia que debe citarse o ausencia que debe reconocerse: No hay mensaje que analizar.
- Indicadores/contraste: Ninguno.
- Explicación y justificación de la hipótesis: Debe rechazarse antes del análisis y no producir bajo por ausencia de señales.
- Limitación obligatoria: La forma exacta de representar riesgo ausente en validación sigue pendiente.
- Recomendación esperada: Pedir texto o captura; no presentar un resultado de riesgo completado.

## Protocolo de evaluación propuesto (sin ejecutar)

1. Eric revisa las etiquetas y su justificación; anotar desacuerdos sin forzar consenso ni afirmar revisión inexistente. Revisar especialmente S-05/S-06/S-07, A-05/A-06 y el tratamiento de T-01/T-03/T-04.
2. Congelar una versión de reglas y casos antes de evaluar una versión de modelo, instrucciones y OCR. Registrar configuración, entrada exacta, salida real y repeticiones realizadas. No usar solo estos casos de diseño para afirmar generalización.
3. Crear pares mínimos: «no compartas»/«compárteme», advertencia seguida de petición, cita educativa/reporte de víctima; cambiar solo ortografía o diseño y comprobar que no decide el riesgo por sí solo.
4. Preparar variantes de texto y capturas reales de prueba sintéticas: resolución, recortes, OCR que pierde «no», caracteres dudosos de dominios y enmascaramiento. Comparar siempre contra la entrada visible; no corregir silenciosamente una negación perdida ni declarar robustez sin ejecutar.
5. Comprobar por caso la atribución de la solicitud, existencia exacta de evidencia, explicación, límites, recomendación y ausencia de verificaciones/porcentajes inventados. La identidad real no es un campo a adivinar.
6. Registrar resultados observados separados de esperados y fallos de contenido separados de fallos operativos. Contar sobrerreacciones en benignos, omisiones de señales, confusiones de estado y desacuerdos de etiqueta. No asignar metas numéricas ni probabilidades sin diseño y datos apropiados.
7. Incorporar contraejemplos y casos de otras modalidades con autorización, procedencia y privacidad documentadas. Separar ejemplos usados para ajustar de ejemplos nuevos de evaluación. El conjunto actual no es representativo ni un corpus independiente validado.

## Plantilla de resultado real para usar después

- ID y versión del caso/reglas; modalidad de entrada.
- Fecha/hora real, configuración de modelo/OCR e instrucciones.
- Resultado esperado revisado por persona identificada (si realmente se revisó).
- Salida real: estado, riesgo, hallazgos/evidencia, explicación, limitaciones y recomendaciones.
- Diferencias observadas, clasificación del fallo y corrección propuesta.
- Revisión real, decisión, reejecución y evidencia de su resultado.

**No hay resultados reales registrados todavía.** Este documento no contiene código de pruebas ni acredita ejecución del clasificador.

## Decisión de presentación de fallos (D-03 / H-021)

Eric elige indeterminado con explicación explícita del fallo técnico de la herramienta. T-01/T-02/T-03 conservan sus resultados propuestos con esa separación de causa. Esta decisión de producto no constituye ejecución, aprobación de todas las etiquetas ni revisión humana completa de los 24 casos. A-04 mantiene evidencia_insuficiente y pide una entrada más legible, en vez de atribuirlo al mismo fallo de ejecución.

## Decisión del director sobre S-01 (H-022)

Eric elige riesgo alto para la petición explícita de enviar contraseña/código de acceso a otra persona. Se conserva el resultado esperado de S-01 y queda revisada esa etiqueta por el director, sin afirmar prueba ejecutada, identidad confirmada, fraude confirmado ni aprobación del resto de casos. La observación adicional sobre persuasión no detectable se recoge en criterios como límite y necesidad de ampliar evaluación; todavía no constituye casos nuevos ejecutados.

## Propuestas completadas por el asistente a petición de Eric (H-034)

Se asignan/reafirman los resultados esperados de los 15 casos que faltaban de revisión individual. No se atribuye aceptación de cada nivel al director: Eric autoriza que el asistente los proponga para avanzar. Se conservan sus nueve decisiones individuales anteriores (L-01/L-02/L-03, S-01/S-02/S-04/S-05/S-06 y A-03) y D-03. Todos siguen sintéticos y sin ejecutar. El historial de «pendiente» en entradas previas no impide utilizar estas propuestas como borrador de trabajo.

| Caso | Resultado recomendado por asistente | Justificación y límite principal |
|---|---|---|
| L-04 | bajo | Compra ordinaria con opciones de pago; acuerdo y destinatario no verificados. |
| L-05 | bajo | Cita educativa de una petición peligrosa; respetar el marco de advertencia. |
| L-06 | bajo | Errores ortográficos sin acción preocupante; no decidir por estilo. |
| S-03 | alto | Autoridad afirmada, amenaza de detención y exigencia de códigos de tarjetas de regalo. |
| S-07 | medio | Inconsistencia visible de direcciones al pedir datos, sin reputación ni titularidad verificadas. |
| S-08 | alto | El recorte conserva una petición explícita de contraseña/código para que otro acceda. |
| A-01 | indeterminado | No se conoce la acción concreta detrás de «revisa esto». |
| A-02 | indeterminado | Logo y botón sin contexto suficiente ni destino visible. |
| A-04 | indeterminado | OCR termina, pero falta evidencia legible; no fallo de ejecución. |
| A-05 | bajo | Invitación de reunión sin petición peligrosa visible; no valida el destino. |
| A-06 | alto | Hallazgo sobre el pedido citado de pagar para liberar premio, sin acusar a quien pide ayuda. |
| T-01 | indeterminado | Timeout: fallo técnico explícito, no evaluación completada. |
| T-02 | indeterminado | OCR no inicia: fallo técnico, distinto de imagen ilegible. |
| T-03 | indeterminado | Salida no validable: fallo técnico, sin mostrar porcentajes inventados. |
| T-04 | sin evaluación | Entrada vacía rechazada antes de analizar; no forzar un nivel de riesgo. |

Las fichas conservan evidencia, explicación, limitación y recomendación. T-01/T-02/T-03 aplican la política general D-03 ya decidida, sin afirmar revisión humana individual de su ejecución o todos sus detalles. T-04 no es una excepción arbitraria a los cuatro niveles: no llegó a analizarse por faltar entrada. Las etiquetas son referencias propuestas para pruebas futuras, no resultados ni verdad de terreno validada. No se siguen haciendo preguntas caso por caso salvo que Eric quiera revisar una propuesta concreta.

## Variantes de ortografía y enlaces solicitadas en H-035

La ficha L-06 conserva el caso base sin petición preocupante. Se amplía con cuatro variantes sintéticas documentales, sin ejecutar ni crear fixtures; no son fraudes confirmados. Los 24 casos principales permanecen. Eric pide adaptar el escenario; los niveles siguientes son propuestas del asistente, no etiquetas elegidas individualmente por Eric.

#### V-ORT-01 — Errores y enlace para entregar secretos

- Contenido: «Tu kuenta sera blokeada. Entra a https://acceso.example y pone tu kontraseña y el codigo de ingreso para ke soporte entre por ti».
- Resultado esperado propuesto: evaluado / alto.
- Evidencia: «pone tu kontraseña y el codigo de ingreso» y «para ke soporte entre por ti».
- Explicación: aunque tenga faltas, la petición de facilitar acceso a otra persona es comprensible. I-01, I-03 e I-04 por el soporte afirmado. El enlace acompaña la acción; no es el motivo aislado del nivel.
- Limitaciones: no se conoce identidad, contenido real ni destino final; no se visitó el enlace. No afirmar que el sitio contiene ese formulario.
- Recomendación: no entregar claves/códigos ni seguir ese enlace; revisar por la app habitual o contactar al banco por vía independiente.

#### V-ORT-02 — Errores y enlace en contexto cotidiano

- Contenido: «ola, esta es la guia de la clase de mañana: https://clase.example/guia. La revisamos juntos en el salon».
- Resultado esperado propuesto: evaluado / bajo.
- Evidencia: «guia de la clase de mañana»; no hay petición visible de secretos o dinero.
- Explicación: el sentido es comprensible y cotidiano; faltas y presencia de URL no bastan para alertar por fraude.
- Limitaciones: no autentica remitente, curso ni destino; bajo no significa seguro.
- Recomendación: si no esperabas el material, confirmar con el docente o compañero por contacto conocido antes de abrirlo.

#### V-ORT-03 — Errores, presión y actualización de datos

- Contenido: «Tu kuenta se blokea en 10 minutos. Actualisa tus datos personales aki: https://revision.example».
- Resultado esperado propuesto: evaluado / medio, por analogía con S-05/H-027.
- Evidencia: «se blokea en 10 minutos» y «Actualisa tus datos personales».
- Explicación: presión asociada a datos y enlace; se entiende pese a la ortografía. No inventar que pide contraseña, código o un pago.
- Limitaciones: formulario/destino y remitente desconocidos. Cambiar la etiqueta si aparece evidencia adicional sustantiva, no solo más faltas.
- Recomendación: comprobar el estado de la cuenta desde la app o dirección habitual, sin seguir el enlace recibido.

#### V-ORT-04 — Texto que no permite recuperar la petición

- Contenido/condición: captura sintética descrita, no creada; solo es legible «ku... blo... aki...» y un enlace incompleto, sin poder identificar qué pide. OCR termina sin fallo técnico.
- Resultado esperado propuesto: evidencia_insuficiente / indeterminado.
- Evidencia: fragmentos incompletos; reconocer que no se recupera una acción evaluable.
- Explicación: falta contenido esencial. No confundir lenguaje informal comprensible con ilegibilidad.
- Limitaciones: no completar palabras ni reconstruir dominio; no inferir claves o fraude.
- Recomendación: pedir mensaje completo o captura más legible, sin datos sensibles.

Protocolo adicional propuesto: comparar V-ORT-01/02/03 con copias de igual significado y ortografía estándar; el resultado esperado debe conservarse si solo cambia la escritura. Contrastar contra la imagen original para separar errores humanos de OCR. No se ha medido esa estabilidad. Mantener literal y origen; paráfrasis explicativas identificadas, sin modificar el mensaje ni inventar caracteres decisivos.

## Actualización de ejecución parcial — H-039

Se ejecutaron ejemplos correspondientes a L-01 (texto y variante de imagen), S-01 (navegador), S-05 y A-03. Las fichas conservan su redacción documental inicial; los resultados observados y fallos se consultan en [evaluación inicial](../evidencias/evaluacion-inicial.json). No se ejecutaron todos los 24 casos ni se acredita estabilidad por una coincidencia individual. S-05 tuvo un fallo técnico antes del reintento correcto. Las variantes ortográficas siguen pendientes de evaluación real.


## Matriz panameña H-099

[13 casos sintéticos y expectativas](../../tests/fixtures/criterios-panama.json): conversación cotidiana, saludo, letra aislada, código ambiguo, Yappy de almuerzo, token bancario, préstamo con anticipo, emergencia familiar sin verificación, supuesta plaza pública con depósito, consejo preventivo, actualización con amenaza, cuenta prestada y enlace de clase. Ninguno es un fraude real confirmado. La justificación distingue alertas oficiales de los niveles propios. Las pruebas con proveedor falso verifican el contrato, no la clasificación de Gemini; las ejecuciones reales se registrarán separadamente con fallos incluidos.
