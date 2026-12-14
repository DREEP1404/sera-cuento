# Cómo funciona ¿Será Cuento?

Manual de uso trasladado desde la pantalla anterior por decisión de Eric. Conserva sus tres pasos y capturas; no incorpora las propuestas de recuperación ni revisión de enlaces.

## 1. Comparte el contenido

Abre la aplicación local en http://127.0.0.1:8080. Pega el texto o selecciona una captura PNG/JPEG en la que se vea el mensaje completo. Revisa y oculta los datos personales antes de enviarlo. No necesitas registrarte ni conectar tus chats.

![Formulario de entrada de la aplicación](imagenes/guia-de-uso/paso-1.png)

Se admite una modalidad por análisis: texto de hasta 6.000 caracteres o una imagen de hasta 5 MiB y 12 millones de píxeles. Seleccionar una imagen la muestra en el mismo recuadro junto con su archivo; se envía al pulsar «Analizar mensaje». Puedes ampliar, recortar, cambiar o quitar la captura antes de enviarla. «Ampliar» abre un visor con fondo oscuro: ciérralo con la X o con Escape. El visor amplía la imagen; el botón «Recortar» abre el editor local.

Puedes cerrar con la X el aviso celeste después de leerlo. Seguirá oculto mientras preparas esa revisión, incluso si cambias o amplías la captura. Volverá al regresar del resultado, iniciar otro análisis, pulsar «Limpiar» o regresar a Inicio desde otra página. Cerrar el aviso no oculta los datos que sigan visibles en la imagen.

Para recortar, ajusta las cuatro esquinas del marco con el ratón o el dedo y arrastra su interior para moverlo. Los controles también aceptan flechas del teclado (1 píxel) y Mayús + flechas (10 píxeles). Puedes abrir «Ajuste preciso con teclado» para introducir medidas exactas, especialmente en áreas muy pequeñas. Pulsa «Aplicar recorte» y revisa la nueva vista previa. La X, Escape o «Cancelar» descartan el recorte pendiente. «Restaurar original» recupera el archivo inicial; después de un análisis debes usar «Editar contenido» y analizar de nuevo si lo modificas. Nada se envía por abrir o aplicar el editor: «Analizar mensaje» envía únicamente el archivo activo que ves en la vista previa.

Recortar elimina zonas fuera del área seleccionada; no oculta información que permanezca dentro. Se conserva el original temporalmente en el navegador para poder restaurarlo. La imagen debe tener como máximo12MP y el PNG generado no puede superar5MiB; si el recorte falla o excede ese límite, el archivo activo no cambia.

## 2. Revisa las señales

Pulsa «Analizar mensaje». Mientras esperas, verás el estado de carga. El análisis utiliza Gemini por internet para revisar el contenido que compartiste. La aplicación no visita enlaces ni verifica quién envió el mensaje.

![Estado de análisis en curso](imagenes/guia-de-uso/paso-2.png)

## 3. Decide con más información

Lee el nivel de riesgo orientativo y las recomendaciones. Abre cada señal para consultar la evidencia, su explicación y los límites del análisis. Revisa siempre el contexto completo del mensaje.

![Ejemplo de presentación del resultado](imagenes/guia-de-uso/paso-3.png)

En «Entrada y límites del análisis», abre «Captura revisada» y pulsa «Ampliar» para volver a ver la imagen que seleccionaste. Abrirla no hace un segundo envío a Gemini.

Puedes usar «Editar contenido» para corregir la entrada o «Analizar otro mensaje» para empezar de nuevo. Entrada, carga y resultado son estados de una misma pantalla.

## Límites que debes conocer

