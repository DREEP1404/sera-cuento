# Historial de cambios

## 2026-12-14 — Dominios sin protocolo (H-103)

- Corrige la extracción y la presentación de dominios sin HTTP/HTTPS, incluidos enlaces en transcripciones.
- Propone HTTPS visible y editable antes de confirmar, conservando el protocolo explícito cuando existe. Sin cambio de riesgo, API, dependencias o navegación por destinos.
- Amplía pruebas de extracción, contrato HTTP, UI y navegador con servicios simulados.

## 2026-12-12 — Reportes de phishing/malware (H-090)

- Sustituye comparación/cuatro entidades por Google Safe Browsing v5 mediante MCP revisar_reputacion_enlace; sin abrir destinos. Confirmación del envío de URL completa y Privacidad actualizada, sin nueva pantalla o dependencias.
- Tres estados claros, amenaza y acción/ausencia de reportes/fallo, atribución/fecha y caché técnica; sin etiqueta seguro ni modificar riesgo. Clave propia y prueba real pendientes de configuración humana.

## 2026-12-12 — Estructura y comparación de enlaces (H-089)

- Confirmación/corrección o enlace original, selección de entidad y revisión en el mismo resultado. Candidatos de la entrada/transcripción existente, sin otra llamada Gemini.
- Herramienta MCP real con validación estricta, tres estados de correspondencia, fuentes y límites; sin visitas ni reputación, puntuaciones o cambios de clasificador.
- Captura ampliable, cancelación de resultados tardíos y errores recuperables. Dependencias conservadas.

## 2026-12-12 — Carga y resultado más claros (H-083)

- Mensaje de carga breve sin rótulo en mayúsculas ni advertencia repetida.
- Resultado dividido en nivel/explicación, acciones, señales y entrada/límites; citas y explicaciones visibles, límites/fuentes desplegables.
- Ajuste H-087: estado indeterminado sin títulos repetidos y cuadro completo con color de su nivel.
- Ajuste H-086: apertura/cierre suaves de señales, respetando movimiento reducido y teclado.
- Ajuste H-085: cuadros suaves para nivel/acciones y señales desplegables exclusivas; se conserva un cuadro principal sin rayas divisorias.
- Ajuste H-084: un único cuadro exterior sin divisores internos; presentación adaptable y referencias conocidas del catálogo; sin modificar clasificador, APIs ni dependencias. Revisión de enlaces continúa en planificación.


## 2026-12-11 — Marco de recorte móvil y ajustable (H-079)

- Arrastre desde el centro y desde las cuatro esquinas; ajuste por flechas/Mayús y campos numéricos, con límites y cancelación del gesto.
- Clics/toques sin arrastre conservan el área. Seis pruebas geométricas nuevas y comprobación de exportación real por gesto. [Evidencias](docs/evidencias/recorte/esquinas.json).


## 2026-12-11 — Recorte local de capturas (H-078)

- Editor con ratón/dedo y ajuste numérico, aplicar/cancelar/restaurar original. Vista previa, envío y resultado utilizan el mismo archivo activo; solo se envía al pulsar Analizar.
- Límites y fallos de exportación controlados; el recorte no oculta datos que permanezcan dentro. API, proveedor y dependencias conservados. [Evidencias](docs/evidencias/recorte/checks.json).


## 2026-12-11 — Aviso de captura descartable (H-077)

- X en el aviso celeste, sin repetirlo durante el mismo borrador. Se restablece al regresar del resultado, empezar otra revisión o volver desde otra página.
- Cierre con teclado, foco y descripción accesible ajustados; sin persistir la decisión ni cambiar el envío a Gemini. [Comprobaciones](docs/evidencias/aviso-captura/checks.json).


## 2026-12-11 — Footer gris compartido (H-075)

- Pie adaptable con enlaces a Inicio, Guía y Privacidad, mención de Gemini y límites del análisis. Las tres pautas de Privacidad permanecen intactas.
- 61 pruebas aprobadas y verificación en navegador a cinco anchos. [Evidencias](docs/evidencias/footer-gris/checks.json).


## 2026-12-11 — Capturas ampliables y títulos alineados (H-073)

- Imagen y archivo en el propio recuadro de subida, con Cambiar/Quitar/Ampliar. Visor con X y Escape antes del envío y desde el resultado; fondo oscuro y borroso.
- Separación superior común en Inicio, Guía y Privacidad. Carrusel y funcionamiento del análisis conservados.
- 61 pruebas aprobadas y controles de navegador con fixture sintético/respuestas simuladas. [Evidencias](docs/evidencias/visor-capturas/checks.json). Recorte registrado solo como propuesta PF-04.


## 2026-12-10 — Cómo funciona pasa a documentación (H-072)

- Manual de uso con tres capturas en docs/guia-de-uso.md y enlace desde README; archivos originales conservados como historia.
- Ayuda retirada del menú; dirección antigua redirige al inicio. Inicio/Guía/Privacidad y su indicador permanecen operativos.
- Recuperación y revisión de enlaces documentadas solo como propuestas; no se programan todavía. 61 pruebas aprobadas y traslado verificado.

## 2026-12-10 — Semántica accesible del carrusel (H-071)

- Corregidos los tres patrones role=group señalados por SonarCloud del PR #24 mediante artículos nativos y fieldset/legend para sus controles; contenido y aspecto conservados.
- 60 pruebas aprobadas y navegación/nombres accesibles comprobados en cinco anchos; sin modificar reglas del analizador estático.

## 2026-12-10 — Cierre de la guía con orientación adicional (H-070)

