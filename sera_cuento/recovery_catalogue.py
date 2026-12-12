"""Fixed, sourced post-response guidance; ordering is a project editorial rule.

Sources support the actions, not a diagnosis, their effectiveness or the
project's numeric ordering. No network, user text or model is used here.
"""

RECOVERY_VERSION = "2026-12-12.1"
SITUATIONS = (
    "abri_enlace", "comparti_acceso", "comparti_datos", "envie_dinero",
    "descargue_archivo", "instale_aplicacion",
)

_SOURCES = (
    ("bg_seguridad", "Banco General: seguridad y orientación ante fraude",
     "https://www.bgeneral.com/personas/seguridad/"),
    ("ftc_estafa", "FTC: qué hacer después de una posible estafa",
     "https://consumer.ftc.gov/articles/what-do-if-you-were-scammed"),
    ("ftc_malware", "FTC: protección, detección y eliminación de malware",
     "https://consumer.ftc.gov/articles/malware-how-protect-against-detect-and-remove-it"),
    ("google_cuenta", "Google: proteger una cuenta comprometida",
     "https://support.google.com/accounts/answer/6294825?hl=es"),
    ("ftc_phishing", "FTC: reconocer y evitar mensajes de phishing",
     "https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams"),
)


def build_orientation(situaciones, version=RECOVERY_VERSION):
    """Return a fresh deterministic plan for one or more fixed situation IDs."""
    if type(version) is not str or version != RECOVERY_VERSION:
        raise ValueError("version_no_disponible")
    if (type(situaciones) is not list or not 1 <= len(situaciones) <= len(SITUATIONS)
            or any(type(item) is not str for item in situaciones)):
        raise ValueError("situaciones_invalidas")
    selected = set(situaciones)
    if len(selected) != len(situaciones) or not selected.issubset(SITUATIONS):
        raise ValueError("situaciones_invalidas")
    steps = {}

    def add(identifier, priority, title, description, *sources):
        steps[identifier] = {
            "id": identifier, "prioridad": priority, "titulo": title,
            "descripcion": description, "fuentes": list(sources),
        }

    add("detener_contacto", 10, "Haz una pausa y no compartas más",
        "No envíes más dinero, contraseñas ni códigos por esa conversación. "
        "Si necesitas confirmar algo, usa la aplicación o el sitio oficial que ya conoces; "
        "no el enlace ni los datos de contacto del mensaje.",
        "bg_seguridad", "ftc_phishing")

    if "instale_aplicacion" in selected:
        add("proteger_dispositivo", 20, "Revisa el dispositivo y la aplicación instalada",
            "Si sospechas de la aplicación, evita realizar operaciones sensibles en ese equipo "
            "mientras lo revisas. Usa otro dispositivo de confianza para proteger tus cuentas. "
            "Actualiza las herramientas de seguridad, realiza un análisis y sigue sus indicaciones. "
            "Si necesitas ayuda para retirar la aplicación o sus permisos, consulta al fabricante "
            "o a soporte de confianza. Instalarla no demuestra por sí solo una infección; "
            "un análisis tampoco garantiza descartarla.", "ftc_malware", "ftc_estafa")
    elif "descargue_archivo" in selected:
        add("revisar_descarga", 20, "No abras ni ejecutes el archivo descargado",
            "Una descarga no equivale a instalar o ejecutar un archivo. No lo abras para comprobar "
            "qué contiene. Actualiza las herramientas de seguridad y analiza el dispositivo. "
            "Si ya lo ejecutaste o instalaste una aplicación, selecciona también esa situación "
            "y busca ayuda de soporte de confianza si tienes dudas.", "ftc_malware", "ftc_phishing")

    if "envie_dinero" in selected:
        add("contactar_pago", 30, "Contacta cuanto antes a quien procesó el pago",
            "Usa el canal oficial de tu banco, tarjeta o servicio de pago. Explica lo ocurrido "
            "y pregunta si todavía es posible detener o reclamar la operación y qué medidas "
            "de protección corresponden. Conserva el comprobante. No pagues una comisión "
            "adicional para supuestamente recuperar el dinero; la recuperación no está garantizada.",
            "bg_seguridad", "ftc_estafa")

    if "comparti_acceso" in selected:
        add("proteger_acceso", 40, "Protege el acceso a la cuenta afectada",
            "Si compartiste una contraseña, cámbiala desde el servicio oficial usando un equipo "
            "de confianza; cambia también las cuentas donde la reutilizaste. Si compartiste un "
            "código de verificación, revisa de inmediato la actividad de seguridad y las opciones "
            "de protección del servicio. Si perdiste el acceso, utiliza su recuperación oficial. "
            "No compartas nuevos códigos con quien te contactó.", "ftc_estafa", "google_cuenta")
        add("revisar_sesiones", 50, "Revisa sesiones y opciones de recuperación",
            "En la configuración oficial, revisa dispositivos y actividad que no reconozcas, "
            "y sigue las instrucciones del proveedor para cerrar accesos ajenos. Comprueba "
            "tus opciones de recuperación y activa la verificación en dos pasos si está disponible. "
            "La guía de Google enlazada es un ejemplo para cuentas de Google; otros servicios "
            "tienen sus propios procedimientos.", "google_cuenta")

    if "comparti_datos" in selected:
        add("proteger_datos", 60, "Actúa según el tipo de datos que compartiste",
            "Si fueron datos bancarios o de una tarjeta, comunícalo a tu entidad por su canal "
            "oficial y pregunta si debes bloquear o reemplazar el medio afectado. Compartir "
            "solo un nombre, teléfono o correo no implica por sí solo que accedieran a una cuenta: "
            "mantente atento a nuevas solicitudes o intentos de suplantación. No necesitamos "
            "que escribas aquí esos datos para darte esta orientación.",
            "bg_seguridad", "ftc_phishing")

    if "abri_enlace" in selected:
        add("revisar_enlace_abierto", 70, "Distingue abrir el enlace de otras acciones",
            "Cierra la página y no introduzcas datos ni aceptes nuevas descargas. Abrir un enlace "
            "no permite afirmar por sí solo que se comprometió tu cuenta o tu dispositivo. "
            "Si además compartiste acceso, datos, dinero o descargaste algo, marca esas situaciones "
            "para recibir sus pasos. Esta herramienta no visita el enlace ni verifica su destino.",
            "ftc_phishing")

    add("conservar_evidencia", 80, "Conserva los comprobantes disponibles",
        "Guarda para ti los mensajes, fechas y comprobantes que ya tengas. Pueden servir "
        "para explicar lo ocurrido al banco o al soporte del servicio. No reabras enlaces ni "
        "ejecutes archivos para obtener evidencia, y no envíes contraseñas ni códigos al solicitar ayuda.",
        "bg_seguridad", "ftc_phishing")

    ordered_steps = sorted(steps.values(), key=lambda step: (step["prioridad"], step["id"]))
    used_sources = {source for step in ordered_steps for source in step["fuentes"]}
    return {
        "estado": "orientacion", "version": RECOVERY_VERSION,
        "situaciones": [item for item in SITUATIONS if item in selected],
        "pasos": ordered_steps,
        "fuentes": [
            {"id": identifier, "titulo": title, "url": url, "revisado_en": "2026-12-12"}
            for identifier, title, url in _SOURCES if identifier in used_sources
        ],
        "advertencia": (
            "Esta orientación no confirma una estafa ni garantiza recuperar dinero o cuentas. "
            "El orden de los pasos es una propuesta de ¿Será Cuento?, no una prioridad oficial "
            "de las fuentes. Sigue las instrucciones del proveedor afectado para tu caso."
        ),
    }
