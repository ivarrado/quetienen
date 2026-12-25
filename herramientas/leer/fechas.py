import os
QT=os.environ.get('QT',os.getcwd())  # carpeta de trabajo
AQUI=os.path.dirname(os.path.abspath(__file__))
import json,sys
sys.path.insert(0,AQUI); import ocr
from multiprocessing import Pool
W=QT+'/work/'
if __name__=='__main__':
    fs=[f for f in sorted(os.listdir(W+'crops')) if f.endswith('.fecha.png')]; A={}
    with Pool(2) as p:
        for r in p.imap_unordered(ocr.rec,[fs[i:i+120] for i in range(0,len(fs),120)]): A.update(r)
    json.dump(A,open(W+'fec.json','w'),ensure_ascii=False); print('fechas',len(A))
