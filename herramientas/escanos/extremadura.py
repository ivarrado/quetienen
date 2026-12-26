# Asientos de la Asamblea de Extremadura -> data/escanos.json. Salen de su plano oficial (descargas/hemicicloXIIlegis.pdf), leído en fuentes/extremadura/asientos.json: [código, x, y, giro, partido].
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); G=json.load(open(R+'/herramientas/fuentes/extremadura/asientos.json')); E=json.load(open(R+'/data/escanos.json'))
A=[[round(x/30,1),round(y/30,1),round(g)] for _,x,y,g,_ in G]
E['extremadura']={'v':[2,2,113,79],'s':[5.6,7.2,1.2],'t':[58.4,58,8,3],'a':A,'d':{int(c):i for i,(c,*_) in enumerate(G) if c},'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(E['extremadura']['d']))
