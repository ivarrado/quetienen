# Sueldo de 2025 de los diputados que están en el Gobierno catalán: tabla retributiva oficial de la Generalitat (analisi.transparenciacatalunya.cat, conjunto 3b6m-hrxk; Decreto Ley 5/2025).
import json,os
F=os.path.dirname(os.path.abspath(__file__))+'/../../data/cataluna-15.json'; L=json.load(open(F)); P,C=144468.68,128127.14
for r in L:
    s=r.get('su')
    if s and s.get('o')=='gov': v=P if r['id']=='salvador-illa-roca' else C; s.update({'y':2025,'r':v,'i':0.0,'a':v,'c':'Presidente de la Generalitat' if v==P else 'Consejero o consejera de la Generalitat'})
json.dump(L,open(F,'w'),ensure_ascii=False,separators=(',',':'))
