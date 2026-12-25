import cv2,os,re,json,sys,numpy as np
sys.path.insert(0,'/ruta/de/trabajo'); W='/ruta/de/trabajo/work/'
from amt import amounts
T={**json.load(open(W+'tess2.json')),**json.load(open(W+'tess3.json'))}; R={**json.load(open(W+'rec2.json')),**json.load(open(W+'rec3.json'))}
from rapidocr_onnxruntime import RapidOCR
E=RapidOCR(intra_op_num_threads=2); out=[]; n=0
for d in('edge3','edge'):
    for f in sorted(os.listdir(W+d)):
        if not re.search(r'(\.e|\.conc|\.pend)\.png$',f): continue
        im=cv2.imread(W+d+'/'+f,0); b=(im<140).astype(np.uint8); h,w=b.shape
        # texto: filas con tinta en la zona central
        V=b.sum(0); lines=[x for x in range(w) if V[x]>h*.82]
        H=[y for y in range(h) if b[y].sum()>w*.6]
        c=b.copy(); 
        for y in H: c[y]=0
        right=[x for x in lines if x>w*.6]; left=[x for x in lines if x<w*.3]
        rx=min(right) if right else w-8; lx=max(left)+2 if left else 4
        body=c[:,lx:rx-1]; ys=np.where(body[:, :].sum(1)>0)[0]
        if len(ys)<12: continue
        # tomar la fila de texto principal, dejando la linea vertical fuera pero no el digito que la toca
        rows=np.split(ys,np.where(np.diff(ys)>4)[0]+1); rows=[r for r in rows if len(r)>=15]
        if len(rows)!=1: continue
        y0,y1=rows[0][0],rows[0][-1]; crop=c[max(0,y0-6):y1+7,lx:min(w,rx+1)]
        xs=np.where(crop[:, :max(1,crop.shape[1]-2)].sum(0)>0)[0]
        if len(xs)==0: continue
        crop=crop[:,max(0,xs[0]-6):]; g=(255-crop*255).astype(np.uint8); g=cv2.copyMakeBorder(g,2,2,4,14,cv2.BORDER_CONSTANT,value=255)
        o,_=E.text_recognizer([cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)]); t3=o[0][0]; n+=1
        d3=re.sub(r'\D','',re.sub(r'[Ee€]|6$' if '€' in T.get(f,'') else '[Ee€]','',t3)); dt=re.sub(r'\D','',T.get(f,'').split('€')[0]); dr=re.sub(r'\D','',''.join(x[0] for x in R.get(f,[])))
        if d3!=dt and d3!=dr and '€' not in T.get(f,''): out.append((f,T.get(f,''),t3))
print(n,len(out))
for f,a,c in out: print(f[3:10],f[:-4].split('__')[2],repr(a)[:30],'|',c)
json.dump(out,open(W+'third.json','w'))
