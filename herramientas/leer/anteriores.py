"""Declaraciones del Congreso de legislaturas anteriores (X a XIV) de quien sigue en activo. uso: QT=/carpeta python3 anteriores.py
Antes: cells.py, ocr.py y fechas.py con los PDF en raw/pdf (lista en ../historial/por-leer.json). Deja historial/congreso-leidas.json (documento -> datos)"""
import os,sys,re,json,collections,copy
QT=os.environ['QT']; AQUI=os.path.dirname(os.path.abspath(__file__)); W=QT+'/work/'; HI=AQUI+'/../historial/'
L=json.load(open(HI+'congreso.json')); PL=set(json.load(open(HI+'por-leer.json')))
open(QT+'/raw/index.json','w').write('[]'); open(QT+'/raw/diputados.json','w').write('[]')
B=open(AQUI+'/build.py').read().replace("id2='_'.join(base.split('_')[:2])","id2=base").replace("/manual.py'","/manual-anteriores.py'")
g={'__file__':AQUI+'/build.py','__name__':'build'}; exec(compile(B,'build','exec'),g)
E=open(AQUI+'/export.py').read().replace("/manual.py'","/manual-anteriores.py'"); E=E[:E.index("out=[]; slugs=set()")]
E=re.sub(r"from merge import \*\nfrom build import safe as SAFE","",E).replace("import sueldos","")
M=open(AQUI+'/merge.py').read(); M=M[M.index("RX=re.compile"):M.index("if __name__")]
x={'__file__':AQUI+'/export.py','__name__':'export','SAFE':g['safe'],'copy':copy}; exec('import re,json,copy,collections\n'+M,x); exec(compile(E,'export','exec'),x)
S2=x['S2']; OUT={}; OBS=[]; T=g['T']; n=collections.Counter(); AV=[]
for q,legs in L.items():
    for leg,U in legs.items():
        st=None
        for u in U:
            if u not in PL: continue
            b=u.split('/')[-1][:-4]; ty=int(b.split('_')[1]); da=b[-8:]; da=f'{da[:4]}-{da[4:6]}-{da[6:]}'
            if b in g['ONE']: OUT[u]={'r':1}; n['1 página']+=1; continue
            if not g['FI'].get(b): n['sin leer']+=1; AV.append(('sin leer',q,b)); continue
            d=g['parse_doc'](b,da)
            for kk,D in(('inm',g['INM']),):
                if b in D: d['inm']=D[b]
            if b in g['MANUAL']: d.update(g['MANUAL'][b])
            if b in g['EX']:
                for kk,vv in g['EX'][b].items(): d[kk]=d[kk]+copy.deepcopy(vv)
                d['fuera']=1
            d['civ']=g['CIV'](T.get(b+'__1__civil.png','')); d['reg']=g['REG'](T.get(b+'__1__regimen.png',''))
            if b in g['THREE']: d['falta']=True
            d=x['clean'](d); so=x['doc_out'](d); rem=set(d['rem']); e={'t':min(ty,2)}
            subst=bool(re.search(r'sustituye a l|reemplaza a',d['obs'],re.I))
            full=st is None or subst or (ty==2 and not d['remg']) or (ty==1 and so['dep'] and d['irpf'] is not None and not d['remg']); new={}; her=[]; bl=[]
            for k in S2:
                v=so[k]; has=(v is not None) if k in('dep','irpf') else bool(v)
                if st is None: new[k]=v; continue
                miss=d.get('falta') and k in('inm','dep','pre')
                if has:
                    if (b,k) in g['ADD'] and k!='dep': v=st[k]+[y for y in v if y not in st[k]]
                    new[k]=v
                else:
                    old=st[k]; oh=(old is not None) if k in('dep','irpf') else bool(old)
                    if not full or miss or k in rem: new[k]=old; (her.append(k) if oh else None)
                    else:
                        new[k]=v
                        if oh: bl.append(k)
            if st is None and d['remg']: AV.append(('la primera remite',q,b,d['obs'][:90]))
            st=new; e['ren']=so['ren']
            if d.get('obl') or b in g['OBL']: e['obl']=g['OBL'].get(b)
            if d.get('fuera'): e['fu']=1
            for k in('civ','reg'):
                if d.get(k): e[k]=d[k]
            if so.get('part'): st['part']=so['part']
            e['s']={k:copy.deepcopy(st[k]) for k in S2}; e['m']=x['metr'](st)
            if st.get('part'): e['s']['part']=st['part']
            if b in g['OBSM'] and g['OBSM'][b]: e['ob']=g['OBSM'][b]
            if len(re.sub(r'\W','',d['obs'] or ''))>8: OBS.append((b,q.split('/')[1],d['obs'])); e['obs']=1
            if d.get('od'): OBS.append((b,q.split('/')[1],'DEUDA: '+d['od']))
            if her: e['h']=her
            if bl: e['bl']=bl
            if d.get('falta'): e['falta']=1
            if not full: e['par']=1
            OUT[u]=e; n['leídas']+=1
