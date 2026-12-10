"""python -m sera_cuento; solo escucha en loopback."""
from waitress import serve
from . import create_app

if __name__ == '__main__':
    print('¿Será Cuento? — abre http://127.0.0.1:8080 (Ctrl+C para cerrar)', flush=True)
    serve(create_app(), host='127.0.0.1', port=8080, threads=2,
          max_request_body_size=5*1024*1024+100_000, expose_tracebacks=False)