- Pregunta «¿Tienes dudas sobre un mensaje que recibiste?» completamente en negrita.
- Sexta tarjeta explica que las formas de engaño cambian y aconseja hacer una pausa, verificar por otra vía y buscar apoyo. Conserva cinco capturas y seis posiciones en el carrusel.
- [Escritorio](docs/evidencias/guia-sexta/guia-1440.png), [móvil](docs/evidencias/guia-sexta/guia-390.png), [comprobaciones](docs/evidencias/guia-sexta/checks.json).

## 2026-12-10 — Esqueleto inicial y raya del navbar (H-069)

- Skeleton de la estructura real de cada pantalla durante su preparación, sin círculo ni fundido global.
- Fondo activo del navbar sustituido por raya que viaja entre etiquetas; movimiento reducido y alternativas sin JS/storage.
- #20/#21 integrados por Eric y comprobados. #22 descartado, cerrado sin merge y conservado como historial. Esta alternativa parte de main.
- [Esqueleto](docs/evidencias/esqueleto-navbar/esqueleto-privacidad.png), [recorrido normal](docs/evidencias/esqueleto-navbar/normal-filmstrip.png), [reducido](docs/evidencias/esqueleto-navbar/reduced-filmstrip.png), [comprobaciones](docs/evidencias/esqueleto-navbar/checks.json), [revisión](docs/evidencias/esqueleto-navbar/revision.json).

## 2026-12-10 — Privacidad en dos columnas (H-065/H-067)

- Texto distribuido en dos mitades sobre 900 px y una columna en pantallas pequeñas; título y retorno a ancho completo.
- Conservado el recuadro celeste de condiciones de Gemini y todo el contenido anterior. Sin cambios de análisis ni animación entre páginas.
- Comprobación visual a ocho anchos: [escritorio](docs/evidencias/privacidad-split-1440.png), [móvil](docs/evidencias/privacidad-split-390.png).

## 2026-12-10 — Aviso de orientación en inicio (H-064)

- Retirado el bloque «¿Sabías que…?» con el dato estadístico.
- Pasos, límites y disponibilidad trasladados a ese espacio, sin duplicar el bloque inferior; disposición adaptable a una columna.
- Formulario y análisis conservados. 60 pruebas aprobadas y revisión visual a siete anchos, sin Gemini. Capturas: [escritorio](docs/evidencias/inicio-orientacion-1440.png) y [móvil](docs/evidencias/inicio-orientacion-390.png).

## 2026-12-10 — Entregables finales (H-063)

- Especificaciones activas contrastadas con el código; copias anteriores conservadas en docs/historial.
- Modelo final de datos temporales y arquitectura editable/exportada; comparación con la propuesta inicial.
- Índice académico, atribución de contribuciones y evidencia de pruebas/revisión mediante rama y PR.
- Sin cambios de código de aplicación, pruebas existentes, dependencias o funcionalidades.

## 2026-12-10 — Consolidación y publicación del trabajo previo (H-061/H-062)

Los commits siguientes agrupan trabajo acumulado; su fecha de Git es la fecha real de consolidación, no la fecha de cada intervención previa. No se reconstruyó un historial ficticio.

| Commit | Área consolidada |
|---|---|
| 7074e0f | Dependencias y arranque local. |
| c5123cd | Investigación, criterios, escenarios y especificaciones. |
| ed93004 | Coordinación Gemini, catálogo MCP y pruebas. |
| b36177b | HTTP Flask y transcripción de capturas con Gemini Vision. |
| f603707 | Logo, capturas reales y Poppins local. |
| a1cd3a8 | Interfaz adaptable, guía, ayuda, privacidad y estados del analizador. |
| abc78fd | Skills locales e instrucciones de trabajo. |
| 711d572 | Decisiones, evaluaciones y registro de la consolidación. |
| a5d4e2c | Autorización y publicación del historial existente en main. |

## 2026-12-02 — Repositorio inicial

`6f9395d`: commit inicial. No se atribuye su autoría material a partir del nombre configurado en Git. Para fechas y participación previas a la consolidación, consultar [registro humano](docs/decisiones-y-participacion.md) y [AI log](specs/ai-log.md).

## 2026-12-12 — Textos globales más claros (H-094)

- Avisos, privacidad, guía, footer, errores y prosa del resultado simplificados; se retira plantilla info.html antigua no referenciada. Sin modificar comportamiento, criterios, prompts, citas, niveles o contratos.
- PR separado sobre #33, con100Python/seisNode y comprobación de invariantes/navegador; historial documental anterior se conserva.


## 2026-12-12 — Ajuste contextual panameño y enlaces detectados (H-099)

- Panel de revisión oculto por completo si no hay direcciones; reinicio limpia consultas anteriores. Corrección/confirmación se conserva tras detectar un candidato.
- Catálogo 2026-12-12.2: saludos/frases cotidianas, código ambiguo, Yappy explicado, token bancario, anticipo de préstamo/plaza pública y cuenta prestada. Ocho indicadores, sin puntuación ni navegación; cinco fuentes panameñas originales y reglas propias diferenciadas.
-100 pruebas Python y10JavaScript correctas;13casos sintéticos Gemini:12coincidencias iniciales y un timeout, cuyo reintento separado fue bajo.18combinaciones de navegador sin errores/overflow, con backend simulado para interfaz. No imágenes personales.
- Referencias de versión y diagrama final actualizados para incluir la consulta de reportes Google Safe Browsing ya implementada.


## 2026-12-12 — Diagrama final de Excalidraw (H-101/H-102)

- Fuente editable nativa con77elementos y estilo manuscrito de la referencia de Eric; PNG/SVG exportados desde el editor. Imagen inicial de Excalidraw preservada sin alteraciones.
- Diagrama sincronizado con Gemini Vision, dos pasadas, catálogo MCP y reportes de enlaces. Sin nuevas funcionalidades o publicación del lienzo.
