# Cruza los vehículos declarados con los precios medios de Hacienda (Orden HAC/1501/2025) -> data/coches.json
import json,re,unicodedata,statistics,collections,difflib
T=json.load(open('tabla.json')); Q='../../'
def N(x): x=unicodedata.normalize('NFD',x).encode('ascii','ignore').decode().upper(); return re.sub(r'\s+',' ',re.sub(r'[^A-Z0-9 ]',' ',re.sub(r'(?<=[A-Z0-9])[-.](?=[A-Z0-9])','-',x).replace('-','' if 0 else ' '))).strip()
ALIAS=[(r'VOLKS ?WAGEN|WOLKS ?WAGEN|VOLSWAGEN|VOLSKWAGEN|VOLKSWAGUEN|WOLSWAGEN|VOLWAGEN|\bVW\b','VOLKSWAGEN'),(r'MERCEDES ?BENZ|MERCERDES|MERCEDES','MERCEDES'),(r'HYUNDAY|HYUNDAI|HIUNDAI|HYUNDI','HYUNDAI'),(r'PEUGEOT|PEUGOT|PEUGEUT','PEUGEOT'),(r'PORSHE|PORSCHE','PORSCHE'),(r'CINTROEN|CITROEN','CITROEN'),(r'RENAULT?\b|RENAULT','RENAULT'),(r'BMW ?(?=X\d|\d|I\d|S)|BMW','BMW '),(r'\bRANGE ROVER|LAND ROVER RANGE(?: ROVER)?','LAND ROVER RANGE ROVER'),(r'OPEL','OPEL '),(r'SSANGYONG','SSANYONG'),(r'\bGLA\b','GLA'),(r'\bMINI\b(?! MOTO)|MINI ?COOPER','MINI COOPER'),(r'SKODA','SKODA'),(r'ALFA ?ROMEO','ALFA ROMEO'),(r'SPORTVAN','GOLF SPORTSVAN'),(r'GRAN PICASSO|XARA PICASSO|SXARA','XSARA PICASSO'),(r'BEATLE','BEETLE'),(r'CLIO HIBRIDO|^CLIO','RENAULT CLIO'),(r'COROLA','COROLLA'),(r'X TRAUL','X TRAIL'),(r'C3 AIRCROSS$','CITROEN C3 AIRCROSS')]
MOTO=re.compile(r'\bMOTO|MOTICIC|CICLOMOTOR|SCOOTER|VESPA|KYMCO|KYMKO|\bSYM\b|HARLEY|YAMAHA|KAWASAKI|DUCATI|PIAGGIO|TRIUMPH|APRIL|DERBI|BENELLI|ENFIELD|HUSQVARNA|\bKTM\b|MONTESA|BULTACO|OSSA|LAMBRETTA|VOGE|BRIXTON|SUPERDINK|\bCBR|\bCB ?\d|FORZA|\bPCX|\bSH ?\d|VAN VAN|BURGMAN|V STROM|ROAD GUIDE|SOFTAIL|SPORTSTER|\bGS\b|R ?1[12]\d0|F ?[78]00|C ?400|C ?650|\d{2,4} ?CC\b|TRICITY|XMAX|X MAX|NMAX|TMAX|T MAX|TRACER|MT ?0|INTEGRA|TRANSALP|AFRICA TWIN|HONDA (?:NC|CB|SH|SCOOP|VISION|VFR|HORNET|SILVER|DEAUVILLE|SHADOW|VARADERO)')
BARCO=re.compile(r'BARCO|EMBARC|VELERO|LANCHA|QUICKSILVER|SESSA|SEA REAY|SEA RAY|JENAU|JEANNEAU|ZODIAC|BAVARIA')
OTRO=re.compile(r'TRACTOR|CARAVANA|REMOLQUE|MOBILE HOME|QUAD|\bATV\b|JOHN DEERE|SAME SILVER|CAMPER|BENIMAR')
# erratas y formas raras de escribir el modelo
FIX=[(r'Q?G?ASHG?Q?A[IL]\b','QASHQAI'),(r'^TTOY','TOY'),(r'COUNTRY MAN','COUNTRYMAN'),(r'\bWW UP','VOLKSWAGEN UP'),(r'^M\. ?GLA','MERCEDES GLA'),(r'RAVA\b','RAV4'),(r'I-?X35','IX35'),(r'HYUNDAI 110','HYUNDAI I10'),(r'AIGO','AYGO'),(r'TOYOTA LC ?250','TOYOTA LAND CRUISER 250'),(r'TRASFER','TRANSPORTER'),
 (r'BMW 1\.8 ?D','BMW 118 D'),(r'AUDI 4\.? ?1','AUDI A4 1'),(r'AUDI 3\b','AUDI A3'),(r'SMART TWO','SMART FORTWO'),(r'FOUR FOR\b','FORFOUR'),(r'HYUNDAI!? FASTBACK','HYUNDAI I30 FASTBACK'),(r'^DS ?7','DS DS 7')]
