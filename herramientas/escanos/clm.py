# Asientos de las Cortes de Castilla-La Mancha -> data/escanos.json. Las Cortes no publican el plano. La Mesa (elegida el 22-6-2023), el banco del Gobierno delante
# y Vox en primera fila salen de las fotos oficiales y de prensa del salón (iglesia de San Gil); el lado de cada grupo y el orden dentro de él son orientativos.
import json,os,math,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); F=json.load(open(R+'/herramientas/fuentes/clm/fichas.json')); E=json.load(open(R+'/data/escanos.json'))
A=[]; Z=[]
def arco(r,z,a=-90,b=90,dy=0):
    n=len(z); w=(b-a)/n
    for k,g in enumerate(z): t=math.radians(a+w*(k+.5)); A.append([round(r*math.sin(t),1),round(r*math.cos(t)+dy,1),round(-(a+w*(k+.5)))]); Z.append(g)
S,P,V='PSOE','PP','VOX'
arco(24,['GO']*3,-80,0); arco(36,[S]*4+['']+[V]*4); arco(48,[S]*5+['']+[P]*5); arco(60,[S]*6+['']*2+[P]*6)
co={r['n']:r['co'] for r in F}; d={}
G=[i for i,z in enumerate(Z) if z=='GO']
for n,i in zip(('José Manuel Caballero Serrano','José Luis Martínez Guijarro','Emiliano García-Page Sánchez'),G): d[co[n]]=i
M={'Santiago Lucas-Torres López-Casero':-11,'Pablo Bellido Acevedo':0,'Josefa Navarrete Pérez':11,'Tania María Andicoberry Esparcia':-22}
for x in(-22,-11,0,11,22):
    A.append([x,-26,0]); Z.append('M'); n=next((n for n,v in M.items() if v==x),None)
    if n: d[co[n]]=len(A)-1
q=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
for g in (S,P,V):
    L=sorted((r for r in F if r['pt']==g and r['co'] not in d),key=lambda r:q(r['ap'])); I=[i for i,z in enumerate(Z) if z==g]; assert len(L)<=len(I),(g,len(L),len(I))
    for r,i in zip(L,I): d[r['co']]=i
E['clm']={'v':[-70,-35,140,103],'s':[8.4,8.4,2],'t':[0,3,12,4.4],'a':A,'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
