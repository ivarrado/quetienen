# Valor de cada inmueble, por la parte que es suya.
# Andalucía y Cataluña: el que declaran (x.vc). Congreso y Canarias: no se publica, así que se usa el que alguno escribe en la descripción
# y, si no, el valor catastral medio de su provincia y tipo (Catastro, estadísticas 2026).
# Escribe en cada inmueble x.va (su parte), x.vt (entero, si solo tiene una parte) y x.vr=1 (lo pone la declaración); y en r.m:
#   cat / cae = total a su nombre (declarado / aproximado) · cas, can = valor y número de los que son de una sociedad suya, que no se suman
#   porque ya cuentan en lo que valen sus participaciones · caf = cuántos quedan sin valor
import csv,json,os,re,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); C={r['provincia']:r for r in csv.DictReader(open(R+'/herramientas/catastro-2026.csv'),delimiter=';')}
n=lambda x:float(x.replace('.','').replace(',','.')); ES=C['España']
pa=sum(float(r['rustica_parcelas'] or 0) for r in C.values()); va=sum(float(r['rustica_valor_miles'] or 0) for r in C.values())*1000
ESCRITO=r'valor (?:catastral|mercado refer|declaración herederos)\s*[:.]*\s*(\d[\d.]*(?:,\d+)?)'
def entero(x):
    if x.get('vc'): return x['vc'],1
    q=(x.get('q') or '')+' '+(x.get('d') or ''); d=re.findall(ESCRITO,q,re.I)
    if d: return sum(map(n,d)),1
    if x.get('p')=='Extranjero' or 'No pone el valor' in q: return None,0
    c=C.get({'Santa Cruz de Tenerife':'S.C. Tenerife'}.get(x.get('p'),x.get('p')),ES); v=0
    for t,k in x['t'].items():
        if t=='vivienda': v+=k*float(c['vivienda'])
        elif t in('garaje','trastero'): v+=k*float(c['garaje_trastero'])
        elif t=='local': v+=k*float(c['oficina' if re.search('oficina|despacho',q,re.I) else 'local'])
        elif t=='terreno' and 'vivienda' not in x['t']: v+=k*(float(c['suelo']) if x.get('s')!='r' and re.search(r'solar|urban',q,re.I) else float(c['rustica_valor_miles'])*1000/float(c['rustica_parcelas']) if c['rustica_parcelas'] else va/pa)
    return v or None,0
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from regimen import regimen; from lista import DET,APROX
def parte(x,gan): # de lo ganancial, la mitad; lo heredado, lo donado y lo de una sociedad no se reparte
    if x.get('pc') is not None: return x['pc']/100
    return .5 if x.get('d')=='gananciales' or gan and x.get('s')!='s' and x.get('h') not in('herencia','donación') and (x.get('d') not in('nuda propiedad','usufructo') or x.get('h')=='compra') and not re.search('privativ',x.get('q') or '',re.I) else 1
VIEJAS=('congreso-15','andalucia-13','cataluna-15','canarias-11')
for a in(*DET,'historial'):
    f=R+f'/data/{a}.json'; J=json.load(open(f)); N=[0,0,0]; H=J if a=='historial' else None
    if H is not None: J=[{'n':v['n'],'docs':v['docs'],'m':{}} for v in H.values()]
    for r in J:
        for k in('cae','caf','cas','can'): r['m'].pop(k,None)
        for ix,d in enumerate(r['docs']):
            gan=regimen(r['docs'],ix) and not any(x.get('pc')==50 and x.get('h')!='herencia' for x in (d.get('s') or {}).get('inm') or []) # si en otros marca su 50 %, lo que no marca es solo suyo
            for x in (d.get('s') or {}).get('inm') or []:
                for k in('va','vt','vr'): x.pop(k,None)
                v,real=entero(x)
                if v is None: continue
                x['va']=round(v*parte(x,gan),2 if real else None)
                if parte(x,gan)<1: x['vt']=round(v,2 if real else None)
                if real: x['vr']=1
        if H is not None: continue
        L=[d for d in r['docs'] if d.get('s') and d['s'].get('inm') is not None]; I=L[-1]['s']['inm'] if L else []
        if not I: continue
        soc=[x for x in I if x.get('s')=='s' and r['m'].get('inv')]; pro=[x for x in I if x not in soc]; val=[x['va'] for x in pro if x.get('va') is not None]
        k='cae' if a.startswith(APROX) or a not in VIEJAS and any(x.get('va') is not None and not x.get('vr') for x in pro) else 'cat'; r['m'][k]=round(sum(val),2) if val or k=='cae' else None
        cu=lambda L: sum(sum(x['t'].values()) for x in L)
        if soc: r['m']['cas']=round(sum(x.get('va') or 0 for x in soc)); r['m']['can']=cu(soc)
        sv=cu([x for x in I if x.get('va') is None]); 
        if sv: r['m']['caf']=sv
        N[0]+=len(val); N[1]+=len(soc); N[2]+=len(pro)-len(val)
    json.dump(H or J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(a,'a su nombre',N[0],'de sociedades',N[1],'sin valor',N[2])
    if H is None: print('  ',[(r['n'],r['m'].get('cae') or r['m'].get('cat'),r['m'].get('cas'),r['m']['inm']) for r in sorted(J,key=lambda r:-((r['m'].get('cae') or r['m'].get('cat') or 0)+(r['m'].get('cas') or 0)))[:7]])
