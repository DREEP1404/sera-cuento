# Comprobación de entregables finales

Registrado: 2026-12-10T19:20:21-05:00; America/Panama. Solicitud H-063, trabajo AI-036. Base de la rama: a5d4e2c. Responsable de redacción, verificación y revisión: asistente principal Codex; sin delegación ni aprobación humana inferida.

## Alcance y comprobaciones ejecutadas

- 60 pruebas existentes: `python -W error::ResourceWarning -m unittest discover -s tests -q`, OK en 1.096 s. Ejecutadas con `.venv/Scripts/python.exe` desde el repositorio; no se consulta Gemini. La automatización está en tests, sin añadir un servicio CI.
- `node --check sera_cuento/static/app.js` y `node --check sera_cuento/static/guia.js`: salida correcta, sin cambios JavaScript.
- Comparación SHA-256 de los 42 archivos de sera_cuento y tests (excluye __pycache__): sin cambios respecto al comienzo de esta unidad. Manifest en [verificacion-entregables.json](verificacion-entregables.json).
- Cinco specs anteriores y matriz académica: contenido igual a la base a5d4e2c tras normalizar finales de línea para la comparación; copias preservadas antes de sustituirlas.
- Diagrama final PNG inspeccionado visualmente; ajustes de encaje realizados. SVG XML parseado correctamente; Mermaid editable incluido. La imagen de propuesta inicial es idéntica por SHA-256 al archivo aportado.
- Revisión documental contra engine.py, schemas.py, provider.py, ocr.py, __init__.py y mcp_server.py: entradas, errores, campos opcionales, límites, llamadas, catálogo MCP y ciclo de vida reflejados sin cambiar contratos.
- Estado remoto de issues comprobado con gh: #1–18 cerradas; #6, #17, #18 NOT_PLANNED; las restantes COMPLETED. No se crean ni eliminan issues.

## Revisión y pull request

Rama: `docs/entregables-finales`. [Pull request #19](https://github.com/DREEP1404/sera-cuento/pull/19), base main a5d4e2c. Commits iniciales b225074 (modelo/arquitectura/specs) y eaecdbd (índice/atribución/evidencias). [Revisión inicial COMMENT](https://github.com/DREEP1404/sera-cuento/pull/19#pullrequestreview-6290730475) anclada a eaecdbd: sin hallazgos bloqueantes; pidió sustituir el enlace general por referencias concretas al PR y revisión. Ese ajuste se realiza en un tercer commit documental.

Revisor material: Codex, asistente principal que también redactó los documentos. Publicación mediante la cuenta conectada de Eric; no es aprobación humana ni revisión independiente. El SHA final recibirá una segunda revisión COMMENT antes del merge normal, con verificación de que el head no cambió. El [historial del PR](https://github.com/DREEP1404/sera-cuento/pull/19) acredita el SHA, orden de revisión, resultado y fecha de integración, evitando simular un merge antes de que ocurra.

Comprobaciones editoriales adicionales: 76 enlaces locales vigentes y 38 referencias a funciones de prueba comprobados; `git diff --check` del diff completo correcto. Las comprobaciones se realizan en esta unidad; la suite se ejecutó una sola vez, sin repeticiones innecesarias.

## Límites y pendientes reales

No se reevalúa Gemini ni se envían capturas personales. El cierre documental no implica nueva evidencia de precisión, cuotas o disponibilidad del proveedor. No se modifica la interfaz, por lo que las comprobaciones visuales de las cuatro páginas y del flujo siguen siendo las históricas de AI-031/AI-032. Las copias históricas conservan enlaces relativos de su ubicación original: se consultan como archivo, no como índice vigente.

No hay revisión humana del nuevo contenido acreditada, aprobación del profesor, envío en Teams ni exposición realizada. Eric debe revisar el contenido y realizar esas acciones académicas. Las limitaciones conocidas del producto continúan vigentes: clasificación no validada con muestra representativa, errores visuales, posible selección contextual incorrecta de I-05 y dependencia de Gemini. No se añaden funciones para resolverlas en esta entrega.
