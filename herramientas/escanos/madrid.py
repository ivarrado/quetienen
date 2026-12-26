# Asientos de la Asamblea de Madrid -> data/escanos.json. Salen del plano que hay en cada ficha oficial, leído en fuentes/madrid/asientos.json: [código, x, y].
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); G=json.load(open(R+'/herramientas/fuentes/madrid/asientos.json')); E=json.load(open(R+'/data/escanos.json'))
E['madrid']={'v':[-3,4,227,187],'s':[7.8,7.8,2.4],'t':[110.4,62,17,6],'a':[[x,y] for _,x,y in G],'d':{int(c):i for i,(c,*_) in enumerate(G) if c},'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(G),len(E['madrid']['d']))
