# Congreso, XVI legislatura: el Congreso aún no ha publicado qué escaño ocupa cada uno («próximamente», 29-12-2026).
# La forma del salón es la misma de la XV. La Mesa está en su sitio; lo demás es orientativo: por partido, de derecha a izquierda como en la XV.
import json,math,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); E=json.load(open(R+'/data/escanos.json')); O=E['congreso']; A=O['a']
F=json.load(open(R+'/herramientas/fuentes/congreso16/fichas.json')); X={str(r['co']):r for r in json.load(open(R+'/data/congreso-15.json'))}
ME=[f for f in F if f['bio'] and 'del Congreso, desde el 23' in f['bio'][0]]
mesa=[O['d'][str(r['co'])] for r in X.values() if any('Mesa del Congreso' in c[0] or c[0] in('Presidencia del Congreso','Vicepresidencia del Congreso') for c in (r.get('su') or {}).get('c') or []) and str(r['co']) in O['d']]
assert len(mesa)==9,len(mesa)
cx,cy=O['t'][0]+O['t'][2]/2,O['t'][1]
usados=set(O['d'].values())-set(mesa)
ang=sorted(usados,key=lambda i:math.atan2(cy-A[i][1],A[i][0]-cx) if A[i][1]<cy else (0 if A[i][0]>cx else math.pi)+(-(A[i][1]-cy)/2000 if A[i][0]>cx else (A[i][1]-cy)/2000))
xm={}
for co,i in O['d'].items(): xm.setdefault(X[co]['pt'],[]).append(A[i][0])
izq=sum(xm['PSOE'])/len(xm['PSOE'])<sum(xm['PP'])/len(xm['PP'])
orden='Adelante|Frente Amplio|EH Bildu|BNG|ERC|MÉS per Mallorca|Compromís|PSOE|Junts|PNV|CCa|UPN|PP|VOX'.split('|')
if izq: ang=ang[::-1] # de izquierda (ángulo pi) a derecha
P=sorted((f for f in F if f not in ME),key=lambda f:(orden.index(f['pt']),f['ap'])); assert len(P)==len(ang),(len(P),len(ang))
d={str(f['co']):i for f,i in zip(P,ang)}
car=['Presidenta','Vicepresidenta primera','Vicepresidenta segunda','Vicepresidente tercero','Vicepresidente cuarto','Secretaria primera','Secretario segundo','Secretaria tercera','Secretario cuarto']
ME.sort(key=lambda f:next(i for i,c in enumerate(car) if f['bio'][0].startswith(c))); ms=sorted(mesa,key=lambda i:abs(A[i][0]-sum(A[j][0] for j in mesa)/9))
for f,i in zip(ME,ms): d[str(f['co'])]=i
assert len(d)==350; E['congreso16']={**O,'d':d,'n':{}}; json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print('congreso16',len(d),'izquierda a la izquierda' if izq else 'al revés')
