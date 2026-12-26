# Asientos del Parlamento de Navarra -> data/escanos.json. La sala, las sillas y la zona de cada grupo son reales: foto oficial del salón de plenos
# (parlamentodenavarra.es, «Descubre el Parlamento») y reparto por grupos de Diario de Noticias, 16-6-2023. Quién ocupa cada silla dentro de su grupo no se publica: va por orden alfabético.
import json,os,math,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); F=json.load(open(R+'/herramientas/fuentes/navarra/fichas.json')); E=json.load(open(R+'/data/escanos.json'))
A=[]; Z=[]
def arco(r,a,b,z): # θ desde abajo, positivo a la derecha
    n=len(z); w=(b-a)/n
    for k,g in enumerate(z): t=math.radians(a+w*(k+.5)); A.append([round(r*math.sin(t),1),round(r*math.cos(t),1),round(-(a+w*(k+.5)))]); Z.append(g)
r0,r1,r2,r3=31,43.5,56,68.5; L,C,D=(-124,-43),(-37,37),(43,124)
arco(r1,*L,['UPN']*5); arco(r2,*L,['UPN']*6); arco(r3,*L,['UPN']*4+['']+['PP']*3); arco(r0,*L,['']*4)
arco(r0,*C,['']*5); arco(r1,*C,['Geroa Bai']*5); arco(r2,*C,['']*4+['Geroa Bai']*2); arco(r3,*C,['VOX']*2+['']+['Contigo Navarra']*3+['']+['EH Bildu'])
arco(r0,*D,['']*3+['PRE']); arco(r1,*D,['PSOE']*5); arco(r2,*D,['']+['PSOE']*5); arco(r3,*D,['EH Bildu']*8)
M={'Yolanda Ibáñez Pérez':-22,'Juan Luis Sánchez de Muniáin Lacasia':-11,'Unai Hualde Iglesias':0,'María Teresa Esporrín Las Heras':11,'Adolfo Araiz Flamarique':22}
d={}; co={r['n']:r['co'] for r in F}
for x in(-33,-22,-11,0,11,22,33):
    A.append([x,-60,0]); Z.append('M'); n=next((n for n,v in M.items() if v==x),None)
    if n: d[co[n]]=len(A)-1
d[co['María Victoria Chivite Navascués']]=Z.index('PRE')
q=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
for g in sorted(set(Z)-{'','M','PRE'}):
    P=sorted((r for r in F if (('VOX' if r['pt']=='No adscrita' else r['pt'])==g) and r['co'] not in d),key=lambda r:q(r['ap'])); S=[i for i,z in enumerate(Z) if z==g]; assert len(P)<=len(S),(g,len(P),len(S))
    for r,i in zip(P,S): d[r['co']]=i
E['navarra']={'v':[-77,-68,154,143],'s':[8.4,8.4,2],'t':[0,3,12,4.4],'a':A,'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
