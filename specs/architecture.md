# Arquitectura final de la primera versión

Contrastada con el código el 10 de diciembre de 2026. [Diagrama PNG](../docs/diagramas/arquitectura-final.png), [SVG](../docs/diagramas/arquitectura-final.svg) y [fuente Mermaid](../docs/diagramas/arquitectura-final.mmd). [Historial anterior](../docs/historial/specs-2026-12-10/architecture.md).

![Arquitectura final](../docs/diagramas/arquitectura-final.png)

## Componentes y flujo

1. Navegador: Flask/Jinja sirve Inicio, Guía y Privacidad, CSS, JavaScript y Poppins locales. El formulario alterna texto/captura; entrada, carga y resultado se muestran como estados excluyentes. H-078 añade recorte local opcional mediante Canvas: el usuario aplica/cancela/restaura y el File activo se usa para vista previa, envío y captura revisada. El original se conserva temporalmente solo para restaurar; no se envía junto al recorte ni se crea historial.
2. Waitress escucha en 127.0.0.1:8080 con dos hilos. Flask valida Host local, Origin cuando existe, token CSRF y una sola modalidad. Un semáforo permite un análisis simultáneo por instancia.
3. Texto: se limita a 6.000 caracteres. Captura: se comprueba PNG/JPEG, tamaño y píxeles; Pillow normaliza orientación/RGB y elimina EXIF al generar JPEG en memoria. `ocr.py` conserva un nombre histórico: usa Gemini Vision, no Tesseract.
4. La captura normalizada completa se envía a Gemini Vision para obtener `{texto, legible}`. Un resultado ilegible se trata como evidencia insuficiente; un error de servicio se trata como fallo técnico. Una transcripción que exceda 6.000 caracteres se rechaza sin truncarla.
5. `Engine` minimiza datos comunes del texto. Un cliente MCP abre un subproceso local por stdio y solicita `obtener_criterios` para la versión 2026-12-12.2. El catálogo contiene ocho indicadores. No recibe mensajes, capturas ni rutas del usuario; el entorno del subproceso filtra nombres de variables sensibles.
6. Gemini analiza y después revisa el borrador con el mismo texto protegido y catálogo. Cada salida se valida con Pydantic y reglas adicionales de evidencia literal, coherencia y límites. Es el mismo proveedor/modelo en dos pasadas, sin independencia garantizada.
7. El backend reemplaza la prosa pública por explicaciones, límites y recomendaciones controlados; preserva citas validadas e incorpora referencias del catálogo. Devuelve JSON; la interfaz presenta el resultado o el error.

Una petición de texto requiere normalmente dos llamadas a Gemini; una imagen requiere tres, contando la transcripción. Los errores pueden detener el flujo antes. No hay reintentos automáticos. Visión usa `gemini-3.1-flash-lite` fijo; análisis permite `GEMINI_MODEL` validado y usa ese mismo modelo por defecto.

## Límites de confianza

| Zona | Datos / controles | Límite real |
|---|---|---|
| Navegador → backend local | Texto o imagen no confiables, CSRF, validación de modalidad/tamaño. | No acredita quién envió el mensaje original. |
| Backend → Gemini | Texto minimizado o imagen completa normalizada; clave solo en backend. | La imagen conserva contenido visible; las políticas del proveedor son externas. |
| Backend → MCP local | Versión de catálogo por stdio, herramienta de lectura. | No es un navegador ni un agente que investiga mensajes. |
| Modelo → backend | JSON estricto y cita presente en texto protegido; textos públicos controlados. | Validar estructura/citas no demuestra clasificación correcta; puede haber errores semánticos. |
| Backend → navegador | JSON, no-store, CSP y renderizado de texto. | No constituye garantía de seguridad del enlace. |

No hay base de datos, cuentas, historial de mensajes ni almacenamiento voluntario de capturas. La recepción HTTP puede usar temporales administrados por la biblioteca. La sesión firmada de Flask conserva el token CSRF, no el mensaje. Véase [modelo de datos y ciclo de vida](../docs/modelo-de-datos.md).

## Tecnología y límites operativos

