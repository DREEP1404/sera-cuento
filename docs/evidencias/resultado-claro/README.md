# Carga y resultado: comprobación de interfaz

12 de diciembre de 2026. H-083 y AI-052. Cambio de presentación desde main, independiente del PR #31 abierto.

- navegador.json: Chromium a1440/1024/768/740/390/320, dos columnas equivalentes y alineadas en escritorio, apilado en móvil, sin desbordamiento ni errores JS.
- Citas/explicaciones visibles, límites/fuentes cerrados y desplegables con teclado; referencias fijas conocidas, rechazo de IDs desconocidos y HTML literal mostrado sin crear elementos.
- Estados alto/medio/bajo, falta de información, fallo técnico y recomendaciones vacías; volver a editar y nuevo análisis. Una captura sintética comprueba carga, resultado, ampliación/Escape y conservación de la imagen al editar.
- Ocho respuestas simuladas/interceptadas en navegador; cero consultas Gemini y ninguna captura personal. Los ejemplos no son mediciones del clasificador. Capturas result-1440/result-390 y result-loading-desktop/mobile inspeccionadas.
- 61 pruebas Python aprobadas; seis pruebas Node de geometría existentes aprobadas. Una aserción textual se actualiza para comprobar el aviso de ausencia de garantía en vez del título anterior. Sintaxis JS/diff correctos.

La explicación del nivel y los hallazgos siguen siendo los devueltos por el backend. No se modifica la decisión ni se inventa un criterio para justificarla. No se prueban Safari/Firefox ni eficacia con usuarios. Los avisos del detector por Jinja/imágenes ocultas se distinguen de recursos rotos visibles; no se silencian.

H-084 / AI-053: se repitió el recorrido sobre un único cuadro sin líneas internas. Capturas y JSON actualizados; versiones anteriores conservadas por Git. Seis anchos sin overflow ni errores, citas visibles, desplegables/teclado/visor y ocho respuestas interceptadas sin Gemini. Solo CSS y documentación cambiaron en este refinamiento.

H-085 / AI-054: la presentación vigente agrupa nivel/acciones en cuadros suaves y las señales en desplegables exclusivos. Navegador: primera abierta, abrir otra cierra anterior, cerrar todas, Enter y fuentes anidadas. Se repitieron seis anchos y ocho escenarios sin overflow/errores. fallback-acordeon.json comprueba mediante simulación de propiedad ausente el comportamiento alternativo; no acredita Safari antiguo real. Capturas/JSON vigentes actualizados; no se consultó Gemini.
