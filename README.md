# ¿Será Cuento?

Primera versión local de una aplicación universitaria de orientación sobre posibles estafas digitales en Panamá. Acepta texto o captura PNG/JPEG; presenta riesgo orientativo, evidencia, explicación, límites y recomendaciones en español. Bajo no significa seguro.

## Revisión opcional de enlaces

Desde el resultado del análisis se puede confirmar/corregir una dirección o pegar el original y elegir Banco General, Banistmo, Caja de Ahorros, UTP u Otra. La herramienta MCP revisar_estructura_enlace separa estructura y compara con referencias locales; no abre destinos ni consulta reputación, DNS, certificados o disponibilidad. No añade llamadas Gemini ni cambia el riesgo del mensaje.

Hasta8candidatos HTTP/HTTPS/www y 2.048 caracteres por dirección. Unicode en host requiere representación ASCII; para dominios ajenos al catálogo se muestra host completo, sin adivinar dominio registrable. Pegar manualmente sigue disponible si no se detecta el enlace. [Uso](docs/guia-de-uso.md), [API](specs/api.md), [fundamento](docs/investigacion/revision-estructura-enlaces.md) y [evidencia](docs/evidencias/revision-enlaces/README.md).

## Estado actual

Web Flask/Jinja con CSS/JavaScript propios; extracción de capturas mediante Gemini con visión; Gemini por internet; consulta real de ocho criterios versionados mediante MCP por stdio. La interfaz está adaptada al boceto de Stitch y utiliza el logo aportado por Eric, con cabecera gris oscuro y páginas informativas locales. El trabajo previo se consolidó por áreas y se publicó en main con autorización de Eric. Los entregables finales se gestionan en la rama docs/entregables-finales mediante [PR #19](https://github.com/DREEP1404/sera-cuento/pull/19) y revisión registrada. La aplicación continúa siendo local; no se ha desplegado en un servicio público.

Las verificaciones y limitaciones se mantienen en [evidencias de primera versión](docs/evidencias/primera-version.md). No son un estudio de exactitud del clasificador ni validación del profesor.

## Iniciar en esta computadora

Desde PowerShell, en la carpeta del repositorio:

```powershell
.\.venv\Scripts\python.exe -m sera_cuento
```

Abre http://127.0.0.1:8080 y conserva la terminal abierta. Ctrl+C cierra el servidor. Alternativamente, ejecuta iniciar.ps1 desde PowerShell. El servidor Waitress escucha solo en loopback; no se utiliza modo debug.

## Preparar otro entorno

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

El lock corresponde al entorno Windows/Python 3.12 verificado; requirements.txt describe dependencias directas. Revisa compatibilidad para otro sistema. La versión actual no necesita Tesseract: Gemini recibe imágenes normalizadas en memoria, sin metadatos EXIF, para transcribir el texto. El motor instalado anteriormente no se desinstaló.

Configura GEMINI_API_KEY como variable de usuario de Windows o entorno del proceso. El adaptador lee la variable y, en Windows, consulta el registro del usuario si la sesión todavía no la heredó. Nunca pegues claves en código, issues, capturas o registros. No se necesita .env para esta versión. Modelo por defecto: gemini-3.1-flash-lite.

## Usar la demo

Consulta [Cómo funciona: manual de uso con capturas](docs/guia-de-uso.md).

1. Elige texto o captura; conserva contexto y usa ejemplos sintéticos.
2. Texto de hasta 6.000 caracteres; una imagen de hasta 5 MiB y 12 millones de píxeles.
3. Pulsa Analizar mensaje. Se ejecuta análisis y revisión; el tiempo depende de la API.
4. Lee la evidencia, sus límites y la recomendación. Falta de evidencia y fallo técnico se muestran por separado, ambos indeterminados.
5. Una entrada vacía o inválida se rechaza sin asignar riesgo.

Se intenta proteger datos comunes antes de enviar texto a Gemini, pero el enmascaramiento es heurístico e incompleto. La captura se envía a Gemini antes de enmascarar el texto: retira sus datos personales antes de cargarla. Eliminar EXIF no oculta el contenido visible. No hay historial ni base de datos; pueden existir temporales administrados por la recepción HTTP. El proveedor tiene su propia política de datos. No se visitan enlaces del mensaje.

## Pruebas

```powershell
.\.venv\Scripts\python.exe -W error::ResourceWarning -m unittest discover -s tests -v
```

Las seis pruebas de geometría del recorte se ejecutan con Node.js, solo para desarrollo y sin paquetes adicionales:

```powershell
node --test tests/capture-crop.test.cjs
```

La suite usa dobles de proveedor/OCR: no consume API ni requiere clave. Las pruebas reales de Gemini/MCP/OCR se reportan separadamente, con fallos conservados. No se usa una salida simulada como si fuese una respuesta real.

## Organización

- sera_cuento/: web, OCR, coordinador, proveedor, contratos y catálogo MCP.
- tests/: contratos HTTP, coordinación y OCR.
- specs/: outcome, architecture, business-rules, api, acceptance-criteria y ai-log.
- docs/investigacion/: fuentes, criterios y casos sintéticos.
- docs/evidencias/: resultados y limitaciones de verificación.
- [Decisiones y participación](docs/decisiones-y-participacion.md), [backlog](docs/backlog.md), [evolución futura](docs/propuestas-futuras.md) y [guía académica](docs/requisitos-academicos.md).

No hay dataset representativo ni eficacia demostrada. PWA e inspección de enlaces sospechosos siguen como propuestas futuras.

## Cambio H-043: extracción visual remota

Una llamada de visión transcribe, y las dos llamadas de análisis/revisión siguen validando el texto preparado. Más llamadas implican mayor cuota/latencia. La evidencia se contrasta con la transcripción, no directamente con los píxeles; errores de visión siguen siendo posibles. No se visitan enlaces ni autentican logos.


## Historial de consolidación

Los commits de consolidación se crean el 10 de diciembre de 2026, con sus fechas reales. Agrupan trabajo acumulado previamente; no representan que todo se desarrolló ese día ni reconstruyen commits retroactivos. Los registros existentes en docs/decisiones-y-participacion.md y specs/ai-log.md conservan las fechas documentadas de las intervenciones.

La interfaz actual utiliza Poppins alojada localmente y estilos adaptables. El inicio muestra los pasos y el aviso de orientación junto al formulario; el dato estadístico anterior fue retirado por petición de Eric (H-064). Las skills de diseño están dentro de .agents/skills, con procedencias fijadas en sources.json; son herramientas de desarrollo, no dependencias del servidor.

## Entregables y documentación vigente

- [Matriz académica y evidencias](docs/requisitos-academicos.md).
- [Modelo de datos](docs/modelo-de-datos.md) y [arquitectura final](specs/architecture.md) ([PNG](docs/diagramas/arquitectura-final.png), [SVG](docs/diagramas/arquitectura-final.svg), [fuente editable](docs/diagramas/arquitectura-final.mmd)).
- [Alcance](specs/outcome.md), [reglas](specs/business-rules.md), [API y MCP](specs/api.md), [aceptación](specs/acceptance-criteria.md).
- [Historial de cambios](CHANGELOG.md), [atribución humano/agente](docs/trazabilidad.md), [AI Development Log](specs/ai-log.md).
- [Comprobación y PR de cierre](docs/evidencias/cierre-entregables.md). Las versiones anteriores están en [historial documental](docs/historial/README.md).

Los errores técnicos, límites de transcripción y ausencia de validación representativa siguen documentados. La aprobación del profesor y el envío de la entrega no se infieren del cierre de issues o de este índice.