LU={'Asturlas':('Asturias',None),'Ripoll':('Girona','Ripoll'),'Viveiro':('Lugo','Viveiro'),'Madrd':('Madrid',None),'Motilla del Palancar':('Cuenca','Motilla del Palancar'),'Motilla del P.':('Cuenca','Motilla del Palancar'),"Lal Vall D'Uixó":('Castellón',"La Vall d'Uixó"),"La Vall D'Uixó":('Castellón',"La Vall d'Uixó"),"La Vall D'Uixo":('Castellón',"La Vall d'Uixó"),
'Valtadolid':('Valladolid',None),'Gunuuda':('Granada',None),'Puerto de Santa Maria':('Cádiz','El Puerto de Santa María'),'Diabougou-Senagal':('Extranjero','Senegal'),'Diabougou-Senegal':('Extranjero','Senegal'),'Joal':('Extranjero','Senegal'),'Isla Cristina':('Huelva','Isla Cristina'),'Bellpuig':('Lleida','Bellpuig'),'Juin':('Granada','Jun'),'Calpe':('Alicante','Calpe'),
'Lucena del Cid':('Castellón','Lucena del Cid'),'Gerona':('Girona',None),'Lérida':('Lleida',None),'Quart':('Valencia','Quart de Poblet'),'Villareal':('Castellón','Vila-real'),'Villarreal':('Castellón','Vila-real'),'Padron':('A Coruña','Padrón'),'Abenojar':('Ciudad Real','Abenójar')}
VE=[(r'(?i)audi (as|46)\b','Audi A6'),(r'(?i)audi (44|4)\b','Audi A4'),(r'(?i)qashqa!','Qashqai'),(r'(?i)td!|ts!|cd\]',lambda m:{'td!':'TDI','ts!':'TSI','cd]':'CDI'}[m[0].lower()]),(r'^W Golf','VW Golf'),(r'Zá4','Z4'),(r'1x35','ix35'),(r'(?i)volvo x90','Volvo XC90'),(r'XC860','XC60'),(r'(?i)citro[eéó]n','Citroën'),(r'Cllo','Clio'),(r'\bSl\b','SL'),(r'(?i)^veh[ií]culo:? (modelo |marca |de km o marca )?(?=\S)',''),(r'(?i)^(marca|modelo) ',''),(r'(?i)jaguar f ?page','Jaguar F-Pace'),(r'VT125c','VT 125 C'),(r'125€','125 C')]
for e in OUT.values():
    if 's' not in e: continue
    for y in e['s']['inm']:
        if y.get('l') in LU: q,w=LU[y['l']]; y['p']=q; y.pop('l'); y.update({'l':w} if w else {})
    e['s']['veh']=[y for y in e['s']['veh'] if not re.search(r'no existen|se remite|^50% veh',y['d'],re.I)]
    for y in e['s']['veh']:
        for r1,r3 in VE: y['d']=re.sub(r1,r3,y['d'])
        y['d']=y['d'][:1].upper()+y['d'][1:]
    for k in('pre','val','otros'):
        for y in e['s'][k]: y['d']=re.sub(r'\s*\b\d{9,}\b','',y['d'])
    e['m']=x['metr'](e['s'])
json.dump(OUT,open(HI+'congreso-leidas.json','w'),ensure_ascii=False,separators=(',',':')); json.dump(g['DUD'],open(W+'dudosas.json','w'),ensure_ascii=False); json.dump(OBS,open(W+'obs.json','w'),ensure_ascii=False,indent=0)
print(dict(n),'cifras dudosas',len(g['DUD']),'observaciones',len(OBS)); [print(a) for a in AV]
