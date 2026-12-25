# Declaraciones en otras instituciones, leídas a mano -> otros.json. Los textos están en otros/*.txt y se leen con dsl.py, que explica cómo se escriben.
import json,os,glob
from dsl import lee
A=os.path.dirname(os.path.abspath(__file__)); O={}
for F in sorted(glob.glob(A+'/otros/*.txt')): lee(F,O)
json.dump(O,open(A+'/otros.json','w'),ensure_ascii=False,indent=0); print('otros',len(O),'personas',sum(map(len,O.values())),'documentos')
