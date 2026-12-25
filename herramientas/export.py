import sueldos
import json,re,collections,copy,unicodedata,sys
sys.path.insert(0,'/ruta/de/trabajo')
from merge import *
from build import safe as SAFE
O=json.load(open('/ruta/de/trabajo/raw/ods15.json'))
REP=set(map(int,"1,2,4,9,10,11,15,21,24,25,26,27,28,29,35,38,45,47,48,50,52,53,55,60,61,62,63,64,65,67,70,72,73,78,82,89,93,94,95,96,97,103,104,107,109,110,111,112,114,116,117,118,120,121,123,124,128,130,132,136,139,140,142,148,153,158,159,160,161,164,165,167,168,173,178,180,184,185,187,188,193,194,195,196,199,202,206,208,209,211,214,216,217,218,221,224,229,231,232,233,236,238,239,241,243,245,246,248,249,252,253,256,257,258,263,270,275,277,281,282,283,284,287,291,293,294,299,303,307,309,310,312,314,315,316,317,318,319,320,324,331,334,338,339,344,345,346,347,349,351,354,363,370,373,377,388,389,390,398,400".split(',')))
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
key=lambda s:' '.join(sorted(re.sub(r'[^a-z ]',' ',na(s).lower()).split()))
def CIR(s):
    if 'Tenerife' in s: return 'Santa Cruz de Tenerife'
    if 'Araba' in s: return 'Álava'
    s=s.split('/')[0].strip(); m=re.fullmatch(r'(.+) \((.+)\)',s)
    return f'{m.group(2)} {m.group(1)}' if m else s
iso=lambda s:'-'.join(reversed(s.split('/'))) if s else None
P=collections.defaultdict(list)
for o in O: P[key(o['NOMBRE'])].append(o)
PART={'PP':'PP','UPN':'UPN','VOX':'VOX','SUMAR':'Sumar','ERC':'ERC','JxCAT-JUNTS':'Junts','EH Bildu':'EH Bildu','EAJ-PNV':'PNV','BNG':'BNG','CCa':'CCa'}
GR={'Grupo Parlamentario Socialista':'Socialista','Grupo Parlamentario Popular en el Congreso':'Popular','Grupo Parlamentario Plurinacional SUMAR':'Plurinacional Sumar','Grupo Parlamentario VOX':'Vox','Grupo Parlamentario Junts per Catalunya':'Junts','Grupo Parlamentario Mixto':'Mixto','Grupo Parlamentario Republicano':'Republicano','Grupo Parlamentario Euskal Herria Bildu':'EH Bildu','Grupo Parlamentario Vasco (EAJ-PNV)':'Vasco (PNV)'}
# lugares
MUN={'torredonjimeno':'Jaén','cervo':'Lugo','moratalla':'Murcia','torremolinos':'Málaga','reus':'Tarragona','llles balears':'Baleares','castropol':'Asturias','cartagena':'Murcia','centelles':'Barcelona','benavites':'Valencia','hendaya':'Extranjero',"la vall d'uixo":'Castellón','o incio':'Lugo','sanlucar de barrameda':'Cádiz','elche':'Alicante','cieza':'Murcia','piedrabuena':'Ciudad Real','caravaca':'Murcia','ciuda real':'Ciudad Real','alcala de henares':'Madrid','calanda':'Teruel','quart':'Valencia','quari':'Valencia','jumilla':'Murcia','simat de valldigna':'Valencia','almenara':'Castellón','orrios':'Teruel','mezquita de jarque':'Teruel','cuzcurrita de rio tiron':'La Rioja','basauri':'Bizkaia','marin':'Pontevedra','maurid':'Madrid','maarid':'Madrid','maurild':'Madrid','mauri':'Madrid','castelldefels':'Barcelona','hospitalet':'Barcelona','sat boi':'Barcelona','sabaden':'Barcelona','tavernes de la valldigna':'Valencia','chiclana de la frontera':'Cádiz','bizkaja':'Bizkaia','bizkala':'Bizkaia','alava':'Álava','marchena':'Sevilla','guardo':'Palencia','layos':'Toledo','oledo':'Toledo','fuensaldana':'Valladolid','funsaldana':'Valladolid','soto del real':'Madrid','iobeira':'Ourense','bande':'Ourense','brion':'A Coruña','ribeira':'A Coruña','sanxenxo':'Pontevedra','san javier':'Murcia','asiuurias':'Asturias','as1urias':'Asturias','can abria':'Cantabria','can ! abria':'Cantabria','cantabia':'Cantabria','aviles':'Asturias','el campello':'Alicante','laluered':'Cáceres','martorell':'Barcelona','el port de':'Girona','pozuelo':'Madrid','torre de la horadada':'Alicante','el saler':'Valencia','sagunto':'Valencia','sagunio':'Valencia','denia':'Alicante','vilagarcia':'Pontevedra','telde':'Las Palmas','cambrils':'Tarragona','santiago de compostela':'A Coruña','salteras':'Sevilla','tirgo':'La Rioja','castro urdiales':'Cantabria','joal':'Extranjero','senegal':'Extranjero','ndoffane':'Extranjero','havarra':'Navarra','labastida':'Álava','zalduondo':'Álava','muedla':'Huelva','fohui':'A Coruña','lumlua':'Murcia','dal lei':'Barcelona','bastavalinos':'A Coruña'}
MUN.pop('laluered')
def place(x):
    l=x.get('l') or ''; p=x.get('p'); s=na(l).lower()
    if not p:
        for m,q in MUN.items():
            if m in s: p=q; break
    # municipio legible: solo letras y con mayusculas normales
    t=re.sub(r'\s*\(.*','',l).strip(); t=re.sub(r'[,/;-]\s*$','',t)
    ok=re.fullmatch(r"[A-Za-zÁÉÍÓÚÑÜÇáéíóúñüçàèòÀÈÒï' .-]{3,28}",t) and not re.search(r'dominio|propiedad|terreno|compra|maurid|maarid|mauri\b|iuur|fohui|oledo\b|sabade|quari|sagunio|bizkaj|bizkal|ciuda real|cantabia|can abria|havarra|llles|muedla|funsald|dal lei',na(t).lower())
    if not ok: t=''
    if t:
        t=' '.join(w if w.lower() not in('de','la','del','el','y','los','las','a') or i==0 else w.lower() for i,w in enumerate(t.title().replace("'S","'s").split()))
        w=t.split(); 
        if len(w)>1 and len(set(w))==1: t=w[0]
    if p and (not t or na(t).lower()==na(p).lower() or na(p).lower() in na(t).lower() or p=='Extranjero' and False): t=t if (t and p=='Extranjero') else ''
    if p and t and re.search(r'\b(Madrid|Barcelona|Santander|Asturias)\b.*\b(Madrid|Barcelona|Santander|Asturias)\b',t): t=''
    return p,t or None
