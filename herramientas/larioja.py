# Parlamento de La Rioja, XI legislatura: fichas (rio/fichas.json), resumen de bienes (rio/*.txt) y percepciones de 2024 (rio/perc.pdf) -> data/larioja-11.json
import json,re,os,sys,unicodedata,subprocess
W=sys.argv[1]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); F=json.load(open(W+'/fichas.json')); MES={m:i+1 for i,m in enumerate('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}
nz=lambda s:set(re.findall(r'[a-z]+',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()))-{'de','la','del','los','m'}
def num(s):
    s=s.replace('€','').strip().rstrip('.,')
    if not re.search(r'\d',s): return None
    if ',' in s: a,b=s.rsplit(',',1); return round(float(re.sub(r'\D','',a)+'.'+b),2)
    return float(re.sub(r'\D','',s))
G={'Popular':('PP','Popular'),'VOX':('VOX','VOX'),'Podemos-Izquierda Unida':('Podemos-IU','Podemos-Izquierda Unida'),'Socialista':('PSOE','Socialista')}
P=[]
for l in subprocess.run(['pdftotext','-layout',W+'/perc.pdf','-'],capture_output=True,text=True).stdout.split('\n'):
    v=re.findall(r'\d[\d.]*,\d\d',l); m=re.match(r'\s*([A-ZÁÉÍÓÚÑÜ ,.ª]{8,}?)\s{2,}',l)
    if m and v and 'APELLIDOS Y' not in l and l[:60].strip(): P.append((m[1].strip(),l,[num(x) for x in v],re.search(r'(\d\d-\d\d-\d\d)/',l)))
GOB={'alberto-galiana-garcia','gonzalo-capellan-de-miguel'}
L=[]
for i,(x,f) in enumerate(F.items()):
    n=f[1]; g=next(z for z in f if z.startswith('Grupo Parlamentario'))[20:]; pt,gr=G[g]; k=f.index('Contacto:'); a=f.index('Grupo Parlamentario '+g)
    bio=[re.sub(r'\s+',' ',z).strip() for z in f[a+1:k] if not re.match(r'(Formación y actividad|Trayectoria política)',z) and len(z)>4]; bio=[z if re.search(r'[.!?)]$',z) else z+'.' for z in bio]
    t=open(f'{W}/{x}.txt').read(); m=re.search(r'1\. BIENES INMUEBLES(.*?)2\. OTROS BIENES(.*?)PASIVO(.*?)Logroño,? a (\d+) de (\w+) de (\d{4})',t,re.S); S=[num(' '.join(m[j].split())) for j in(1,2,3)]
    d={'f':f'{m[6]}-{MES[m[5].lower()]:02d}-{int(m[4]):02d}','t':0,'u':f'/composicion-y-organos/legislatura-11/diputados/{x}/at_download/declaracionBienes','ren':[],'sum':S,'s':{'inm':[],'val':[],'otros':[],'veh':[],'pre':[],'dep':None,'irpf':None},'m':{'dep':None,'inv':None,'deu':S[2],'inm':0,'viv':0,'veh':0,'irpf':None,'cat':S[0] or 0.0,'otr':S[1] or 0.0}}
    p=n.split(); c=nz(n); q=[z for z in P if len(nz(z[0])&c)>=min(3,len(c)) or nz(z[0])<=c and len(nz(z[0]))>1]
    ap=n
    if q: # apellidos, del listado oficial «APELLIDOS NOMBRE»
        for j in range(len(p)-1,0,-1):
            if nz(' '.join(p[j:]))==nz(' '.join(q[0][0].replace(',',' ').split()[:len(p)-j])): ap=' '.join(p[j:]); break
    if ap==n: ap=' '.join(p[2:] if p[0]=='María' else p[1:])
    su=None
    if q:
        z=q[0]; tot=z[2][-1]; base=z[2][0] if re.search(r'\d[\d.]*,\d\d',z[1]).start()<50 else 0
        su={'y':2024,'r':base,'a':tot}; su['i']=round(tot-su['r'],2)
        if z[3] and z[3][1]!='01-01-24': su['p']=1
        if not su['r']: su['p']=1; su['o']='gob' if x in GOB else 'sin'
    L.append({'id':x,'co':x,'n':n,'ap':ap,'pt':pt,'g':gr,'pr':'La Rioja','fin':1,**({'bio':bio} if bio else {}),'docs':[d],'m':dict(d['m']),**({'su':su} if su else {})})
json.dump(L,open(R+'/data/larioja-11.json','w'),ensure_ascii=False,separators=(',',':'))
for r in L: print(r['ap'],'|',r['pt'],r['docs'][0]['f'],r['docs'][0]['sum'],r.get('su'),len(r.get('bio',[])))
