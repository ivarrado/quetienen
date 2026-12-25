# Cuentas, fondos, préstamos y vehículos compartidos: deja en cada importe solo la parte que es suya.
# Guarda el importe entero en x.e (y en x.ec el concedido de los préstamos) y el porcentaje en x.k. x.ns=1: no separa lo compartido y cuenta todo.
# No toca: porcentajes de una sociedad (el valor ya es el de sus participaciones) ni los importes que ya son solo su parte.
# Se puede repetir: parte siempre del importe entero.
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from regimen import regimen; from lista import DET,APROX
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
# cuentas del Congreso con varias líneas, leídas en el PDF: (nombre, fecha) -> su parte. None = el documento no las separa
CTA={('Tomás Cabezón','2023'):27103/2+71035+23500,('Juan Carlos Jerez','2023'):12496.76/2+8778.58,('Juan Carlos Jerez','2026'):56416.68/2,('Maribel García López','2023'):10631.78+1750.23/2,
('Trinidad Carmen Argota','2023'):11752.31+5153.92+11768.43/2+36.80,('Begoña García Bernal','2023'):20456.90+411.81+60.62/2,('Begoña García Bernal','2024'):21156.90+632.56+88.50/2,
('Marta Madrenas','2023'):2307.15/2+16017.81+2420.22+4460.29/2,('Marta Madrenas','2026'):1277.26/2+18000.03+485.04+694.62/3,('Iñaki Ruiz de Pinedo','2023'):(24000+7000+74558+23000)/2+27300,
('Zaida Cantera','2023'):14705/2+2048/2+200+50,('Zaida Cantera','2025'):21705.4/2+3240.26/2+1200+120.93/2,('Candela López Tagliafico','2024'):60000+500,('Vicente Montávez','2024'):71803.09/2+956.03,('Viviane Ogou','2025'):91.66*.05+176.32+879.23,
('José Ramón Gómez Besteiro',''):None,('Juan Antonio Rojas Manrique',''):None,('Alberto Ibáñez Mezquita',''):None,('Pepe Mercadal','2023'):None,('Iñaki Ruiz de Pinedo','2025'):None,('Alfonso Carlos Macías',''):None,('Yolanda Díaz Pérez','2026'):None,('Carmelo Barrio',''):None}
YA=[('Enrique Fernando Santiago','dep'),('Caridad Rives','dep'),('Caridad Rives','val'),('Milagros Marcos','dep'),('Milagros Marcos','val'),('Santiago Abascal','pre')] # ya ponen solo su parte
BIEN={('María Luisa Del Moral',r'al 50%'),('Jorge Ángel Paradela',r'^Fondo de inversión'),('Olga Manzano',r'^Banco Santander'),('Javier José Folch',r'^FL\. FUTURO'),('Conchi Jiménez',r'^Modul camping')} # fondos y bienes que comparte
def pct(t):
    m=re.search(r"(\d+(?:[.,']\d+)?) ?%",t); return float(re.sub("[,']",'.',m[1])) if m else 50.0 if re.search(r'gananc',t,re.I) and not re.search(r'no gananc',t,re.I) else None
