"""Web local de orientación. Sin persistencia de mensajes ni capturas."""
import secrets
import threading
from hmac import compare_digest

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from werkzeug.exceptions import RequestEntityTooLarge

from .engine import Engine, TechnicalError
from .link_structure import LinkInputError, extract_candidates
from .link_reputation import validate_address
from .link_client import load_link_review, validate_review
from .ocr import InvalidImage, OCRUnavailable, extract_text, ocr_available

LINK_API_PATH = '/api/revisar-enlace'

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
    link_busy = threading.BoundedSemaphore(1)
    link_loader = app.config.get('LINK_REVIEW_LOADER', load_link_review)

    def input_error(cause, status):
        if request.path == LINK_API_PATH:
            return jsonify(estado='entrada_invalida', mensaje=cause), status
        return result_error(cause, status, 'entrada_invalida')

    @app.before_request
    def local_only():
        # La vinculación del servidor y esta lista impiden hosts externos/rebinding.
        host = request.host.split(':', 1)[0].lower()
        if host not in {'127.0.0.1', 'localhost'}:
            return input_error('Esta aplicación solo admite acceso local.', 403)
        if request.path == LINK_API_PATH:
            request.max_content_length = 16_384
            # Unknown-length form streams may otherwise parse a truncated body.
            if request.method == 'POST' and len(request.get_data(cache=True)) >= 16_384:
                return input_error('La solicitud de revisión debe ser menor de 16 KiB.', 413)
        if request.method == 'POST':
            origin = request.headers.get('Origin')
            if origin and origin != request.host_url.rstrip('/'):
                return input_error('Origen de la solicitud no permitido.', 403)
            token = request.form.get('csrf_token', '')
            expected = session.get('csrf_token', '')
            if any(len(request.form.getlist(name)) > 1 for name in ('texto', 'csrf_token')) or len(request.files.getlist('imagen')) > 1:
                return input_error('La solicitud contiene campos repetidos.', 422)
            if not token or not expected or not compare_digest(token.encode(), expected.encode()):
                return input_error('Recarga la página antes de volver a analizar.', 403)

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
        return redirect(url_for('index'), code=302)

    @app.get('/privacidad')
    def privacy():
        return render_template('privacidad.html', title='Privacidad', active_page='privacidad')

    @app.post(LINK_API_PATH)
    def review_link():
        allowed = {'csrf_token', 'direccion', 'confirmado'}
        if request.files or set(request.form) != allowed or any(len(request.form.getlist(key)) != 1 for key in allowed):
            return input_error('Envía una dirección y su confirmación de envío a Google Safe Browsing, sin archivos ni campos extra.', 422)
        if request.form['confirmado'] != 'si':
            return input_error('Confirma que la dirección coincide con la que quieres revisar.', 422)
        address = request.form['direccion']
        try:
            validate_address(address)
        except LinkInputError as error:
            return input_error(str(error), 422)
        if not link_busy.acquire(blocking=False):
            return jsonify(estado='no_disponible', mensaje='Ya se está revisando una dirección. Espera y vuelve a intentarlo.'), 429
        try:
            result = validate_review(link_loader(address), address)
            if result['estado'] == 'no_disponible':
                messages = {
                    'sin_configurar': 'La consulta de reportes todavía no está configurada. No se revisó el enlace.',
                    'acceso_denegado': 'El servicio no autorizó la consulta. No se revisó el enlace; vuelve a intentarlo más tarde.',
                    'cuota_agotada': 'Se alcanzó el límite de consultas. No se revisó el enlace; vuelve a intentarlo más tarde.',
                }
                return jsonify(estado='no_disponible', mensaje=messages.get(result['motivo'], 'No pudimos consultar los reportes. Vuelve a intentarlo más tarde; no hay una conclusión sobre el enlace.')), 503
            return jsonify(result)
        except Exception:
            return jsonify(estado='no_disponible', mensaje='No pudimos completar la revisión por un problema técnico. La dirección se conserva para reintentar; no se comprobó su disponibilidad.'), 503
        finally:
            link_busy.release()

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
            result['enlaces_detectados'] = extract_candidates(text)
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
        if request.path == LINK_API_PATH:
            return input_error('La solicitud de revisión supera el límite de 16 KiB.', 413)
        return result_error('La solicitud supera el tamaño permitido (captura de hasta 5 MiB).', 413, 'entrada_invalida')

    return app
