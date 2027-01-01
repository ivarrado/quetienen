# lee los PDF del Senado (texto con coordenadas, sen_g.json) y escribe cada declaración con el formato de dsl.py
import json,re,sys,ast,collections,unicodedata,copy
H='/home/claude/quetienen/herramientas/'; sys.path[:0]=[H]; from amt import parse,NUM,norm
def trozo(f,quiero,env):
    src=open(H+f).read(); 
    for n in ast.parse(src).body:
        nm=[n.name] if isinstance(n,ast.FunctionDef) else [t.id for t in n.targets if isinstance(t,ast.Name)] if isinstance(n,ast.Assign) else []
        if any(x in quiero for x in nm): exec(compile(ast.Module([n],[]),f,'exec'),env)
G=globals(); trozo('build.py',{'na','low','clean_nums','tx','NIN','CAL','FAM','safe','N2','KW','clas','pct','como','derecho','year','lugar','prov','per','CIV','REG'},G)
PROV=json.load(open(H+'prov.json')); _cn=clean_nums
def clean_nums(s): return _cn(re.sub(r'\(?\b\d{1,2}\s*[-/.]\s*\d{1,2}\s*[-/.]\s*(?:19|20)?\d\d\b\)?',' ',s))
trozo('export.py',{'MUN','place','FAMW','desc','RENT','SEG','ONLYNUM','KEEP','det'},G); MUN.pop('laluered',None); MUN.update({'badalona':'Barcelona','la union':'Murcia','platja d aro':'Girona','arrecife':'Las Palmas','san bartolome':'Las Palmas','belmonte de miranda':'Asturias','benidorm':'Alicante','ciudad rodrigo':'Salamanca','esgos':'Ourense','el rompido':'Huelva','linares baeza':'Jaén','finestrat':'Alicante','hoyos del espino':'Ávila','nucia':'Alicante','lasarte':'Gipuzkoa','los villares':'Jaén','lepe':'Huelva','mengibar':'Jaén','mieres':'Asturias','tives':'Ourense','santona':'Cantabria','sotosalbos':'Segovia','tarancon':'Cuenca','villablanca':'Huelva','vitoria':'Álava'}); SAFE=safe
O=json.load(open('/home/claude/par/sen_g.json')); CV=json.load(open('/home/claude/par/sen_civ.json'))
S={'salario':[533,511,490,467],'dividendos':[446],'intereses':[413],'otras':[390,372,355,338,320,303,286,268]}
I2={'urbana':[677,649,621,591,563,535],'rustica':[507,478,450],'sociedad':[421,393,364,336]}
def celdas(k):
    L=O[k]; rol={}
    for p,x,y,s,w in L:
        if y==62 and 508<x<540 and s in '12345': rol[p]=int(s)
    C=collections.defaultdict(list); nuevo=k.startswith('15_4') and len(k.split('_')[2])==4
    o2,o3,o4=(-8,-3.5,-7.5) if nuevo else (0,0,0)
    def fila(tab,y,o,tol=7):
        F=[(n,i,v+o) for n,V in tab.items() for i,v in enumerate(V)]; F.sort(key=lambda f:-f[2])
        for j,(n,i,v) in enumerate(F):
            if y<=v+tol and (j+1==len(F) or y>F[j+1][2]+tol): return n,i
    for p,x,y,s,w in L:
        r=rol.get(p); s=s.strip()
        if r is None or y>705 and r!=1: continue
        if r==1:
            if y>=705:
                m=re.search(r'(\d\d/\d\d/\d{4}) \d\d:\d\d',s)
                if m: C['fecha'].append((0,0,m[1]))
                continue
            if 630<=y<=648: C['civil' if x<290 else 'regimen' if x<470 else 'z'].append((y,x,s)); continue
            if x>430 and 203<=y<=222 and re.search(r'\d',s): C['irpf'].append((y,x,s)); continue
            if 228<y<545 and x>=188:
                f=fila(S,y,-2 if nuevo else 0)
                if f and not re.fullmatch('[1-5]',s): C['%s.%d.%s'%(*f,'c' if x<430 else 'e')].append((y,x,s))
        elif r==2:
            if 290<y<690+o2+8 and not (s in '6789' and len(s)==1):
                X=[135,294,385,446]; c=sum(x+(-8 if nuevo else 0)>=v for v in X)
                f=fila(I2,y,o2)
                if c and f: C['%s.%d.%s'%(*f,('clase','sit','fecha','der')[c-1])].append((y,x,s))
            elif 190<y<262 and not (y<232 and x<60 and len(s)<3): C['depositos.0.'+('d' if x<380 else 'e')].append((y,x,s))
        elif r==3:
            if 522+o3-20<y<672 and x>=190: f=fila({'valores':[659,635,608,582,556,530]},y,o3,9); f and C['%s.%d.%s'%(*f,'d' if x<462 else 'e')].append((y,x,s))
            elif 388<y<=505 and x>=190: C['participadas.0.d'].append((y,x,s))
            elif 272<y<345 and not re.fullmatch('12|13',s): f=fila({'vehiculos':[333,319,306,293]},y,o3,5); f and C['%s.%d.%s'%(*f,'fecha' if x<176 else 'd')].append((y,x,s))
            elif 168<y<249: f=fila({'otros':[241,223,205,186]},y,o3,6); f and C['%s.%d.%s'%(*f,'d' if x<462 else 'e')].append((y,x,s))
        elif r==4:
            xx=x-(8 if nuevo else 0)
            if 595<y<678 and not re.fullmatch('14',s): f=fila({'prestamos':[669,653,637,622,606]},y,o4,6); f and C['%s.%d.%s'%(*f,'d' if xx<362 else 'fecha' if xx<420 else 'conc' if xx<474 else 'pend')].append((y,x,s))
            elif 425<y<=590: C['otrasdeudas'].append((y,x,s))
            elif 92<y<398: C['obs1'].append((y,x,s))
        elif r==5 and 270<y<705: C['obs2'].append((y,x,s))
    R={}
    for c,l in C.items():
        # junta los trozos de la misma línea
        F=collections.OrderedDict()
        for y,x,s in sorted(l,key=lambda t:(-t[0],t[1])):
            q=next((z for z in F if abs(z-y)<=2),y); F.setdefault(q,[]).append((x,s))
        R[c]='\n'.join(' '.join(s for x,s in sorted(v)) for v in F.values())
    return R
