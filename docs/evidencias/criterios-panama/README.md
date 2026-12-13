# Ajuste contextual panameño y enlaces detectados

- `gemini-real.json`:13mensajes sintéticos, proveedor Gemini real, catálogo real por MCP stdio.12expectativas coinciden a la primera; PA-01 agota tiempo. No medición representativa.
- `reintento-arroz.json`: único reintento dirigido tras timeout, resultado bajo. No reemplaza ni borra el fallo inicial.
- `navegador.json` y `comprobar-interfaz.js`:18combinaciones320/390/1440, backend simulado exclusivamente para interfaz. Cero consultas a Google/Gemini, errores o overflow. Captura sintética mínima; archivos PNG muestran resultados móviles con/sin dirección. No se usaron capturas personales.
- Reproducción de evaluación real: desde raíz, `PYTHONPATH=.` y Python de la venv ejecutando `docs/evidencias/criterios-panama/evaluar.py`; consume cuota y debe ejecutarse deliberadamente. No es parte de la suite offline. Navegador: Playwright CLI `run-code --filename` con app8080; adaptar rutas absolutas de capturas al equipo antes de repetir.
- Suite offline:100pruebas unittest y10Node (incluye ciclo de vida del panel). No acredita comportamiento universal de Gemini.

Fuentes oficiales, distinción de patrones/reglas y límites en investigación/criterios/fuentes; expectativas en tests/fixtures/criterios-panama.json. Versiones previas conservan su historia. Revisión material del diff: Codex principal; no revisión independiente ni aprobación humana atribuida.
