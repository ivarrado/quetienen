# Cuántos de los 466 en activo están ya comprobados. Quien no tiene ningún cargo en cargos.json NO cuenta como comprobado hasta que esté en vistos.json, con lo que se leyó para saber que no ha tenido otros cargos (biografía oficial, listas...).
# Un cargo solo está cerrado si tiene su declaración puesta o si está en sin.json, donde se apunta qué se miró en la web de esa institución para saber que no la publica.
import json,re,os,unicodedata,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); D=R+'/data/'
nz=lambda s:re.sub(r'[^a-z]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip()
H=json.load(open(D+'historial.json')); C=json.load(open(R+'/herramientas/historial/cargos.json')); SIN=json.load(open(R+'/herramientas/historial/sin.json')); VIS=json.load(open(R+'/herramientas/historial/vistos.json'))
P=[f"{i}/{r['id']}" for i,f in(('congreso','congreso-15'),('andalucia','andalucia-13'),('cataluna','cataluna-15'),('canarias','canarias-11')) for r in json.load(open(D+f+'.json')) if (r.get('xvi') if i=='congreso' else r.get('fin'))]
pend=collections.defaultdict(list); ab={}
for q in P:
    O=nz(' | '.join(d.get('oc') or d['o'] for d in H.get(q,{}).get('docs',[]))+' | '+' | '.join(d['o'] for d in H.get(q,{}).get('docs',[])))
    if not C.get(q) and q not in VIS: ab[q]=['Sin mirar qué otros cargos ha tenido']; pend['Sin mirar qué otros cargos ha tenido'].append(q)
    for c in C.get(q,[]):
        pl=re.sub(r'\s[\d,–-]+$','',c)
        if nz(pl) in O or any(nz(x) in(nz(pl),nz(q+' '+pl)) for x in SIN): continue
        ab.setdefault(q,[]).append(c); pend[pl].append(q)
if __name__=='__main__':
    n=collections.Counter(q.split('/')[0] for q in P); a=collections.Counter(q.split('/')[0] for q in ab)
    print('comprobados',len(P)-len(ab),'de',len(P),{k:f'{n[k]-a[k]}/{n[k]}' for k in n}); print(len(pend),'instituciones pendientes')
    import sys
    if len(sys.argv)>1:
        for k,v in sorted(pend.items(),key=lambda z:-len(z[1])): print(' ',k,'|',' '.join(x.split('/')[0][0]+':'+x.split('/')[1][:24] for x in v))
