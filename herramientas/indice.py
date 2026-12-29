# Índice de todas las personas para el buscador y los rankings de la portada: data/*.json -> data/indice.json
import json,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); O=[]
J=open(R+'/js/app.js').read(); INST=re.findall(r"\{ id: '(\w+)',[^\n]*?archivo: '(data/[\w-]+\.json)'",J)
SB=set(re.findall(r"\{ id: '(\w+)',[^\n]*?sinBienes: ",J)) # las que no publican bienes: solo sueldo
NUEVO={r['n'] for r in json.load(open(R+'/data/congreso-16.json'))} # del Congreso anterior solo salen los que no repiten, y ya no cuentan como cargos en activo
for k,f in INST:
    for r in json.load(open(f'{R}/{f}')):
        if k=='congreso':
            if r['n'] in NUEVO or r['id'] in('carmen-navarro-lacoba','rosa-quintana-carballo'): continue # estas dos repiten con el nombre completo
            r['fin']=0
        m=r.get('m') or {}; su=r.get('su') or {}
        if r.get('falta') and k not in SB: m={} # sin declaración: solo el sueldo
        O.append({'k':k,'i':r['id'],'c':r['co'],'n':r['n'],'a':r['ap'],'t':r['pt'],'r':r['pr'],'f':r.get('fin',0),'m':[m.get(x) for x in('dep','inv','deu','inm','viv','veh')]+[None if k=='europa' or su.get('p') else su.get('a') or None,m.get('cat',m.get('cae')) if m.get('cat') is not None else m.get('cae'),m.get('vh')]+([m['otr']] if m.get('otr') is not None else []),**({'o':r['fo']} if r.get('fo') else {})})
i=J.index('  const FAM = [['); 
for n,v,q in re.findall(r"\['([^']+)', (\d+(?:\.\d+)?), '([^']+)'(?:, \d+)?\]",J[i:J.index('const Q = ',i)]): O.append({'k':'casareal','i':'','c':0,'n':n,'a':n.split(' ',1)[-1],'t':'Casa Real','r':q,'f':1,'m':[None]*6+[float(v)]})
# La Comisión publica intereses, sin una cuantía patrimonial comparable.
O.append(dict(k='comision',i='',c=335,n='Teresa Ribera Rodríguez',a='Ribera Rodríguez',t='PSOE',r='España',f=1,m=[None]*9))
json.dump(O,open(R+'/data/indice.json','w'),ensure_ascii=False,separators=(',',':')); print(len(O),'personas',os.path.getsize(R+'/data/indice.json')//1024,'KB',{k:sum(x['k']==k for x in O) for k in {x['k'] for x in O}})
# los coches de quien repite en el Congreso van a su ficha nueva
C=json.load(open(R+'/data/coches.json')); IDS={r['id'] for r in json.load(open(R+'/data/congreso-16.json'))}
for c in C:
    if c['k']=='congreso' and c['i'] in IDS: c['k']='congreso16'
json.dump(C,open(R+'/data/coches.json','w'),ensure_ascii=False,separators=(',',':'))
