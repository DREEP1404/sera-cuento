# Propuestas futuras

Registrado: 2026-12-02T03:18:08-05:00 (America/Panama). Son posibilidades de evolución, sin promesa de implementación, compra o fecha. La prioridad actual es completar una primera versión funcional demostrable y sus evidencias académicas.

## PF-01 — Evolución a PWA

- Origen: petición de Eric H-016; actualiza el estado anterior de H-014. Ver [decisiones y participación](decisiones-y-participacion.md).
- Estado: propuesta futura; fuera de la primera entrega.
- Propósito candidato: facilitar acceso desde un icono e instalación en dispositivos compatibles, conservando una experiencia ligera.
- Alcance por evaluar: qué capacidades de PWA aportan utilidad, compatibilidad, mantenimiento y costo. No se aprueba un conjunto concreto de funciones con esta entrada.
- Condiciones para retomarla: núcleo web funcionando y evaluado; revisión del beneficio y esfuerzo; nueva decisión del director antes de implementarla.
- Límites: ser PWA no hace que el análisis de IA funcione sin conexión. No almacenar contenido sensible mediante caché por el hecho de añadir funciones de PWA.
- Evidencia pendiente: no hay implementación, pruebas ni evaluación de esta propuesta.

## Relación con la entrega actual

La entrega prevista es una aplicación web funcional de alcance acotado: texto o captura, análisis orientativo, explicación, recomendaciones y manejo de errores. La demo es su presentación en funcionamiento. La guía también exige aplicación, pruebas y documentación; este aplazamiento no reduce esas obligaciones.

No se trasladan automáticamente aquí las integraciones bancarias, lectura de chats, monitoreo u otras funciones excluidas: siguen fuera de alcance, sin propuesta de implementación aprobada.

## PF-02 — Inspección aislada de enlaces sospechosos

