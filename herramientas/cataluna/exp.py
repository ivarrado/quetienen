# Parlament de Catalunya: de las fichas oficiales (w/) a cataluna-15.json
import re,html,json,unicodedata,collections
C=json.load(open('codis.json')); X=open('lista.html',encoding='utf8').read()
lim=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).replace('\xa0',' ').strip()
def num(x):
    m=re.search(r'-?[\d.]+(?:,\d+)?',x or ''); return round(float(m.group(0).replace('.','').replace(',','.')),2) if m else None
def fe(x):
    m=re.search(r'(\d\d?)[./](\d\d?)[./](\d{4})',x or ''); return f'{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}' if m else None
slug=lambda x:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode()).strip('-')
PT=[('Socialistes','PSC','Socialistes i Units per Avançar'),('Junts','Junts','Junts per Catalunya'),('Esquerra Republicana','ERC','Esquerra Republicana'),('Partit Popular','PP','Popular'),('VOX','VOX','VOX'),('Comuns','Comuns','Comuns'),('Unitat Popular','CUP','CUP'),('Aliança','Aliança','Mixt')]
TI={'Habitatge':'vivienda','Garatge':'garaje','Finca rústica':'terreno','Altres immobles urbans':'otro','Local':'local'}
HI={'Compravenda':'compra','Herència':'herencia','Donació':'donación'}
S=[('Béns immobles','inm'),('Import aproximat de comptes','dep'),('Accions i altres tipus','acc'),('Altres valors mobiliaris','alt'),('Plans de pensions','pla'),('Participacions en societats','soc'),('Automòbils','veh'),('Altres béns i drets','obj'),('Préstecs hipotecaris','pre'),('Altres consideracions','ob'),('Notes sobre la disponibilitat','not'),('Capital mobiliari','cap')]
def mia(x): # frases en mayúsculas a tipo frase
    x=x.strip(' .'); return x if not x.isupper() or len(x)<5 else x.capitalize()
def tok(s):
    s=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->|<thead.*?</thead>','',s,flags=re.S); s=s[s.find('name="declaracio_bens"'):] ; o=[]
    for p in re.split(r'(<tr>.*?</tr>)',s,flags=re.S):
        if p.startswith('<tr>'): o.append([lim(x) for x in re.findall(r'<td[^>]*>(.*?)</td>',p,re.S)])
        else:
            for l in re.sub('<[^>]+>','\n',p).split('\n'):
                l=lim(l)
                if l.startswith('Aneu al'): return o
                if l: o.append(l)
    return o
HO=[]; CR=[(r'ico\b','Préstamo ICO para empresas'),(r'agr','Préstamo agrario'),(r'familiar','Préstamo de familiares'),(r'micro','Microcrédito'),(r'hipotec|hiptec',"Préstamo hipotecario"),(r'p[eè]rsonal|consum',"Préstamo personal"),(r'vehic|cotxe|coche|moto',"Préstamo para vehículo"),(r'estudi',"Préstamo de estudios"),(r'habitatge','Préstamo para vivienda'),(r'pr[eèé]ste|cr[eè]dit','Préstamo')]
VE=[(r'\bcotxe\b','Coche'),(r'\bturisme\b','Turismo'),(r'embarcació','Embarcación'),(r'vehicle clàssic','Vehículo clásico'),(r'^vehicle','Vehículo'),(r'2a mà de|segona mà','segunda mano'),(r'herència','herencia'),(r'titularitat','titularidad'),(r'propietat','propiedad'),(r'elèctric','eléctrico'),(r'gris fosc','gris oscuro'),(r'negre','negro'),(r'automovil\b|automòbil','Automóvil'),(r'portes','puertas'),(r'matricula del','matrícula de')]
def coche(x):
    x=re.sub(r'(?:amb )?matr[ií]cula (?=\d{4} ?[a-z]{3})|\b\d{4}[ -]?[bcdfghjklmnprstvwxyz]{3}\b|\b[a-z]{1,2}[ -]\d{4}[ -][a-z]{1,2}\b','',mia(x),flags=re.I)
    for a,b in VE: x=re.sub(a,b,x,flags=re.I)
    x=re.sub(r'\s+',' ',x).strip(' .-'); return x[:1].upper()+x[1:]
