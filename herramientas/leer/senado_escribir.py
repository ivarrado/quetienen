# aplica las correcciones a mano (sen_fix*.txt), pule el texto y escribe el fichero con el formato de dsl.py
import json,re,sys,collections
X=json.load(open('/home/claude/par/sen_x.json')); D=json.load(open('/home/claude/par/sen_docs.json'))
FX=collections.defaultdict(list)
for f in sys.argv[3:]:
    for l in open(f):
        l=l.rstrip('\n')
        if l.startswith('@'): ks=l[1:].split(); continue
        if l:
            for k in ks: FX[k].append(l)
W={'prestamo':'préstamo','prestamos':'préstamos','deposito':'depósito','depositos':'depósitos','titulos':'títulos','accion':'acción','nomina':'nómina','nominas':'nóminas','vehiculo':'vehículo','credito':'crédito','inversion':'inversión','participacion':'participación','suscripcion':'suscripción','pension':'pensión','prevision':'previsión','abogacia':'abogacía','financiacion':'financiación','administracion':'administración','imputacion':'imputación','garantia':'garantía','gestoria':'gestoría','electrico':'eléctrico','automovil':'automóvil','economicas':'económicas','matriculacion':'matriculación','antiguedad':'antigüedad','agricola':'agrícola','adquisicion':'adquisición','adquisión':'adquisición','clasico':'clásico','regimen':'régimen','indice':'índice','conyuge':'cónyuge','politica':'política','disposicion':'disposición','hibrido':'híbrido','ahoirro':'ahorro','conferencais':'conferencias','vvienda':'vivienda','trienos':'trienios','doetas':'dietas','publicos':'públicos','microcredito':'microcrédito','cta':'cuenta','ctas':'cuentas','cc':'cuenta corriente','union':'unión','españa':'España','senado':'Senado','madrid':'Madrid','teruel':'Teruel','zaragoza':'Zaragoza','barcelona':'Barcelona','valladolid':'Valladolid','melilla':'Melilla','santiago':'Santiago','compostela':'Compostela','galicia':'Galicia','bilbao':'Bilbao','jaén':'Jaén','cervo':'Cervo','portomarin':'Portomarín','marchamalo':'Marchamalo','montiel':'Montiel','carmona':'Carmona','henares':'Henares','yunquera':'Yunquera','sorbe':'Sorbe','vigo':'Vigo','baleares':'Baleares','alicante':'Alicante','calahorra':'Calahorra','asturias':'Asturias','tenerife':'Tenerife','rioja':'Rioja','zamora':'Zamora','valenciana':'Valenciana','xunta':'Xunta','concello':'Concello',
'santander':'Santander','santader':'Santander','telefonica':'Telefónica','telefónica':'Telefónica','iberdrola':'Iberdrola','repsol':'Repsol','endesa':'Endesa','abertis':'Abertis','mapfre':'Mapfre','bankinter':'Bankinter','bankia':'Bankia','bancaja':'Bancaja','abanca':'Abanca','ibercaja':'Ibercaja','kutxabank':'Kutxabank','unicaja':'Unicaja','cajasur':'Cajasur','cajamar':'Cajamar','liberbank':'Liberbank','sabadell':'Sabadell','sabadel':'Sabadell','citibank':'Citibank','eurocaja':'Eurocaja','eurocajarural':'Eurocaja Rural','axa':'Axa','ferrovial':'Ferrovial','acerinox':'Acerinox','mutualidad':'mutualidad','prisa':'Prisa','saeca':'SAECA','ico':'ICO','sch':'SCH','inss':'INSS','gps':'grupo parlamentario socialista','ppa':'PPA','pia':'PIA','pias':'PIAS','cb':'CB','ahorro.':'ahorro',
'bmw':'BMW','honda':'Honda','hyundai':'Hyundai','hyundai.':'Hyundai','nissan':'Nissan','qashqai':'Qashqai','qasqai':'Qashqai','toyota':'Toyota','volvo':'Volvo','mercedes':'Mercedes','benz':'Benz','volkswagen':'Volkswagen','wolkswagen':'Volkswagen','volswagen':'Volkswagen','wolvagen':'Volkswagen','passat':'Passat','pasat':'Passat','peugeot':'Peugeot','renault':'Renault','ranault':'Renault','megane':'Mégane','clio':'Clio','captur':'Captur','scenic':'Scénic','citroen':'Citroën','ford':'Ford','focus':'Focus','mazda':'Mazda','lexus':'Lexus','audi':'Audi','audia':'Audi','seat':'Seat','leon':'León','kia':'Kia','sportage':'Sportage','picasso':'Picasso','astra':'Astra','opel':'Opel','vectra':'Vectra','fiat':'Fiat','barchetta':'Barchetta','dacia':'Dacia','doker':'Dokker','dokker':'Dokker','sandero':'Sandero','stepway':'Stepway','suzuki':'Suzuki','vstrom':'V-Strom','yamaha':'Yamaha','vespa':'Vespa','piaggio':'Piaggio','triumph':'Triumph','jeep':'Jeep','mitsubishi':'Mitsubishi','montero':'Montero','chrysler':'Chrysler','pt':'PT','cruiser':'Cruiser','cruisier':'Cruiser','lancia':'Lancia','delta':'Delta','land':'Land','rover':'Rover','freelander':'Freelander','range':'Range','evoque':'Evoque','mini':'Mini','cooper':'Cooper','countryman':'Countryman','couytriman':'Countryman','alfa':'Alfa','romeo':'Romeo','mito':'MiTo','smart':'Smart','beetle':'Beetle','multivan':'Multivan','tiguan':'Tiguan','golf':'Golf','glf':'Golf','gti':'GTI','tdi':'TDI','glc':'GLC','gle':'GLE','byd':'BYD','atto':'Atto','fendt':'Fendt','deutz':'Deutz','agroton':'Agrotron','hybrid':'Hybrid','pcx':'PCX','cv':'CV','quabit':'Quabit','harley':'Harley','kawasaki':'Kawasaki','juke':'Juke','jaecoo':'Jaecoo','lambretta':'Lambretta','sym':'SYM','santa fe':'Santa Fe','huinday':'Hyundai','aircross':'Aircross','tractor':'tractor','lepe':'Lepe','obradoiro':'Obradoiro'}
FR=[(r'\bcaixa ?bank\b','CaixaBank'),(r'\bcaixa ?banc\b','CaixaBank'),(r'\bcaja rural\b','Caja Rural'),(r'\bs\. ?a\.?(?= |$|,)','S.A.'),(r'\bs\.? ?l\.?(?= |$|,)','S.L.'),(r'\bcastilla[ -]+la[ -]+mancha\b','Castilla-La Mancha'),(r'\bcastilla y le[oó]n\b','Castilla y León'),(r'\bla rioja\b','La Rioja'),(r'\bpartido popular\b','Partido Popular'),(r'\bregion de murcia\b','Región de Murcia'),(r'\bleón\b','León'),(r'\blogroño\b','Logroño'),(r'\bbanco popular\b','Banco Popular'),(r'\bciudad real\b','Ciudad Real'),(r'\bsanta fe\b','Santa Fe'),(r'\bciudad autonoma de\b','ciudad autónoma de'),(r'\bseguridad social\b','Seguridad Social'),(r'\bjunta de\b','Junta de'),(r'\bpais vasco\b','País Vasco'),(r'\bparlamento vasco\b','Parlamento Vasco'),(r'\basamblea de\b','Asamblea de'),(r'\bcortes de\b','Cortes de'),(r'\bcorts valencianes\b','Cortes Valencianas'),(r'\bcortes valencianas\b','Cortes Valencianas'),(r'\bservicio andaluz de salud\b','Servicio Andaluz de Salud'),(r'\bministerio de politica\b','Ministerio de Política'),(r'\bexcmo\. ','' ),(r'\billes balears\b','Baleares'),(r'^Vehículo:? (?:marca )?(?=[A-Z])',''),(r'^Coche (?=[A-Z])',''),(r'^Turismo:? (?=[A-Z])',''),(r'(\d) ?%',r'\1 %'),(r'\( ','('),(r' \)',')'),(r' ,',','),(r'(\d) ?€',r'\1 €'),(r'\.{2,}','. '),(r'IRPF IRPF','IRPF'),(r'\s{2,}',' '),(r' / - ?',' / '),(r'/ -','/ ')]
def pule(t,z):
    t0=t; baja=not re.search('[A-ZÁÉÍÓÚÑ]',t[1:])
    def una(m):
        w=m[0]; l=w.lower()
        if l=='cc' and z!='C': return w
        if l in W and (w.islower() or w[0].isupper() and w[1:].islower()):
            r=W[l]
            if not r[0].isupper() and w[0].isupper(): r=r[0].upper()+r[1:]
            if l in('leon','santiago','delta','land','range','mini') and not baja and z!='V' : return w
            return r
        return w
    t=re.sub(r'[A-Za-zÁÉÍÓÚÑáéíóúñü]+',una,t)
    for a,b in FR: t=re.sub(a,b,t,flags=re.I if a[0:2]=='\\b' else 0)
    if z=='V' and baja:
        t=re.sub(r'\b(gs|gt|rt|xc|cdi|crdi|hdi|dci|tsi|ml|ka|id|cx|ds|ct|suv|fl)(?=[ \d]|$)',lambda m:m[1].upper(),t); t=re.sub(r'\b([a-hj-z])(\d{1,3})\b',lambda m:m[1].upper()+m[2],t); t=re.sub(r'\b([aqx])[ -](\d)\b',lambda m:m[1].upper()+m[2],t)
    t=t.strip(' .,/') if not re.search(r'S\.[AL]\.$|F\.I\.$|C\.B\.$',t.strip()) else t.strip()
    return t[:1].upper()+t[1:]