- Riesgo bajo indica ausencia de señales preocupantes identificadas en el contenido revisado; **no significa mensaje seguro**.
- Falta de contexto y fallo técnico son estados diferentes; ambos pueden impedir una evaluación concluyente. Una entrada inválida se rechaza sin asignarle nivel.
- Si compartes una captura, todo su contenido visual se envía a Gemini antes de minimizar el texto transcrito. Oculta los datos sensibles antes de enviarla. En texto, la minimización es parcial y puede fallar.
- No hay historial propio de mensajes o capturas; eso no equivale a retención cero por parte del proveedor. Consulta Privacidad en la aplicación.

Las capturas son las mismas de la guía anterior, conservadas sin recrearlas; la tercera ilustra un resultado previo, no una nueva consulta realizada durante este traslado. No reflejan necesariamente cada detalle del diseño más reciente.

La dirección antigua `/como-funciona` redirige al inicio. La plantilla y estilos originales permanecen como [historial](historial/como-funciona/README.md). Instalación, ejecución y pruebas en el [README principal](../README.md); contrato vigente en [API](../specs/api.md).

### Lectura del resultado (H-083)

«Resultado del análisis» muestra primero el nivel y su explicación, junto a los pasos recomendados. Las señales son desplegables: al abrir una se cierra la anterior. La primera aparece abierta; dentro se muestran la cita, explicación y recomendación. Abre «Límites y fuentes» de una señal para conocer sus precauciones y referencias; estas fundamentan el criterio, no verifican el mensaje particular. «Mensaje revisado y límites» conserva la entrada y la captura ampliable. Editar y analizar otro mensaje mantienen su comportamiento. La revisión opcional de direcciones se explica a continuación.

## Revisar una dirección sin abrirla

En el resultado, abre «Revisar un enlace». Si se detectaron direcciones, elige una; también puedes pegar la original. Contrasta lo leído de una captura con la imagen ampliada y corrige lo necesario. Una captura no revela el destino de un botón y la aplicación no completa caracteres que falten.

Selecciona la entidad que dice representar el mensaje y pulsa «Confirmar y revisar». Verás el host, referencia cuando existe y el resultado de comparación. «Ver estructura y observaciones» muestra protocolo, puerto, ruta y límites/fuentes. Puedes editar para repetir; el resultado anterior deja de ser válido. Al analizar otro mensaje se limpia esta revisión.

Coincidir no garantiza seguridad; diferir no confirma fraude. Para otra entidad, solo se muestra estructura. No se abre la página ni se comprueba reputación o si fue eliminada; no hay otra llamada a Gemini. No pegues enlaces privados con códigos o contraseñas.

## Actualización H-090 — Reportes en lugar de comparación

La comparación de dominios/cuatro entidades descrita previamente queda sustituida. Dentro del análisis, confirmar/corregir/pegar URL con HTTP/HTTPS y pulsar «Confirmar y consultar reportes» envía la dirección completa a Google Safe Browsing por MCP, sin abrirla. Captura ampliable y sin reparación de transcripción. Amenaza reportada/sin reportes/fallo separados, fecha, acción y atribución; no garantía de seguridad. SAFE_BROWSING_API_KEY y activación del servicio por Eric pendientes; ver README/specs/api.md. La visita/contenido/redirecciones siguen futuras, no implementadas. RF-09/CA-23/AI-058; tests/test_link_reputation.py y evidencia actual.

H-091: después de la configuración de Eric se comprueban respuestas reales en dos direcciones públicas de prueba, por MCP y HTTP local, sin visitarlas. El pendiente anterior de activación/prueba inicial queda resuelto; no acredita exhaustividad/eficacia o seguridad de otros enlaces. Evidencias en reputacion/consulta-real-mcp.json y consulta-real-http.json.


## Actualización H-103 — Direcciones sin HTTP/HTTPS

También se detectan dominios escritos sin protocolo. Antes de confirmar se muestra la dirección completa propuesta con HTTPS y se explica que el mensaje no indicaba protocolo. Puedes corregirla, incluido HTTP si corresponde al original. Esto no verifica que el dominio exista ni que sea seguro. Una dirección leída de una captura sigue requiriendo contraste visual. No se unen caracteres separados ni se navega por el destino.
