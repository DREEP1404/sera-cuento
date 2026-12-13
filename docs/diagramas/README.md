# Diagramas de arquitectura

- [Arquitectura final editable de Excalidraw](arquitectura-final.excalidraw): fuente principal para editar y presentar,77elementos nativos (cuadros, textos manuscritos y flechas vinculadas), sin imagen de fondo. Abrir desde el menú de Excalidraw o arrastrar al lienzo; desagrupar cuadro/etiquetas si se desea editarlos por separado.
- [PNG final](arquitectura-final.png) y [SVG final](arquitectura-final.svg): exportados desde el propio Excalidraw, con la misma escena y estilo manuscrito. Inspeccionados visualmente. No son un segundo diseño.
- [Planteamiento inicial en Excalidraw](arquitectura-inicial-excalidraw.png): imagen original que Eric aportó en H-102, copiada sin alterar contenido (SHA-256 comprobado). Es la referencia visual de la versión final; no se dispone del archivo editable inicial.
- [Propuesta funcional anterior](arquitectura-inicial-propuesta.png): archivo aportado anteriormente, conservado como antecedente sin sustitución ni recreación.
- [Mermaid](arquitectura-final.mmd): representación textual técnica del mismo flujo; no es la fuente visual de la presentación.

El final representa código implementado: Flask/Waitress local, preparación y recorte de imagen, Gemini Vision, dos pasadas de análisis, MCP stdio obtener_criterios y revisar_reputacion_enlace, consulta Google Safe Browsing únicamente tras detectar y confirmar dirección. Sin orientación posterior integrada ni visitas a destinos.

La captura completa activa se envía al proveedor de visión antes de minimizar texto. No hay anonimización garantizada ni historial propio. Los resultados no confirman identidad, fraude o seguridad de un enlace.

Especificación y diferencias respecto del planteamiento inicial: [architecture.md](../../specs/architecture.md). No se publicó el lienzo ni se activó colaboración. Eric autorizó expresamente abrir este diagrama técnico en el editor web para comprobarlo; PNG/SVG proceden de sus acciones de exportación.