def sale(r):
    o=[('',l) for l in r['o']]; N=[]; av=[]
    for f in FX.get(r['k'],[]):
        if f[0]=='+': (N.append(f[3:]) if f[1:3]=='N ' else o.append(('m',f[1:]))); continue
        if f.startswith('N '): N.append(f[2:]); continue
        if f.startswith('~~doc '): r['doc']=f[6:]; continue
        a,_,b=f[1:].partition(' => ') if f[0]=='~' else (f[1:],'','')
        i=next((i for i,(m,l) in enumerate(o) if m!='m' and l.startswith(a)),None)
        if i is None: av.append(f'{r["k"]}: no encuentro «{a}»'); continue
        l=o[i][1]
        if not b: o.pop(i); continue
        if '{v}' in b: b=b.replace('{v}',l.rsplit('=',1)[1])
        if '{pp}' in b: b=b.replace('{pp}',l.rsplit(';',1)[1])
        if '{c};{p}' in b: b=b.replace('{c};{p}',l.split(';',1)[1])
        o[i]=('m',b)
    S=[]
    for m,l in o:
        z=l[0]
        if not m:
            if z in'RACO':
                a,v=l.rsplit('=',1); p=a[:4] if z=='R' else a[:2]; t=a[len(p):]; s=t.startswith('~'); t=pule(t.lstrip('~'),z); l=p+('~' if s else '')+t+'='+v
            elif z in 'PV':
                c=l[2:].split(';'); i=0 if z=='P' else 1; c[i]=pule(c[i],z); l=z+' '+';'.join(c)
            elif z=='I':
                c=l[2:].split(';'); c[1]=c[1].replace('Platja D Aro','Playa de Aro').replace(':Illes Balears',':').replace('Pobra Tives','Pobra de Trives').replace('Cuellar','Cuéllar').replace('Mengibar','Mengíbar')
                if len(c)>6 and c[6]: c[6]=pule(c[6],'I')
                l='I '+';'.join(c)
        if z in 'RACO':
            a,v=l.rsplit('=',1); l=a+'='+(f'{float(v):.2f}'.rstrip('0').rstrip('.') if v else '')
        if z=='P':
            c=l.split(';'); c[2:4]=[f'{float(v):.2f}'.rstrip('0').rstrip('.') if v.strip() else '' for v in c[2:4]]; l=';'.join(c)
        S.append(l)
    S.sort(key=lambda l:'RICAOVP'.index(l[0]))
    if N: S.append('N '+' '.join(N))
    for a in av: print('!!',a)
    return S
if __name__=='__main__':
    sin=sys.argv[1]; out=open(sys.argv[2],'w')
    out.write('=Senado|Senado|https://www.senado.es/legis{}/publicaciones/pdf/senado/bocg/BOCG_D_|https://www.senado.es\n'); n=0
    for q,L in X.items():
        if D[q]['sin']!=(sin=='1'): continue
        L=[r for r in L if r['f']]
        if not L: continue
        out.write('@'+q+'\n'); ant=None
        for r in sorted(L,key=lambda r:r['f']):
            S=sale(r); n+=1
            ir='' if r['irpf'] is None else f"{r['irpf']:.2f}".rstrip('0').rstrip('.')
            out.write(f"#{r['f']}|{r['t']}|{r.get('doc') or r['k']}|{r['civ']}|{r['reg']}|{ir}\n"); out.write('=\n' if S==ant and S else ''.join(l+'\n' for l in S)); ant=S
    print(n,'declaraciones')