def toks(x,b):
    x=N(x); 
    if b=='BMW': x=re.sub(r'\b(\d{3}) (I|D|E|DA|IA|XD|TD|CI)\b',r'\1\2',x); x=re.sub(r'\bX ?(\d)\b',r'X\1',x); x=re.sub(r'\b(?:SERIE|SERIES|S) ?(\d)\b',r'SERIE\1',x)
    if b=='MERCEDES': x=re.sub(r'\b(A|B|C|E|S|R|V|G|ML|GL|GLA|GLB|GLC|GLE|GLK|GLS|CLA|CLS|CLK|SLK|SLC|SL|EQA|EQB|EQC|EQE|EQS) ?(\d{2,3})',r'\1 \2',x); x=re.sub(r'\bCLASE ',' ',x); x=x.replace('AMG ','')
    if b in('VOLVO','TOYOTA','HONDA','NISSAN','JAGUAR','PEUGEOT','AUDI','MAZDA','KIA','FORD','CITROEN','LEXUS','RENAULT','HYUNDAI'): x=re.sub(r'\b(V|S|C|XC|EX|EC|EV|RAV|CR|HR|X|E|F|A|Q|CX|MX|NX|UX|RX|IS|IX|I|DS|T|K|B) (\d{1,3}[A-Z]?|V|HR|TRAIL|PACE|TYPE|MAX)\b',r'\1\2',x)
    if b=='VOLKSWAGEN': x=re.sub(r'\bT (ROC|CROSS)\b',r'T\1',x); x=re.sub(r'\bID (\d|BUZZ)',r'ID\1',x)
    if b=='TESLA': x=re.sub(r'\bMODEL ?([3SXY])\b',r'MODEL\1',x)
    if b=='MITSUBISHI': x=x.replace('SPACE STAR','SPACESTAR')
    return x.split()
B=collections.defaultdict(list)
for b,m,a,f,mo,cv,p in T:
    k=toks(m,N(b)); k=k[1:] if len(k)>1 and k[0]==N(b) else k # «MAZDA 2 1.3», «DS 7 …»
    B[N(b)].append((k,a,f,p,m))
