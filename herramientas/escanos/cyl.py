# Asientos de las Cortes de Castilla y León -> data/escanos.json. Salen del hemiciclo oficial (ccyl.es/Parlamento/Composicion), leído en fuentes/cyl/asientos.json: [código, x, y].
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); G=json.load(open(R+'/herramientas/fuentes/cyl/asientos.json')); E=json.load(open(R+'/data/escanos.json')); q=lambda v:round(v/5,1)
E['cyl']={'v':[4,4,173,106],'s':[5.2,5.2,1.4],'t':[90.6,82,14,5],'a':[[q(x),q(y)] for _,x,y in G],'d':{c:i for i,(c,*_) in enumerate(G) if c},'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(G),len(E['cyl']['d']))
