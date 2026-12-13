# Fuentes y verificación de la investigación

Consulta: 2026-12-02, zona America/Panama. Registro iniciado 2026-12-02T03:58:43-05:00. Verificación documental por el asistente principal, sin revisión humana acreditada todavía.

## Procedencia y alcance

Eric aporta una investigación preliminar en el archivo adjunto `Pasted text.txt` del mensaje actual. Aportar ese material constituye participación humana; no le atribuye la autoría de las fuentes, estudios o de todo el texto original. SHA-256 del adjunto: `b0eab8b06b30a1f7375d6c91701bfc907d0b7aa2ab6aa27a95837661ba5bf69a`. El texto se conserva como adjunto, sin crear una segunda copia como especificación.

Se abrieron originales institucionales y artículos científicos en sus repositorios. La comprobación se limita a las afirmaciones y secciones indicadas, no a una auditoría de toda su bibliografía ni a una validación del clasificador. Se eliminaron parámetros de seguimiento y barras de escape de los enlaces; se conservaron parámetros funcionales como `pub_id`.

Siete fuentes principales tienen original consultado (F01–F07); CISA tiene verificación parcial (F08). F09 corrobora la procedencia institucional de Tu Balboa, sin añadir reglas de clasificación. No se usan comentarios de lectores de la FTC como evidencia institucional.

<a id="f01"></a>
## F01 — NIST Phish Scale User Guide

