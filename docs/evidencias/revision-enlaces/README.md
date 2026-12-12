# Evidencia de revisión local de enlaces

- mcp-real.json: stdio real lista obtener_criterios y revisar_estructura_enlace; preserva versión del catálogo, comprueba mismatch, input inválido y cliente de coincidencia. #31 seguía abierto; no se afirma que su herramienta de orientación estuviera en main.
- navegador.json: Chromium 1440/1024/768/390/320, sin overflow/errores o solicitudes a destinos externos. Análisis de mensaje simulado; revisiones por MCP real, excepto503 y respuesta tardía simuladas identificadas. Sin Gemini ni capturas personales.
- Casos: varias direcciones, ninguna consulta sin confirmación/entidad, mismatch/match/sin referencia, edición que invalida resultado, dirección cortada, HTML literal, fallo que conserva entrada, respuesta tardía descartada, captura sintética/visor, pegar original, reinicio y destino oculto.
-89 pruebas Python (28 nuevas), seis Node existentes del recorte y sintaxis JS correctos. Se detectó que un stream sin Content-Length podía parsearse truncado; se corrige antes del formulario con cuerpo cacheado y cota estricta menor de 16 KiB. Advertencia previa de pydantic_settings/lifespan permanece sin fallos de pruebas o MCP.

Capturas inspeccionadas. Detector estático ejecutado una vez: conserva limitaciones de Jinja y preview dinámico oculto; no se silencian. No se probaron Safari/Firefox, todas las URLs posibles, eficacia o comprensión con usuarios. Es autorrevisión de Codex principal; Sonar/revisión del SHA publicado se documentan en el PR al terminar.
