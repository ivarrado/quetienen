import os
QT=os.environ.get('QT',os.getcwd())  # carpeta de trabajo
AQUI=os.path.dirname(os.path.abspath(__file__))
import cv2,os,sys,json,subprocess,tempfile,glob,numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1)
P=QT+'/raw/pdf'; W=QT+'/work'; OUT=W+'/crops'; os.makedirs(OUT,exist_ok=True); os.makedirs(W+'/edge',exist_ok=True)
def rows(ys,a): return list(zip(ys[:-1],ys[1:]))
C={1:{},2:{},3:{},4:{},5:{}}
def add(p,k,x0,y0,x1,y1): C[p][k]=(x0,y0,x1,y1)
# pagina 1
add(1,'nombre',178,342,1840,408); add(1,'civil',178,458,1293,527); add(1,'regimen',1300,458,2311,527)
add(1,'eleccion',182,577,1293,621); add(1,'credencial',1300,577,2311,621); add(1,'circ',860,652,2311,716)
def table(p,pre,ys,xs,names):
    for i,(a,b) in enumerate(zip(ys[:-1],ys[1:])):
        for n,(x0,x1) in zip(names,zip(xs[:-1],xs[1:])): add(p,f'{pre}.{i}.{n}',x0+2,a+5,x1-5,b-4)
table(1,'salario',[985,1171,1349,1527,1730],[776,1943,2318],['c','e'])
table(1,'dividendos',[1730,1905],[776,1943,2318],['c','e'])
table(1,'intereses',[1905,2036],[776,1943,2318],['c','e'])
table(1,'otras',[2036,2119,2201,2286,2370,2455,2539,2623,2709],[776,1943,2318],['c','e'])
add(1,'irpf',1952,2836,2216,2996)
X=[552,1304,1642,2018,2394]; N=['clase','sit','fecha','der']
table(2,'urbana',[469,638,785,934,1080,1228,1377],X,N)
table(2,'rustica',[1377,1523,1669,1818],X,N)
table(2,'sociedad',[1818,1966,2113,2260,2435],X,N)
add(2,'depositos.0.d',180,2692,1714,2920); add(2,'depositos.0.e',1722,2692,2392,2920)
table(3,'valores',[544,696,844,990,1141,1286,1424],[814,2054,2393],['d','e'])
add(3,'participadas.0.d',816,1430,2386,1902)
table(3,'vehiculos',[2207,2268,2330,2390,2453],[180,743,2396],['fecha','d'])
table(3,'otros',[2638,2723,2807,2892,2976],[180,2060,2398],['d','e'])
table(4,'prestamos',[568,642,714,786,858],[174,1602,1865,2128,2392],['d','fecha','conc','pend'])
for n,(x0,x1) in zip(['d','fecha','conc','pend'],[(174,1602),(1602,1865),(1865,2128),(2128,2392)]): add(4,f'prestamos.9.{n}',x0+2,501,x1-5,564)  # primera fila de la tabla
add(4,'otrasdeudas',176,912,2386,1536); add(4,'obs1',226,1836,2388,3124); add(5,'obs2',244,334,2388,2260)
REF=[cv2.imread(f'{AQUI}/formulario/p{p}.png',0) for p in range(5)]
S=0.4
orb=cv2.ORB_create(3000,scaleFactor=1.2,nlevels=6,fastThreshold=12)
def feat(im):
    g=cv2.GaussianBlur(cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_AREA),(3,3),0)
    return orb.detectAndCompute(g,None)
RF=[feat(r) for r in REF]
def glines(im,d):
    b=(im<128).astype(np.uint8)*255
    return cv2.dilate(cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,110),np.uint8))|cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((85,1),np.uint8)),np.ones((d,d),np.uint8))[20:3440,150:2430]
RL=[glines(r,1) for r in REF]
bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def register(im,p):
    k,d=feat(im)
    if d is None: return None,0
    m=bf.match(d,RF[p][1])
    if len(m)<20: return None,len(m)
    a=np.float32([k[x.queryIdx].pt for x in m])/S; b=np.float32([RF[p][0][x.trainIdx].pt for x in m])/S
    M,inl=cv2.findHomography(a,b,cv2.USAC_MAGSAC,4,maxIters=8000,confidence=.9995)
    return M,int(inl.sum()) if inl is not None else 0
def clean(w):
    inv=255-w
    b=(inv>110).astype(np.uint8)*255
    h=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((1,110),np.uint8)); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((85,1),np.uint8))
    L=cv2.dilate(h|v,np.ones((5,5),np.uint8))
    inv[L>0]=0
    return inv,L
