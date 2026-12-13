"""Evaluación sintética con Gemini real; ejecuta desde la raíz, sin datos personales.
PYTHONPATH=. .venv/Scripts/python.exe docs/evidencias/criterios-panama/evaluar.py
No sustituye una evaluación representativa ni las pruebas unitarias.
"""
import json
import time
from pathlib import Path
from datetime import datetime, timezone, timedelta
from sera_cuento.engine import Engine, TechnicalError, load_criteria
from sera_cuento.provider import GeminiProvider

root = Path(__file__).resolve().parents[3]
cases = json.loads((root/'tests/fixtures/criterios-panama.json').read_text(encoding='utf-8'))
catalogue = load_criteria()  # MCP stdio real; reutiliza catálogo inmutable para la muestra.
provider = GeminiProvider()
engine = Engine(provider=provider, criteria_loader=lambda: catalogue)
report = {'registrado_en': datetime.now(timezone(timedelta(hours=-5))).isoformat(),
          'modelo': provider.model, 'version_criterios': catalogue['version'],
          'sinteticos': True, 'proveedor': 'Gemini real', 'casos': []}
output = Path(__file__).with_name('gemini-real.json')
for case in cases:
    started = time.monotonic()
    item = {'id': case['id'], 'texto': case['texto'], 'esperado': {
        'estado': case['estado_esperado'], 'nivel': case['nivel_esperado'],
        'indicadores_requeridos': case['indicadores_requeridos']}}
    try:
        result = engine.analyze(case['texto'])
        indicators = {f['indicador'] for f in result['hallazgos']}
        item['resultado'] = result
        item['coincide'] = (result['estado_analisis'] == case['estado_esperado'] and
            result['nivel_riesgo'] == case['nivel_esperado'] and
            set(case['indicadores_requeridos']).issubset(indicators))
    except TechnicalError as error:
        item.update(error_tecnico=error.code, coincide=False)
    report['casos'].append(item)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(case['id'], 'coincide' if item['coincide'] else item.get('error_tecnico', 'no coincide'), flush=True)
    if item.get('error_tecnico') in {'api_limite', 'api_acceso', 'api_sin_clave'}:
        break  # No insistir ni ocultar restricciones del proveedor.
    if case is not cases[-1]:
        time.sleep(max(0, 12 - (time.monotonic() - started)))
print(f"{sum(c['coincide'] for c in report['casos'])}/{len(report['casos'])} coincidencias; {len(cases)-len(report['casos'])} sin ejecutar", flush=True)
