# Asientos de las Asambleas de Ceuta y de Melilla -> data/escanos.json. Ninguna publica un plano: la Mesa es la real; el lado de cada grupo y el orden dentro de él son orientativos.
import json,os,math,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); E=json.load(open(R+'/data/escanos.json')); q=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
def pon(inst,mesa,orden):
    F=json.load(open(f'{R}/herramientas/fuentes/{inst}/fichas.json')); A=[]; T=[]; d={}
    for r,n in ((30,9),(43,13)):
        for k in range(n): t=-90+180/n*(k+.5); A.append([round(r*math.sin(math.radians(t)),1),round(r*math.cos(math.radians(t)),1),round(-t)]); T.append((t,r))
    for i,s in enumerate(mesa): A.append([(i-1)*12,-22,0]); d[s]=len(A)-1
    G=lambda r:('Gobierno' not in r['su'].get('l',[['']])[0][0],q(r['ap'])); L=[]
    for p in orden: L+=sorted((r for r in F if r['pt']==p and r['co'] not in d),key=G)
    O=sorted(range(len(T)),key=lambda i:(T[i][0],T[i][1])); assert len(L)==len(O),(inst,len(L),len(O))
    for r,i in zip(L,O): d[r['co']]=i
    E[inst]={'v':[-52,-31,104,82],'s':[8.4,8.4,2],'t':[0,6,11,4.2],'a':A,'d':d,'n':{}}; print(inst,len(A),len(d))
pon('ceuta',['fatima-hamed-hossain','juan-jesus-vivas-lara','melchor-leon-encomienda'],['PSOE','MDyC','Ceuta Ya!','No adscritos','VOX','PP'])
pon('melilla',['randa-mohamed-el-aoula','juan-jose-imbroda-ortiz','maria-jose-aguilar-silveti'],['CpM','PSOE','Somos Melilla','No adscritos','VOX','PP'])
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':'))
