import re,os,time,subprocess,html,json
from concurrent.futures import ThreadPoolExecutor
B='https://www.parlament.cat/web/composicio/'; os.makedirs('w',exist_ok=True)
def get(u,f):
    if os.path.exists(f) and os.path.getsize(f)>4000: return
    for i in range(4):
        r=subprocess.run(['curl','-sL','-m','45','-A','Mozilla/5.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True)
        if r.stdout=='200' and os.path.getsize(f)>4000: time.sleep(.3); return
        time.sleep(3*(i+1))
    print('FALLO',u,r.stdout)
s=open('lista.html',encoding='utf8').read()
C=sorted({c for c in re.findall(r'p_codi=(\d+)',s)},key=int); json.dump(C,open('codis.json','w')); print(len(C))
T=[]
for c in C:
    T.append((f'{B}diputats-fitxa/index.html?p_codi={c}&p_legislatura=15',f'w/{c}_f.html'))
    T.append((f'{B}diputats-fitxa/rendes-anuals/index.html?p_codi={c}',f'w/{c}_r.html'))
    for k,p in(('b','declaracions-bens'),('e','declaracions-econom')): T.append((f'{B}diputats-fitxa/{p}/index.html?p_codi={c}&p_legislatura=15',f'w/{c}_{k}.html'))
with ThreadPoolExecutor(3) as x: list(x.map(lambda t:get(*t),T))
print('hecho',len(os.listdir('w')))
