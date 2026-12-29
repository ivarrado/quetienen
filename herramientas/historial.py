# Declaraciones anteriores de cada persona, también de otras administraciones -> data/historial.json
# {institución/id: {n, docs:[{f, t, u (enlace oficial completo), oi (institución), o (de dónde es), s, m}]}}
# Fuentes en herramientas/historial/: andalucia-12.json (id -> declaraciones ya leídas) y congreso.json (id -> {legislatura: [pdf]}), más las propias fichas de quien está en dos instituciones.
import copy,json,os,re,unicodedata
from lista import INST
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); W='https://www.congreso.es'; A='https://www.parlamentodeandalucia.es'
nz=lambda s:re.sub(r'\s+',' ',re.sub('[^a-z ]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())).strip()
F={i:(a,w,n) for i,a,w,n,_ in INST}
J={k:json.load(open(f'{R}/data/{v[0]}.json')) for k,v in F.items()}; H={}; HT=f'{R}/herramientas/historial/'
def pon(k,r,d): H.setdefault(f"{k}/{r['id']}",{'n':r['n'],'docs':[]})['docs'].append(d)
IGUAL={'pere lluis huguet tous':'pedro luis huguet tous','maria carmen navarro lacoba':'carmen navarro lacoba','rosa maria quintana carballo':'rosa quintana carballo','maria mar blanco garrido':'maria del mar blanco garrido','maria mercedes cantalapiedra alvarez':'maria de las mercedes cantalapiedra alvarez','carlos fernando garcia adanero':'carlos garcia adanero','isabel belen iniesta egido':'isabel iniesta egido','ana maria martinez labella':'ana martinez labella'} # la misma persona, con el nombre escrito de otra forma
P={}
for k,L in J.items():
    for r in L: P.setdefault(IGUAL.get(nz(r['n']),nz(r['n'])),[]).append((k,r))
an=json.load(open(HT+'andalucia-12.json')) if os.path.exists(HT+'andalucia-12.json') else {}
lo=json.load(open(HT+'locales.json')) if os.path.exists(HT+'locales.json') else {}
ot=json.load(open(HT+'otros.json')) if os.path.exists(HT+'otros.json') else {}
le=json.load(open(HT+'congreso-leidas.json')) if os.path.exists(HT+'congreso-leidas.json') else {}
co=json.load(open(HT+'congreso.json')) if os.path.exists(HT+'congreso.json') else {}
for V in P.values():
    for k,r in V:
        for k2,r2 in V: # ayuntamientos y diputaciones
            for d in lo.get(f"{k2}/{r2['id']}",[]): pon(k,r,copy.deepcopy(d))
            if any(x.get('xvi') if kk=='congreso' else x.get('fin') for kk,x in V): # solo de quien sigue en activo
                for d in ot.get(f"{k2}/{r2['id']}",[]): pon(k,r,copy.deepcopy(d))
        for k2,r2 in V: # lo que declaró en la otra institución
            if k2!=k:
                for d in r2['docs']: e=copy.deepcopy(d); e['u']=F[k2][1]+e['u']; e['oi'],e['o']=k2,F[k2][2]; pon(k,r,e)
            if k2=='andalucia':
                for d in an.get(r2['id'],[]): e=copy.deepcopy(d); e['u']=A+e['u']; e['oi'],e['o']='andalucia','Andalucía, XII legislatura'; pon(k,r,e)
        for leg,L in {l:u for k2,r2 in V for l,u in (co.get(f"{k2}/{r2['id']}") or {}).items()}.items(): # las legislaturas antiguas del Congreso, en todas las fichas de la persona
            for u in L:
                m=re.search(r'_(\d{3})_e_\d+_(\d{4})(\d\d)(\d\d)',u)
                if m: pon(k,r,{'f':f'{m[2]}-{m[3]}-{m[4]}','t':{'000':0,'002':2}.get(m[1],1),'u':W+u,'oi':'congreso','o':f'Congreso, {leg} legislatura',**copy.deepcopy(le.get(u,{}))})
for v in H.values(): v['docs']=sorted({(d['u'],d['f'],d['t']):d for d in v['docs']}.values(),key=lambda d:d['f']) # sin repetir la misma, que puede llegar por dos caminos
json.dump(H,open(R+'/data/historial.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(H),'personas',sum(len(v['docs']) for v in H.values()),'documentos',sum('s' in d for v in H.values() for d in v['docs']),'leídos',os.path.getsize(R+'/data/historial.json')//1024,'KB')
