# Coordenadas de los 266 asientos del pleno tomadas del plano oficial y su hoja style.css
# https://www.senado.es/web/composicionorganizacion/hemiciclo/index.html
# El 26/12/2026 no aparecen los ocupantes. Agrupación provisional por partido y Mesa aparte.
import json, math
from pathlib import Path
raiz = Path(__file__).resolve().parents[2]
archivo = raiz/'data/escanos.json'
planos = json.loads(archivo.read_text(encoding='utf8'))
fichas = json.loads((raiz/'herramientas/fuentes/senado/fichas.json').read_text(encoding='utf8'))
asientos = json.loads(Path(__file__).with_suffix('.json').read_text())
mesa = ['14005','19824','20049','19063','20034','19809','20168']
orden = 'IU|Comunes|Más Madrid|EH Bildu|ERC|BNG|Compromís|CHA|GxF|PSE-EE|PSC|PSdeG|PSOE|ASG|Geroa Bai|Independiente|AHI|CCa|PNV|Junts|UPN|PP|VOX'.split('|')
pleno = sorted((r for r in fichas if r['co'] not in mesa),key=lambda r:(orden.index(r['pt']),r['ap']))
lugares = sorted(range(len(asientos)),key=lambda i:math.atan2(asientos[i][0]-383,460-asientos[i][1]))
d = {r['co']:i for r,i in zip(pleno,lugares)}
for j,co in enumerate(mesa):
    d[co]=len(asientos)
    asientos.append([383+(j-3)*20,474,0])
assert set(d)=={r['co'] for r in fichas} and len(d)==len(fichas)
planos['senado']=dict(v=[96,76,575,418],s=[12,12,3],a=asientos,d=d,n={},t=[383,392,36,14])
archivo.write_text(json.dumps(planos,ensure_ascii=False,separators=(',',':')),encoding='utf8')
