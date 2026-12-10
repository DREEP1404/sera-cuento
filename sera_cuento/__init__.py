"""Web local de orientación. Sin persistencia de mensajes ni capturas."""
import secrets
import threading
from hmac import compare_digest

from flask import Flask, jsonify, render_template, request, session
from werkzeug.exceptions import RequestEntityTooLarge

from .engine import Engine, TechnicalError
from .ocr import InvalidImage, OCRUnavailable, extract_text, ocr_available

WARNING = 'Resultado orientativo: no confirma una estafa ni garantiza que el mensaje sea seguro.'


def result_error(cause, status, state='fallo_tecnico', origin='texto'):
    return jsonify(estado_analisis=state, nivel_riesgo='indeterminado' if state != 'entrada_invalida' else None,
                   causa=cause, hallazgos=[], recomendaciones=[], advertencia=WARNING, origen=origin), status


def create_app(config=None, engine=None):
    app = Flask(__name__)
    app.config.from_mapping(SECRET_KEY=secrets.token_hex(32), MAX_CONTENT_LENGTH=5*1024*1024+100_000,
                            SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Strict')
    if config:
        app.config.update(config)
    analyzer = engine if engine is not None else Engine()
    busy = threading.BoundedSemaphore(1)

    @app.before_request
    def local_only():
        # La vinculación del servidor y esta lista impiden hosts externos/rebinding.
        host = request.host.split(':', 1)[0].lower()
        if host not in {'127.0.0.1', 'localhost'}:
            return result_error('Esta aplicación solo admite acceso local.', 403, 'entrada_invalida')
        if request.method == 'POST':
            origin = request.headers.get('Origin')
            if origin and origin != request.host_url.rstrip('/'):
                return result_error('Origen de la solicitud no permitido.', 403, 'entrada_invalida')
            token = request.form.get('csrf_token', '')
            expected = session.get('csrf_token', '')
            if any(len(request.form.getlist(name)) > 1 for name in ('texto', 'csrf_token')) or len(request.files.getlist('imagen')) > 1:
                return result_error('La solicitud contiene campos repetidos.', 422, 'entrada_invalida')
            if not token or not expected or not compare_digest(token.encode(), expected.encode()):
                return result_error('Recarga la página antes de volver a analizar.', 403, 'entrada_invalida')

    @app.after_request
    def headers(response):
        response.headers['Cache-Control'] = 'no-store'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'no-referrer'
        response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' blob:; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
        return response

    @app.get('/')
    def index():
        session.setdefault('csrf_token', secrets.token_urlsafe(32))
        return render_template('index.html', csrf_token=session['csrf_token'])

    @app.get('/api/estado')
    def status():
        from .provider import api_key, ProviderError
        try:
            configured = bool(api_key())
        except ProviderError:
            configured = False
        return jsonify(gemini_configurada=configured, ocr_disponible=ocr_available(),
                       modelo='gemini-3.1-flash-lite', extraccion_imagen='gemini_vision')

    @app.get('/favicon.ico')
    def favicon():
        return '', 204

    @app.get('/guia')
    def guide():
        return render_template('guia.html', title='Guía contra estafas', active_page='guia')

    @app.get('/como-funciona')
    def how_it_works():
        return render_template('como_funciona.html', title='Cómo funciona', active_page='como')

    @app.get('/privacidad')
    def privacy():
        return render_template('privacidad.html', title='Privacidad', active_page='privacidad')

    @app.post('/api/analizar')
    def analyze():
        text = request.form.get('texto', '').strip()
        image = request.files.get('imagen')
        has_image = image is not None and bool(image.filename)
        origin = 'imagen' if has_image else 'texto'
        if (bool(text) + has_image) != 1:
            return result_error('Introduce texto o una captura, una modalidad por análisis.', 422, 'entrada_invalida', origin)
        if len(text) > 6000:
            return result_error('El texto supera el límite de 6.000 caracteres.', 422, 'entrada_invalida', origin)
        if not busy.acquire(blocking=False):
            return result_error('Ya hay un análisis en curso. Espera y reintenta.', 429, origin=origin)
        try:
            if has_image:
                try:
                    data = image.read(5*1024*1024+1)
                    if len(data) > 5*1024*1024:
                        return result_error('La captura supera 5 MiB.', 413, 'entrada_invalida', origin)
                    text = extract_text(data)
                finally:
                    image.close()
                if not text.strip():
                    return result_error('No se encontró texto legible. Pega el mensaje o carga otra captura.', 200, 'evidencia_insuficiente', origin)
                if len(text) > 6000:
                    return result_error('La captura contiene demasiado texto. Recorta el mensaje relevante.', 422, 'entrada_invalida', origin)
            result = analyzer.analyze(text, origin=origin)
            if has_image:
                result['extraccion_imagen'] = 'gemini_vision'
                result['limitacion_visual'] = 'Texto transcrito por IA: puede omitir o alterar caracteres. La evidencia no es una comprobación independiente de la imagen.'
            return jsonify(result)
        except InvalidImage:
            return result_error('La captura debe ser PNG o JPEG válida de hasta 12 millones de píxeles.', 422, 'entrada_invalida', origin)
        except OCRUnavailable:
            return result_error('No pudimos extraer el texto con la IA de visión. Puedes pegar el texto del mensaje.', 503, origin=origin)
        except TechnicalError as error:
            timeout = 'timeout' in str(error.code)
            return result_error('No pudimos completar el análisis: tiempo de espera agotado.' if timeout else
                                'No pudimos completar el análisis por un problema técnico. Puedes reintentar.',
                                504 if timeout else 503, origin=origin)
        except Exception:
            # No imprimir excepción: podría contener entrada o credenciales del proveedor.
            return result_error('No pudimos completar el análisis por un problema técnico.', 503, origin=origin)
        finally:
            busy.release()

    @app.errorhandler(RequestEntityTooLarge)
    def too_large(error):
        return result_error('La solicitud supera el tamaño permitido (captura de hasta 5 MiB).', 413, 'entrada_invalida')

    return app