FA={b:collections.Counter(r[0][0] for r in L if r[0]) for b,L in B.items()}
CARO=re.compile(r'AMG|MAYBACH|\bRS ?\d|\bS[3-8]\b|\bM[2-8]\b|M[345]0|\bSVR\b|\bSV\b|BRABUS|TURBO S|PLAID|W12|\bR\b|\bN\b|GTI|CUPRA|ABARTH|\bV8\b|POLESTAR|FIRST ED',re.I)
NO={'Range rover 3.2','Vehiculo toyota lc 250'} # la tabla no tiene esa versión
def precio(d,y):
    if d in NO or re.search(r'\b7?19[5-9]\d\b',d): return None,'coche',None,None # clásicos: el precio de nuevo no dice nada
    a=[int(k) for k in re.findall(r'(?<![\d.])(20[0-2]\d)(?!\d)',d)]; y=min(a) if a and min(a)<=2026 else y
    for a,c in FIX: d=re.sub(a,c,d,flags=re.I)
    x=N(d)
    for a,c in ALIAS: x=re.sub(a,' '+c+' ',x,count=1)
    x=re.sub(r'\s+',' ',x).strip(); b=next((k for k in sorted(B,key=len,reverse=True) if re.search(rf'\b{re.escape(k)}\b',x)),None)
    if BARCO.search(x): return None,'barco',None,None
    if OTRO.search(x): return None,'otro',None,None
    if b=='PIAGGIO' or 'PIAGGIO' in x: return 'PIAGGIO','moto',None,None
    if MOTO.search(x) and not (b and b not in('BMW','HONDA','SUZUKI','PEUGEOT') and not re.search('MOTO|SCOOTER|CICLOM',x)): return b,'moto',None,None
    if not b: return None,'coche',None,None # «coche», «turismo», sin marca
    v=[t for t in toks(x.replace(b,' ',1),b) if t not in {'MARCA','MODELO','VEHICULO','AUTOMOVIL','AUTO','TURISMO','COCHE','COLOR','PARTICULAR','USADO','SEGUNDA','MANO','PROPIO','CLASICO','TODOTERRENO','SUV'}]; L=B[b]; f=None
    if b=='BMW':
        s=next((t for t in v if re.match(r'SERIE\d$|\d{3}[A-Z]*$|X\d$|Z\d$|I\d$|M\d$|IX\d?$',t)),None)
        if s and re.match(r'SERIE\d|\d{3}',s): n=re.search(r'\d',s)[0]; f=lambda r:re.match(rf'{n}\d\d',r[0][0]); fam='Serie '+n
        elif s: f=lambda r:r[0][0]==s; fam=s
    elif b=='LAND ROVER':
        k=next((k for k in('EVOQUE','VELAR','SPORT') if k in v),None) if 'RANGE' in v or 'EVOQUE' in v or 'VELAR' in v else next((k for k in('DISCOVERY','DEFENDER','FREELANDER') if k in v),None)
        if 'RANGE' in v or k in('EVOQUE','VELAR'): f=lambda r:r[0][0]=='RANGE' and ((k in r[0]) if k else not {'EVOQUE','VELAR','SPORT'}&set(r[0])); fam='Range Rover '+(k or '').title()
        elif k: f=lambda r:r[0][0]==k and ('SPORT' in r[0])==('SPORT' in v); fam=k.title()
    elif b=='MINI': f=lambda r:True; fam=next((k.title() for k in('COUNTRYMAN','CLUBMAN','CABRIO','PACEMAN') if k in v),'Cooper'); g=fam.upper(); f=(lambda r:g in r[0]) if fam!='Cooper' else (lambda r:'COOPER' in r[0] and not {'COUNTRYMAN','CLUBMAN','PACEMAN'}&set(r[0]))
    else:
        for i,t in enumerate(v):
            if t not in FA[b] and len(t)>3 and not t.isdigit():
                z=difflib.get_close_matches(t,[k for k in FA[b] if len(k)>3],1,.8)
                if z: v[i]=z[0]
        if b=='LEXUS': FA[b].update({})
        if b=='LEXUS' and v and not set(v)&set(FA[b]):
            z=next((k for t in v for k in FA[b] if k[:2]==t[:2] and len(t)<=5),None)
            if z: v=[z]+v
        C=[t for t in v if t in FA[b] and FA[b][t]>=1 and not (len(t)==1 and b not in('MERCEDES','MAZDA','OMODA','DS'))]
        if C:
            t=C[0]; f=lambda r:r[0][0]==t; fam=t.title() if len(t)>3 and t.isalpha() else t
            if b in('TOYOTA',) and t=='LAND': fam='Land Cruiser'
            if t in('GRAND','GRAN','C4','NEW','SANTA','GOLF') and False: pass
    if not f: return b,'coche',None,None
    R=[r for r in L if r[0] and f(r)]
    if not R: return b,'coche',None,None
    Y=[r for r in R if (r[1] or 1990)<=(y or 2026) and (r[2] or 2026)>=(y-4 if y else 2016)] or [r for r in R if (r[2] or 2026)>=((y or 2026)-10)] or R
    if not CARO.search(d): Y=[r for r in Y if not CARO.search(r[4])] or Y
    sc=[(len(set(r[0][1:])&set(v)),r) for r in Y]; mx=max(s for s,_ in sc); P=sorted(r[3] for s,r in sc if s==mx)
    return b,'coche',int(round(P[int(len(P)*.35)],-2)),fam # versión de gama media-baja: casi nunca dicen el acabado
if __name__=='__main__':
    O=[]; sin=[]
    for f,k in(('congreso-15','congreso'),('andalucia-13','andalucia'),('cataluna-15','cataluna'),('canarias-11','canarias')):
        for r in json.load(open(f'{Q}data/{f}.json')):
            L=[d for d in r['docs'] if d.get('s')]
            for x in (L[-1]['s'].get('veh',[]) if L else []):
                b,t,p,fa=precio(x['d'],x.get('y')); 
                if t=='coche' and not p: sin.append(x['d'][:50])
                O.append({'k':k,'i':r['id'],'d':x['d'],**({'y':x['y']} if x.get('y') else {}),**({'v':x['v']} if x.get('v') else {}),'c':t,**({'b':b} if b else {}),**({'p':p,'f':fa} if p else {})})
    print(len(O),collections.Counter(o['c'] for o in O),'con precio',sum('p' in o for o in O)); print('SIN',len(sin),sin[:75])
    json.dump(O,open(Q+'data/coches.json','w'),ensure_ascii=False,separators=(',',':'))
    S=sorted([o for o in O if 'p' in o],key=lambda o:-o['p']); [print(o['p'],o.get('v'),o.get('y'),o['d'][:52],'=>',o['b'],o['f'],'|',o['i'][:22]) for o in S[:48]]; print('ALEATORIO'); import random; random.seed(3); [print(o['p'],o.get('y'),o['d'][:45],'=>',o['b'],o['f']) for o in random.sample(S,28)]
