# Revisión persona a persona de los 466 que están en activo, empezada de cero el 25-12-2026. Todo está en revision.json:
#   "institución/persona": {"mirado": [fuentes donde se han buscado sus cargos], "cargos": [[cargo, institución, años, qué pasa]], "nota": "..."}
#   qué pasa = "puesta" (hay al menos una declaración suya de esa institución en la web), "no publica: qué página se miró" o "" (pendiente).
# Una persona solo cuenta como revisada si se han mirado las CUATRO fuentes de FUENTES y ninguno de sus cargos está pendiente. «puesta» se comprueba contra los datos de la web.
import json,re,os,unicodedata,collections,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); D=R+'/data/'; AQ=R+'/herramientas/historial/'
FUENTES=['biografía oficial','electos locales y generales del Ministerio','BOE de altos cargos','búsqueda por su nombre']
nz=lambda s:re.sub(r'[^a-z]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip()
H=json.load(open(D+'historial.json')); REV=json.load(open(AQ+'revision.json'))
CH={'congreso':'congreso-15','andalucia':'andalucia-13','cataluna':'cataluna-15','canarias':'canarias-11'}
N={f"{i}/{r['id']}":r for i,f in CH.items() for r in json.load(open(D+f+'.json'))}
P=[q for q,r in N.items() if (r.get('xvi') if q[:8]=='congreso' else r.get('fin'))]
def falta(q):
    v=REV.get(q)
    if not v: return ['sin empezar']
    o=nz(' | '.join(d['o'] for d in H.get(q,{}).get('docs',[]))); m=['mirar '+f for f in FUENTES if f not in v.get('mirado',[])]
    for c in v.get('cargos',[]):
        if c[3]=='puesta':
            if nz(c[1]) not in o: m.append('no está en la web: '+c[1])
        elif not re.match(r'no publica: .{12,}',c[3]): m.append('pendiente: '+c[1]+' '+c[2])
    return m
if __name__=='__main__':
    F={q:falta(q) for q in P}; n=collections.Counter(q.split('/')[0] for q in P); h=collections.Counter(q.split('/')[0] for q in P if not F[q])
    print('revisados',sum(h.values()),'de',len(P),{k:f'{h[k]}/{n[k]}' for k in n}); print('empezados',sum(1 for q in P if REV.get(q) and F[q]))
    if len(sys.argv)>1:
        for q in P:
            if REV.get(q) and F[q]: print(' ',q,F[q])