FAMW=re.compile(r'esposa|mujer|marido|hij[oa]s?|c[oó]nyuge|\bmadre|\bpadre|herman[oa]s\b(?! mart| cobo)|hermana\b|familiares|herencia ad?yacente',re.I)
def desc(s,sec):
    s=(s or '').strip()
    if FAMW.search(s):
        return {'dep':'Cuentas y depósitos, algunos compartidos','val':'Acciones y participaciones','otros':'Préstamo a familiares' if re.search('pr[eé]stamo|cedidos',s,re.I) else 'Herencia','pre':'Préstamo de estudios' if 'estudio' in s.lower() else 'Préstamo familiar','rentas':s}.get(sec,s)
    if sec=='pre' and re.search('familiar|persona f',s,re.I): return 'Préstamo familiar'
    s=re.sub(r'\b(nif|cif)?\s*V?[a-z]\d{8}\b|\(\s*[a-z]\d{8}\s*\)','',s,flags=re.I); s=re.sub(r'\s+/\s*(/\s*)*',' / ',s).strip(' /.'); s=re.sub(r'\s+[yYtkJ]$','',s); s=s.replace('r80ort','R80RT'); s=s.replace('TD!','TDI').replace('TO!','TDI').replace('lll','III').replace('!ll','III')
    for a,b in (('bbva','BBVA'),('caixabank','CaixaBank'),('psoe','PSOE'),('psc','PSC'),('bmw','BMW'),('ing','ING'),('irpf','IRPF')): s=re.sub(rf'\b{a}\b',b,s,flags=re.I)
    return s[:1].upper()+s[1:]
