# Comprobación de orientación posterior

12 de diciembre de 2026; H-080/H-081, AI-051. Ejecución local sin Gemini ni capturas personales.

- `mcp-real.json`: lista real de las dos herramientas por stdio, catálogo anterior conservado, orientación y rechazos de categoría/versión inválida; POST Flask real conectado a MCP.
- `navegador.json`: Chromium, cuatro rutas y seis anchos (1440/1024/900/768/390/320), sin desbordamiento ni errores de página. Selección vacía, selección múltiple, carga, plan que reemplaza formulario, fuentes, volver conservando opciones y reintento después de 503 interceptado. Las consultas exitosas atraviesan MCP real; el 503 es una simulación identificada. Cero llamadas a /api/analizar.
- Imágenes escritorio/móvil de selección y plan, inspeccionadas visualmente. No representan un caso personal ni acreditan efectividad de los consejos.
- Python: 86 pruebas aprobadas, 25 nuevas incluyendo las 63 combinaciones y seguridad/errores. Node: 6 pruebas existentes del recorte aprobadas. `node --check` del nuevo JS y `git diff --check` correctos.

Revisión independiente de `/root/revision_orientacion`: sin defectos accionables en Python/contratos JS; ejecutó por separado las 25 pruebas nuevas. Su observación de mostrar la instrucción del servidor ante 403 se corrigió. No se atribuye revisión humana a Eric. Advertencia existente de pydantic_settings sobre la anotación lifespan observada, sin fallos de pruebas o MCP; dependencias conservadas.

Límites: no se probó Safari/Firefox, no hay evaluación con usuarios ni demostración de recuperación de cuentas/dinero. El detector estático de interfaz no añadió observaciones; mantiene limitaciones conocidas por Jinja/preview dinámico ajenas a esta función. El estado de Sonar y la revisión del SHA publicado se registran en el PR, después de consultarlos.

Recomprobación posterior a Sonar: `comprobacion-final.json` acredita MCP real HTTP200, output de carga visible, selección con Espacio, envío con Enter y foco en el título del resultado, sin errores de página. Las25pruebas nuevas y suite86fueron repetidas tras mover el manejo del descriptor; sin regresiones.