- Autoras: Shanée Dawkins y Jody Jacobs. NIST TN 2276, publicado el 15 de noviembre de 2023.
- [Ficha NIST](https://www.nist.gov/publications/nist-phish-scale-user-guide) y [PDF original](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956851). DOI: `10.6028/NIST.TN.2276`.
- Consultado: resumen; secciones 2.1.1/2.1.2, tabla 1 (p. impresa 6; página 13 del archivo) y apéndice B, especialmente B.4.3–B.4.6 (p. 34).
- Aporte comprobado: organiza características observables y contexto para estimar dificultad humana de reconocer correos de phishing en formación. Incluye solicitudes sensibles, urgencia, amenazas e inconsistencias.
- Límite: parte de correos de phishing y del contexto de entrenamiento. Sus cuentas y categorías no estiman si un mensaje arbitrario es fraude ni su probabilidad. No trasladar sus puntuaciones o umbrales a los cuatro niveles del proyecto. La extensión a chats/capturas en Panamá es adaptación nuestra.
- Estado: original consultado para esas afirmaciones. No implica certificación NIST del proyecto.

<a id="f02"></a>
## F02 — FTC: How To Avoid a Scam

- Autor institucional: Federal Trade Commission, Consumer Advice. Fecha visible: julio de 2023.
- [Original](https://consumer.ftc.gov/articles/how-avoid-scam).
- Consultado: Four Signs That It’s a Scam y How To Avoid a Scam.
- Aporte comprobado: describe suplantación, pretextos de problemas/premios, presión y exigencias de pago; recomienda verificar por una vía independiente conocida.
- Límite: orientación preventiva de EE. UU., sin una función de clasificación validada para esta aplicación. No demuestra que toda transferencia, plazo u oferta sea fraudulenta.
- Estado: original consultado. No extrapolar canales estadounidenses de denuncia como si fueran panameños.

<a id="f03"></a>
## F03 — FTC: What’s a verification code and why would someone ask me for it?

- Autor institucional: FTC, Consumer Advice. La ruta identifica marzo de 2024; el día de publicación no se corroboró en el texto extraído. Las fechas de comentarios no lo sustituyen.
- [Original](https://consumer.ftc.gov/consumer-alerts/2024/03/whats-verification-code-why-would-someone-ask-me-it?page=0).
- Consultado: cuerpo editorial antes de comentarios.
- Aporte comprobado: diferencia el código usado en la pantalla de acceso del propio usuario de entregárselo a otra persona; advierte sobre solicitudes de terceros que buscan acceso.
- Límite: no convierte cualquier aparición de «código» en solicitud de un secreto ni autentica una pantalla de inicio de sesión.
- Estado: original consultado. Los comentarios de usuarios no forman parte del respaldo.

<a id="f04"></a>
## F04 — Tu Balboa con Sentido: Cómo proteger tus cuentas bancarias del fraude digital

- Sitio de educación financiera vinculado a la Superintendencia de Bancos de Panamá (SBP). Fecha visible: 15 de marzo de 2024; relación institucional corroborada en F09.
- [Original](https://www.tubalboaconsentido.gob.pa/blog/como-proteger-tus-cuentas-bancarias-del-fraude-digital/).
- Consultado: Señales de alerta y Medidas de protección.
- Aporte comprobado: alerta sobre peticiones de claves/PIN/códigos, datos financieros y actualizaciones por canales no oficiales, y recomienda contacto bancario independiente.
- Límite: contexto bancario. No usar sus afirmaciones para certificar todos los servicios, remitentes o dominios ni concluir que cualquier uso de autenticación es fraude.
- Estado: original consultado; no es validación experimental del sistema.

<a id="f05"></a>
## F05 — Policía Nacional de Panamá: alerta de enlaces por WhatsApp

- Institución: Policía Nacional; refiere detección de la DIJ. Fecha visible: 19 de mayo de 2025, 2:00 p. m.
- [Alerta original](https://www.policia.gob.pa/27983-alerta-por-link-fraudulento-enviado-por-whatsapp-que-puede-robar-los-datos-personales-y-bancarios.php).
- Consultado: cuerpo de la alerta, no noticias relacionadas del pie de página.
- Aporte comprobado: describe una modalidad de mensajes que aparentan ser bancarios para obtener datos o códigos mediante enlaces y urgencia.
- Límite: modalidad reportada por la autoridad en esa fecha; no determina frecuencia actual, autoría o identidad de un mensaje recibido por nuestra aplicación. No aporta un dataset etiquetado para evaluar el proyecto.
- Estado: original consultado; la investigación preliminar lo mencionaba sin enlace y aquí queda identificado.

<a id="f06"></a>
## F06 — Steves, Greene y Theofanos (2020)

- Título: Categorizing human phishing difficulty: a Phish Scale. Journal of Cybersecurity. DOI `10.1093/cybsec/tyaa009`.
- [DOI de la investigación aportada](https://doi.org/10.1093/cybsec/tyaa009) y [artículo original alojado en NIST](https://csrc.nist.gov/csrc/media/projects/Usable-Cybersecurity/images-media/Categorizing%20human%20phishing%20difficulty.pdf).
- Consultado: resumen, componentes de la escala, limitaciones y Future work (pp. del artículo 11–14).
- Aporte comprobado: considera señales y relación del pretexto con el contexto del destinatario; pide mayor diversidad de datos para validación.
- Límite: ejercicios organizacionales por correo; no valida niveles de fraude ni usuarios de chats panameños. No se infiere precisión de ¿Será Cuento? de sus resultados.
- Estado: DOI no accesible mediante la herramienta; contenido y DOI corroborados en el PDF institucional alternativo. No tratar el fallo del enlace DOI como fallo del artículo.

<a id="f07"></a>
## F07 — Dhamija, Tygar y Hearst (2006)

- Título: Why Phishing Works. CHI 2006.
- [Ficha Berkeley aportada](https://www.ischool.berkeley.edu/research/publications/2006/why-phishing-works) y [copia del artículo en MIT](https://css.csail.mit.edu/6.566/2017/readings/why_phishing_works.pdf).
- Consultado: resumen, descripción del estudio y discusión de señales visuales.
- Aporte comprobado: estudio con 22 participantes y 20 sitios; documenta engaños visuales y dificultades de interpretación de señales de seguridad.
- Límite: pequeño estudio histórico de sitios web. No trasladar sus porcentajes a Panamá ni a mensajes actuales. Nuestra regla «logo no acredita legitimidad» es una aplicación prudente de ese antecedente, no un detector de logos validado.
- Estado: ficha Berkeley no accesible con la herramienta; artículo consultado en repositorio académico de MIT. No se distribuye una copia completa del artículo en el repositorio del proyecto.

<a id="f08"></a>
## F08 — CISA: materiales de reconocimiento de phishing

- La investigación no identificaba una publicación concreta. Se localizó [Secure Our World: Phishing Tip Sheet](https://www.cisa.gov/sites/default/files/2024-09/Secure-Our-World-Phishing-Tip-Sheet.pdf) en el índice del buscador del dominio oficial, así como [Recognize and Report Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing).
- Estado: **verificación parcial**. El índice muestra señales preventivas, pero las aperturas directas de página y PDF fallaron; también falló abrir una transcripción oficial alternativa. No se afirma lectura íntegra ni fecha exacta de publicación a partir de la carpeta de la URL.
- Uso: referencia pendiente de comprobación directa. Ningún indicador activo del catálogo depende exclusivamente de CISA. No se usa un espejo de terceros como sustituto silencioso del original.
- Pendiente: obtener acceso al original y registrar versión/sección antes de añadirle respaldo normativo al catálogo.

<a id="f09"></a>
## F09 — Corroboración institucional de Tu Balboa

- SBP, 30 de agosto de 2023: [Unen esfuerzos para fomentar la educación financiera en estudiantes de primaria](https://www.superbancos.gob.pa/guias-meduca-sbp).
- Consultado: párrafo que remite al sitio Tu Balboa con Sentido como recurso educativo.
- Aporte: confirma la vinculación institucional del portal de F04. No se utiliza para inferir reglas de fraude ni datos sobre el rendimiento de la aplicación.
- Estado: original consultado; fuente auxiliar de procedencia.

## Correcciones a la investigación preliminar

1. Mantener la advertencia de NIST como dificultad humana, sin reutilizar puntuaciones.
2. Identificar la alerta policial concreta y el material CISA pendiente, en vez de dejar atribuciones genéricas.
3. Separar estado técnico y suficiencia de evidencia: «indeterminado» no debe ocultar la causa.
4. Etiquetar niveles y casos esperados como hipótesis del proyecto, no como resultados de las fuentes.
5. No tomar faltas de ortografía, enlaces, logos o una aplicación de pagos como prueba suficiente por sí solos.
6. No afirmar verificación de identidad, autenticidad de capturas ni destino de enlaces ocultos.

## Ampliación: bancos de Panamá — consulta 2026-12-04

Ver [síntesis, propuestas y pendientes](criterios.md#contraste-con-bancos-panameños-h-029-y-h-030). Páginas oficiales abiertas y secciones indicadas leídas; sin fecha de publicación visible comprobada. Fecha de consulta no equivale a publicación. No se contactó a bancos ni se accedió a cuentas.

<a id="f10"></a>
## F10 — Caja de Ahorros: recomendaciones de seguridad bancaria

- [Original](https://www.cajadeahorros.com.pa/recomendaciones-seguridad-bancaria/).
- Consultado: sección A, manejo de PIN/contraseña, puntos 5, 8 y 9.
- Aporte: uso personal y confidencial; ninguna persona está autorizada a solicitar el PIN. No declara excepción de sucursal.
- Límite: no es una evaluación del clasificador ni una regla legal universal. No se adoptan recomendaciones ajenas a esta consulta, como composición o rotación de contraseñas.
- Estado: original consultado directamente.

<a id="f11"></a>
## F11 — Banco General Panamá: seguridad del app

- [Original](https://www.bgeneral.com/personas/banca-movil/).
- Consultado: Consejos de seguridad; Políticas de Privacidad del app; Tipos de Fraude: Ingeniería Social.
- Aporte: proteger usuario, contraseña y visibilidad del PIN; autenticación en el propio app; posibilidad de engaño cara a cara.
- Límite: distinguir autenticación personal de revelación a un tercero. No adoptar literalmente frases generales de otras secciones que borrarían esa diferencia ni recomendaciones antiguas de navegadores/certificados.
- Estado: original consultado directamente. La página alternativa /personas/seguridad/ fue localizada en el índice, pero su apertura falló; no es respaldo exclusivo.

<a id="f12"></a>
## F12 — Banistmo: actualización de datos

- [Original](https://www.banistmo.com/personas/actualizacion-de-datos).
- Consultado: canales digitales y sucursales; advertencia de datos que no solicitará; preguntas frecuentes sobre información general, canales y notificaciones.
- Aporte: actualización legítima de contacto, trabajo, domicilio e identificación; sustento de ingresos; permite app, banca en línea o sucursal. Excluye claves/PIN/Soft Token del pedido de actualización, aunque el flujo propio incluye autenticación. Contempla avisos por correo/SMS/llamada.
- Límite: reglas del trámite descrito, no prohibición de ingresar credenciales personalmente ni garantía de cualquier aviso que invoque al banco. No se verificaron los acuerdos regulatorios citados por la página; no se hacen conclusiones legales.
- Estado: original consultado directamente.

### Otras comprobaciones y exclusiones

Banco Nacional de Panamá: se localizaron en el índice oficial las páginas [Seguridad web](https://www.banconal.com.pa/seguridad-web/) y [Fraude](https://www.banconal.com.pa/fraude/); ambas aperturas directas fallaron. Verificación parcial, sin respaldo exclusivo para conclusiones. Resultados BAC de otros países y noticias de terceros se excluyeron como prueba de políticas panameñas. La muestra confirmada queda limitada a F10–F12.

## Ampliación técnica: propuesta de enlaces — 2026-12-04

Consulta por el asistente principal de los originales/secciones que siguen, sin instalar dependencias ni visitar enlaces recibidos como ejemplos. Son fuentes de funcionamiento y precauciones; no estudios de eficacia de nuestras heurísticas.

<a id="f13"></a>
## F13 — Sintaxis e interpretación de URL

- Original: [RFC 3986, §§3.2–3.2.1 y 7.6](https://www.rfc-editor.org/rfc/rfc3986.html) y [WHATWG URL Standard, hosts/IDNA](https://url.spec.whatwg.org/).
- Consultado y aporte: Autoridad con userinfo, host y puerto; riesgo de presentar userinfo como host; IDNA y límites de sufijos. No establecen probabilidad de fraude.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f14"></a>
## F14 — Python 3.12: urllib.parse

- Original: [Documentación oficial](https://docs.python.org/3.12/library/urllib.parse.html).
- Consultado y aporte: Secciones URL Parsing, URL parsing security y URL Quoting: separar componentes no valida URL ni seguridad; sus resultados pueden diferir de navegadores. Preservar entrada original.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f15"></a>
## F15 — tldextract: sufijos y caché

- Original: [README original](https://raw.githubusercontent.com/john-kurkowski/tldextract/master/README.md).
- Consultado y aporte: Extracción con PSL, sufijos privados, configuración y caché. Por defecto consulta remota inicial y caché persistente; puede configurarse snapshot/local sin descarga. No valida propiedad de marcas ni reputación. Rama mutable, versión por fijar.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f16"></a>
## F16 — IDNA y caracteres confundibles

- Original: [Python codecs/encodings.idna](https://docs.python.org/3.12/library/codecs.html#module-encodings.idna), [paquete idna original](https://github.com/kjd/idna) y [Unicode UTS #39](https://unicode.org/reports/tr39/).
- Consultado y aporte: Python incorpora codec IDNA basado en RFC3490; el paquete idna es externo y soporta IDNA2008/UTS46. UTS39 trata confundibilidad y sus límites; Punycode no implica suplantación. Conversión no equivale a detectar homógrafos.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f17"></a>
## F17 — Let's Encrypt: certificados

- Original: [FAQ original](https://letsencrypt.org/docs/faq/).
- Consultado y aporte: Secciones servicios y costo: certificados DV gratuitos para HTTPS. Inferencia del proyecto: costo/emisor no demuestran fraude ni legitimidad; la fecha del certificado no es la del registro del dominio.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f18"></a>
## F18 — OWASP: SSRF y redirecciones

- Original: [SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) y [Unvalidated Redirects and Forwards](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html).
- Consultado y aporte: Consultadas defensas de redirecciones, validación de IP/dominio y ejemplos de parámetros de redirección. Las consultas desde backend necesitan controles; parámetro con URL no prueba una redirección explotable. No se probaron vulnerabilidades.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f19"></a>
## F19 — RDAP: datos de registro

- Original: [ICANN: RDAP](https://www.icann.org/en/contracted-parties/registry-operators/resources/registration-data-access-protocol) y [RFC9083, §4.5](https://www.rfc-editor.org/rfc/rfc9083.html#section-4.5).
- Consultado y aporte: RDAP proporciona datos de registro; eventos tienen acción y fecha, sin equivaler todos a creación. ICANN describe cambio de obligaciones gTLD desde enero2025; no generalizar a ccTLD. No respalda umbrales 7/30 días ni probabilidades de fraude.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f20"></a>
## F20 — Tesseract: calidad OCR

- Original: [ImproveQuality original](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html).
- Consultado y aporte: Procesamiento de imagen y reescalado pueden ayudar según entrada; no garantizan recuperar una URL exacta. No se hicieron pruebas OCR ni se midió mejora con Pillow.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

<a id="f21"></a>
## F21 — HTTPX: tiempos de espera

- Original: [Timeouts oficial](https://www.python-httpx.org/advanced/timeouts/).
- Consultado y aporte: Distingue connect/read/write/pool; read limita espera de cada bloque. Un timeout por operación no garantiza presupuesto total de 2–3 segundos para DNS, consultas y saltos encadenados. No se midió latencia.
- Estado: original consultado; adaptación al proyecto propuesta, sin evaluación experimental.

### Estadísticas de TLD y umbrales no comprobados

La aportación H-034 no enlaza estudios para su lista de TLD, pesos ni umbrales de edad. Se abrió https://www.spamhaus.org/reputation-statistics/ sin contenido legible; no se obtuvo un ranking verificable ni base para afirmar volumen o probabilidad. No se adopta la lista como reputación actual, universal o específica de Panamá. Harían falta fuente fechada, población, denominadores, definición de abuso y evaluación local. No equiparar proporción de dominios reportados en una muestra a probabilidad de fraude de un mensaje particular.


## Ampliación: privacidad panameña y proveedor (H-048)

Consulta: 2026-12-05, America/Panama. Fuentes oficiales consultadas; no certificación de cumplimiento ni revisión jurídica integral. La legislación de ANTAI sigue listando Ley 81 y Decreto 285. La búsqueda no identificó una reforma general sustitutiva; esto no acredita una búsqueda exhaustiva de modificaciones. Las disposiciones adicionales de 2026 se distinguen de reformas de la ley.

<a id="f22"></a>
### F22 — Ley 81 de 26 de marzo de 2019

- [Original publicado por ANTAI, Gaceta 28743-A de 29/03/2019](https://antai.gob.pa/wp-content/uploads/2019/04/Ley-81-de-2019-Proteccion-de-Datos-Personales.pdf).
- Consultado: arts. 1–9, 15 y 33; PDF escaneado leído mediante OCR local, con comprobación visual de páginas pertinentes. Define tratamiento más ampliamente que almacenamiento. Establece principios, condiciones de licitud, derechos y condiciones para transferencias. Art. 3 contempla actividad exclusivamente personal/doméstica: no se presume que cubra una aplicación para usuarios por ser demo universitaria local.
- Límites: el alcance concreto y la condición jurídica de los participantes/proveedor requieren evaluación; no se concluye cumplimiento ni exención.

<a id="f23"></a>
### F23 — Decreto Ejecutivo 285 de 28 de mayo de 2021

- [Original publicado por ANTAI, Gaceta 29296-A](https://www.antai.gob.pa/wp-content/uploads/2021/05/Reglamentacio%CC%81n-de-Ley-81-de-Proteccio%CC%81n-de-Datos-Personales.pdf).
- Consultado: arts. 2–3, 7–18, 36–38, 47–48 y 51–53; extracción OCR local y revisión visual parcial. Arts. 14 y 16 desarrollan información al titular y presentación por capas; 17–18, licitud/consentimiento; 36–38, seguridad e incidentes; 51–53, transferencias extrafronterizas.
- Límites: una casilla o mención de la ley no demuestra cumplimiento; no se ha auditado cada obligación.

<a id="f24"></a>
### F24 — ANTAI: cláusulas modelo de transferencias, 2026

- [Resolución ANTAI-DG-003-2026, 26/03/2026, publicada en Gaceta 30541 A de 08/06/2026](https://antai.gob.pa/wp-content/uploads/2026/08/Gaceta-No.-30541-A-clausulas-modelo.pdf).
- Consultado: considerandos pp. 1–3 por OCR local y parte resolutiva primera/segunda, p. 4, visualmente. Adopta cláusulas modelo RIPD como mecanismo de garantía para transferencias internacionales; su uso está sujeto al marco aplicable. No implica que nuestro contrato con Google ya las incorpore ni que debamos contratar sin evaluación. Anexos no auditados íntegramente.

<a id="f25"></a>
### F25 — Gemini API: tratamiento contractual de entradas/salidas

- [Términos adicionales oficiales, vigentes desde 23/03/2026](https://aistudio.google.com/docs/terms).
- Consultado: Age Requirements; Unpaid Services / How Google Uses Your Data; Paid Services / How Google Uses Your Data. En servicios gratuitos, Google usa contenido y respuestas para mejorar productos y puede recurrir a revisores humanos; indica no enviar información personal, sensible o confidencial. En API de pago, no usa entradas/salidas para mejorar productos, pero contempla registros de seguridad y tratamiento/almacenamiento internacional. Pago no significa retención cero.
- Límites: no se inspeccionó la facturación actual de la cuenta; una captura anterior de nivel gratuito no prueba el estado actual. Gemini Pro de consumo no acredita un proyecto API de pago. Los términos restringen clientes dirigidos o probablemente accesibles a menores de 18; evaluar público antes de ampliar el piloto. No se aceptaron contratos ni activó facturación.

<a id="f26"></a>
### F26 — ANTAI: orientación y recordatorio de obligaciones

- [Preguntas frecuentes oficiales](https://antai.gob.pa/preguntas-frecuentes-de-proteccion-de-datos-personales/): apartados datos personales, derechos y deber de informar. Incluye atención de solicitudes aun sin datos almacenados del solicitante.
- [Circular DS-002-2026, 15/04/2026](https://antai.gob.pa/wp-content/uploads/2026/04/Circular-DS-002-2026.pdf): revisada por OCR local y p. 1 visual. Dirigida al sector público; recuerda seguridad y notificación de incidentes. No se impone automáticamente a Eric como sujeto institucional ni se presenta la demo como servicio oficial de la universidad.
- [Índice legislativo ANTAI](https://antai.gob.pa/legislacion/): localización y contraste de denominaciones; algunos textos explicativos institucionales contienen fechas discordantes, por lo que se priorizan las portadas de las normas originales.


## Presentación de información de privacidad — H-050

Consulta: 2026-12-06, America/Panama. Investigación de Revisor contrastada por el asistente principal. Las siguientes son referencias de diseño, no legislación panameña ni acreditación de cumplimiento; F22–F26 siguen rigiendo la investigación jurídica/contractual.

<a id="f27"></a>
### F27 — ICO: privacidad por capas y avisos en contexto

- [Original: What methods can we use to provide privacy information?](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/what-methods-can-we-use-to-provide-privacy-information/).
- Consultado: apartados métodos, layered approach y advertencias tempranas. Recomienda información esencial inmediata, detalle accesible y visibilidad de usos potencialmente inesperados. La página indica revisión de su guía por cambios normativos británicos; no se presenta como norma aplicable en Panamá.
- Adaptación propia: aviso visual completo de Gemini visible, resumen del recorrido y detalles nativos desplegables. No se utiliza el despliegue como excusa para ocultar información relevante ni como prueba de consentimiento válido.

<a id="f28"></a>
### F28 — W3C: transparencia en Privacy Principles

- [Original fechado, W3C Statement de 15/05/2025, §2.11](https://www.w3.org/TR/2025/STMT-privacy-principles-20250515/#transparency).
- Consultado: principios 2.11.1–2.11.2. Explicar en contexto quién accede, qué información recibe y para qué; información accesible en lenguaje claro. La transparencia es necesaria pero insuficiente para consentimiento. Es una declaración de principios, no ley ni certificación.
- Alcance: esta UI mejora la presentación humana; no acredita implementar todas las recomendaciones del documento, incluida la información legible por máquinas.


## Fuentes panameñas contrastadas para H-099 (consulta: 12 de diciembre de 2026)

### F29 — Banco General: prevención del fraude
[Original](https://www.bgeneral.com/personas/seguridad/). Página original abierta y secciones de secretos, Yappy y verificación de familiares consultadas. Respalda no entregar credenciales/token y verificar pedidos familiares de dinero. No dice que todo Yappy sea fraude. Complementa F11; su anterior dificultad de acceso se conserva como historia. No se adoptan como pruebas de seguridad HTTPS, candado o apariencia.

### F30 — Policía Nacional: phishing bancario (15 de marzo de 2022)
[Original](https://policia.gob.pa/19816-alerta-de-estafa-phishing.html). Original abierto. Describe suplantación bancaria y solicitudes de actualizar datos para obtener información financiera. Se usa el patrón, no la generalización de que ninguna empresa contacta por correo ni el eslogan de que sin clic no hay phishing.

### F31 — Policía Nacional: falsas financieras (27 de febrero de 2023)
[Original](https://policia.gob.pa/22465-sepa-como-identificar-una-estafa-financiera-en-lnea-cmo-saber-si-no-es-un-fraude.html). Original abierto. Patrón: supuesto préstamo aprobado con depósito para trámite/documentación antes del desembolso. No demuestra que cualquier comisión bancaria o abono comercial sea fraude; no se adoptan absolutos como regla universal.

### F32 — Ministerio de Seguridad: falsas ofertas de empleo (8 de agosto de 2025)
[Original](https://www.minseg.gob.pa/2025/08/cuidado-con-falsas-ofertas-de-empleo-del-ministerio-de-seguridad/). Original abierto. Alerta sobre suplantación del Ministerio, solicitudes de dinero/datos sensibles en supuesta contratación. No extrapolar sus procedimientos a todo empleador ni decidir por salario, ortografía o extensión del dominio.

### F33 — Policía Nacional: cuentas prestadas (15 de abril de 2022)
[Original](https://www.policia.gob.pa/19990-no-preste-sus-cuentas-bancarias-evite-el-delito-de-estafa.html). Original abierto. Advertencia sobre cuentas prestadas para fondos de terceros y ofertas virtuales de trabajo. Se distingue prestar la cuenta para recibir/reenviar dinero ajeno de proporcionar una cuenta para cobrar un salario. No se emiten conclusiones penales.

Estas alertas documentan modalidades en Panamá, no su frecuencia comparada con otros países ni la probabilidad de un mensaje concreto. Los niveles y exclusiones contextuales siguen siendo reglas propuestas por el proyecto, sujetas a evaluación.
