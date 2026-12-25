import json,os,re,sys
sys.path.insert(0,'/ruta/de/trabajo'); import ocr2
from multiprocessing import Pool
W='/ruta/de/trabajo/work/'
def run(a):
    ocr2.D=a[0]; return ocr2.rec(a[1])
if __name__=='__main__':
    jobs=[]
    for d in('crops2','crops3'):
        fs=[f for f in sorted(os.listdir(W+d)) if f.endswith('.fecha.png')]; jobs+=[(W+d,fs[i:i+120]) for i in range(0,len(fs),120)]
    A={}
    with Pool(2) as p:
        for r in p.imap_unordered(run,jobs): A.update(r)
    json.dump(A,open(W+'fec.json','w'),ensure_ascii=False)
    T={**json.load(open(W+'tess2.json')),**json.load(open(W+'tess3.json'))}
    import importlib; b=open('build.py').read().split("PROV=json")[0]; g={}; exec(b[b.index('def year'):],{'re':re},g); year=g['year']
    import builtins; year.__globals__['re']=re
    n=0;D=[]
    for f,l in A.items():
        a=year(T.get(f,'')); c=year(' '.join(x[0] for x in l)); n+=1
        if a!=c: D.append((f,T.get(f,''),' '.join(x[0] for x in l),a,c))
    print(n,len(D))
    for d in D: print(d[0][3:10],d[0].split('__',1)[1][2:-10],repr(d[1])[:40],'|',d[2][:36],d[3],d[4])
