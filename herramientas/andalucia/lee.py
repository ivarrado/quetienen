import json,re,collections
T=json.load(open('dec.json')); N=dict(json.load(open('dips.json')))
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
def num(s):
    s=s.strip().strip('.'); s=re.sub(r"[´’'`]",'.',s)
    m=re.fullmatch(r'(\d{1,3}(?:\.\d{3})+|\d+),(\d\d),00',s)
    if m: s=m.group(1)+','+m.group(2)
    if re.fullmatch(r'\d{1,3}(\.\d{3})*(,\d+)?|\d+(,\d+)?',s): return float(s.replace('.','').replace(',','.'))
    if re.fullmatch(r'\d{1,3}(\.\d{3})*\.\d\d',s): p=s.rsplit('.',1); return float(p[0].replace('.','')+'.'+p[1])
    if re.fullmatch(r'\d{1,3}(,\d{3})+(\.\d\d)?',s): return float(s.replace(',',''))
    return None
NU=r"\d[\d.,´’']*"
SEC=[('cargos',r'- ?CARGOS PÚBLICOS'),('pub',r'- ?ACTIVIDADES PÚBLICAS'),('ing',r'- ?INGRESOS Y RETRIBUCIONES CON CARGO AL SECTOR PÚBLICO|OTROS INGRESOS Y RETRIBUCIONES'),('priv',r'-? ?ACTIVIDADES PRIVADAS|- ?OTRAS ACTIVIDADES'),('x',r'DECLARACIÓN DE BIENES E INTERESES'),('inm',r'-? ?BIENES INMUEBLES|Clave \(\*\)'),('sal',r'-? ?SALDO TOTAL'),('val',r'-? ?ACCIONES Y PARTICIPACIONES'),('aut',r'-? ?AUTOMÓVILES'),('seg',r'-? ?SEGUROS DE VIDA CUYA'),('deu',r'-? ?CRÉDITOS, PRÉSTAMOS'),('fin',r'En .{3,30}, ?a \d')]
RUIDO=re.compile(r'(no contrata con|contratos con Admin)|^(Valor \(euros\)|NATURALEZA CUYO|DE CUALQUIER|CUALQUIER NATURALEZA|CERTIFICADOS DE|DE DEPÓSITOS Y|DEPÓSITOS Y OTROS|Entidad \(Debe|Descripción \(Debe|valores mobiliarios\)|mobiliarios|\(\*+\)|Clave \(|\d{1,2}$|\(a la fecha|INVERSIONES|FONDOS DE INVERSIONES, CERT)|^.{0,90}Valor \(euros\)$')
rest=[]
def secciones(t):
    S=collections.defaultdict(list); k=None
    for l in t.replace('\f','').split('\n'):
        s=l.strip()
        if not s: continue
        for n,rx in SEC:
            if re.match(rx,s): k=n; break
        S[k].append(l.rstrip())
    return S
def filas(L,c):
    """descripcion ... importe (xx%)  -> con lineas partidas"""
    o=[]; pre=''
    for l in L:
        s=re.sub(r'\s+',' ',l).strip()
        if RUIDO.search(s) or re.match(r'-? ?(ACCIONES Y PART|AUTOMÓV|SEGUROS DE VIDA CUYA|CRÉDITOS, PRÉ)',s): continue
        m=re.match(r'^(.*?)\s{2,}('+NU+r')\s*(?:€|euros)?\s*(?:\(?\s*(\d{1,3}(?:[.,]\d+)?)\s*%\s*\)?)?\s*$',l) or re.match(r'^(.*?)\s('+NU+r',\d\d)\s*(?:€|euros)?\s*(?:\(?\s*(\d{1,3}(?:[.,]\d+)?)\s*%\s*\)?)?\s*$',l) 
        if m and num(m.group(2)) is not None:
            d=re.sub(r'\s+',' ',(pre+' '+m.group(1))).strip(); pre=''; o.append([d,num(m.group(2)),float(m.group(3).replace(',','.')) if m.group(3) else None])
        elif len(re.findall(r'\s{4,}',l.strip()))==0 and o and not pre and s[:1].islower(): o[-1][0]+=' '+s
        else:
            if pre: rest.append((c,'sin valor',pre))
            pre=s
    if pre: o.append([pre,None,None])
    return o
