# Las cifras de cada persona (rankings, comparativas, buscador) salen siempre de su declaración más reciente, aunque la presentara en otra institución (salvo las que no preguntan por los préstamos, marcadas con nd).
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); H=json.load(open(f'{R}/historial.json')); N=('dep','inv','deu','inm','viv','veh','irpf')
for i,a in(('congreso','congreso-15'),('andalucia','andalucia-13'),('cataluna','cataluna-15'),('canarias','canarias-11'),('larioja','larioja-11')):
    J=json.load(open(f'{R}/{a}.json')); L=[]
    for r in J:
        r.pop('mr',None); T=[d for d in r['docs'] if d.get('m')]
        if not T: continue
        O=sorted((d for d in H.get(f"{i}/{r['id']}",{}).get('docs',[]) if d.get('m') and not d.get('nd') and d['f']>T[-1]['f']),key=lambda d:d['f'])
        if not O: r['m'].update({k:T[-1]['m'].get(k) for k in N}); continue
        d=O[-1]; m={k:d['m'].get(k) for k in N}; I=d['s'].get('inm') or []; cu=lambda L:sum(sum(x['t'].values()) for x in L); k='cat' if all(x.get('vr') for x in I) else 'cae'
        soc=[x for x in I if x.get('s')=='s' and m['inv']]; pro=[x for x in I if x not in soc]; val=[x['va'] for x in pro if x.get('va') is not None]
        if m['irpf'] is None: m['irpf']=r['m'].get('irpf') # si el otro formulario no lo pregunta, vale el último conocido
        if I: m[k]=round(sum(val),2) if val or k=='cae' else None
        if soc: m['cas']=round(sum(x.get('va') or 0 for x in soc)); m['can']=cu(soc)
        sv=cu([x for x in I if x.get('va') is None])
        if sv: m['caf']=sv
        if d['m'].get('vh'): m['vh']=d['m']['vh']
        L.append((r['n'],r['m'],m,d['o'],d['f'])); r['m']=m; r['mr']={'f':d['f'],'o':d['o']}
    json.dump(J,open(f'{R}/{a}.json','w'),ensure_ascii=False,separators=(',',':')); print(a,len(L),'con una más reciente en otra institución'); [print('  ',*x,sep='\n     ') for x in L]
