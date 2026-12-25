import os
QT=os.environ.get('QT',os.getcwd())  # carpeta de trabajo
AQUI=os.path.dirname(os.path.abspath(__file__))
import os,subprocess,json,sys,cv2,numpy as np,re
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool
W=QT+'/work'; D=W+'/crops'
AM=re.compile(r'__(?:.*\.e|1__irpf|.*\.conc|.*\.pend)\.png$')
def tess(a):
    i,fs=a; l=f'{W}/l{i}.txt'; open(l,'w').write('\n'.join(D+'/'+f for f in fs)+'\n')
    subprocess.run(['tesseract',l,f'{W}/o{i}','-l','spa','--psm','6','--oem','1'],stderr=subprocess.DEVNULL,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
    t=open(f'{W}/o{i}.txt').read().split('\f')
    assert len(t)>=len(fs),(len(t),len(fs))
    return {f:x.strip() for f,x in zip(fs,t)}
def segs(im):
    b=(im<128).sum(1)>0; out=[]; s=None
    for y,v in enumerate(b):
        if v and s is None: s=y
        if not v and s is not None:
            out.append([s,y]); s=None
    m=[]
    for a in out:
        if m and a[0]-m[-1][1]<4: m[-1][1]=a[1]
        else: m.append(a)
    return [a for a in m if a[1]-a[0]>=14]
R=None
def rec(fs):
    global R
    if R is None:
        from rapidocr_onnxruntime import RapidOCR
        R=RapidOCR(intra_op_num_threads=1,inter_op_num_threads=1)
    REC=getattr(R,'text_recognizer',None) or getattr(R,'text_recognition',None) or R.text_rec
    out={}
    for f in fs:
        im=cv2.imread(D+'/'+f,0); L=[]
        for a,b in segs(im):
            r=im[max(0,a-7):b+7]; xs=np.where((r<128).sum(0)>0)[0]
            r=r[:,max(0,xs[0]-9):xs[-1]+10]
            o,_=REC([cv2.cvtColor(r,cv2.COLOR_GRAY2BGR)]); L.append((o[0][0],round(float(o[0][1]),2)))
        out[f]=L
    return out
if __name__=='__main__':
    fs=sorted(os.listdir(D)); n=len(fs); print(n)
    T0=json.load(open(W+'/tess.json')) if os.path.exists(W+'/tess.json') else {}
    fs_all=fs; fs=[f for f in fs if f not in T0]; n=len(fs); print('nuevas',n)
    ch=[(i,fs[i*n//8:(i+1)*n//8]) for i in range(8) if i*n//8<(i+1)*n//8]
    T=dict(T0)
    with ThreadPoolExecutor(2) as ex:
        for d in ex.map(tess,ch): T.update(d)
    json.dump(T,open(W+'/tess.json','w'),ensure_ascii=False); print('tess',len(T),flush=True)
    am=[f for f in fs_all if AM.search(f)]; print('importes',len(am),flush=True)
    A={}
    with Pool(2) as p:
        for d in p.imap_unordered(rec,[am[i:i+100] for i in range(0,len(am),100)]): A.update(d)
    json.dump(A,open(W+'/rec.json','w'),ensure_ascii=False); print('rec',len(A))
