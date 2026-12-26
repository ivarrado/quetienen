# Asientos del Parlamento Vasco -> data/escanos.json. No publica ningún plano: la Mesa es la real; el lado de cada grupo y el orden dentro de él son orientativos.
import json,os,math,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); F=json.load(open(R+'/herramientas/fuentes/paisvasco/fichas.json')); E=json.load(open(R+'/data/escanos.json'))
A=[]; T=[]
for r,n in ((33,8),(45,11),(57,14),(69,18),(81,20)):
    for k in range(n): t=-90+180/n*(k+.5); A.append([round(r*math.sin(math.radians(t)),1),round(r*math.cos(math.radians(t)),1),round(-t)]); T.append((t,r))
d={}; co={r['n']:r['co'] for r in F}; q=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
M=['Eraitz Saez de Egilaz Ramos','Eba Blanco de Angulo','Bakartxo Tejeria Otermin','Susana Corcuera Leunda','Jon Aiartza Zallo']
for i,n in enumerate(M):
    A.append([(i-2)*11,-24,0])
    if n: d[co[n]]=len(A)-1
O=sorted(range(len(T)),key=lambda i:(T[i][0],T[i][1])); L=[]
for g in ('EH Bildu','Mixto','Socialistas Vascos','Nacionalistas Vascos','Popular Vasco'): L+=sorted((r for r in F if r['g']==g and r['co'] not in d),key=lambda r:q(r['ap']))
i0=0
for r,i in zip(L,O): d[r['co']]=i
E['paisvasco']={'v':[-91,-34,182,123],'s':[8.4,8.4,2],'t':[0,6,12,4.4],'a':A[:],'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
