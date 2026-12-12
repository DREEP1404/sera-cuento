# Movimiento de las señales (H-086)

Apertura220ms y cierre180ms por altura, sin escala/opacidad del texto; con movimiento reducido o teclado, cambio inmediato. Mejora progresiva CSS: donde no existan interpolate-size/::details-content se conserva el desplegable inmediato. Sin dependencia nueva.

- capturas.json y frames/: capturas reales de apertura/cierre, normales y reducidas, en Chromium1000×900. Metadatos medidos justo antes de cada PNG; el costo de captura puede desplazar su instante. No se pausaron transiciones ni se inventaron tiempos. El harness añade espacio inferior y desactiva scroll anchoring solo para fijar el viewport de evidencia.
- movil.json: muestreo requestAnimationFrame en390px de apertura/cierre, varias alturas intermedias y sin overflow. No demuestra rendimiento continuo ni60fps.
- interaccion.json: clics rápidos conservan una señal abierta; teclado sin transición. Incluye mediciones suplementarias anteriores cuyos PNG permanecen temporales, no como evidencia principal del repositorio.

Motor sustituido únicamente en un servidor local de pruebas8081; cero Gemini/capturas personales. El servidor de pruebas se cierra al terminar. Herramienta motion-capture utilizada en ambos sentidos/preferencias: no enumera la transición del pseudoelemento, por lo que su durationMs=0 no se interpreta como ausencia de movimiento. Las capturas CDP suplen esa limitación.

Revisión independiente /root/motion_review_result: ship para apertura/cierre visual de la primera señal en1000×900, normal/reducido. Sin fixes materiales; texto estable, sin saltos de sombra/brillo o superposición observados. No extiende su dictamen a teclado, móvil, clics rápidos o60fps; root comprobó por separado los tres primeros. No se probaron Safari/Firefox ni rendimiento en dispositivos físicos.
