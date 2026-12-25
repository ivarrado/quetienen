import math,json,re,collections
P=[]
for l in open('pos.txt'):
    c,x=l.split(':'); P+=[(int(a),int(b),c) for a,b in re.findall(r'(\d+),(\d+)',x)]
cx,cy=766.5,700; RX=[211,288,360,433,504,575,647,726]; RY=[123,200,280,359,440,513,583,650]
sala=[p for p in P if p[1]<920]; F=collections.defaultdict(list)
for p in sala:
    x,y,_=p
    if y>cy: d=[abs(abs(x-cx)-r) for r in RX]; k=d.index(min(d)); t=(-(y-cy) if x<cx else 10000+(y-cy))
    else:
        d=[abs(math.hypot((x-cx)/a,(y-cy)/b)-1)*a for a,b in zip(RX,RY)]; k=d.index(min(d)); t=5000*(math.pi-math.atan2((cy-y)/RY[k],(x-cx)/RX[k]))/math.pi
    F[k+1].append((t,p,round(min(d))))
FL={l.split(':')[0]:l.strip().split(':')[1].split('/') for l in open('filas.txt')}
J={r['co']:r for r in json.load(open('../../data/congreso-15.json'))}
G={'PSOE':'S','PP':'P','VOX':'V','Sumar':'U','ERC':'E','Junts':'J','EH Bildu':'B','PNV':'N','BNG':'k','CCa':'k','UPN':'k'}
FILAS={}
if __name__=='__main__': print(len(P))
for k in sorted(F):
    L=[x[1] for x in sorted(F[k])]; g=sorted(((round(math.dist(a[:2],b[:2])),i+1) for i,(a,b) in enumerate(zip(L,L[1:]))),reverse=True)
    FILAS[k]=(L,g)
    if __name__=='__main__': print('fila',k,len(L),'desv',max(x[2] for x in F[k]),'huecos',sorted(g[:4],key=lambda t:t[1]),'cod',[len(FL.get(f'z{z}f{k}',[])) for z in(1,2,3)],''.join(p[2] for p in L),'|',' '.join(''.join('.' if not c else G[J[int(c)]['pt']] for c in FL.get(f'z{z}f{k}',[])) for z in(1,2,3)))
