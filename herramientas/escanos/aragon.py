# Asientos de las Cortes de Aragón -> data/escanos.json. Sitios y partido de cada uno: infografía oficial de la XII legislatura (cortesaragon.es, página «Pleno»), que no pone nombres.
# La Mesa y el Gobierno (por orden de cargo) son seguros. Dentro de cada grupo, los portavoces delante y el resto por orden alfabético: orientativo. El plano es anterior a los últimos relevos: 3 del PP van en huecos libres.
import json,os,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); F=json.load(open(R+'/herramientas/fuentes/aragon/fichas.json')); E=json.load(open(R+'/data/escanos.json'))
A=[]; Z=[]
def p(z,*q):
    for x in q: A.append([x[0],x[1]]+([x[2]] if len(x)>2 else [])); Z.append(z)
P,S,V,C,T,I='PP','PSOE','VOX','CHA','Aragón Existe','IU'
Y=[307,343,379,413,449,482]
p('2213',(610,148)); p('2307',(572,148)); p('3062',(539,148)); p('2138',(647,148)); p('2198',(679,148)); p('',(509,148),(708,148))
for i,z in enumerate(['2212','2892','853','','','']): p(z,(505,Y[i])) # Azcón, Nolasco, Vaquero, Bermúdez de Castro, López, Valle
p('3464',(505,549,-5)); p('3216',(516,587,-25)); p('',(539,614,-45)); p('407',(573,637,-70))
p(P,*[(450,y) for y in Y],(453,547,-5),(458,585,-15),(474,622,-30)); p(V,(500,653,-45),(531,676,-58),(569,691,-75))
p(P,*[(395,y) for y in Y],(395,550,-4),(401,589,-12),(413,628,-22),(431,663,-35),(462,694,-45)); p(V,(488,719,-55),(526,737,-67),(564,750,-80))
p(S,*[(715,y) for y in Y]); p(C,(718,552,5),(704,589,25)); p('',(680,618,45)); p(P,(646,637,70))
p(S,*[(769,y) for y in Y]); p(C,(771,550,5),(763,588,15),(742,623,30),(715,649,45)); p(V,(685,674,58),(647,687,75))
p(S,*[(823,y) for y in Y[:4]]); p('',(823,449)); p(I,(824,484)); p('',(823,549,4),(817,589,12),(807,628,22),(787,663,35)); p(T,(762,694,45),(727,715,57)); p(V,(690,730,67),(652,743,80))
d={z:i for i,z in enumerate(Z) if z.isdigit()}; k=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode()
for g in (P,S,V,C,T,I):
    L=sorted((r for r in F if r['pt']==g and r['co'] not in d),key=lambda r:('ortavoz' not in r['su'].get('l',[['']])[0][0],k(r['ap']))); J=[i for i,z in enumerate(Z) if z==g]; assert len(L)==len(J),(g,len(L),len(J))
    for r,i in zip(L,J): d[r['co']]=i
E['aragon']={'v':[374,128,468,640],'s':[27,27,6],'t':[610,400,48,17],'a':A,'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
