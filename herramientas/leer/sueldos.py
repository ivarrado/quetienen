"""Lo que cobra cada diputado: cuantias oficiales aplicadas a los cargos de su ficha.
Actualizar CUANTIAS si cambia el año: congreso.es/cem/regecodip y 'Cuantias retributivas' de Hacienda (Gobierno)."""
import os,json,re,datetime as dt
QT=os.environ.get('QT',os.getcwd()); PAGAS=14  # supuesto: el Congreso no lo publica
BASE=3366.99; IND={'Madrid':1032.38}; IND0=2162.85
CU={'X':10963.85,'Y':3509.12,'Z':2925.03,'J':3197.41,'K':2497.05,'P':1712.5,'V':1252.04,'S':834.71,'T':1252.04,'A':834.71}
NOM={'X':'Presidencia del Congreso','Y':'Vicepresidencia del Congreso','Z':'Secretaría de la Mesa del Congreso','J':'Portavocía de su grupo','K':'Portavocía adjunta de su grupo','P':'Presidencia','V':'Vicepresidencia','S':'Secretaría','T':'Portavocía','A':'Portavocía adjunta'}
GOB={'P':('Presidencia del Gobierno',96921.84/12),'V':('Vicepresidencia del Gobierno',91097.04/12),'M':('Cargo de ministro en el Gobierno',85513.32/12)}
ENGOB={}  # 'Nombre Apellidos': 'P', 'V' o 'M'. Comprobar en lamoncloa.gob.es quien es diputado y miembro del Gobierno a la vez
iso=lambda s:'-'.join(reversed(s.split('/'))) if s else None
def clave(rol,org):
    if re.match('Comisi',org): return next((k for p,k in (('Presid','P'),('Vicepres','V'),('Secret','S'),('Portavoz adj','A'),('Portavoz','T')) if rol.startswith(p)),None)
    if re.match('Junta de Port',org): return 'J' if 'Titular' in rol else 'K' if 'adjunt' in rol else None
    if re.match('Mesa del C',org): return next((k for p,k in (('Presid','X'),('Vice','Y'),('Secret','Z')) if rol.startswith(p)),None)
corto=lambda o:o if len(o)<=95 else o[:92].rsplit(' ',1)[0]+'…'
CAR={x['c']:[(clave(r[0],r[1]),r[1],iso(r[2]),iso(r[3])) for r in x.get('cargos',[])] for x in json.load(open(QT+'/raw/index.json'))}
def sueldo(r):
    hoy=dt.date.today().isoformat(); fin=r.get('b') or hoy
    ref=(dt.date.fromisoformat(fin)-dt.timedelta(1)).isoformat() if r.get('b') else hoy
    L=[(k,o,a,b) for k,o,a,b in CAR.get(r['co'],[]) if k]; s={'f':ref,'i':IND.get(r['pr'],IND0)}
    act=[x for x in L if x[2]<=ref and (not x[3] or ref<x[3])]; mesa=any(x[0] in 'XYZ' for x in act)
    if r['n'] in ENGOB: g=GOB[ENGOB[r['n']]]; s['g']=[g[0],round(g[1],2)]
    else:
        s['b']=BASE; c=[]
        for grupo in ('XYZJK','PVSTA'):  # como mucho un complemento de la Camara y otro de comision
            z=[x for x in act if x[0] in grupo and not (mesa and re.search('Reglamento|gastos reservados|Nombramientos',x[1]))]
            if z: x=max(z,key=lambda x:CU[x[0]]); c.append([NOM[x[0]]+(f', {corto(x[1])}' if grupo=='PVSTA' else ''),CU[x[0]]])
        if c: s['c']=c
    s['t']=round(s.get('b',0)+sum(x[1] for x in s.get('c',[]))+s['i']+(s['g'][1] if 'g' in s else 0),2)
    s['a']=round((s['t']-(s['g'][1] if 'g' in s else 0))*PAGAS+(s['g'][1]*12 if 'g' in s else 0),2)
    h={}
    for k,o,a,b in L: h.setdefault(NOM[k]+(f', {corto(o)}' if k in 'PVSTA' else ''),[]).append([a,b or hoy])
    if h: s['h']=[[n,min(x[0] for x in v),max(x[1] for x in v)] for n,v in sorted(h.items(),key=lambda z:min(x[0] for x in z[1]))]
    return s