# casado en gananciales (o conquistas, o consorcial aragonés): lo que no es herencia, donación, plan de pensiones ni «100 %» se presume de los dos (art. 1361 del Código Civil) y cuenta la mitad
SUYO=re.compile(r'pensi[oó]n|jubilaci|\bPPA\b|\bPIAS\b|EPSV|mutualidad|previsi[oó]n|seguro|herenc|heredad|donaci|privativ|no gananc|100 ?%|suya|propi[oa]s?\b|gil pelegr',re.I)
VIEJAS=('congreso-15','andalucia-13','cataluna-15','canarias-11','historial') # en las demás, «(50 %)» al final de la descripción es siempre la parte que es suya
r2=lambda v:round(v+1e-9,2); tot={}
for a in(*DET,'historial'):
    f=R+f'/data/{a}.json'; J=json.load(open(f)); N=[0,0,0,0]; H=J if a=='historial' else None
    if H is not None: J=[{'n':v['n'],'docs':v['docs'],'m':{}} for v in H.values()]
    for r in J:
        con=[d for d in r['docs'] if d.get('s')]
        for ix,d in enumerate(con):
            gan=regimen(con,ix); s=d['s']; ds=(s.get('dep') or {}).get('d') or ''
            # si en el mismo apartado marca con % lo compartido, lo que no marca es solo suyo
            gd=gan and not re.search(r'\d ?%',ds) and not any(re.search('(al |^|\\()50 ?%',x.get('d') or '') and not re.search(r's\.? ?l|sociedad|particip',x.get('d') or '',re.I) for x in (s.get('val') or [])+(s.get('otros') or []))
            gp=gan and not any(re.search(r'\d ?%',x.get('d') or '') for x in s.get('pre') or [])
            D={'dep':0,'inv':0,'deu':0}; ya=lambda k:any(r['n'].startswith(n) and q==k for n,q in YA)
            def pon(x,c,parte,k,m): # c: campo; parte: importe suyo
                act=x[c]; 
                if parte is None: x.pop('e',None); x.pop('k',None); return
                x['e']=ent(x,c); x[c]=r2(parte)
                x.pop('g',None)
                if k=='g': x['g']=1; k=50.0
                if k: x['k']=k
                if m: D[m]+=x[c]-act
            ent=lambda x,c: x['e'] if 'e' in x else x[c]
            x=s.get('dep')
            if x and x.get('v') is not None and not ya('dep'):
                x.pop('ns',None); t=x.get('d') or ''; z=[v for (n,y),v in CTA.items() if r['n'].startswith(n) and d['f'].startswith(y)] if a.startswith('congreso') and not d.get('oi') else []
                if z and z[0] is None: x['ns']=1; N[3]+=1
                elif z: pon(x,'v',z[0],None,'dep'); N[0]+=1
                else:
                    q=(x.get('k') if not x.get('g') else None) or pct(t)
                    if q is None and gd and not SUYO.search(t) and 'total' not in t.lower().replace('saldo total',''): pon(x,'v',ent(x,'v')/2,'g','dep'); N[0]+=1
                    elif q and q<100 and 'total' not in t.lower().replace('saldo total',''): pon(x,'v',ent(x,'v')*q/100,q,'dep'); N[0]+=1; x['d']=t.replace(' (pone «50 %»)','')
            for x in s.get('pre') or []:
                q=pct(x.get('d') or ''); mk=q
                if q is None and gp and not SUYO.search(x.get('d') or ''): q,mk=50.0,'g'
                if q and q<100 and x.get('p') is not None and not ya('pre'):
                    if x.get('c') is not None: x['ec']=x.get('ec',x['c']); x['c']=r2(x['ec']*q/100)
                    pon(x,'p',ent(x,'p')*q/100,mk,'deu'); N[1]+=1
            for c in('val','otros'):
                for x in s.get(c) or []:
                    q=pct(x.get('d') or ''); t=x.get('d') or ''
                    if x.get('v') is None or x.get('n') or ya('val'): continue
                    if q and (any(r['n'].startswith(n) and re.search(e,t) for n,e in BIEN) or a not in VIEJAS and re.search(r'\(\d+(,\d+)? %\)$',t)): pon(x,'v',ent(x,'v')*q/100,q,'inv'); N[2]+=1
                    elif gd and q is None and not SUYO.search(t) and not re.search(r'\b(33|50|25|20) ?%.*(600|1\.437)|a tercero|le deben',t): pon(x,'v',ent(x,'v')/2,'g','inv'); N[2]+=1
            for x in s.get('veh') or []:
                q=re.search(r'(\d+) ?%',x.get('d') or '')
                if q and x.get('v') and int(q[1])<100: pon(x,'v',ent(x,'v')*int(q[1])/100,float(q[1]),None)
            for k,v in D.items():
                if abs(v)>.004:
                    d['m'][k]=r2(d['m'][k]+v)
                    if d is con[-1]: r['m'][k]=d['m'][k]
    json.dump(H or J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(a,'cuentas',N[0],'préstamos',N[1],'fondos y otros',N[2],'sin separar',N[3])
