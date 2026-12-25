"""Parlamento de Andalucia (XIII): declaraciones, nominas y cargos -> data/andalucia-13.json"""
import json,re,collections,sys,unicodedata
sys.path.insert(0,'.'); from web import text
rd=lambda f:open('./w/'+f,encoding='latin-1').read()
N=dict(json.load(open('dips.json'))); R=json.load(open('lee.json')); Z=json.load(open('nom.json')); A=json.load(open('org.json')); X=json.load(open('docs.json'))
na=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
PROV={'sevilla':'Sevilla','malaga':'Málaga','almeria':'Almería','cadiz':'Cádiz','cordoba':'Córdoba','codoba':'Córdoba','jaen':'Jaén','granada':'Granada','huelva':'Huelva','madrid':'Madrid','coruna':'A Coruña','exterior':'Extranjero'}
MUN={'antequera':'Málaga','polopos':'Granada','carmona':'Sevilla','umbrete':'Sevilla','sorbas':'Almería','algeciras':'Cádiz','tabernas':'Almería','jerez':'Cádiz'}
NOMM={'antequera':'Antequera','polopos':'Polopos','carmona':'Carmona','umbrete':'Umbrete','sorbas':'Sorbas','algeciras':'Algeciras','tabernas':'Tabernas','pechina':'Pechina','torredonjimeno':'Torredonjimeno','cartama':'Cártama','roquetas':'Roquetas de Mar','puerto santa maria':'El Puerto de Santa María','alcala de guad':'Alcalá de Guadaíra','jerez':'Jerez de la Frontera'}
def lug(l,ci):
    s=na(l).lower(); p=next((v for k,v in PROV.items() if re.search(r'\b'+k,s)),None) or next((v for k,v in MUN.items() if k in s),None); m=next((v for k,v in NOMM.items() if k in s),None)
    return p,m
FAM=re.compile(r'\b(padres?|madre|espos[oa]|mujer|marido|hij[oa]s?|herman[oa]s?|c[oó]nyuge)\b',re.I)
MAY='BBVA BMW ING SL SA S.L. S.A. S.L.U. PSOE PP IRPF UGT CCOO KIA SEAT AUDI MG SUV TDI GLA GLC CX-5 CX5 X1 X2 X3 X5 II III IV V6 4X4 RAV T-ROC HR-V'.split()
NOMP='Parlamento Junta Ayuntamiento Diputación Congreso Senado Gobierno Mancomunidad Adelante Gibraleón Begíjar Algeciras Rota Fernando Roquetas Jurcos PSOE Tesla Nvidia Apple Inditex Airbus Indra Stellantis Kymco Omoda BYD Generali Allianz Occident Axa Telefónica Cellnex Bankia Cofidis Tractor'.split()
def bon(s,n=140):
    s=re.sub(r'^.*?(?:\(a la fecha de declaraci[oó]n\)|supere la cifra de 30\.000 euros|los 6\.000 euros)\s*(?:valor \(euros\))?','',s,flags=re.I); s=re.sub(r'n[ºo°]\s*p[oó]liza.*|con referencia \S+|^nes, ','',s,flags=re.I)
    if re.search(r'alimentos',s,re.I): return 'Pensión de alimentos'
    if FAM.search(s) or re.search('familiar en calidad',s,re.I): return 'Préstamo a un familiar' if re.search('pr[eé]stamo',s,re.I) else 'Compartido con familiares'
    s=re.sub(r'\s+',' ',s).strip(' -.;:'); s=re.sub(r'\b\d{4}[ -]?[BCDFGHJKLMNPRSTVWXYZ]{3}\b','',s); s=re.sub(r'\b(n[ºo°]\.?|cuenta|cta\.?|pr[eé]stamo)\s*\d{4,}\b',lambda m:m.group(1),s,flags=re.I)
    if sum(c.isupper() for c in s)>.6*max(1,sum(c.isalpha() for c in s)) and len(s)>4: 
        s=' '.join(w if w.strip('().,').upper() in MAY or re.search(r'\d',w) else w.lower() for w in s.split()); 
        for b in ('Santander','Unicaja','Cajamar','CaixaBank','Sabadell','Bankinter','Kutxabank','Abanca','Ibercaja','Volkswagen','Toyota','Peugeot','Renault','Citroën','Ford','Nissan','Hyundai','Mercedes','Honda','Yamaha','Volvo','Skoda','Opel','Mazda','Cupra','Dacia','Fiat','Mini','Jeep','Tesla','Lexus','Mapfre','Granada','Sevilla','Málaga','Cádiz','Córdoba','Jaén','Almería','Huelva','Andalucía','España','Cajasur','Caixabank','Triodos','Openbank','Suzuki','Piaggio','Harley','Davidson','Kawasaki','Vespa','Land','Rover','Porsche','Mitsubishi','Subaru','Caja','Rural','Banco',*NOMP): s=re.sub(rf'\b{b}\b',b if b!='Caixabank' else 'CaixaBank',s,flags=re.I)
    s=re.sub(r'\b(xii|xiii|xi)\b',lambda m:m.group(1).upper(),s); s=s.replace('Junta de portav','junta de portav').replace('roquetas de mar','Roquetas de Mar').replace('Roquetas de mar','Roquetas de Mar').replace('costa del sol','Costa del Sol').replace('san Fernando','San Fernando').replace('desarrollo Rural','desarrollo rural').replace('la caixa','La Caixa').replace('excmo. ','').replace('excma. ','')
    return (s[:1].upper()+s[1:])[:n].strip()
