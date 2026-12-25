# Asientos del Parlamento de La Rioja -> data/escanos.json. Son los de su propia web: la portada trae el sitio de cada diputado (posicionHemiciclo) y hemiciclo.js, la forma de la sala.
import json,math,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); P=json.load(open(R+'/herramientas/fuentes/larioja/pos.json')); E=json.load(open(R+'/data/escanos.json'))
A={}; Rx=44; ci=2.5; cx=52; by=52
for z,off,ang,out,inn in(('left',5,50,range(20,28),range(1,7)),('center',61.875,56.25,range(28,37),range(7,14)),('right',125,50,range(37,45),range(14,20))):
    for L,r in((out,Rx),(inn,Rx-9.5)):
        st=ang/len(L)
        for k,i in enumerate(L): a=math.radians(off+st/2+k*st); A[i]=[round(cx-r*math.cos(a),1),round(by-r*math.sin(a),1)]
MESA=json.loads(sys.argv[1]) # de izquierda a derecha
for k,i in enumerate(MESA): A[i]=[round(cx+(k-(len(MESA)-1)/2)*6.6,1),by+7]
N=sorted(A); E['larioja']={'v':[-1,2,106,62],'s':[5,5,2.5],'t':[cx,by-12,9,3.2],'a':[A[i] for i in N],'d':{x:N.index(int(p)) for p,x,g,n in P},'n':{x:int(p) for p,x,g,n in P}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(N),len(P),[p for p in P if int(p[0]) not in A])