def doc(f):
    out={'f':f,'reg':[],'cells':{}}; base=f[:-4]
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdfimages',f'{P}/{f}',t+'/i'],stderr=subprocess.DEVNULL)
        fs=sorted(glob.glob(t+'/i-*'))
        if len(fs)!=5:
            subprocess.run(['pdftoppm','-r','300','-gray',f'{P}/{f}',t+'/r'],stderr=subprocess.DEVNULL); fs=sorted(glob.glob(t+'/r-*'))
        out['n']=len(fs)
        if len(fs) not in (3,5): return out
        for p,fn in (enumerate(fs) if len(fs)==5 else zip((0,2,4),fs)):
            im=cv2.imread(fn,0)
            if im is None: out['reg'].append(-1); continue
            if im.mean()<127: im=255-im
            M,q=register(im,p); out['reg'].append(q)
            if M is None: continue
            w=cv2.warpPerspective(im,M,(2480,3507),flags=cv2.INTER_LINEAR,borderValue=255)
            Lw=glines(w,11); out.setdefault('fit',[]).append(round(float((Lw[RL[p]>0]>0).mean()),3))
            if p==4:
                bx=[]
                for x in (1029,1635,2070):
                    r=w[2430:2500,x-60:x+60]; bx.append(int((r<128).sum()))
                out['chk']=bx
            c,LL=clean(w)
            for k,(x0,y0,x1,y1) in C[p+1].items():
                r=c[y0:y1,x0:x1]
                n,lab,st,_=cv2.connectedComponentsWithStats((r>110).astype(np.uint8))
                good=[i for i in range(1,n) if st[i,4]>=9 and st[i,3]>=3 and not (st[i,3]>48 and st[i,2]<.25*st[i,3]) and not (st[i,2]>70 and st[i,3]<8)]
                big=[i for i in good if st[i,3]>=13 and st[i,4]>=35 and st[i,3]<75]
                if not big: continue
                bx0=min(st[i,0] for i in big); bx1=max(st[i,0]+st[i,2] for i in big); by0=min(st[i,1] for i in big); by1=max(st[i,1]+st[i,3] for i in big)
                good=[i for i in good if st[i,0]>=bx0-60 and st[i,0]<=bx1+60 and st[i,1]>=by0-20 and st[i,1]<=by1+20]
                keep=np.zeros(n,np.uint8); keep[good]=1; r=np.where(keep[lab]>0,r,np.where(cv2.dilate(keep[lab],np.ones((3,3),np.uint8))>0,r,0)).astype(np.uint8)
                ink=sum(int(st[i,4]) for i in good)
                if ink<45: continue
                xs=min(st[i,0] for i in good); ys=min(st[i,1] for i in good); xe=max(st[i,0]+st[i,2] for i in good); ye=max(st[i,1]+st[i,3] for i in good)
                if ye-ys<12: continue
                kk=(r>110); lw=cv2.dilate(LL[y0:y1,x0-3:x1+3],np.ones((3,3),np.uint8))[:,3:-3]>0
                if int((kk&lw).sum())>3 or kk[:,-2:].sum()>2:
                    out.setdefault('edge',[]).append(f'{p+1}/{k}'); cv2.imwrite(f'{W}/edge/{base}__{p+1}__{k}.png',w[max(0,y0-8):y1+8,max(0,x0-14):x1+18])
                cr=255-r[max(0,ys-4):ye+4,max(0,xs-4):xe+4]
                cr=cv2.copyMakeBorder(cr,16,16,20,20,cv2.BORDER_CONSTANT,value=255)
                nm=f'{base}__{p+1}__{k}.png'; cv2.imwrite(f'{OUT}/{nm}',cr); out['cells'][f'{p+1}/{k}']=nm
    return out
if __name__=='__main__':
    fs=sorted(os.listdir(P)); 
    if len(sys.argv)>1 and sys.argv[1]=='only': fs=sys.argv[2:]
    elif len(sys.argv)>1: fs=fs[::int(sys.argv[1])]
    with Pool(2) as pool: res=pool.map(doc,fs,chunksize=4)
    json.dump(res,open(W+'/cells.json','w'))
    if len(sys.argv)>1 and sys.argv[1]=='only': print([(x['f'],x['n'],x.get('fit'),len(x['cells'])) for x in res]); sys.exit()
    r=[x for x in res if x['n']==5]; q=np.array([x['reg'] for x in r]); print(len(r),'docs min inliers',q.min(0),'p5',np.percentile(q,5,axis=0),'med',np.median(q,axis=0)); print('cells',sum(len(x['cells']) for x in r))
    print(sorted((min(x['reg']),x['f']) for x in r)[:12])
    f=sorted((min(x['fit']),x['f'],x['fit']) for x in r); print(np.percentile([a for a,_,_ in f],[1,3,5,10,50])); print(*f[:45],sep='\n')
