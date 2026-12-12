# Consulta de reportes de enlaces — estado vigente H-090

Eric descarta la comparación de dominios; las referencias anteriores se conservan debajo como investigación histórica. La integración actual consulta Google Safe Browsing v5 sin abrir destinos.

Fuentes originales consultadas el 12 de diciembre de 2026:
- https://developers.google.com/safe-browsing/reference/rest/v5/urls/search : GET endpoint fijo, hasta50URLs (la app envía una),200 vacío significa sin coincidencias, no404; cacheDuration debe respetarse con y sin amenazas. Las coincidencias pueden ser expresiones de host/ruta, no idénticas a la URL enviada.
- https://developers.google.com/safe-browsing/reference : urls.search envía dirección en claro al proveedor; hashes.search requiere canonización/expresiones/caché más complejos y no se implementa.
- https://developers.google.com/safe-browsing/reference/Appropriate.Usage : APIs gratuitas/no comerciales con cuotas, advertencias calificadas, atribución y explicación de falsos positivos/negativos.
- https://developers.google.com/safe-browsing/terms : avisar antes de uso, no mostrar como inseguro un reporte sin actualización dentro de30min; Google puede usar/compartir URLs y datos asociados. No se promete confidencialidad o retención cero del proveedor.
- https://developers.google.com/safe-browsing/reference/rpc/google.security.safebrowsing.v5 : enums de amenaza; phishing dentro de SOCIAL_ENGINEERING.

Reglas propias: tres estados y acciones breves; no etiqueta seguro, porcentaje o cambio de riesgo. HTTP/HTTPS explícito, sin credenciales/ambigüedad y longitud2.048. Fuente fija y versión .2, caché128 en memoria por hash sin URL en claro; no alertas mayores30min aunque TTL proveedor siga vigente. Confirmación previa de envío, no consultas automáticas desde la captura, no mensaje/captura al servicio.

Pendientes de evaluación: eficacia/cobertura con usuarios/datos representativos. H-091 resuelve clave/activación y primera prueba real de API, conservando el fallo inicial de formato y la corrección binaria. Pruebas simuladas verifican contratos, no reputación real ni exhaustividad. No abrir páginas, seguir redirecciones o comprobar existencia. El servicio puede no conocer un fraude nuevo y puede marcar erróneamente una página legítima.

## Historial de la propuesta de comparación (sustituida)

# Fundamento de la revisión estructural

H-088/H-089; referencias verificadas el 12 de diciembre de 2026. Catálogo/algoritmo 2026-12-12.1. Herramienta local determinista; no verifica reputación o estado remoto de la página.

| Entidad | Dominio base documentado | Fuente original |
|---|---|---|
| Banco General | bgeneral.com | [Seguridad](https://www.bgeneral.com/personas/seguridad/) |
| Banistmo | banistmo.com | [Personas](https://www.banistmo.com/personas) |
| Caja de Ahorros | cajadeahorros.com.pa | [Portal oficial](https://www.cajadeahorros.com.pa/) |
| UTP | utp.ac.pa | [Inicio, con servicios/subdominios enlazados](https://utp.ac.pa/inicio) |

Las páginas respaldan esas referencias, no una lista exhaustiva de dominios, terceros, subsidiarias ni la seguridad de cada recurso. Enlaces oficiales que usan otro proveedor pueden no coincidir; no se acusa fraude por ello. La comparación estructural de subdominios no comprueba su administración, contenido ni integridad.

## Base técnica y reglas propias

[Python 3.12 urllib.parse, URL parsing security](https://docs.python.org/3.12/library/urllib.parse.html#url-parsing-security) advierte que separar componentes no valida seguridad y puede diferir de un navegador. Se añaden validaciones conservadoras: caracteres/espacios, esquemas, hostASCII, etiquetas, puertos, IP y truncamiento. No se abre ni resuelve ningún destino. Comparación exacta o sufijo con punto; no usar una mera subcadena del nombre.

La lista pequeña, límite2.048, máximo8candidatos, confirmación, tres estados y textos son decisiones del proyecto, no probabilidades validadas. Solo se detectan prefijos HTTP/HTTPS/www; no se garantizan todas las direcciones ni una transcripción exacta. Puntuación adyacente se conserva para revisión humana. Host conUnicode se rechaza sin sustituir letras; xn-- no se etiqueta automáticamente como fraude. No hay PSL: se muestra host completo de direcciones ajenas al catálogo y solo se separa subdominio respecto de una referencia conocida.

## Límites y evaluación pendiente

No se afirma que un enlace sea seguro, que un dominio diferente sea fraudulento, que el remitente sea quien dice o que una página exista/haya cambiado. Tampoco se interpreta una consulta fallida como ausencia de reportes. Hay que mantener el catálogo/fuentes versionados y evaluar comprensión con usuarios. Las pruebas de software no miden eficacia general ni legitimidad de instituciones/mensajes. No se verificaron certificados, WHOIS o páginas sospechosas. Las consultas a sitios oficiales durante desarrollo no son navegación del motor.

H-091: https://developers.google.com/safe-browsing/reference indica que los cuerpos son protocol-buffer, aunque urls/search muestre JSON de referencia. Se comprueba application/x-protobuf real y se corrige el adaptador. La URL de ensayo SOCIAL_ENGINEERING proviene de https://github.com/google/safebrowsing/blob/master/README.md y se envía a la API sin abrirla. Dos casos no prueban exhaustividad.
