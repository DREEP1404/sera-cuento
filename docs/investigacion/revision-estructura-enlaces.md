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
