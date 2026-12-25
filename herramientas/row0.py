import sys; sys.argv=['x']
from cells import *
import re
xs=[174,1602,1865,2128,2392]; names=['d','fecha','conc','pend']
O2=W+'/crops3'; os.makedirs(O2,exist_ok=True); os.makedirs(W+'/edge3',exist_ok=True)
def one(f):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm','-r','300','-gray','-f','4','-l','4','-singlefile',f'{P}/{f}',t+'/p'],stderr=subprocess.DEVNULL)
        im=cv2.imread(t+'/p.pgm',0)
    if im is None: return f,-1,0
    if im.shape!=(3507,2480): im=cv2.resize(im,(2480,3507),interpolation=cv2.INTER_AREA)
    M,q=register(im,3)
    if M is None: return f,-2,0
    w=cv2.warpPerspective(im,M,(2480,3507),flags=cv2.INTER_LINEAR,borderValue=255); c,LL=clean(w); n0=0
    for nm,x0,x1 in zip(names,xs[:-1],xs[1:]):
        x0+=2;x1-=5;y0,y1=501,564
        r=c[y0:y1,x0:x1]; n,lab,st,_=cv2.connectedComponentsWithStats((r>110).astype(np.uint8))
        good=[i for i in range(1,n) if st[i,4]>=9 and st[i,3]>=3 and not (st[i,3]>48 and st[i,2]<.25*st[i,3]) and not (st[i,2]>70 and st[i,3]<8)]
        big=[i for i in good if st[i,3]>=13 and st[i,4]>=35]
        if not big: continue
        good=[i for i in good if st[i,0]>=min(st[j,0] for j in big)-60 and st[i,0]<=max(st[j,0]+st[j,2] for j in big)+60]
        k=np.zeros(n,np.uint8); k[good]=1; r=np.where(cv2.dilate(k[lab],np.ones((3,3),np.uint8))>0,r,0).astype(np.uint8)
        ys,xx=np.where(r>110); cr=255-r[max(0,ys.min()-4):ys.max()+5,max(0,xx.min()-4):xx.max()+5]; cr=cv2.copyMakeBorder(cr,16,16,20,20,cv2.BORDER_CONSTANT,value=255)
        cv2.imwrite(f'{O2}/{f[:-4]}__4__prestamos.9.{nm}.png',cr); n0+=1
        cv2.imwrite(f'{W}/edge3/{f[:-4]}__4__prestamos.9.{nm}.png',w[y0-6:y1+8,max(0,x0-14):x1+18])
    return f,q,n0
if __name__=='__main__':
    fs=[l.split()[1] for l in open(W+'/pages.txt') if l.startswith('5 ')]
    with Pool(2) as p: r=p.map(one,fs,chunksize=8)
    print(len(r),sum(1 for x in r if x[2]),[x for x in r if x[1]<100])