RENT=re.compile(r'alquiler|arrendam|subvenc|ayuda |percepci|donativ|venta (de |part)|derechos de autor',re.I); SEG=re.compile(r'seguros? (de )?vida(?!.*ahorro)|general!?\) por 75',re.I)
ONLYNUM=re.compile(r'^[\W\d_]*$|^[a-z]{1,2}$|^aportaci[oó]n$',re.I)
def doc_out(d):
    """apartados listos para mostrar"""
    o={}
    o['inm']=[]
    for x in d['inm']:
        p,l=place(x); o['inm'].append({k:v for k,v in {'t':x['t'],'p':p,'l':l,'y':x['y'],'pc':x['pc'],'h':x['h'],'d':x['d'],'s':x['s'] if x['s']!='u' else None,'q':det(x)}.items() if v is not None})
    o['val']=[{'d':desc(x['d'],'val'),'v':x['v']} for x in d['val'] if not (ONLYNUM.match(x['d']) and x['v'] is None)]
    o['otros']=[]
    for x in d['otros']:
        if ONLYNUM.match(x['d']) and x['v'] is None: continue
        y={'d':desc(x['d'],'otros') or 'Sin descripción','v':x['v']}
        if RENT.search(x['d']): y['n']='renta'
        elif SEG.search(x['d']): y['n']='seguro'
        o['otros'].append(y)
    o['veh']=[{k:v for k,v in {'d':desc(x['d'],'veh'),'y':x['y']}.items() if v} for x in d['veh'] if not re.search(r'figuraba en|^[a-z]{1,2}$|^baja del',x['d'],re.I)]
    o['pre']=[]; seen=set()
    for x in d['pre']:
        if re.search('cancelado',x['d'],re.I) and x['p'] is None: continue
        if ONLYNUM.match(x['d']) and x['c'] is None and x['p'] is None: continue
        if len(re.sub(r'\W','',x['d']))<3 and not x['c'] and not x['p']: continue
        k=(x['d'].lower(),x['p'])
        if k in seen and x['c'] is None: continue
        seen.add(k); o['pre'].append({k:v for k,v in {'d':desc(x['d'],'pre'),'y':x['y'],'c':x['c'],'p':x['p'],'n':'errata' if x['c'] and x['p'] and x['p']>x['c']*1.05 else None}.items() if v is not None})
    o['dep']={'d':desc(d['dep']['d'],'dep'),'v':d['dep']['v']} if d['dep'] and (d['dep']['v'] is not None or len(d['dep']['d'])>4) else None
    o['ren']=[{k:v for k,v in {'k':x['k'],'d':desc(x['c'],'rentas'),'v':x['v'],'per':x.get('per')}.items() if v is not None and v!=''} for x in d['rentas'] if not (ONLYNUM.match(x['c'] or '') and x['v'] is None)]
    o['irpf']=d['irpf']
    if d.get('part'): o['part']=desc(d['part'],'val')
    return o
exec(open('/ruta/de/trabajo/manual.py').read())
KEEP=re.compile(r'\bm2\b|hect[aá]rea|\bha\b|valor (catastral|mercado|decl)|ruinas|reconstruir|en alquiler|playa|en construcci|\brural\b|moto\b|hotel|olivar|olivos|vi[ñn]edo|monte|huert|naranjo|regad[ií]o|secano|pastos|encinar|pante[oó]n|chalet|d[uú]plex|[aá]tico|loft|corral|concesi[oó]n|superficie|sociedad|comunidad|portería|agr[ií]cola',re.I)
def det(x):
    t=x.get('_c') or ''; t=re.sub(r'\(?\b\d{5}\b\)?','',t)
    if len(t)<6 or not KEEP.search(t) or re.search(r'U\.ULU|laiasikal|pol[ií]gono \d|poligono:? \d|vivienda habitual|domicilio|me remito|madre|padre|hermano',t,re.I): return None
    t=desc(SAFE(t),'val'); return t if len(t)>=6 and KEEP.search(t) else None
BOI=re.compile(r'vend|cancel|pr[eé]stamo|venta|adquis|herencia|incremento|corrig|precio|cuenta de',re.I)
PROPER='Madrid Murcia Valencia Toledo Salamanca Zaragoza Asturias Castropol Sanxenxo Hita Guadalajara Badalona Bailén Cambrils IRPF PSOE BMW Congreso'.split()
def obs(d,k2):
    if k2 in OBSM: return OBSM[k2]
    s=d['obs']
    if len(re.sub(r'\W','',s))<8 or re.fullmatch(r'\W*(ninguna|declaraci[oó]n fin de legislatura.*)\W*',s,re.I): return None
    if RX.search(s) and len(s)<170 and not BOI.search(s): return None
    if re.search(r'actualizaci[oó]n de la declaraci[oó]n inicial\W*$|sustituye a la|reemplaza a la',s,re.I): return None
    up=sum(c.isupper() for c in s)/max(1,sum(c.isalpha() for c in s))
    if up>.6:
        s=s.lower()
        for w in PROPER: s=re.sub(rf'\b{w}\b',w,s,flags=re.I)
        s=re.sub(r'(^|[.:] +)([a-záéíóúñ])',lambda m:m.group(1)+m.group(2).upper(),s)
    s=re.sub(r'\b\d{4}[ -]?[BCDFGHJKLMNPRSTVWXYZ]{3}\b','',s); s=re.sub(r'\s+',' ',s).strip(' -*'); 
    return s+('' if s[-1] in '.!?' else '.')
