import os
QT=os.environ.get('QT',os.getcwd())  # carpeta de trabajo
AQUI=os.path.dirname(os.path.abspath(__file__))
import json,re,collections,unicodedata,sys,copy
sys.path.insert(0,AQUI)
from amt import parse,NUM,norm
W=QT+'/work/'; RAW=QT+'/raw/'
T=T1=json.load(open(W+'tess.json')); R=R1=json.load(open(W+'rec.json')); FEC=json.load(open(W+'fec.json'))
I=json.load(open(RAW+'index.json'))
def na(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
def low(s): return na(s).lower()
exec(open(AQUI+'/manual.py').read())  # OV, MANUAL, INM, EX, OBL, OBSM
DUD=[]
def clean_nums(s):
    out=[]
    for l in s.split('\n'):
        l=norm(l.strip())
        l=re.sub(r'\d{1,3}(?:[.,]\d+)?\s*%',' ',l)                       # porcentajes
        l=re.sub(r'\b\d{1,2}\s*[-/.]\s*\d{1,2}\s*[-/.]\s*(?:20)?2\d\b',' ',l)   # fechas
        l=re.sub(r'\b\d{1,2}\s+(?:de\s+)?(?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)(?:\s+(?:de\s+)?20\d\d)?',' ',l,flags=re.I)
        l=re.sub(r'\((?:20)?2\d\)|\b(?:a[nñ]o|ejercicio|irpf|medio|oct|ago|con|agosto)\s*:?\s*(?:20)?2\d\b:?|\d+\s*pagas',' ',l,flags=re.I)
        l=re.sub(r'(\d)\s*[Ee€](?![a-zA-Z])',r'\1€',l)
        l=re.sub(r"(?<![\d.,])(\d{1,3}) (\d{3})(?: (\d{3}))?(?= \d\d\b|[.,'’´`]\d|\s*€|\s*$)",lambda m:'.'.join(x for x in m.groups() if x),l)
        l=re.sub(r"(\d{3}) (\d\d)\b(?=\s*€|\s*$)",r'\1,\2',l)
        l=re.sub(r"([.,'’´`\"]) ?(?=\d)",lambda m:"'" if m.group(1)=='"' else m.group(1),l); l=re.sub(r"(?<=\d) ([.,'’´`]\d)",r'\1',l)
        for m in NUM.finditer(l):
            tok=m.group(0).strip(" .,'’´`")
            if re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d{3}",tok): v=float(tok.replace('.','').replace(',','.'))
            elif re.fullmatch(r"\d+\.\d{3},\d{3}",tok): v=float(tok.replace('.','').replace(',','.'))
            else: v=parse(tok)
            if v is not None:
                neg=re.search(r'-\s*$',l[:m.start()]) is not None and m.start()<=2
                out.append(-v if neg else v)
    return out
def val(key,f):
    """valor de una casilla de importe -> lista de numeros"""
    k=(key[0],key[1],key[2])
    if k in OV: return [OV[k]]
    src,rs=(T1,R1) if key[2]=='irpf' and f in T1 else (T,R)
    t=src.get(f,''); a=clean_nums(t); b=clean_nums('\n'.join(x[0] for x in rs.get(f,[])))
    if a==b: return a
    r2=[re.sub(r"(?<=[\d])[6]\s*$",'',x[0]) if '€' in t else x[0] for x in rs.get(f,[])]
    b2=clean_nums('\n'.join(r2))
    if a and (a==b2 or sorted(a)==sorted(b2)): return a
    if '€' in t and a: return a
    DUD.append((key,t,[x[0] for x in rs.get(f,[])],a,b)); return a or b
def tx(s):
    s=re.sub(r'[|¡¿¬~“”«»*_\\]+',' ',s); s=re.sub(r'\s+',' ',s).strip(" .,;:-'`´—"); return s
NIN=re.compile(r'^(ningun[oa]?s?|no poseo|no tengo|no|sin (bienes|deudas).*|n/?p|nada|no proced[ea]|cero|0|-+)\.?$',re.I)
CAL=re.compile(r"\b(c/|c:|calle|cl\.|avda|avenida|av\.|plaza (?!de (?:garaje|aparc|park)|garaj|aparc|park|garag|cochera)|pl\.|paseo|p[ºo]\.|n[ºo°]\s*\d|num\.|portal|escalera|ref\.? ?cat)",re.I)
FAM=re.compile(r"\b(mi |su |con )?(espos[oa]|mujer|marido|hij[oa]s?|c[oó]nyuge|madre|padre|herman[oa]s?|pareja)\b[ ,:]*(?:[A-ZÁÉÍÓÚÑ][\w*ªº.áéíóúñÁÉÍÓÚÑ]*\s*(?:de |del |y )?){2,}")
def safe(s):
    s=tx(s); m=CAL.search(s)
    if m: s=s[:m.start()].strip(' ,(-:')
    s=re.sub(r'\b(cta|cuenta)[^\d]{0,12}\d{4,}',r'\1',s,flags=re.I); s=re.sub(r'\bES\d{2}[ \d]{8,}','',s); s=re.sub(r'\b\d{4}[ -]?[BCDFGHJKLMNPRSTVWXYZ]{3}\b','',s)
    s=FAM.sub(lambda m:(m.group(1) or '')+m.group(2),s)
    if s.isupper() and len(s)>4:
        s=s[0]+s[1:].lower()
    s=s.strip(' ,(-:'); return s if len(s)<=240 else s[:239].rsplit(' ',1)[0]+'…'
N2={'un':1,'una':1,'dos':2,'tres':3,'cuatro':4,'cinco':5,'seis':6,'siete':7,'ocho':8,'diez':10}
KW=[('garaje',r'garaj\w*|garag\w*|aparcam\w*|parkin\w*|parquin\w*|praking|cocher\w*|plazas? (?:de )?coche'),('trastero',r'traster\w*'),
('vivienda',r'viv[iv]?en?d\w*|vivend\w*|vivi?ei?nd\w*|vviend\w*|pisos?|casas?|caser[ií]\w*|apart?amen\w*|chalets?|duplex|aticos?|loft|estudios?|unifamiliar\w*|residencial|adosad\w*|bungal\w*|mobil hou\w*|propiedad horizontal|caravana|residencia|segunda vivienda|atico'),
('local',r'local\w*|oficinas?|despachos?|almacen\w*|naves?|edificios?|hotel\w*|pajar|portales?|restaurante|bodega'),
('terreno',r'solar\w*|terren\w*|parcel\w*|finca\w*|suelo|huert\w*|olivar\w*|vi[nñ]edo|monte|rustic\w*|tierra\w*|agricol\w*|pastos?|encinar|bosque')]
def clas(raw,sec):
    raw=re.sub(r'(\d)(?=[A-Za-zÁÉÍÓÚÑ]{4,})',r'\1 ',raw); raw=re.sub(r'\b1/\d+\b|\d+(?:[.,]\d+)?\s*%',' ',raw); raw=re.sub(r'[\d.,]+\s*(?:m2|metros|ha\b|hect)',' ',raw,flags=re.I); s=low(re.sub(r'\([^)]*(?:m2|valor|hect)[^)]*\)',' ',raw)); lines=[re.sub(r'\s+',' ',l).strip(' -.*') for l in s.split('\n') if l.strip()]
    s1=' '.join(lines); out=collections.OrderedDict()
    rep=1
    if len(lines)>1 and len(set(lines))==1: rep=len(lines); s1=lines[0]
    bul=sum(1 for l in raw.split('\n') if re.match(r'\s*-\s*\w',l))
    for k,rx in KW:
        c=0
        for m in re.finditer(r'(?:(\d{1,2}|un|una|dos|tres|cuatro|cinco|seis|siete|ocho|diez)\s+(?:plazas? (?:de )?|peque\w+ )?)?\b(?:'+rx+r')\b',s1):
            q=m.group(1); n=(int(q) if q and q.isdigit() else N2.get(q,1)) if q else None
            if n: c+=n if n<=60 else 1
            elif c==0: c=1
            elif bul>1: c+=1
        if c: out[k]=c*rep
    if 'vivienda' in out and 'terreno' in out and not re.search(r'solar|finca|terreno|parcela',s1): out.pop('terreno')
    if sec=='rustica' and not out: out['terreno']=1
    if 'terreno' in out and sec=='urbana' and 'finca urbana' in s1 and not re.search('solar|terreno|parcela',s1): out={'otro':out['terreno']} if 'vivienda' not in out else out
    if 'terreno' in out and 'vivienda' in out and re.search(r'finca|parcela',s1) and sec=='urbana': out.pop('terreno')
    if not out: out['otro']=1
    return dict(out)
def pct(s):
    s=s.replace('O%','0%'); m=re.search(r"(\d{1,3}(?:[.,']\d+)?)\s*%",s)
    if m:
        v=float(re.sub(r"[,']",'.',m.group(1))); return round(v,2) if 0<v<=100 else None
    m=re.search(r'\b1/([2-9]|1\d|2\d|3\d)\b',s)
    if m: return round(100/int(m.group(1)),2)
    return None
def como(s):
    s=low(s)
    for k,rx in (('herencia','herenc|heredad|sucesion|legad'),('donación','donac'),('compra','compra|adquis|escritura'),('autoconstrucción','autoconst|obra nueva|construcc')):
        if re.search(rx,s): return k
def derecho(s):
    s=low(s)
    for k,rx in (('nuda propiedad','nuda'),('usufructo','usufru'),('derecho de superficie','superficie'),('gananciales','gana[n]?cial|consorcial|conquista'),('multipropiedad','multiprop')):
        if re.search(rx,s): return k
def year(s,hi=2026):
    s=re.sub(r'\b([12])\.(\d{3})\b',r'\1\2',s)
    m=re.findall(r'\b(19[3-9]\d|20[0-2]\d)\b',s)
    if m: return int(m[-1]) if int(m[-1])<=hi else None
    m=re.search(r'\b\d{1,2}[-/. ]\d{1,2}[-/. ](\d\d)\b',s)
    if m: y=int(m.group(1)); return 2000+y if y<=26 else 1900+y
PROV=json.load(open(AQUI+'/prov.json'))
def lugar(s):
    s=safe(s); return s.strip(' .,-/')[:60]
def prov(s):
    x=' '+re.sub(r'[^a-z ]',' ',low(s))+' '; x=re.sub(r' +',' ',x)
    for p,al in PROV['prov']:
        if any(' '+a+' ' in x for a in al): return p
    for m,p in PROV['mun'].items():
        if ' '+m+' ' in x: return p
def per(t,c=''):
    s=low(t+' '+c)
    if re.search(r'/ ?mes|al mes|mensual|/mes',s): return 'mes'
def yf(C,p,k):
    f=C.get((p,k))
    if not f: return None
    a=year(T.get(f,'')); b=year(' '.join(x[0] for x in FEC.get(f,[]))); return b if b else a
def CIV(t):
    s=low(t)
    for k,rx in (('Pareja de hecho','pareja de hecho'),('Casado','casa[dst]'),('Viudo','viud'),('Divorciado','divorc'),('Separado','separa'),('Soltero','solte')):
        if re.search(rx,s): return k
def REG(t):
    s=low(t)
    for k,rx in (('Separación de bienes',r'separa?ci|eparaci|vdepar'),('Gananciales',r'gan[a-z]*l'),('Conquistas','conquist'),('Consorcial aragonés','consorcial')):
        if re.search(rx,s): return k
def parse_doc(base,date):
    ty=int(base.split('_')[1]); pre=base+'__'; id2='_'.join(base.split('_')[:2])
    C={}
    for f in FI.get(base,[]):
        p,k=f[:-4].split('__')[1:]; C[(p,k)]=f
    g=lambda p,k:T.get(C[(p,k)],'').strip() if (p,k) in C else ''
    v=lambda p,k:val((id2,p,k),C[(p,k)]) if (p,k) in C else []
    d={'f':base,'fecha':date,'tipo':ty}
    x=v('1','irpf') if C.get(('1','irpf')) in T1 else []; d['irpf']=x[0] if x else None
    if re.search(r'mano|Bolet',g('1','irpf')): d['irpf']=None
    d['rentas']=[]
    for sec,n in (('salario',4),('dividendos',1),('intereses',1),('otras',8)):
        for i in range(n):
            c,e=g('1',f'{sec}.{i}.c'),g('1',f'{sec}.{i}.e'); am=v('1',f'{sec}.{i}.e')
            if not c and not am: continue
            if NIN.match(tx(c)) and not am: continue
            tot=sum(am) if am else None
            if not tx(c) and not am: continue
            r={'k':sec,'c':safe(c),'v':round(tot,2) if tot is not None else None}
            if per(e,c): r['per']='mes'
            d['rentas'].append(r)
    d['inm']=[]
    for sec,n in (('urbana',6),('rustica',3),('sociedad',4)):
        for i in range(n):
            c,s,f,r=(g('2',f'{sec}.{i}.{q}') for q in('clase','sit','fecha','der'))
            if len(re.sub(r'[^A-Za-zÁÉÍÓÚÑáéíóúñ]','',c+s))<3 or NIN.match(tx(c)) or NIN.match(tx(c+' '+s)): continue
            if not tx(c) and not (tx(f) or tx(r)): continue
            d['inm'].append({'s':sec[0],'t':clas(c,sec),'l':lugar(s),'p':prov(s) or prov(c),'y':yf(C,'2',f'{sec}.{i}.fecha'),'pc':pct(r) or pct(c) or pct(s),'h':como(r),'d':derecho(r),'_c':tx(c),'_r':tx(r)})
    dd,de=g('2','depositos.0.d'),g('2','depositos.0.e'); am=v('2','depositos.0.e')
    d['dep']=None
    if am or tx(dd):
        d['dep']={'d':safe(dd.replace('\n',' / ')),'v':None,'_e':de,'_a':am,'_d':dd}
        if am:
            m=max(am,key=abs); rest=sum(am)-m
            if len(am)>2 and abs(m-rest)<=max(1,abs(m)*.002): t=m
            elif len(am)>1 and re.search(r'total',low(de)): t=am[-1] if re.search(r'total',low(de.split('\n')[-1])) else m
            else: t=sum(am)
            d['dep']['v']=round(t,2)
    def lst(p,sec,n):
        o=[]
        for i in range(n):
            c=g(p,f'{sec}.{i}.d'); am=v(p,f'{sec}.{i}.e')
            if NIN.match(tx(c)) and not am: continue
            if len(re.sub(r'\W','',c))<2 and not am: continue
            o.append({'d':safe(c),'v':round(sum(am),2) if am else None,'_c':c,'_e':g(p,f'{sec}.{i}.e'),'_n':len(am)})
        return o
    d['val']=lst('3','valores',6); d['otros']=lst('3','otros',4)
    x=g('3','participadas.0.d'); d['part']=safe(x) if x and not NIN.match(tx(x)) and len(tx(x))>3 else None
    d['veh']=[]
    for i in range(4):
        c=safe(g('3',f'vehiculos.{i}.d'))
        if len(re.sub(r'\W','',c))<2 or NIN.match(c): continue
        d['veh'].append({'d':c,'y':yf(C,'3',f'vehiculos.{i}.fecha')})
    d['pre']=[]
    for i in (9,0,1,2,3):
        c=g('4',f'prestamos.{i}.d'); co,pe=v('4',f'prestamos.{i}.conc'),v('4',f'prestamos.{i}.pend')
        if (NIN.match(tx(c)) and not co and not pe) or (len(re.sub(r'\W','',c))<3 and not co and not pe): continue
        d['pre'].append({'d':safe(c),'y':yf(C,'4',f'prestamos.{i}.fecha'),'c':sum(co) if co else None,'p':sum(pe) if pe else None})
    x=g('4','otrasdeudas'); d['od']=safe(x) if x and not NIN.match(tx(x)) and len(tx(x))>4 else None
    d['obs']=tx(g('4','obs1')+' '+g('5','obs2'))
    return d
FI=collections.defaultdict(list)
for f in T: FI[f.split('__')[0]].append(f)
ONE={l.split()[1][:-4] for l in open(W+'pages.txt') if l.startswith('1 ')}; THREE={l.split()[1][:-4] for l in open(W+'pages.txt') if l.startswith('3 ')}
docs={}
if __name__=='__main__':
    for x in I:
        for fe,u in x['docs']:
            b=u.split('/')[-1][:-4]; date='-'.join(reversed(fe.split('/')))
            if b in ONE: docs[b]={'f':b,'fecha':date,'tipo':2,'remite':True}; continue
            d=parse_doc(b,date) if b not in MANUAL else {**parse_doc(b,date),**MANUAL[b]}
            k2='_'.join(b.split('_')[:2])
            if k2 in INM: d['inm']=INM[k2]
            if k2 in EX:
                for kk,vv in EX[k2].items(): d[kk]=d[kk]+copy.deepcopy(vv)
                d['fuera']=1
            if k2 in OBL: d['obl']=OBL[k2]
            d['civ']=CIV(T.get(b+'__1__civil.png','')); d['reg']=REG(T.get(b+'__1__regimen.png',''))
            if b in THREE: d['falta']=True
            docs[b]=d
    json.dump(docs,open(W+'docs.json','w'),ensure_ascii=False)
    print(len(docs),'dudosas',len(DUD))
    for k,t,r,a,b in DUD: print(k,repr(t)[:60],r,a,b)
    json.dump([[k,t,r,a,b] for k,t,r,a,b in DUD],open(W+'dudosas.json','w'),ensure_ascii=False)