TI={'V':'vivienda','L':'local','O':'otro','R':'terreno','G':'garaje'}
def una(t,c):
    S=secciones(t); d={}
    m=re.search(r'APELLIDOS\s+NOMBRE\s*\n+\s*(.+)',t); a=re.split(r'\s{2,}',m.group(1).strip()); d['ap'],d['no']=a[0],a[-1]
    m=re.search(r'CONCURRENCIA A LAS ELECCIONES\s*\n+\s*(.+)',t); a=re.split(r'\s{2,}',m.group(1).strip()); d['ci'],d['pt']=a[0],a[-1]
    m=re.search(r'profesión/cargo público de\s+(.*?)\s*\n\s*(?:\n|DECLARACIONES DE)',t,re.S); d['prof']=re.sub(r'\s+',' ',m.group(1)).strip() if m else ''
    d['noret']=bool(re.search(r'NO percibe retribuciones',t)); m=re.search(r'MOTIVOS DE LA DECLARACIÓN\s+(.+)',t); d['mot']=m.group(1).strip()
    m=re.search(r'En .{3,40}?,? ?a (\d{1,2}) de (\w+) de (\d{4})',t); d['f']=f'{m.group(3)}-{MES.index(m.group(2).lower())+1:02d}-{int(m.group(1)):02d}' if m else None
    d['inm']=[]
    for l in S['inm']:
        l=re.sub(r'^(\s*)P/N(\s)',r'\1P\2',l); l=re.sub(r'(\d+,\d+)%P \d+,\d+% NP',r'\1%',l)
        m=re.match(r"^\s*([PNMpnm1]?)\s*(?:\(?(\d{1,3}(?:[.,]\d+)?) ?%\)?)?\s+([VLORG])\s+(.*?)\s{2,}(?:(\d{1,3})% de )?("+NU+r")\s*€?\s*(?:\(?\s*(\d{1,3}(?:[.,]\d+)?)\s*%.*)?$",l) if not re.search(r'\(\*',l) else None
        s=re.sub(r'\s+',' ',l).strip()
        if m:
            d['inm'].append({'k':m.group(1).upper(),'t':TI[m.group(3)],'l':m.group(4).strip(),'vc':num(m.group(6)),'pc':next((float(x.replace(',','.')) for x in (m.group(2),m.group(5),m.group(7),(re.search(r'(\d{1,3}(?:[.,]\d+)?) ?%',m.group(4)) or [None,None])[1]) if x),None)})
        elif not re.match(r'-? ?BIENES INM|Clave|.*\(\*',s) and not re.fullmatch(r'\d{1,2}',s): rest.append((c,'inm',s))
    s=' '.join(S['sal']); m=re.search(r'declaración\)\s*('+NU+')',s); d['sal']=num(m.group(1)) if m else None; d['_s']=re.sub(r'\s+',' ',s)[62:]
    for k in ('val','aut','seg','deu'): d[k]=filas(S[k],c)
    for k in ('cargos','pub','ing','priv'): d[k]=[re.sub(r'\s{2,}',' | ',l.strip()) for l in S[k][1:]]
    return d
R={}
for c,v in T.items():
    f1,f2,i,t=v[0]; P=re.split(r'(?=PARLAMENTO DE ANDALUCÍA\. XIII LEGISLATURA)',t); P=[p for p in P if 'APELLIDOS' in p]
    if len(P)!=t.count('DATOS PERSONALES'): P=[p for p in re.split(r'(?=DATOS PERSONALES DEL DECLARANTE)',t) if 'APELLIDOS' in p]
    R[c]={'n':N[c],'id':i,'pub':f1,'act':f2,'D':[una(p,N[c]) for p in P]}
json.dump(R,open('lee.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(len(rest)); [print(r) for r in rest]
    print('saldo raro',[(r['n'],d['_s'][:90]) for r in R.values() for d in r['D'] if d['sal'] is None])
    print('sin fecha',[r['n'] for r in R.values() for d in r['D'] if not d['f']])
    print('sin importe',[(r['n'],k,x[0][:80]) for r in R.values() for d in r['D'] for k in('val','aut','seg','deu') for x in d[k] if x[1] is None])
    print('inm sin valor',[(r['n'],x) for r in R.values() for d in r['D'] for x in d['inm'] if x['vc'] is None])
    print('varias',[(r['n'],[(d['f'],d['mot'][:14],len(d['inm']),d['sal'],len(d['val']),len(d['deu'])) for d in r['D']]) for r in R.values() if len(r['D'])>1])
