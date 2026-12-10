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