PT=lambda s:'PP' if 'POPULAR' in s.upper() else 'PSOE' if re.search('PSOE|SOCIALISTA',s.upper()) else 'VOX' if 'VOX' in s.upper() else 'Adelante' if 'ADELANTE' in s.upper() else 'Por Andalucía'
SAL={next(k for k,v in N.items() if 'Pozo Fern' in v):35500.0,next(k for k,v in N.items() if 'Torres Caballero' in v):50868.42}  # saldos escritos como suma
# su PDF lleva en esta frase el cargo de otro diputado (o está mal escrita): se usan los cargos que detalla más abajo él mismo
ANTES={'Cuenca Rodr':'Concejal del Ayuntamiento de Granada, del que fue alcalde, y diputado provincial de Granada','Blanco Eguren':'Consejera de la Junta de Andalucía, desde enero de 2019','Alonso Lapp':'Concejala del Ayuntamiento de Mairena del Aljarafe y diputada provincial de Sevilla','Peláez Izq':'Concejala del Ayuntamiento de Sevilla','López Gil':'Primer teniente de alcaldesa del Ayuntamiento de San Fernando y diputado provincial de Cádiz'}
exec(open('gob.py').read())  # GOB: nombre -> (cargo, anual, mensualidades)
GR={'G.P. Popular de Andalucía':'Popular','G.P. Socialista':'Socialista','G.P. Vox en Andalucía':'Vox','G.P. Adelante Andalucía':'Adelante Andalucía','G.P. Por Andalucía':'Por Andalucía'}
CARGO={1832.33:r'Presiden\w+ del Parlamento',1471.08:r'^Vicepresident\w+ (Primer|Segund|Tercer)|^Portavoz$',1106.14:r'^Secretari\w+ (Primer|Segund|Tercer)|Representante de Grupo|Portavoz Adjunt',585.29:r'^President\w+ de la Comisi|Portavoz',397.44:r'^Vicepresident\w+ de la Comisi',209.6:r'^Secretari\w+ de la Comisi'}
NC={1832.33:'Presidencia del Parlamento',1471.08:'Vicepresidencia de la Mesa o portavocía de grupo',1106.14:'Secretaría de la Mesa, representante en la Mesa o portavocía adjunta',585.29:'Presidencia o portavocía de comisión',397.44:'Vicepresidencia de comisión',209.6:'Secretaría de comisión'}
ORD=['junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
iso=lambda s:'-'.join(reversed(s.split('/')))
def sueldo(c,n):
    if n in GOB: g=GOB[n]; return {'g':[g[0],round(g[1]/g[2],2)],'t':round(g[1]/g[2],2),'a':g[1],'np':g[2],'f':'2026-10-31'}
    z=Z.get(c) or {}; ms=[m for m in ORD if '2026'+m in z]
    if not ms: return None
    u=z['2026'+ms[-1]]; g=lambda k,u=u:(u['r'].get(k) or [None])[0] or 0
    f='2026-%02d-28'%(ORD.index(ms[-1])+6)
    if g('Básicas')<=0: return {'t':0,'a':0,'f':f,'no':1}
    pr=[m for m in ms if (z['2026'+m]['r'].get('Básicas') or [0])[0]==3599.78]
    if g('Básicas')!=3599.78 and pr: u=z['2026'+pr[-1]]; g=lambda k,u=u:(u['r'].get(k) or [None])[0] or 0; f='2026-%02d-28'%(ORD.index(pr[-1])+6)
    s={'f':f,'b':g('Básicas'),'n':u['n']}
    if s['b']!=3599.78: s['b']=3599.78; s.pop('n')  # entro a mitad de mes
    s['m']=int(f[5:7]); cc=g('Complementarías por cargo'); c2=[]
    if cc:
        rx=CARGO.get(cc); act=[b for b in A[c]['act'] if len(b)==3 and rx and re.search(rx,b[1])]
        c2.append([(f'{act[0][1]}, {act[0][0]}' if act and cc in (585.29,397.44,209.6) else act[0][1] if act else NC.get(cc,'Complemento por cargo')).replace(' en la Comisión','').replace(' de la Comisión','').replace(' y Portavoz',' y portavoz'),cc])
    an=g('Trienios')+g('Quinquenios'); sx=g('Sexenios')
    if an+sx: c2.append(['Antigüedad como empleado público',round(an+sx,2)])
    if c2: s['c']=c2
    s['t']=round(s['b']+cc+an+sx,2); s['a']=round(14*(s['b']+cc+an)+12*sx,2); return s
out=[]
for c,nn in N.items():
    ape,nom=[x.strip() for x in nn.split(',')]; n=f'{nom} {ape}'; t=text(rd(f'f{c}.html')); g=next((v for k,v in GR.items() if re.search(re.escape(k)+r'\s*\n\s*Circunscripci',t)),None); m=re.search(r'Circunscripción: (\S+)',t); al=[b[2] for b in A[c]['act']+A[c]['old'] if len(b)>2 and re.fullmatch(r'\d\d/\d\d/\d{4}',b[2])]
    r={'id':re.sub(r'[^a-z0-9]+','-',na(n).lower()).strip('-'),'co':int(c),'n':n,'ap':ape,'g':g,'pr':m.group(1) if m else None,'a':min(map(iso,al)) if al else '2026-06-11','fin':1,'docs':[]}
    e=R.get(c); r['pt']={'Popular':'PP','Socialista':'PSOE','Vox':'VOX','Adelante Andalucía':'Adelante','Por Andalucía':'Por Andalucía'}.get(g) or PT(e['D'][-1]['pt']) if e else {'Popular':'PP','Socialista':'PSOE','Vox':'VOX','Adelante Andalucía':'Adelante'}.get(g,g)
    if e:
        d0=e['D'][-1]; p=d0['prof']
        if p and 'DECLARACIONES DE' not in p and len(p)>3: r['bio']=['Trabajo o cargo anterior: '+bon(p,200)]
        z=next((v for k,v in ANTES.items() if k in N[c]),None)
        if z: r['bio']=['Trabajo o cargo anterior: '+z]
        for k,d in enumerate(e['D']):
            s={'inm':[],'val':[],'otros':[],'veh':[],'pre':[]}
            for x in d['inm']:
                if x['vc'] is not None and x['vc']<20: x['vc']=None
                pv,mu=lug(x['l'],d['ci']); l=na(x['l']).lower(); ty='garaje' if re.search('cochera|aparcam|garaje',l) else 'local' if 'nave' in l else x['t']
                y=re.search(r'\b(19[5-9]\d|20[0-2]\d)\b',x['l']); q={'t':{ty:1},'p':pv or (PROV.get(na(d['ci']).lower())),'l':mu,'y':int(y.group(1)) if y else None,'pc':x['pc'] or (25.0 if '¼' in x['l'] else 33.33 if '1/3' in x['l'] else None),'h':'herencia' if re.search('herenc|legado',l) else 'compra' if 'compra' in l else None,'d':{'N':'nuda propiedad','M':'multipropiedad'}.get(x['k']),'vc':x['vc']}
                s['inm'].append({a:b for a,b in q.items() if b is not None})
            s['val']=[{'d':'Acciones y participaciones' if FAM.search(x[0]) else bon(x[0]) or 'Sin descripción','v':x[1]} for x in d['val']]
            extra=[]
            for x in d['aut']:
                if re.search(r'seguro',x[0],re.I): extra.append({'d':bon(x[0]) or 'Seguro de vida','v':x[1],'n':'seguro'}); continue
                w=bon(x[0]) or 'Sin descripción'
                (s['veh'] if not re.search(r'plan|fondo|joya|arte|cuadro|derecho|cr[eé]dito|pr[eé]stamo|seguro|ahorro|dep[oó]sito|terreno|finca|vivienda|empresa|barco de',x[0],re.I) else s['otros']).append({'d':w,'v':x[1]})
            for x in d['deu']:
                if re.search(r'cobrar|a tercero|prestamista',x[0],re.I): s['otros'].append({'d':'Dinero que le deben: '+(bon(x[0]) or 'préstamo').lower().replace('pendiente de cobrar préstamo','préstamo'),'v':x[1]}); continue
                w=bon(re.sub(r'pr[eé]stamo 3811','PRÉSTAMO',re.sub(r'\(?\s*(\d+)\s*%\s*\)?','',x[0]))) or 'Préstamo'; pc=re.search(r'(\d+)\s*%',x[0]); pc=pc.group(1) if pc else str(round(x[2])) if x[2] else None
                s['pre'].append({'d':w+(f' ({pc} %)' if pc and pc!='100' else ''),'p':x[1]})
            seg=[{'d':bon(x[0]) or 'Seguro de vida','v':x[1],'n':'seguro'} for x in d['seg']]; s['otros']+=seg+extra
            if c in SAL and k==len(e['D'])-1: d['sal']=SAL[c]
            s['dep']={'d':'Saldo total de cuentas bancarias'+(' (pone «50 %»)' if re.search(r'\(50 ?%\) euros',d['_s']) and c not in SAL else ''),'v':d['sal']} if d['sal'] is not None else None; s['irpf']=None
            inv=[x['v'] for x in s['val'] if x['v']]+[x['v'] for x in s['otros'] if x['v'] and not x.get('n')]
            q=lambda t=None:sum(v for x in s['inm'] for a,v in x['t'].items() if t in(None,a)); de=sum(x['p'] or 0 for x in s['pre'])
            m={'dep':d['sal'],'inv':round(sum(inv),2) if inv else None,'deu':round(de,2) if de else None,'inm':q(),'viv':q('vivienda'),'veh':len(s['veh']),'irpf':None,'cat':round(sum(x.get('vc') or 0 for x in s['inm']),2) or None}
            r['docs'].append({'f':d['f'],'t':0 if k==0 else 1,'u':next((z[3] for z in X[c] if 'Decl' in z[0]),'/webdinamica/portal-web-parlamento/pdf.do?tipodoc=bopa&id=207714'),'ren':[],'s':s,'m':m})
        r['m']=r['docs'][-1]['m']
    su=sueldo(c,n)
    if su:
        h=collections.OrderedDict()
        for b in A[c]['act']+A[c]['old']:
            if len(b)<3 or not re.fullmatch(r'\d\d/\d\d/\d{4}',b[2]) or not any(re.search(x,b[1]) for x in CARGO.values()) or re.search('Diputación Perm|Junta de Port',b[0]): continue
            k=b[1].replace(' en la Comisión','').replace(' de la Comisión','')+', '+b[0]; h[k]=[k,iso(b[2]),iso(b[3]) if len(b)>3 else None]
        if h: su['h']=list(h.values())
        r['su']=su
    out.append(r)
CON={x['id'] for x in json.load(open('../../data/congreso-15.json'))}
for r in out:
    if r['id'] in CON: r['tb']=[['congreso',r['id'],'Congreso, 2023 a 2026']]
out=[r for r in out if r['docs']]
json.dump(out,open('andalucia-13.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    print(len(out),collections.Counter(r['pt'] for r in out),collections.Counter(r['g'] for r in out),'sin docs',[r['n'] for r in out if not r['docs']],'sin sueldo',[r['n'] for r in out if 'su' not in r],'0:',[r['n'] for r in out if r.get('su',{}).get('no')])
    L=[r for r in out if r['docs']]
    for k in ('dep','inv','deu','inm','viv','cat'): v=sorted([(r['m'][k] or 0,r['n']) for r in L],reverse=True); print(k,v[:4])
    print(sorted([(r['su']['a'],r['n'],r['su'].get('c')) for r in out if 'su' in r],reverse=True)[:14])
    print('sin prov',[(r['n'],x) for r in L for d in r['docs'] for x in d['s']['inm'] if not x.get('p')])
    al=[x.get('d') for r in L for x in r['docs'][-1]['s']['val']+r['docs'][-1]['s']['veh']+r['docs'][-1]['s']['otros']+r['docs'][-1]['s']['pre']]; print(len(al)); print(' ; '.join(sorted(set(al))))
    print([r['bio'][0] for r in L if r.get('bio')])
