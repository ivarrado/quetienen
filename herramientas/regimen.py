# ¿Está casado en gananciales, conquistas o consorcial aragonés, según lo último que ha declarado?
import re
GAN=re.compile(r'gananc|conquist|consorcial',re.I)
def regimen(docs,i):
    c=next((d['civ'] for d in reversed(docs[:i+1]) if d.get('civ')),''); g=next((d['reg'] for d in reversed(docs[:i+1]) if d.get('reg')),'')
    return bool(re.search('Casad',c) and GAN.search(g))