NADA=re.compile(r'nada que (declarar|rese)|no (aplica|procede|consta|existen?|hay|tiene|posee)|^ning[uú]n|^-+$|^x+$',re.I)
def lee(k):
    C=celdas(k); g=lambda c:'' if NADA.search(C.get(c,'')) and len(C[c])<45 else C.get(c,''); v=lambda c:clean_nums(g(c)); AV=[]; o=[]
    irpf=clean_nums(C.get('irpf','')); irpf=irpf[0] if irpf else None
    civ=CIV(C.get('civil','')) or ''; 
    if civ.endswith('o') and re.search('ada|era|uda',low(C.get('civil',''))): civ=civ[:-1]+'a'
    f='-'.join(reversed(C['fecha'].split('\n')[0].split('/'))) if C.get('fecha') else None
    R=[]
    for sec,n,c in(('salario',4,'s'),('dividendos',1,'d'),('intereses',1,'i'),('otras',8,'o')):
        for i in range(n):
            t,am=g(f'{sec}.{i}.c'),v(f'{sec}.{i}.e')
            if NIN.match(tx(t)) and not am or not tx(t) and not am or not any(am): 
                if tx(t) and not NIN.match(tx(t)): AV.append('renta sin importe: '+tx(t)[:80])
                continue
            if len(am)>1: AV.append(f'renta con {len(am)} importes: '+g(f'{sec}.{i}.e').replace('\n','/'))
            R.append([c,desc(safe(t.replace('\n',' ')),'rentas') or {'s':'Retribuciones','d':'Dividendos','i':'Intereses','o':'Otras rentas'}[c],round(sum(am),2)])
            if per(g(f'{sec}.{i}.e'),t): AV.append('¿mensual? '+tx(t)[:50])
    for c,t,x in R: o.append(f'R {c} {t.replace("=",":")}={x:g}' if x==int(x) else f'R {c} {t.replace("=",":")}={x:.2f}')
    TI={'vivienda':'v','garaje':'g','trastero':'t','local':'l','terreno':'r','otro':'o'}
    for sec,n in(('urbana',6),('rustica',3),('sociedad',4)):
        for i in range(n):
            c,s,fe,r=(g(f'{sec}.{i}.{q}') for q in('clase','sit','fecha','der'))
            if len(re.sub(r'[^A-Za-zÁÉÍÓÚÑáéíóúñ]','',c+s))<3 or NIN.match(tx(c)): 
                if tx(fe+r+c+s) and not NIN.match(tx(c)): AV.append(f'inmueble suelto {sec}.{i}: '+tx(' | '.join((c,s,fe,r)))[:110])
                continue
            if not tx(c) or not tx(s+fe+r): AV.append(f'inmueble incompleto {sec}.{i}: '+tx(' | '.join((c,s,fe,r)).replace('\n','/'))[:130])
            t=clas(c,sec); x={'l':lugar(s.replace('\n',' ')),'p':prov(s) or prov(c),'_c':tx(c)}; p,l=place(x); pc=pct(r) or pct(c) or pct(s)
            if not pc and re.search(r'\bmitad\b|\b50\b',low(r+' '+c)): pc=50
            y=year(fe) or year(r); h=como(r) or como(c); d=derecho(r)
            if not p: AV.append('¿provincia?: '+tx(s))
            if 'otro' in t or sum(t.values())>3 or len(t)>2: AV.append('clase: '+tx(c).replace('\n','/')[:110]+f' -> {t}')
            if not d and not pc and r and not re.search('pleno|propiedad|privativ|compra|herenc|donac',low(r)): AV.append('derecho: '+tx(r)[:80])
            o.append('I '+';'.join(['+'.join(TI[a]+(f'*{b}' if b>1 else '') for a,b in t.items()),(p or '')+(':'+l if l else ':'),str(y or ''),f'{pc:g}' if pc else '',h or '',{'gananciales':'gananciales'}.get(d,d or ''),(det(x) or '').replace(';',','),{'u':'','r':'r','s':'s'}[sec[0]]]).rstrip(';'))
    dd,am=g('depositos.0.d'),v('depositos.0.e')
    if am:
        m=max(am,key=abs); rest=sum(am)-m; t=m if len(am)>2 and abs(m-rest)<=max(1,abs(m)*.002) else am[-1] if len(am)>1 and 'total' in low(g('depositos.0.e')+dd) and abs(am[-1]-sum(am[:-1]))<2 else sum(am)
        if len(am)>1: AV.append(f'cuentas: {am} -> {t:.2f} · '+tx(dd.replace("\n"," / "))[:150])
        o.append(f'C {(desc(safe(dd.replace(chr(10)," / ")),"dep") or "Cuentas bancarias").replace("=",":")}={t:.2f}')
    elif tx(dd) and not NIN.match(tx(dd)): AV.append('cuentas sin importe: '+tx(dd)[:90]+' | '+g('depositos.0.e'))
    for sec,n,z in(('valores',6,'A'),('otros',4,'O')):
        for i in range(n):
            t,am=g(f'{sec}.{i}.d'),v(f'{sec}.{i}.e')
            if NIN.match(tx(t)) and not am or len(re.sub(r'\W','',t))<2 and not am: continue
            if len(am)!=1: AV.append(f'{sec}.{i} importes {am}: '+tx(t.replace("\n"," "))[:90]+' | '+g(f'{sec}.{i}.e').replace('\n','/')[:60])
            e=desc(safe(t.replace('\n',' ')),'val' if z=='A' else 'otros') or 'Sin descripción'; seg=z=='O' and SEG.search(t)
            if z=='O' and re.search('seguro|vida',low(t)) and not seg: AV.append('¿seguro?: '+e[:90]+f' {am}')
            if z=='O' and RENT.search(t): AV.append('¿renta?: '+e[:90])
            o.append(f'{z} {"~" if seg else ""}{e.replace("=",":")}='+(f'{sum(am):.2f}' if am else ''))
    if tx(g('participadas.0.d')) and not NIN.match(tx(g('participadas.0.d'))): AV.append('participadas: '+tx(g('participadas.0.d'))[:220])
    for i in range(4):
        c=safe(g(f'vehiculos.{i}.d').replace('\n',' '))
        if len(re.sub(r'\W','',c))<2 or NIN.match(c):
            if g(f'vehiculos.{i}.fecha') and not NIN.match(c): AV.append('vehículo suelto '+g(f'vehiculos.{i}.fecha'))
            continue
        o.append(f'V {year(g(f"vehiculos.{i}.fecha")) or year(c) or ""};{desc(c,"veh").replace(";",",")}')
    for i in range(5):
        c=g(f'prestamos.{i}.d'); co,pe=v(f'prestamos.{i}.conc'),v(f'prestamos.{i}.pend')
        if NIN.match(tx(c)) and not co and not pe or len(re.sub(r'\W','',c))<3 and not co and not pe: continue
        if len(co)>1 or len(pe)!=1 or not tx(c): AV.append(f'préstamo {i}: {co} {pe} '+tx(c.replace("\n"," "))[:80]+' | '+g(f'prestamos.{i}.pend'))
        o.append(f'P {desc(safe(c.replace(chr(10)," ")),"pre").replace(";",",") or "Préstamo"};{year(g(f"prestamos.{i}.fecha")) or ""};{sum(co) if co else 0:.2f};{sum(pe):.2f}'.replace(';0.00;',';;') if pe else f'P {desc(safe(c.replace(chr(10)," ")),"pre").replace(";",",") or "Préstamo"};{year(g(f"prestamos.{i}.fecha")) or ""};{sum(co) if co else 0:.2f};'.replace(';0.00;',';;'))
    for z,n in(('otrasdeudas','otras deudas'),('obs1','obs'),('obs2','obs2')):
        t=tx(C.get(z,'').replace('\n',' '))
        if len(re.sub(r'\W','',t))>6 and not NIN.match(t) and not NADA.search(t[:30]): AV.append(f'{n}: {t[:420]}')
    reg=REG(C.get('regimen','')) or ''
    if k in CV: civ,reg=CV[k]
    return dict(f=f,civ=civ,reg=reg,rr=C.get('regimen',''),irpf=irpf,o=o,av=AV,roles=len(C))
if __name__=='__main__':
    D=json.load(open('/home/claude/par/sen_docs.json')); n=0; av=0; X={}
    for q,z in sorted(D.items(),key=lambda t:(not t[1]['sin'],t[0])):
        for f,k,ti in z['d']:
            if k in z['ya'] or k not in O: continue
            r=lee(k); r['t']=0 if 'tomar' in ti else 2 if 'cesar' in ti else 1; r['k']=k; r['ti']=ti; X.setdefault(q,[]).append(r); n+=1; av+=len(r['av'])
    json.dump(X,open('/home/claude/par/sen_x.json','w'),ensure_ascii=False); print(len(X),'personas',n,'docs',av,'avisos', 'sin fecha',sum(1 for L in X.values() for r in L if not r['f']),'sin irpf',sum(1 for L in X.values() for r in L if r['irpf'] is None),'sin civil',sum(1 for L in X.values() for r in L if not r['civ']))