ADD={('000338_001','inm'),('000338_001','pre'),('000297_001','inm'),('000167_001','veh'),('000167_001','inm'),('000179_001','veh'),('000084_001','inm'),('000192_001','inm'),('000328_001','inm'),('000204_001','veh'),('000373_001','otros'),('000109_001','inm'),('000132_001','inm'),('000130_002','inm'),('000139_001','inm')}
S2=('inm','val','otros','veh','pre','dep','irpf')
def units(l,only=None): return sum(n for x in l for t,n in x['t'].items() if only is None or t==only)
def metr(s):
    inv=[x['v'] for x in s['val'] if x['v']]+[x['v'] for x in s['otros'] if x['v'] and not x.get('n')]
    return {'dep':s['dep']['v'] if s['dep'] else None,'inv':round(sum(inv),2) if inv else None,'deu':round(sum(x.get('p') or 0 for x in s['pre']),2) if any(x.get('p') for x in s['pre']) else None,
            'inm':units(s['inm']),'viv':units(s['inm'],'vivienda'),'veh':len(s['veh']),'irpf':s['irpf']}
import os
ECO={}
if os.path.exists('/ruta/de/trabajo/eco.txt'):
    for p in open('/ruta/de/trabajo/eco.txt').read().strip().split(';'):
        c,l=p.split(':'); ECO[int(c)]=[]
        for u in filter(None,l.split(',')):
            n,v,g,f=u.split('_'); ECO[int(c)].append({'f':f'{f[:4]}-{f[4:6]}-{f[6:]}','u':f'/docacteco/leg15/{int(n):06d}/{int(n):06d}_{v}_e_{int(g):07d}_{f}.pdf'})
