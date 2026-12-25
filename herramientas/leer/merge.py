import os
QT=os.environ.get('QT',os.getcwd())  # carpeta de trabajo
AQUI=os.path.dirname(os.path.abspath(__file__))
import json,re,collections,copy
W=QT+'/work/'
D=json.load(open(W+'docs.json')); I=json.load(open(QT+'/raw/index.json'))
RX=re.compile(r'\b(me|nos) (remit|kemi)|remitimos|remisi[oó]n al|sin (cambios|modific|variac)|se mantiene(n)? (igual|la decl|inalter|el total)|resto (sin|queda|se rem|de lo decl|de datos me|de los ap)|siguen vigentes|se a[ñn]ade|son los mismos|dem[aá]s como|en lo no modificado|complementa|ampliatori|se incorpora a|no (hay|haber|existir) cambio|declarados en el|misma relaci|no (hay|ha|han) (m[aá]s|existido|variado)|ratifico|resto de informaci',re.I)
ONLY=re.compile(r'(modific|actualiz|cambio).{0,80}(veh[ií]culo|vivienda|adquisi|inmueble|acciones|venta|herencia|pr[eé]stamo)|vehículo',re.I)
SECS=('inm','val','otros','veh','pre')
def clean(d):
    """quita filas que solo remiten a otra declaracion y dice que apartados remiten"""
    rem=set()
    for k in SECS+('rentas',):
        keep=[]
        for x in d[k]:
            t=' '.join(str(x.get(q) or '') for q in('_c','c','d','l'))
            if RX.search(t) or re.search(r'^ *error|se vendi|igual que el|me remito|ya no es de mi propiedad',t,re.I): rem.add(k)
            else: keep.append(x)
        d[k]=keep
    if d['dep'] and RX.search(d['dep']['_d']+' '+d['dep']['d']) : rem.add('dep'); 
    if d['dep'] and 'dep' in rem and d['dep']['v'] is None: d['dep']=None
    d['rem']=sorted(rem); d['remg']=bool(RX.search(d['obs'])) or len(rem)>=2
    return d
if __name__=='__main__':
    cnt=collections.Counter(); L=[]
    for x in I:
        prev=None
        for fe,u in x['docs']:
            b=u.split('/')[-1][:-4]; d=D[b]
            if d.get('remite'): continue
            d=clean(d)
            if prev is not None and d['tipo']==2:
                bl=[k for k in SECS+('dep',) if not d[k] and prev[k] and k not in d['rem']]
                if d.get('falta'): bl=[k for k in bl if k in('val','otros','veh')]
                if bl and not d['remg']: L.append((x['name'],b[3:10],{k:(len(prev[k]) if k!='dep' else prev[k]['v']) for k in bl},'OBS:'+d['obs'][:110],[k for k in SECS+('dep','irpf') if d[k]]))
                for k in bl: cnt[(k,d['remg'])]+=1
            if d['tipo']!=1 or prev is None: prev=d
    print(cnt); print(len(L)); 
    for l in L: print(l)