OUT=[]; raro=[]
EX={'1078':[('val',{'d':'Letras del Tesoro','v':54000.0})],'725':[('otros',{'d':'Dinero que le deben (derecho de crédito)','v':175597.0})]} # importes escritos en las observaciones: codi -> [(apartado, línea)]
for c in C:
    f=re.sub(r'<script.*?</script>|<style.*?</style>','',open(f'w/{c}_f.html',encoding='utf8').read(),flags=re.S); t=lim(f)
    n=re.search(r'Aneu al peu de la pàgina (.*?) Filiació',t[t.find('Aneu al peu'):])
    if not n: raro.append((c,'sin ficha',t[:300])); continue
    n=n.group(1); n=re.sub(r'^.{0,16}?Sra?\. ','',n).strip()
    ll=re.search(r'Llista Electoral: (.*?) Circumscripció',t).group(1); p=next((x for x in PT if x[0].lower() in ll.lower()),None)
    if not p: raro.append((c,n,'lista',ll)); continue
    pr=re.search(r'Circumscripció electoral (?:de |d\')?(\w+)',t).group(1)
    r={'id':slug(n),'co':int(c),'n':n,'ap':' '.join(n.split()[1:]),'pt':p[1],'g':p[2],'pr':pr,'fin':1,'docs':[]}
    al=[fe(x) for x in re.findall(r'Membre\. Alta: ([\d.]+)',t)]; al=[x for x in al if x]
    if al: r['a']=max(al)
    L=re.split('<[^>]+>',f); L=[lim(x) for x in L]; L=[x for x in L if x]
    bio=[]
    for k in('Formació i activitat professional','Trajectòria política i institucional'):
        if k in L:
            for x in L[L.index(k)+1:]:
                if x in('Trajectòria política i institucional','Altres','Declaracions','Activitat cívica i cultural') or x.startswith(('Aneu','Publicacions','Data d')): break
                bio.append(x)
    bio=[' '.join(y for y in re.split(r'(?<=[.;]) (?=[A-ZÀ-Ú])',b) if not re.search(r'\b(fills?|filles?|casada?|parella|vídua|divorciad|soltera?|Viu a)\b',y,re.I)) for b in bio]; bio=[y.strip() for b in bio for y in re.split(r'(?<=[a-zà-ú)\]\d]\.) (?=[A-ZÀ-Ú])',b) if len(y)>12]
    if bio: r['bio']=bio
    K=tok(open(f'w/{c}_b.html',encoding='utf8').read()); d={'f':fe(next(x for x in K if isinstance(x,str) and x.startswith('Declaració de béns'))),'t':0,'u':f'/web/composicio/diputats-fitxa/declaracions-bens/index.html?p_codi={c}&p_legislatura=15','ren':[]}
    s={'inm':[],'val':[],'otros':[],'veh':[],'pre':[],'dep':None,'irpf':None}; e=None; ob=[]
    for x in K:
        if isinstance(x,str):
            q=next((k for a,k in S if x.startswith(a)),None)
            if q: e=q; continue
            v=num(x) if re.match(r'(Import|Valor Total): ',x) else None
            if v is not None:
                if e=='dep': s['dep']={'d':'Cuentas y depósitos, solo su parte','v':v}
                elif e in('acc','alt','pla'): s['val'].append({'d':{'acc':'Acciones y similares','alt':'Deuda pública, fondos y otros valores','pla':'Planes de pensiones'}[e],'v':v})
                else: raro.append((c,n,e,x))
            elif e in('ob','not'): ob.append(x)
            elif not x.startswith('Declaració de béns') and x!='name="declaracio_bens">': raro.append((c,n,e,x[:120]))
        elif not x: continue
        elif e=='inm':
            i={'t':{TI[x[0]]:1}}; pc=num(x[2])
            if pc is not None: i['pc']=pc
            if re.match(r'\d{4}$',x[4]) and 1900<int(x[4])<2027: i['y']=int(x[4])
            if x[3] in HI: i['h']=HI[x[3]]
            if x[1]!='Propietat' and x[1]: i['q']={'Usdefruit':'Usufructo','Nua propietat':'Nuda propiedad','Altres':'Otro derecho'}.get(x[1],x[1])
            i['vc']=num(x[5]); s['inm'].append(i)
        elif e=='veh': s['veh'].append({'d':coche(x[1]),**({'y':int(fe(x[0])[:4])} if fe(x[0]) else {})})
        elif e=='pre': s['pre'].append({'d':next((b for a,b in CR if re.search(a,x[0],re.I)),mia(x[0])),'p':num(x[1])})
        elif e=='soc': s['val'].append({'d':f'{x[0]}, {x[1]} de la sociedad','v':num(x[3])})
        elif e=='obj' and re.match('hipoteca',x[0],re.I): s['pre'].append({'d':'Préstamo hipotecario','p':num(x[1])}); HO.append((n,x,[q for q in s['pre'][:-1]]))
        elif e=='obj': s['otros'].append({'d':mia(x[0]),'v':num(x[1])})
        else: raro.append((c,n,e,x))
    if c in EX:
        for k,z in EX[c]: s[k].append(z)
    if ob and 'residència habitual) està' not in ' '.join(ob): d['ob']=' '.join(ob)
    su=lambda l,k:round(sum(z[k] or 0 for z in l),2) if l else None
    m={'dep':s['dep'] and s['dep']['v'],'inv':su(s['val'],'v'),'deu':su(s['pre'],'p'),'inm':len(s['inm']),'viv':sum('vivienda' in i['t'] for i in s['inm']),'veh':len(s['veh']),'irpf':None,'cat':su(s['inm'],'vc')}
    ot=[z['v'] for z in s['otros'] if z['v']]
    if ot: m['inv']=round((m['inv'] or 0)+sum(ot),2)
    d['s']=s; d['m']=m; r['docs'].append(d); r['m']=m
    u='/web/composicio/diputats-fitxa/'
    r['mas']=[['Intereses económicos',u+f'declaracions-econom/index.html?p_codi={c}&p_legislatura=15','Trabajos anteriores, empresas y otros intereses'],['Lo que cobró del Parlament',u+f'rendes-anuals/index.html?p_codi={c}','Rentas anuales que publica el Parlament']]
    a=lim(re.sub(r'<script.*?</script>','',open(f'w/{c}_r.html',encoding='utf8').read(),flags=re.S)); z=re.search(r'Anualitat (\d{4}) Import Retribucions ([\d.,]+) € Indemnització .*?patrimoni\) ([\d.,]+) €(?: Observacions (.*?))? Aneu al',a)
    if z:
        o=z[4] or ''; R,I=num(z[2]),num(z[3]); r['su']={'y':int(z[1]),'r':R,'i':I,'a':round(R+I,2)}
        if 'President de la Gen' in o: r['su']['o']='gov'
        elif 'Conseller' in o: r['su']['o']='gov'
        elif 'renunciat' in o: r['su']['o']='ren'
        elif 'opta només' in o: r['su']['o']='ind'
        elif o: raro.append((c,n,'obs',o))
    if r.get('su') and 0<r['su']['a']<50000 and r['su'].get('o')!='ind': r['su']['p']=1
    if d['f']: OUT.append(r)
    else: raro.append((n,'sin declaración'))
