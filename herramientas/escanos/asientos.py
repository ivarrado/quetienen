# Congreso XV: código de asiento de las votaciones oficiales (filas.txt) + sitios del salón (pos.txt) -> data/escanos.json
import json,collections
from fit2 import FILAS,FL,J,G,P
D={};N={};mal=[]
def pon(co,code,p):
    co=int(co); assert co not in D; D[co]=p[:2]; N[co]=code
    if p[2] in 'ox' or p[2]!=G[J[co]['pt']]: mal.append((code,J[co]['pt'],p[2]))
for k,(L,g) in FILAS.items():
    if k==1:
        for z,ini in((1,0),(2,8)):
            for i,c in enumerate(FL[f'z{z}f1']):
                if c: pon(c,z*1000+100+i+1,L[ini+i])
        continue
    n=[len(FL[f'z{z}f{k}']) for z in(1,2,3)]; assert sum(n)==len(L); cor=sorted(i for _,i in g[:2]); assert cor==[n[0],n[0]+n[1]],(k,cor,n)
    i=0
    for z in(1,2,3):
        for j,c in enumerate(FL[f'z{z}f{k}']):
            if c: pon(c,z*1000+k*100+j+1,L[i])
            i+=1
for z,xs in((4,{6:200,7:120,8:41}),(5,{6:1333,7:1413,8:1492})):
    for k,x in xs.items():
        A=sorted((p for p in P if p[0]==x and p[1]>920),key=lambda p:-p[1] if z==4 else p[1])
        for j,c in enumerate(FL[f'z{z}f{k}']):
            if c: pon(c,z*1000+k*100+j+1,A[j])
Q={(p[0],p[1]):p for p in P}
for i,(c,q) in enumerate(zip(FL['azul'],[(766,1107),(840,1143),(693,1143),(914,1143),(619,1143),(914,1076),(619,1076),(987,1076),(546,1076)])): pon(c,i+1,Q[q])
print(len(D),len(set(D.values())),'color distinto',len(mal),collections.Counter((b,c) for _,b,c in mal))
a=[list(p[:2]) for p in P]; ix={tuple(p):i for i,p in enumerate(a)}
f='../../data/escanos.json'; O=json.load(open(f))
O['congreso']={'v':[14,26,1505,1146],'s':[33,33,16.5],'t':[766,800,140,52],'a':a,'d':{str(c):ix[p] for c,p in D.items()},'n':{str(c):n for c,n in N.items()}}
json.dump(O,open(f,'w'),separators=(',',':'))