- Origen: Eric, H-035; confirma expresamente que se refiere a visitar links sospechosos.
- Estado: propuesta futura aceptada como tal; fuera de la primera entrega. No autoriza navegación actual, implementación ni contratar servicios.
- Propósito: aportar evidencia adicional sobre destinos y redirecciones, sin exponer al ciudadano directamente a la visita.
- Alcance candidato: consultas o navegación aisladas del entorno del usuario; determinar si aportan valor sobre análisis estático. No se eligió motor, proveedor ni arquitectura de aislamiento.
- Condiciones antes de retomarla: evaluar utilidad, falsos positivos, costo, recursos, privacidad y controles descritos en [contraste técnico](investigacion/criterios.md#propuesta-de-enlaces-aportada-y-contraste-técnico-h-034), incluidas solicitudes a redes internas/redirecciones. Definir límites de descarga/tiempo y datos transmitidos, sin credenciales ni sesión del usuario.
- Límites: visitar un enlace no garantiza legitimidad; una página puede cambiar o mostrar contenidos distintos. Distinguir lo observado del sitio, inferencias y verificaciones no disponibles. No prometer seguridad total ni usar ausencia de hallazgos como permiso para abrir.
- Evidencia pendiente: sin implementación, visitas de prueba ni resultados medidos. Decisión concreta de implementación pendiente de retomarla.

## PF-02 — Aclaración de la revisión de enlaces (H-072)

Consulta y propuesta, no implementación aprobada. Se distinguen tres alcances:

1. **Revisión estática:** usuario pega la dirección; se descompone sin visitarla para explicar el host, posibles confusiones de dirección y límites de lo observable. No certifica propiedad del dominio, reputación ni legitimidad.
2. **Consulta de reputación opcional:** preguntar a un proveedor por reportes conocidos, distinguiendo «sin coincidencias conocidas», «servicio falló» y «alerta reportada». Antes de elegirlo: cuotas/licencia, privacidad, datos enviados y actualización. VirusTotal explica que comparte resultados y reportes; no enviar automáticamente enlaces privados con tokens o datos personales. [Documentación del proveedor](https://docs.virustotal.com/docs/how-it-works).
3. **Visita aislada:** abrir el destino desde un entorno separado para observar redirecciones y elementos de la página. Requiere controlar acceso a redes internas, descargas, scripts, credenciales y tiempo/recursos. No equivale a que el modelo «navegue por sí solo» y sigue sin garantizar seguridad. Mantiene las condiciones de PF-02 anterior.

No se elige proveedor ni se habilita red/búsqueda de URLs del usuario en H-072. Una ausencia de reportes no autoriza declarar «enlace seguro». La primera opción puede diseñarse sin una nueva API de IA; el detalle de reglas y su evaluación siguen pendientes.

## PF-03 — «Ya respondí, ¿qué hago?» (H-072)

Estado: propuesta explicada antes de programar. Eric autoriza trasladar la ayuda; solicita entender esta nueva pantalla, no implementarla todavía.

- Objetivo: guiar después de una interacción que genera dudas, sin afirmar que hubo un fraude confirmado ni culpabilizar.
- Entrada propuesta: seleccionar una o varias situaciones («abrí el enlace», «compartí contraseña/código», «compartí datos personales o bancarios», «envié dinero», «descargué/instalé algo»). No pedir el valor de una clave, cédula, cuenta ni código; distinguir abrir de instalar y pérdida de acceso de compartir información.
- Salida propuesta: plan breve priorizado, siguientes comprobaciones y canales oficiales aplicables. Si coinciden situaciones, combinar acciones sin repetirlas. No prometer recuperar dinero/cuentas ni declarar un dispositivo libre de malware.
- Puede comenzar con contenido revisado y decisiones predefinidas, sin Gemini ni registro de las selecciones. Las fuentes deberán mantenerse y los enlaces verificarse antes de publicar la pantalla. No se configura un diagnóstico automático o un chatbot en esta propuesta.
- Fundamento inicial: [FTC, respuesta a una estafa](https://consumer.ftc.gov/articles/what-do-if-you-were-scammed) distingue dinero, acceso e información de cuentas; [FTC, phishing](https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams) orienta ante posible software dañino; [Banco General Panamá](https://www.bgeneral.com/personas/seguridad/) indica contactar al banco, preservar información y detener pagos adicionales ante sospecha de fraude. Se toman principios técnicos; no se trasladan teléfonos, procedimientos legales o derechos de Estados Unidos a Panamá.
- Pendiente de decisión: escenarios de la primera versión, fuentes/canales panameños necesarios, nombre definitivo y redacción de cada recorrido. No se añaden leyes ni denuncias automáticas, compras, APIs o servicios por esta consulta.

## PF-04 — Recortar una captura antes de enviarla (H-073)

Estado inicial (H-073): propuesta consultada por Eric; no implementada ni aprobada como parte del visor en aquella unidad. Puede facilitar retirar zonas innecesarias o información personal sin salir de la aplicación.

Si se aprueba, el recorte debe realizarse localmente antes del envío, permitir cancelar/restaurar y mostrar exactamente qué archivo se enviará. Habrá que comprobar orientación, calidad de lectura, límites de tamaño y uso accesible con teclado/táctil. Editar después del análisis debe requerir un análisis nuevo y conservar la distinción entre captura evaluada y nueva entrada. Recortar elimina lo que queda fuera del área elegida; no anonimiza datos que permanezcan dentro. No se propone envío adicional ni edición mediante una API de IA.

Actualización H-078: Eric autoriza su implementación en un PR nuevo. Recorte local con ratón/dedo o campos numéricos, aplicar/cancelar/restaurar original y vista previa del archivo activo implementados. El original se mantiene temporalmente en el navegador para restaurar; si hay un recorte aplicado, solo ese archivo se envía al analizar. No hay enmascaramiento automático de datos dentro del área conservada ni historial propio. Evidencias: [recorte](evidencias/recorte/checks.json). La propuesta inicial anterior se conserva como historia.

### PF-02 — Actualización H-089, 12 de diciembre de 2026

La etapa estática deja de ser solo propuesta: estructura y comparación local con cuatro referencias, integrada en el resultado mediante MCP y confirmación del usuario. Reputación externa, DNS/registro/certificados, disponibilidad, redirecciones y visita aislada continúan sin implementar ni autorizar. PF-03 de orientación posterior sigue en su PR #31 abierto al iniciar esta unidad; no se borra su historia.

## Actualización H-090 — Reportes en lugar de comparación

La comparación de dominios/cuatro entidades descrita previamente queda sustituida. Dentro del análisis, confirmar/corregir/pegar URL con HTTP/HTTPS y pulsar «Confirmar y consultar reportes» envía la dirección completa a Google Safe Browsing por MCP, sin abrirla. Captura ampliable y sin reparación de transcripción. Amenaza reportada/sin reportes/fallo separados, fecha, acción y atribución; no garantía de seguridad. SAFE_BROWSING_API_KEY y activación del servicio por Eric pendientes; ver README/specs/api.md. La visita/contenido/redirecciones siguen futuras, no implementadas. RF-09/CA-23/AI-058; tests/test_link_reputation.py y evidencia actual.

H-091: después de la configuración de Eric se comprueban respuestas reales en dos direcciones públicas de prueba, por MCP y HTTP local, sin visitarlas. El pendiente anterior de activación/prueba inicial queda resuelto; no acredita exhaustividad/eficacia o seguridad de otros enlaces. Evidencias en reputacion/consulta-real-mcp.json y consulta-real-http.json.


## PF-03 — Decisión final H-098

La orientación posterior se implementó en la rama de PR #31, pero Eric decide excluirla de la entrega final por desviarse del objetivo principal. Se conserva el PR abierto sin merge y la rama como historial; no se promete implementación posterior. Issue #37 cerrada como no planificada. Consultar reportes de enlaces con Google Safe Browsing permanece en alcance; visitar destinos e inspeccionar páginas queda fuera.
