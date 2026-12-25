# Valor aproximado de los inmuebles donde la institución no lo publica (Congreso): valor catastral medio de su provincia
# y tipo (Catastro, estadísticas 2026) por la parte que es suya. Escribe m.cae en data/congreso-15.json
import csv,json,os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); C={r['provincia']:r for r in csv.DictReader(open(R+'/herramientas/catastro-2026.csv'),delimiter=';')}
n=lambda x:float(x.replace('.','').replace(',','.')); ES=C['España']
pa=sum(float(r['rustica_parcelas'] or 0) for r in C.values()); va=sum(float(r['rustica_valor_miles'] or 0) for r in C.values())*1000
def valor(x):
    if x.get('s')=='s' or x.get('p') in('Extranjero',None): return None # de una sociedad, fuera de España o sin provincia
    q=(x.get('q') or '')+' '+(x.get('d') or ''); d=re.findall(r'valor catastral:? ?([\d.]+(?:,\d+)?)',q,re.I); f=(x.get('pc') if x.get('pc') is not None else 100)/100
    if d: return sum(map(n,d))*f # lo escribe él mismo
    c=C.get(x['p'],ES); v=0
    for t,k in x['t'].items():
        if t=='vivienda': v+=k*float(c['vivienda'])
        elif t in('garaje','trastero'): v+=k*float(c['garaje_trastero'])
        elif t=='local': v+=k*float(c['oficina' if re.search('oficina|despacho',q,re.I) else 'local'])
        elif t=='terreno' and 'vivienda' not in x['t']: v+=k*(float(c['suelo']) if x.get('s')!='r' and re.search(r'solar|urban',q,re.I) else float(c['rustica_valor_miles'])*1000/float(c['rustica_parcelas']) if c['rustica_parcelas'] else va/pa)
    return v*f if v else None
f=R+'/data/congreso-15.json'; J=json.load(open(f)); a=b=0
for r in J:
    L=[d for d in r['docs'] if d.get('s') and d['s'].get('inm') is not None]; I=L[-1]['s']['inm'] if L else []; V=[valor(x) for x in I]; r['m'].pop('cae',None); r['m'].pop('caf',None)
    if I: r['m']['cae']=round(sum(v for v in V if v)); k=sum(v is None for v in V); a+=len(V)-k; b+=k
    if I and k: r['m']['caf']=k # cuántos quedan sin contar
json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print('inmuebles contados',a,'sin contar',b)
S=sorted(J,key=lambda r:-(r['m'].get('cae') or 0)); print([(r['n'],r['m']['cae'],r['m']['inm']) for r in S[:8]])
