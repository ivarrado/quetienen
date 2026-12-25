# Lo que valen hoy los coches y motos de cada uno, por la parte que es suya: x.va (su parte), x.vt (entero, si solo es suya una parte), x.vr=1 si lo pone la declaración; y m.vh = total.
# Andalucía: lo que declaran. Resto: precio nuevo de Hacienda (Orden HAC/1501/2025, anexo I) por el porcentaje que le queda según los años que tiene (anexo IV).
# No cuentan los de una sociedad, los de renting, los clásicos ni los que no dicen el modelo.
import json,re,sys,os
sys.path.insert(0,'..'); from regimen import regimen; from casa import precio,Q
PC=[100,84,67,56,47,39,34,28,24,19,17,13,10]
CC=[(50,950),(75,1150),(125,1600),(150,1700),(200,1900),(250,2250),(350,3100),(450,3800),(550,4150),(750,6700),(1000,10000),(1200,12550),(9999,15500)]
def cc(d):
    m=re.search(r'BMW R ?(80|90|100)(?!\d)',d,re.I)
    if m: return int(m[1])*10
    for m in re.finditer(r'(?<!\d)(\d{2,4})(?!\d)',re.sub(r'\b(19|20)\d\d\b|\d[\d.]* ?(€|euros)|sh ?','',d,flags=re.I)):
        n=int(m[1])
        if 49<=n<=2300 and n not in(50,) or n==49: return n
    if re.search('harley|\\bhd\\b',d,re.I): return 1300
    if re.search(r'burgman|scoop|liberty|vespa|tricity|x-?max|like|fly',d,re.I): return 125
def hoy(x,f):
    d=x['d']
    if x.get('ve0') is not None: return x['ve0'],1
    if x.get('v'): return x.get('e',x['v']),1
    if re.search(r'renting|leasing|\bs\.?l\.?(p|u)?\b|sociedad|\bs\.?a\.?\b|abogados|^\d+ (moto|veh)',d,re.I): return None,0
    b,t,p,fa=precio(d,x.get('y'))
    if t=='moto': c=cc(d); p=next(v for k,v in CC if c<=k) if c else None
    if t not in('coche','moto') or not p: return None,0
    a=[int(k) for k in re.findall(r'(?<![\d.])((?:199|20[0-2])\d)(?!\d)',d)]; y=min(a) if a else x.get('y')
    if not y: return None,0
    return p*PC[min(max(int(f[:4])-y,0),12)]/100,0
if __name__=='__main__':
    n=s=0
    for a in('congreso-15','andalucia-13','cataluna-15','canarias-11','historial'):
        F=f'{Q}data/{a}.json'; J=json.load(open(F)); L=J if isinstance(J,list) else list(J.values())
        for r in L:
            con=[d for d in r['docs'] if d.get('s')]
            for i,d in enumerate(con):
                V=d['s'].get('veh') or []; gan=regimen(con,i) and not any(re.search(r'\d ?%',x['d']) for x in V); tot=0
                for x in V:
                    for k in('va','vt','vr'): x.pop(k,None)
                    v,real=hoy(x,d['f']); s+=v is None; n+=v is not None
                    if v is None: continue
                    q=re.search(r'(\d+) ?%',x['d']); q=int(q[1])/100 if q else .5 if (gan or re.search('gananc',x['d'],re.I)) and not re.search('herencia|privativ',x['d'],re.I) else 1
                    x['va']=round(v*q); tot+=x['va']
                    if q<1: x['vt']=round(v)
                    if real: x['vr']=1
                d['m'].pop('vh',None)
                if tot: d['m']['vh']=tot
            if con and isinstance(J,list): r['m'].pop('vh',None); r['m'].update({'vh':con[-1]['m']['vh']} if con[-1]['m'].get('vh') else {})
        json.dump(J,open(F,'w'),ensure_ascii=False,separators=(',',':'))
        if isinstance(J,list): print(a,[(r['n'],r['m'].get('vh')) for r in sorted(L,key=lambda r:-(r['m'].get('vh') or 0))[:5]])
    print('con valor',n,'sin',s)
