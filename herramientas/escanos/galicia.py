# Asientos del Parlamento de Galicia -> data/escanos.json. Salen del plano de su web (Composición > Pleno), leído en fuentes/galicia/asientos.json: [código, x, y, grupo].
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); G=json.load(open(R+'/herramientas/fuentes/galicia/asientos.json')); E=json.load(open(R+'/data/escanos.json'))
A=[[round(x/10,1),round((y-2100)/7,1)] for _,x,y,_ in G]
E['galicia']={'v':[2,6,97,78],'s':[3.3,5.2,1],'t':[50.4,75,7,2.7],'a':A,'d':{int(c):i for i,(c,*_) in enumerate(G) if c},'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(E['galicia']['d']))