OUT.sort(key=lambda r:slug(r['ap'])); assert len({r['id'] for r in OUT})==len(OUT)
T=json.load(open('../../data/congreso-15.json')); B={slug(re.sub(r' i ',' ',r['n'])):r['id'] for r in T}
for r in OUT:
    k=slug(re.sub(r' i ',' ',r['n']))
    if k in B: r['tb']=[['congreso',B[k],'Congreso, 2023 a 2026']]
json.dump(OUT,open('cataluna-15.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    print(len(OUT),'raro',raro); print('hip en otros',HO)
    for q in('Cid Colomer','Esteller Ruedas','Orriols'):
        r=next(r for r in OUT if q in r['n']); print(r['co'],r['n'],json.dumps(r['docs'][0]['s'],ensure_ascii=False)[:700])
    print('sueldos',[(r['su']['a'],r['su']['r'],r['n'],r['pr']) for r in sorted([r for r in OUT if r.get('su')],key=lambda r:r['su']['a']) if 0<r['su']['a']][:9]); A=sorted(r['su']['a'] for r in OUT if r.get('su') and r['su']['a']>50000); print([A[len(A)*i//5] for i in range(1,5)],len(A))
    print([(r['n'],r['docs'][0]['f']) for r in OUT if not r['docs'][0]['f'] or r['docs'][0]['f']<'2024'],'sin nada',[r['n'] for r in OUT if not any(r['m'].values())]); print([x['d'] for r in OUT for x in r['docs'][0]['s']['veh'] if re.search(r'\d{4}|matr',x['d'])]); print([(r['n'],b[:90]) for r in OUT[:3] for b in r.get('bio',[])],sum('bio' in r for r in OUT))
    print([x for r in OUT for x in re.findall(r'[^.]*\b(?:fill|casa[dt]|Viu|marit|esposa|mare|pare)\b[^.]*',' '.join(r.get('bio',[])))][:12])
