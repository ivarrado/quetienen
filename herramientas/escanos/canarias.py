# Asientos del Parlamento de Canarias -> data/escanos.json
# Forma de la sala: foto oficial (https://www.parcan.es/informacion/salas/pleno/): dos bloques enfrentados de tres filas que se curvan hacia la puerta; los asientos azules del Gobierno, a la derecha mirando a la Presidencia.
# Zona de cada grupo: Resolución de la Mesa de 14-7-2015 (BOPC 12/2015): el Gobierno, con su presidente junto a la Mesa; detrás, los grupos que lo apoyan de mayor a menor; enfrente, los de la oposición de mayor a menor; al final, el Mixto.
# Lo que no se publica es el asiento concreto de cada uno dentro de su grupo: van por orden alfabético.
import json,math,os,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data'); L=[r for r in json.load(open(f'{R}/canarias-11.json')) if r.get('fin')]; E=json.load(open(f'{R}/escanos.json'))
nz=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
MESA=['ana-maria-oramas-gonzalez-moro','mario-cabrera-gonzalez','astrid-maria-perez-batista','gustavo-adolfo-matos-exposito','patricia-hernandez-gutierrez'] # de izquierda a derecha; la presidenta, en el centro
GOB=['fernando-clavijo-batlle','manuel-dominguez-gonzalez','nieves-lady-barreto-hernandez','poli-suarez-nuez']
A=[]; pas=6.1; y0=19; n=10; cx=57.5; cy=y0+(n-1)*pas
def fila(x,arc): # recta y luego curva hacia el pasillo; devuelve puntos con su avance desde la Presidencia
    r=x-cx; P=[(x,y0+i*pas,i/(n-1)) for i in range(n)]
    for j in range(1,arc+1): a=math.radians(j*82/arc if r>12 else j*70/arc); P.append((cx+r*math.cos(a),cy+r*math.sin(a),1+j/arc))
    return P
D=[fila(61.5,0),fila(72.5,4),fila(83.5,7)]; I=[[(100-x,y,t) for x,y,t in f] for f in D]; d={}
def pon(p): A.append([round(p[0],1),round(p[1],1)]); return len(A)-1
B={r['id']:r['co'] for r in L}
for i,m in enumerate(MESA): d[B[m]]=pon((50+(i-2)*7.2,4,0))
for i,p in enumerate(D[0]):
    k=pon(p)
    if i<len(GOB): d[B[GOB[i]]]=k
resto=[r for r in L if r['id'] not in MESA+GOB]; falta=[{'co':'f0','ap':'Ramírez Cubas','pt':'CCa'}]
def llena(F,grupos):
    S=sorted((p for f in F for p in f),key=lambda p:(round(p[2],2),p[0] if F is not Ii else -p[0])); K=[pon(p) for p in S]; j=0
    for g in grupos:
        for r in sorted([r for r in resto+falta if r['pt']==g],key=lambda r:nz(r['ap'])): d[r['co']]=K[j]; j+=1
    return len(K)-j
Ii=I; print('libres',llena(D[1:],['CCa','PP','ASG','AHI']),llena(I,['PSOE','NC','VOX','No adscrita']))
assert len(d)==len(L)+1==70
E['canarias']={'v':[4,-3,92,107],'s':[5,4.6,1],'t':[50,48,9,3.4],'a':A,'d':d,'n':{}}
json.dump(E,open(f'{R}/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),'asientos',len(d),'ocupados')
