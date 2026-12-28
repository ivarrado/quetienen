# Una institución con sus textos en fuentes/<id>/: fichas.json (personas) y bienes.txt (declaraciones, con el formato de historial/dsl.py) -> data/<archivo>.json
# Uso: python3 parlamento.py galicia
import json,os,re,sys
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/historial']; from dsl import lee; from lista import INST
for k in sys.argv[1:]:
    _,ar,web,_,_=next(x for x in INST if x[0]==k); F=json.load(open(f'{A}/fuentes/{k}/fichas.json')); D=lee(f'{A}/fuentes/{k}/bienes.txt',{}); L=[]
    for r in F:
        docs=sorted(D.pop(r['id'],[]),key=lambda d:d['f'])
        for d in docs:
            for z in('oi','o','oc'): d.pop(z,None)
            d['u']=d['u'].removeprefix(web)
        M=[d['m'] for d in docs if d.get('m')]
        L.append({**r,'fin':1,'docs':docs,'m':dict(M[-1]) if M else {x:None for x in('dep','inv','deu','irpf')}|{'inm':0,'viv':0,'veh':0}})
    if k=='valencia':
        for r in L:
            if not r['docs']: r['m']={key:None for key in r['m']}
    json.dump(L,open(f'{A}/../data/{ar}.json','w'),ensure_ascii=False,separators=(',',':')); print(k,len(L),'personas',sum(len(r['docs']) for r in L),'documentos; sin declaración:',[r['n'] for r in L if not r['docs']],'sobran',list(D))
