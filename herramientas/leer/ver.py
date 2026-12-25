"""Recorta casillas del PDF para mirarlas. uso: python3 ver.py salida.png 000123_000:4:prestamos.0.pend [...]   (documento:pagina:casilla; casilla vacia = pagina entera)"""
import sys,os,glob,cv2,numpy as np,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cells import C,P,register
L=[]
for a in sys.argv[2:]:
    d,p,k=(a.split(':')+[''])[:3]; p=int(p); f=sorted(glob.glob(f'{P}/{d}*.pdf'))[-1]
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm','-r','300','-gray','-f',str(p),'-l',str(p),'-singlefile',f,t+'/p']); im=cv2.imread(t+'/p.pgm',0)
    M,_=register(im,p-1); w=cv2.warpPerspective(im,M,(2480,3507),borderValue=255)
    if k: x0,y0,x1,y1=C[p][k]; w=w[max(0,y0-10):y1+10,max(0,x0-20):x1+20]
    else: w=cv2.resize(w,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA)
    L.append(cv2.copyMakeBorder(w,34,8,4,4,cv2.BORDER_CONSTANT,value=255)); cv2.putText(L[-1],a,(6,24),0,.7,0,2)
W=max(x.shape[1] for x in L); cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(x,0,0,0,W-x.shape[1],cv2.BORDER_CONSTANT,value=255) for x in L]))
