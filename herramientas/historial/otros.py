# Declaraciones en otras instituciones, leídas a mano -> otros.json. Los textos están en otros/*.txt:
#   =institución|nombre corto|dirección base     @institución de la web/id de la persona     #fecha|0 inicial, 1 cambio, 2 final|documento («-» si lleva datos personales)|estado civil|régimen|irpf
#   «=» copia la declaración anterior (y «-PO» vacía después sus préstamos y sus otros bienes). «*» documento sin datos, con una nota. «+» solo da las sumas: inmuebles|otros bienes|deudas
#   R renta · I inmueble (tipo;provincia:lugar;año;%;cómo;derecho;nota;s sociedad, r rústica;valor) · C cuentas · A inversiones · O otros (~ seguro) · V vehículo (año;cuál;valor) · P préstamo (cuál;año;concedido;pendiente) · N aviso nuestro sobre ese documento · ! el formulario no dice cuánto debe · !! ni cuánto debe ni cuánto tiene en cuentas · !cuentas no pregunta por las cuentas · fecha~texto cuando el día no se sabe
import json,os,re,glob,copy,urllib.parse
A=os.path.dirname(os.path.abspath(__file__)); O={}; TI={'v':'vivienda','g':'garaje','t':'trastero','l':'local','r':'terreno','o':'otro'}; n=lambda s:float(s) if s.strip() else None
def med(s):
    q=lambda t=None:sum(v for x in s['inm'] for a,v in x['t'].items() if t in(None,a)); inv=[x['v'] for x in s['val']]+[x['v'] for x in s['otros'] if not x.get('n')]
    return {'dep':s['dep'] and s['dep']['v'],'inv':round(sum(inv),2) if inv else None,'deu':round(sum(x['p'] or 0 for x in s['pre']),2) or None,'inm':q(),'viv':q('vivienda'),'veh':len(s['veh']),'irpf':s['irpf']}
def doc(l,org):
    c=(l.split('|')+['']*6)[:6]; f,t,u,civ,reg,irpf=c
    f,_,ft=f.partition('~')
    return {'f':f,**({'ft':ft} if ft else {}),'t':int(t),'u':org[3] if u=='-' else u if u.startswith('http') else org[2].replace('{}',u.split('_')[0].lstrip('0'))+u+'.PDF' if '{}' in org[2] else org[2]+urllib.parse.quote(u),'oi':'local','o':org[0],'oc':org[1],'ren':[],**({'civ':civ} if civ else {}),**({'reg':reg} if reg else {}),'s':{'inm':[],'val':[],'otros':[],'veh':[],'pre':[],'dep':None,'irpf':n(irpf)}}
for F in sorted(glob.glob(A+'/otros/*.txt')):
    org=q=d=None
    for l in open(F,encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l.startswith('//'): continue
        try:
            if l[0]=='=' and len(l)>1: org=(l[1:].split('|')+['',''])[:4]; org[3]=org[3] or org[2]; continue
            if l[0]=='@': q=l[1:]; continue
            if l[0]=='#': ant=d; d=doc(l[1:],org); O.setdefault(q,[]).append(d); s=d['s']; continue
            if l[0]=='-' and len(l)<9:
                for z in l[1:]:
                    if z=='R': d['ren']=[]
                    else: s=d['s']; k={'I':'inm','A':'val','O':'otros','V':'veh','P':'pre','C':'dep'}[z]; s[k]=None if z=='C' else []
                continue
            if l=='=': d['ren'],d['s']=copy.deepcopy(ant['ren']),copy.deepcopy(ant['s']); continue
            k,r=l[0],l[2:]
            if k=='!': d['nd']=len(l) if l!='!cuentas' else 3
            elif k=='*': d['no']=r; del d['s']; d['ren']=[]
            elif k=='+': a,b,c=r.split('|'); d['sum']=[n(a),n(b),n(c)]; del d['s']
            elif k=='R': c,x=r.split(' ',1); e,v=x.rsplit('=',1); d['ren'].append({'k':{'s':'salario','d':'dividendos','i':'intereses','o':'otras'}[c],'d':e,'v':float(v)})
            elif k=='I':
                ty,lu,y,pc,h,de,no,so,vc=(r.split(';')+['']*9)[:9]; m=re.fullmatch(r'([a-z+]+)(?:\*(\d+))?',ty); p,_,loc=lu.partition(':')
                s['inm'].append({'t':{TI[z]:int(m[2] or 1) for z in m[1].split('+')},**({'p':p} if p else {}),**({'l':loc} if loc else {}),**({'y':int(y)} if y else {}),**({'pc':float(pc)} if pc else {}),**({'h':h} if h else {}),**({'d':de} if de else {}),**({'q':no} if no else {}),**({'s':so} if so else {}),**({'vc':float(vc)} if vc else {})})
            elif k=='C': e,v=r.rsplit('=',1); s['dep']={'d':e,'v':float(v)}
            elif k in'AO': e,v=r.rsplit('=',1); s['val' if k=='A' else 'otros'].append({'d':e.lstrip('~'),'v':float(v),**({'n':'seguro'} if e[0]=='~' else {})})
            elif k=='V': y,e,v=(r.split(';')+[''])[:3]; s['veh'].append({'d':e,**({'y':int(y)} if y else {}),**({'v':float(v)} if v else {})})
            elif k=='P': e,y,c,p=r.split(';'); s['pre'].append({'d':e,**({'y':int(y)} if y else {}),**({'c':float(c)} if c else {}),'p':n(p)})
            elif k=='N': d['nt']=r
            else: raise ValueError('?')
        except Exception as e: raise SystemExit(f'{F}: {l}: {e}')
for L in O.values():
    for d in L:
        if 's' in d: d['m']=med(d['s'])
json.dump(O,open(A+'/otros.json','w'),ensure_ascii=False,indent=0); print('otros',len(O),'personas',sum(map(len,O.values())),'documentos')
