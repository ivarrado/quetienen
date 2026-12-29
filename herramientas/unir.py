# Quien repite en el Congreso tiene una sola ficha, la de la legislatura nueva: la antigua (campo «xvi» = id de la nueva) solo lleva a ella. Aquí se le pasan solo las fechas del escaño anterior («ra»).
import json,os,re,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); f=lambda n:f'{R}/data/congreso-{n}.json'
nz=lambda s:re.sub(r'\s+',' ',re.sub('[^a-z ]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())).strip()
IGUAL=eval(re.search(r"^IGUAL=(\{[^}]*\})",open(R+'/herramientas/historial.py',encoding='utf8').read(),re.M)[1]); q=lambda r:IGUAL.get(nz(r['n']),nz(r['n']))
A,B=json.load(open(f(15),encoding='utf8')),json.load(open(f(16),encoding='utf8')); N={q(r):r for r in B}; n=0
for r in A:
    v=N.get(q(r)); r.pop('xvi',None)
    if v: n+=1; r['xvi']=v['id']; v['ra']=[r.get('a'),r.get('b')]
for k,L in ((15,A),(16,B)): json.dump(L,open(f(k),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(n,'repiten en el Congreso y tienen una sola ficha')
