import sys,json,os; sys.path.insert(0,'.'); from web import *
from concurrent.futures import ThreadPoolExecutor
R='https://www.parlamentodeandalucia.es'; rd=lambda f:open('w/'+f,encoding='latin-1').read(); N=dict(json.load(open('dips.json')))
def filas(h):
    o=[]
    for tr in re.findall(r'<tr.*?</tr>',h,re.S):
        c=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip() for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,re.S)]; u=re.findall(r'href="([^"]+)"',tr)
        if u and len(c)>=3: o.append((c,html.unescape(u[-1])))
    return o
def one(c):
    out=[]
    for f,u in filas(rd(f'f{c}.html')):
        if not re.search('Declaración|Retribuciones',f[0]): continue
        if 'pdf.do' in u: out.append((f[0],f[1],f[2],u)); continue
        h=get(R+u,f'l{c}_{re.sub(chr(92)+"W","",f[0])[:12]}.html')
        for g,v in filas(h):
            if 'pdf.do' in v: out.append((g[0],g[1],g[2],v))
    for t,a,b,u in out:
        i=re.search(r'iddeclaracion=(\d+)',u).group(1); p=f'pdf/{i}.pdf'
        if not os.path.exists(p): subprocess.run(['curl','-sS','-m','60','-b','ck','-o',p,R+u]); time.sleep(.2)
    return c,out
with ThreadPoolExecutor(4) as ex: X=dict(ex.map(one,N))
json.dump(X,open('docs.json','w'),ensure_ascii=False)
import collections; print(collections.Counter(re.sub(r'\d{4}','',d[0]) for v in X.values() for d in v)); print([N[c] for c,v in X.items() if not v])
bad=[p for p in os.listdir('pdf') if open('pdf/'+p,'rb').read(4)!=b'%PDF']; print(len(os.listdir('pdf')),'malos',bad[:5])
