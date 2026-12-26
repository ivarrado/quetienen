# Asientos de la Asamblea Regional de Murcia -> data/escanos.json. La Asamblea no publica ningún plano: la Mesa es la real; el lado de cada grupo y el orden dentro de él son orientativos.
import json,os,math,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); F=json.load(open(R+'/herramientas/fuentes/murcia/fichas.json')); E=json.load(open(R+'/data/escanos.json'))
A=[]; T=[]
for r,n in ((33,10),(45,13),(57,17)):
    for k in range(n): t=-90+180/n*(k+.5); A.append([round(r*math.sin(math.radians(t)),1),round(r*math.cos(math.radians(t)),1),round(-t)]); T.append((t,r))
d={}; co={r['n']:r['co'] for r in F}
M={'Virginia Lopo Morales':-22,'Miguel Ángel Miralles González-Conde':-11,'Visitación Martínez Martínez':0,'Alfonso Martínez Baños':11,'María del Carmen Ruiz Jódar':22}
for n,x in M.items(): A.append([x,-24,0]); d[co[n]]=len(A)-1
q=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
O=sorted(range(len(T)),key=lambda i:(T[i][0],T[i][1])); L=[]
for g in ('Socialista','Mixto','Vox','Popular'): L+=sorted((r for r in F if r['g']==g and r['co'] not in d),key=lambda r:q(r['ap']))+([None] if g=='Socialista' else [])
assert len(L)<=len(O),(len(L),len(O))
for r,i in zip(L,O):
    if r: d[r['co']]=i
E['murcia']={'v':[-67,-34,134,99],'s':[8.4,8.4,2],'t':[0,6,12,4.4],'a':A,'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