out=[]; slugs=set(); log=[]
for x in sorted(I,key=lambda x:x['c']):
    os_=sorted(P[key(x['name'])],key=lambda o:iso(o['FECHAALTAENGRUPOPARLAMENTARIO']) or ''); o=os_[-1]
    ape,nom=[s.strip() for s in o['NOMBRE'].split(',')]
    sl=re.sub(r'[^a-z0-9]+','-',na(f'{nom} {ape}').lower()).strip('-'); assert sl not in slugs; slugs.add(sl)
    pt=PART.get(o['FORMACIONELECTORAL'],'PSOE'); g=GR[o['GRUPOPARLAMENTARIO']]
    r={'id':sl,'co':x['c'],'n':f'{nom} {ape}','ap':ape,'pt':pt,'g':g,'pr':CIR(o['CIRCUNSCRIPCION']),'a':iso(o['FECHACONDICIONPLENA']),'b':iso(o['FECHABAJA']),'docs':[]}
    if o['FORMACIONELECTORAL'] not in PART and o['FORMACIONELECTORAL']!='PSOE': r['fe']=o['FORMACIONELECTORAL'].replace('Psde','PSde')
    if iso(o['FECHABAJA']) in('2026-10-06','2026-12-23'): r['fin']=1
    if x['c'] in REP: r['xvi']=1
    bio=re.sub(r'[ \t]+',' ',o.get('BIOGRAFIA') or '').strip(); bio=[re.sub(r'\s+',' ',l).strip(' .;') for l in re.split(r'\s*\n\s*|(?<=[a-záéíóú0-9)]{3})\.\s+(?=[A-ZÁÉÍÓÚ])|\s{2,}',bio)]; bio=[l for l in bio if len(l)>2 and not re.match(r'(reside|vive en|domicili)',l,re.I)]
    # fuera: nombres de familiares y lugar donde vive la familia
    bio=[re.sub(r'\s*\.?\s*(Residente en|Residencia familiar en|residente en) [^.]*$','',l) for l in bio if not re.search(r'^(Actualmente reside|(Padre|Madre) de [A-ZÁÉÍÓÚ])',l)]
    fam=lambda l: len(l)<75 and re.match(r'(casad|solter|divorciad|viud|separad|padre|madre|sin hijos|está casad|(un|una|dos|tres|cuatro|cinco|seis|\d) (hij|niñ))',l,re.I) is not None and not re.search(r'licenciad|abogad|empresari|senador|diputad|maestr|ingenier',l,re.I)
    bio=sorted(bio,key=fam)  # primero la trayectoria
    if bio: r['bio']=bio
    r['su']=sueldos.sueldo(r)
    if ECO.get(x['c']): r['eco']=ECO[x['c']]
    st=None; src={}
    for fe,u in x['docs']:
        b=u.split('/')[-1][:-4]; d=D[b]; k2='_'.join(b.split('_')[:2]); e={'f':iso(fe),'t':d['tipo'],'u':u}
        if d.get('remite'): e['r']=1; r['docs'].append(e); continue
        d=clean(d); so=doc_out(d); rem=set(d['rem']); 
        subst=bool(re.search(r'sustituye a l|reemplaza a',d['obs'],re.I)) and k2 not in('000172_001',)
        full= st is None or subst or (d['tipo']==2 and not d['remg']) or (d['tipo']==1 and so['dep'] and d['irpf'] is not None and not d['remg'])
        new={}; her=[]; bl=[]
        for k in S2:
            v=so[k]; has=(v is not None) if k in('dep','irpf') else bool(v)
            if st is None: new[k]=v; src[k]=len(r['docs']); continue
            miss=d.get('falta') and k in('inm','dep','pre')
            if has and not(k=='irpf' and v is None):
                if (k2,k) in ADD and k!='dep':
                    v2=[y for y in st[k]]
                    v2+=[y for y in v if y not in v2]; v=v2
                if k2=='000338_001' and k=='veh': v=[y for y in st[k] if 'Peugeot' not in y['d']]
                if k2=='000171_001' and k=='veh': v=[y for y in st[k] if 'Mazda' not in y['d']]+v
                if k2=='000139_001' and k=='veh': v=[y for y in st[k] if 'Golf' not in y['d']]+v
                if k2=='000130_002' and k=='otros': v=[y for y in st[k] if 'Conces' in y['d']]+v
                new[k]=v; src[k]=len(r['docs'])
            else:
                old=st[k]; oh=(old is not None) if k in('dep','irpf') else bool(old)
                if k2=='000338_001' and k=='veh': new[k]=[y for y in old if 'Peugeot' not in y['d']]; src[k]=len(r['docs']); continue
                if not full or miss or k in rem: new[k]=old; (her.append(k) if oh else None)
                else: 
                    new[k]=v
                    if oh: bl.append(k)
                    src[k]=len(r['docs'])
        if k2=='000187_002': new['inm']=[y for y in new['inm'] if y.get('l')!='Sanxenxo']
        if k2=='000198_002': new['inm']=[y for y in new['inm'] if not(y.get('p')=='Murcia' and 'vivienda' in y['t'])]
        if k2=='000108_002': i0=[i for i,y in enumerate(new['inm']) if 'terreno' in y['t']][0]; new['inm']=new['inm'][:i0]+new['inm'][i0+1:]
        if k2=='000235_002': new['pre']=[]; new['dep']={'d':'Cuentas corrientes o de ahorro','v':95000.0}; her=[h for h in her if h not in('pre','dep')]
        if b.startswith('000136_001_e') and b.endswith('20260319'): new['inm']=[y for y in st['inm'] if y.get('p')!='Baleares']
        st=new
        e['ren']=so['ren']
        ob=obs(d,k2)
        if ob: e['ob']=ob
        if d.get('obl'): e['obl']=d['obl']
        if d.get('fuera'): e['fu']=1
        for q in('civ','reg'):
            if d.get(q): e[q]=d[q]
        if so.get('part'): st['part']=so['part']
        e['s']={k:copy.deepcopy(st[k]) for k in S2}; e['m']=metr(st)
        if st.get('part'): e['s']['part']=st['part']
        if her: e['h']=her
        if bl: e['bl']=bl
        if d.get('falta'): e['falta']=1
        if not full: e['par']=1
        if d['obs'] and len(re.sub(r'\W','',d['obs']))>6: e['obs']=1
        r['docs'].append(e)
    last=[e for e in r['docs'] if 'm' in e][-1]; r['m']=last['m']
    if r['docs'][-1].get('r'): r['pend']=1
    out.append(r)
json.dump(out,open('/ruta/de/trabajo/site/full.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),os.path.getsize('/ruta/de/trabajo/site/full.json')//1024,'KB'); print(collections.Counter(r['pt'] for r in out)); print('finales',sum(1 for r in out if r.get('fin')),collections.Counter(r['pt'] for r in out if r.get('fin')))
import statistics as s
for k in('dep','inv','deu','inm','viv','veh','irpf'):
    v=[r['m'][k] for r in out if r['m'][k] is not None]; print(k,len(v),'mediana',s.median(v),'suma',round(sum(v)))
print('pend',sum(1 for r in out if r.get('pend')),'solo 1 doc',sum(1 for r in out if len([e for e in r['docs'] if 'm' in e])==1))
