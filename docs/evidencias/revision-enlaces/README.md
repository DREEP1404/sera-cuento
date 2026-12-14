# Evidencia vigente — reportes H-090

- reputacion/mcp.json: stdio real con proveedor deshabilitado identifica obtener_criterios/revisar_reputacion_enlace y ausencia de herramienta vieja; sin clave produce no_disponible, entrada inválida rechazada. No acredita respuesta Google real.
- reputacion/navegador.json: Chromium cinco anchos sin overflow/errores/solicitudes externas del navegador. Consulta local real sin clave devuelve503, no sin_reportes. Amenaza/no reportes/cuota/respuesta tardía simulados expresamente; sin Gemini/capturas personales. Capturas de estados sintéticos inspeccionadas; aviso previo se acorta después, sin cambio de distribución.
-90 pruebas Python vigentes (incluyen proveedor httpx simulado, parsers, claves/errores, tamaños, caché/vigencia/hash, confirmación/CSRF/concurrencia), seis Node del recorte. No mide exactitud o cobertura del proveedor. En esa etapa la integración Google estaba pendiente; H-091 la comprueba realmente, ver cierre siguiente.
- Detector una vez: limitaciones conocidas Jinja/stylesheet y previews ocultos dinámicos, jerarquía aparente sin CSS; cadencia del aviso acortada sin eliminar información. Sin suprimir reglas. No Safari/Firefox/usuarios.

## H-091 — Consulta real después de configurar la clave

- reputacion/consulta-real-mcp.json y consulta-real-http.json: clave detectada sin guardarla; stdio y POST/CSRF locales reales a Google. Phishing público de prueba: amenaza_reportada/SOCIAL_ENGINEERING; example.com: sin_reportes. AmbosHTTP200; TTL300s. Sin visitas a destinos, Gemini o imágenes personales.
- reputacion/fallo-inicial-real.json: primer intento esperaba JSON pero v5 entrega protobuf; falló cerrado en ambos casos. Diagnóstico alt=json dio400. Se corrige con decoder limitado al esquema y se preserva el fallo.
-100 unitarias Python (10 nuevas de formato binario) correctas; fixtures públicos observados, truncamientos/overflow/wire inválido, MIME/límites, packed/unpacked/enum futuro, cacheDuration0/duplicado/rango y transporte binario cubiertos. No instala protobuf ni otra dependencia. El navegador previamente verificado no cambia; se comprueba ahora la ruta local real completa. No eficacia/cobertura universal.

## Evidencias históricas de comparación (sustituidas, no describen la versión actual)

# Evidencia de revisión local de enlaces

- mcp-real.json: stdio real lista obtener_criterios y revisar_estructura_enlace; preserva versión del catálogo, comprueba mismatch, input inválido y cliente de coincidencia. #31 seguía abierto; no se afirma que su herramienta de orientación estuviera en main.
- navegador.json: Chromium 1440/1024/768/390/320, sin overflow/errores o solicitudes a destinos externos. Análisis de mensaje simulado; revisiones por MCP real, excepto503 y respuesta tardía simuladas identificadas. Sin Gemini ni capturas personales.
- Casos: varias direcciones, ninguna consulta sin confirmación/entidad, mismatch/match/sin referencia, edición que invalida resultado, dirección cortada, HTML literal, fallo que conserva entrada, respuesta tardía descartada, captura sintética/visor, pegar original, reinicio y destino oculto.
-89 pruebas Python (28 nuevas), seis Node existentes del recorte y sintaxis JS correctos. Se detectó que un stream sin Content-Length podía parsearse truncado; se corrige antes del formulario con cuerpo cacheado y cota estricta menor de 16 KiB. Advertencia previa de pydantic_settings/lifespan permanece sin fallos de pruebas o MCP.

Capturas inspeccionadas. Detector estático ejecutado una vez: conserva limitaciones de Jinja y preview dinámico oculto; no se silencian. No se probaron Safari/Firefox, todas las URLs posibles, eficacia o comprensión con usuarios. Es autorrevisión de Codex principal; Sonar/revisión del SHA publicado se documentan en el PR al terminar.

## H-092 — Textos breves para usuario

reputacion/textos.json y textos-390.png: comprobación sintética de títulos contextuales, aviso conservado y resultados más breves, detalles desplegables. Chromium1440/390/320 sin desbordamiento/errores/peticiones externas. No nuevas consultas al proveedor o Gemini. La comprobación inicial vio aviso anterior por caché de plantilla; reinicio/repetición correctos, sin modificar prueba para ocultarlo. Sin cambios de motor/API/CSS.


## H-103 — Dominios sin protocolo

Evidencia en dominios-sin-protocolo/navegador.json y los recortes confirmacion-1440.png / confirmacion-390.png. HTTP y extractor reales; análisis, visión y reportes simulados en receptor aislado. Un envío únicamente tras confirmar, ninguna solicitud externa. Capturas sintéticas inspeccionadas; no capturas personales ni visitas a destinos.

La lista local sera_cuento/tlds.txt procede de IANA, versión 2026121400 (14 diciembre 2026). SHA-256: 47c41b010fd56510ff46be323ab20bfd72891b15dce141a3f8dd830d4d07b44d. Solo ayuda a reconocer candidatos, no reputación, registro o disponibilidad del dominio. No se descarga durante la ejecución. Un TLD nuevo requiere actualizar la instantánea; los enlaces HTTP/HTTPS explícitos no dependen de esa lista. Las extensiones compartidas con archivos pueden seguir siendo ambiguas y requieren confirmación.
