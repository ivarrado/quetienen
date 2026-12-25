"""Lo que cobra cada diputado: cuantias oficiales de 2026 aplicadas a los cargos de su ficha oficial.
Fuentes: congreso.es/cem/regecodip (diputados), ficha de cada diputado (cargos y fechas) y Hacienda, 'Cuantias retributivas 2026' (Gobierno)."""
import datetime as dt
DISOL='2026-10-06'
PAGAS=14  # el Congreso no publica cuantas pagas son; es un supuesto
BASE=3366.99; IND={'Madrid':1032.38}; IND0=2162.85
CU={'X':3683.74+4000.26+3279.85,'Y':1449.9+1211.65+847.57,'Z':1132.08+981.04+811.91,'J':2087.08+1110.33,'K':1704.48+792.57,'P':1712.5,'V':1252.04,'S':834.71,'T':1252.04,'A':834.71}
CO='''Comisión de Transportes y Movilidad Sostenible|Comisión para la auditoría de la calidad democrática|Comisión de Transición Ecológica y Reto Demográfico|Comisión del Pacto de Toledo|Comisión Mixta de los Objetivos de Desarrollo Sostenible|Comisión de Sanidad|Comisión de Interior|Comisión de Cooperación Internacional para el Desarrollo|Comisión sobre Seguridad Vial|Comisión Mixta de las Adicciones|Comisión de Derechos Sociales y Consumo|Comisión de Investigación del apagón de 2025|Comisión de Investigación del apagón de 2025|Comisión de Investigación del apagón de 2025|Comisión de Defensa|Comisión de Investigación sobre Pegasus y Candiru|Comisión de Presupuestos|Comisión de Trabajo, Inclusión, Seguridad Social y Migraciones|Comisión de Asuntos Exteriores|Comisión de Investigación de la «Operación Cataluña»|Comisión Mixta de Seguridad Nacional|Comisión de Economía, Comercio y Transformación Digital|Comisión de Ciencia, Innovación y Universidades|Comisión Mixta con el Defensor del Pueblo|Comisión de Industria y Turismo|Comisión de Justicia|Comisión de Hacienda y Función Pública|Comisión del Pacto de Estado contra la Violencia de Género|Comisión Constitucional|Comisión para las Políticas Integrales de la Discapacidad|Comisión de Investigación de los atentados de Barcelona y Cambrils|Comisión Mixta con el Tribunal de Cuentas|Comisión de Educación, Formación Profesional y Deportes|Comisión de Igualdad|Comisión de Política Territorial|Comisión de Cultura|Comisión de Juventud e Infancia|Comisión de Investigación de los contratos de material sanitario|Comisión de Reglamento|Comisión de Agricultura, Pesca y Alimentación|Comisión del Estatuto de los Diputados|Comisión de Peticiones|Comisión del Estatuto|Comisión Mixta para la Unión Europea|Comisión de Investigación de la DANA|Comisión de Vivienda y Agenda Urbana|Comisión Mixta sobre Insularidad|Comisión de control de los gastos reservados|Comisión Consultiva de Nombramientos|Comisión Mixta de Control de RTVE'''.split('|')
assert len(CO)==50
NOM={'X':'Presidencia del Congreso','Y':'Vicepresidencia del Congreso','Z':'Secretaría de la Mesa del Congreso','J':'Portavocía de su grupo','K':'Portavocía adjunta de su grupo','P':'Presidencia','V':'Vicepresidencia','S':'Secretaría','T':'Portavocía','A':'Portavocía adjunta'}
GOB={'P':('Presidencia del Gobierno',96921.84/12),'V':('Vicepresidencia del Gobierno',91097.04/12),'M':('Cargo de ministro en el Gobierno',85513.32/12)}
# en el Gobierno el ultimo dia que tuvieron cargo de diputado (La Moncloa, Gobiernos de la XV Legislatura)
ENGOB={'Pedro Sánchez Pérez-Castejón':'P','Yolanda Díaz Pérez':'V','Teresa Ribera Rodríguez':'V','Félix Bolaños García':'M','Óscar Puente Santiago':'M','Luis Planas Puchades':'M','Isabel Rodríguez García':'M','Margarita Robles Fernández':'M','María Pilar Alegría Continente':'M','José Manuel Albares Bueno':'M','Diana Morant Ripoll':'M','Fernando Grande-Marlaska Gómez':'M'}
D0=dt.date(2023,8,1); dia=lambda s:(D0+dt.timedelta(int(s,36))).isoformat()
CAR={}
for x in open('/ruta/de/trabajo/raw/cargos15.txt').read().strip().split(';'):
    c,l=x.split(':'); L=[]
    for e in l.split(','):
        k,f=e.split('.'); a,_,b=f.partition('-'); L.append((k[0],int(k[1:]) if k[1:] else None,dia(a),dia(b) if b else None))
    CAR[int(c)]=L
def sueldo(r):
    fin=min(r.get('b') or DISOL,DISOL); ref=(dt.date.fromisoformat(fin)-dt.timedelta(1)).isoformat()
    L=[(k,o,a,min(b or fin,fin)) for k,o,a,b in CAR.get(r['co'],[]) if k!='U' and a<fin]
    s={'f':ref,'i':IND.get(r['pr'],IND0)}
    act=[x for x in L if x[2]<=ref<x[3]]; mesa=any(x[0] in 'XYZ' for x in act)
    if r['n'] in ENGOB: g=GOB[ENGOB[r['n']]]; s['g']=[g[0],round(g[1],2)]
    else:
        s['b']=BASE; c=[]
        for grupo in ('XYZJK','PVSTA'):
            z=[x for x in act if x[0] in grupo and not (mesa and x[1] in (38,47,48))]  # en esas comisiones estan por ser de la Mesa
            if z: x=max(z,key=lambda x:(CU[x[0]],-(x[1] or 0))); c.append([NOM[x[0]]+(f', {CO[x[1]]}' if x[1] is not None else ''),round(CU[x[0]],2)])
        if c: s['c']=c
    s['t']=round(s.get('b',0)+sum(x[1] for x in s.get('c',[]))+s['i']+(s['g'][1] if 'g' in s else 0),2)
    s['a']=round((s['t']-(s['g'][1] if 'g' in s else 0))*PAGAS+(s['g'][1]*12 if 'g' in s else 0),2)  # el Gobierno cobra en 12 mensualidades (Ley de Presupuestos)
    h={}
    for k,o,a,b in L: h.setdefault(NOM[k]+(f', {CO[o]}' if o is not None else ''),[]).append([a,b])
    if h: s['h']=[[n,min(x[0] for x in v),max(x[1] for x in v)] for n,v in sorted(h.items(),key=lambda z:min(x[0] for x in z[1]))]
    return s
