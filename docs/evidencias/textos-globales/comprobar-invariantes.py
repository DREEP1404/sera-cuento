from pathlib import Path
import copy,json,subprocess,sys,types
root=Path.cwd();sys.path.insert(0,str(root));sys.path.insert(0,str(root/'tests'))
from test_engine import FakeProvider, high, low
from sera_cuento.criteria import catalogue
from sera_cuento.engine import Engine
baseline=types.ModuleType('sera_cuento.engine_copy_baseline');baseline.__package__='sera_cuento'
source=subprocess.run(['git','show','740e72e66682040d55f58bc08e146cf8c8ff1aee:sera_cuento/engine.py'],check=True,capture_output=True).stdout
exec(compile(source,'baseline-engine.py','exec'),baseline.__dict__)
cases=[]
for indicator in catalogue()['indicadores']:
    item=high();item['hallazgos'][0]['indicador']=indicator['id'];cases.append((indicator['id'],item))
cases.append(('bajo',low()));item=low();item.update(estado_analisis='evidencia_insuficiente',nivel_riesgo='indeterminado',causa='Falta contexto.');cases.append(('insuficiente',item))
def substance(result):
    value=copy.deepcopy(result)
    for key in ['causa','explicacion']:value.pop(key,None)
    for finding in value['hallazgos']:
        for key in ['explicacion','limitaciones']:finding.pop(key,None)
    return value
results=[]
for name,payload in cases:
    before=FakeProvider([payload,payload]);after=FakeProvider([payload,payload]);message='Envíame tu contraseña. Correo: prueba@example.test'
    old=baseline.Engine(before,catalogue).analyze(message);new=Engine(after,catalogue).analyze(message)
    assert before.calls==after.calls, name+' provider input differs'
    assert substance(old)==substance(new),name+' non-prose fields differ'
    results.append({'case':name,'same_model_calls_and_inputs':True,'same_non_prose_fields':True})
data={'baseline':'740e72e66682040d55f58bc08e146cf8c8ff1aee','cases':results,'network_calls':0,'scope':'Mock providers; compare both passes, protected input/catalogue/draft, and every output field except cause/explanation/per-finding explanation/limits.'}
(Path(__file__).parent/'invariantes.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print(json.dumps(data))
