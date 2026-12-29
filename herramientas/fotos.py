# Quien no tiene retrato en la carpeta de su institución usa el que la web ya tiene de esa misma persona en otra: campo «fo» en data/*.json. No descarga ni copia nada.
import json,os,re,subprocess,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); J=open(R+'/js/app.js',encoding='utf8').read()
nz=lambda s:re.sub(r'\s+',' ',re.sub('[^a-z ]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())).strip()
IGUAL=eval(re.search(r"^IGUAL=(\{[^}]*\})",open(R+"/herramientas/historial.py",encoding="utf8").read(),re.M)[1])
F=set(subprocess.run(['git','ls-files','fotos'],cwd=R,capture_output=True,text=True).stdout.split('\n')); I=[]
for l in re.findall(r"^\s*\{ id: '\w+',.*$",J,re.M):
    a=re.search(r"archivo: '(data/[\w-]+\.json)'",l)
    if a: d=re.search(r"fotos: '([^']+)'",l); I.append((re.search(r"id: '(\w+)'",l)[1],a[1],d[1] if d else 'fotos/'))
D={k:json.load(open(f'{R}/{a}',encoding='utf8')) for k,a,_ in I}; T={}; q=lambda r:IGUAL.get(nz(r['n']),nz(r['n']))
for k,_,d in I:
    for r in D[k]:
        if f"{d}{r['co']}.jpg" in F: T.setdefault(q(r),f"{d}{r['co']}.jpg")
for k,a,d in I:
    n=s=0; c=False
    for r in D[k]:
        v=None if f"{d}{r['co']}.jpg" in F else T.get(q(r)); n+=v is not None; s+=v is None and f"{d}{r['co']}.jpg" not in F
        if r.get('fo')!=v:
            c=True; r.pop('fo',None)
            if v: r['fo']=v
    if c: json.dump(D[k],open(f'{R}/{a}','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    if n or s: print(k,'usan la de otra institución:',n,'· sin foto:',s)