Python 3.12, Flask/Jinja, Waitress, Pillow, httpx, Pydantic y SDK MCP; versiones en requirements-lock.txt. Navegador con JavaScript y conexión del servidor a Gemini. El cliente REST no sigue redirecciones ni hereda proxies del entorno. MCP tiene timeout exterior de 20 s; análisis HTTP de 35 s con conexión de 10 s; visión de 45 s con conexión de 10 s. Estos valores por operación no son una promesa de tiempo total.

La coordinación del producto está implementada en Python. Los agentes de desarrollo que participaron no son agentes autónomos ejecutándose dentro de la aplicación. El recomendador es un catálogo, no una tercera inferencia generativa.

## Diferencias frente a la propuesta inicial

| Propuesta | Implementación final |
|---|---|
| OCR local Tesseract | Gemini Vision y Pillow; requiere internet y envía la captura. |
| Cuatro roles lógicos de IA | Coordinador Python, dos pasadas de Gemini y recomendaciones de catálogo. |
| SQLite opcional | Sin base de datos ni historial aprobado. |
| Proveedor por definir | Gemini REST; credencial de usuario fuera del repositorio. |
| Desarrollo/publicación por decidir | Demo únicamente local; código en GitHub no equivale a servidor público. |

Se conserva [el diagrama inicial aportado](../docs/diagramas/arquitectura-inicial-propuesta.png) como propuesta histórica, con su título original «Alerta Digital Panamá». No representa el nombre ni el funcionamiento actuales, ni acredita aprobación docente. Los archivos Excalidraw enviados por Eric no constan como fuentes editables en este repositorio.

La ayuda «Cómo funciona» se conserva en [el manual de uso](../docs/guia-de-uso.md), con las capturas originales. La ruta antigua redirige al inicio; no se ha implementado una pantalla sustituta.

## Reportes de amenazas integrados (H-090)

El diagrama del analizador permanece válido. Este flujo opcional no llama Gemini ni abre la página sospechosa:

```mermaid
flowchart LR
  A[Resultado y enlaces literales] --> B[Confirmar dirección y envío a Google]
  B --> C[POST local: CSRF y validación]
  C --> D[Cliente MCP stdio y caché técnica]
  D --> E[revisar_reputacion_enlace]
  E --> F[Google Safe Browsing v5: endpoint fijo]
  F --> G[Validar respuesta y vigencia]
  G --> H[Reporte, sin reportes o fallo en misma pantalla]
```

link_structure.py conserva solo extracción/validación de entrada; se eliminan catálogo y comparación. link_reputation.py consulta el endpoint Google fijo, limita respuesta y respeta caché temporal; no recibe instrucciones del mensaje. link_client.py valida respuesta MCP por esquema/hash/vigencia sin volver a consultar el proveedor. Clave específica externa al repositorio. No fallback favorable.

Editar dirección/nuevo análisis cancela la espera del navegador e invalida respuesta tardía; puede que una consulta que ya recibió el backend termine, sin aplicar ese resultado a la entrada nueva. URL inspeccionada no clicable, fuentes informativas fijas. Aviso de transferencia visible antes de confirmar; Privacidad conserva tres pautas e incorpora Safe Browsing. Sin otra pantalla, cambios de Gemini, dependencias o clasificación. Integración futura de #31 debe conservar herramientas de ambos PR.

H-091 — Formato real: v5 devuelve application/x-protobuf aunque su referencia muestre representación JSON; alt=json dio400 en diagnóstico y no se incorpora. safe_browsing_wire.py decodifica solo SearchUrlsResponse/ThreatUrl/Duration, con longitudes/varints/tipos/repeticiones/campos acotados, sin recursión o dependencias. Admite también application/json para compatibilidad; MIME ajeno o protobuf incompleto falla cerrado. Se preservan límites64KiB, enums futuros como otra amenaza y cacheDuration. API pública .2 permanece igual. Evidencia real MCP/HTTP200 para ensayo phishing y example.com, sin visitar destinos.


[Diagrama final editable en Excalidraw](../docs/diagramas/arquitectura-final.excalidraw). Contiene elementos nativos, sin incluir orientación posterior ni navegación por destinos sospechosos (H-101).
