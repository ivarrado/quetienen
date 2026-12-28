# Plano nominal de https://www.cortsvalencianes.es/es/composicion/organos/pleno
# Los números del SVG se cruzan con las fichas del Pleno y la Mesa.
# Pérez Llorca figura en el asiento 14 del Gobierno. Luis Peris no figura en el plano.
import json
from pathlib import Path
src=Path(__file__)
data=json.loads(src.with_suffix('.json').read_text())
coords,seats=data['coords'],data['seats']
assert len(set(seats.values()))==len(seats)==98 and set(seats.values())<=coords.keys()
p=src.parents[2]/'data/escanos.json'
plans=json.loads(p.read_text(encoding='utf8'))
plans['valencia']=dict(v=[0,0,150,76],s=[4.54,4.54,2.27],a=list(coords.values()),d={k:list(coords).index(n) for k,n in seats.items()},n=seats,t=[75,67,5,2.2])
p.write_text(json.dumps(plans,ensure_ascii=False,separators=(',',':')),encoding='utf8')
