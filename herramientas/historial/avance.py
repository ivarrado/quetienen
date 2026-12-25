import json,re,html,collections,sys
R='/home/claude/quetienen/data/'; H=json.load(open(R+'historial.json')); SE={x.split('|')[2] for x in json.load(open('/home/claude/sen/activos.json'))}
K={'and':'andalucia','can':'canarias','cat':'cataluna','con':'congreso'}; SE={K[x.split('/')[0]]+'/'+x.split('/')[1] for x in SE}
CA=json.load(open('/home/claude/can/x/docs.json')); REV=set(json.load(open('/home/claude/revisados.json')))
LOC=re.compile(r'\b(alcalde|alcaldesa|batlle|batllessa|concejal|concejala|edil|teniente? de alcalde|regidora?|alcaldessa|tinenta? d.alcaldia|portavoz municipal|diputad[oa] provincial|vicepresident[ae] de la diputaci|president[ae] de la diputaci|consejer[oa] (insular|del cabildo)|cabildo|ayuntamiento|diputaci[oó]n (provincial|de))\b',re.I)
AUT=re.compile(r'(parlamento de (andaluc|galicia|catalu|canarias|navarra|cantabria|la rioja|las islas|extremadura)|parlament de|cortes de (arag|castilla|valenc)|corts|asamblea (de madrid|de extrem|regional)|junta general del principado|parlamento vasco|parlamento europeo|eurodiputad|diputad[oa] auton)',re.I)
out={}
for i,f in(('congreso','congreso-15'),('andalucia','andalucia-13'),('cataluna','cataluna-15'),('canarias','canarias-11')):
    for r in json.load(open(R+f+'.json')):
        if not (r.get('xvi') if i=='congreso' else r.get('fin')): continue
        q=f"{i}/{r['id']}"; b=' . '.join(r.get('bio') or []) 
        if i=='cataluna':
            t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','\n',open(f"/home/claude/cat/w/{r['co']}_f.html",encoding='utf8').read()))); b=' . '.join(m[0] for m in re.finditer(r'(?:[^.]|\.(?=\S))*\b(regidora?|alcaldessa|alcalde|batllessa|tinenta? d.alcaldia|vicepresidenta? segona de la Diputació|Diputat i portaveu a la Diputació|diputada de salut)\b(?:[^.]|\.(?=\S))*\.',t,re.I))
        D={d['o'] for d in H.get(q,{}).get('docs',[])}; fal=[]
        if LOC.search(b) and not any(re.search('Ayuntamiento|Diputaci|Cabildo|Consejo Comarcal',o) for o in D): fal.append('local')
        if q in SE and not any('Senado' in o for o in D): fal.append('senado')
        m=[x[0] for x in AUT.findall(b)]
        if m and i=='congreso' and not any(re.search('Andaluc|Catalu|Galicia|Canarias|Xunta|Parlamento|Cortes|Asamblea',o) for o in D): fal.append('autonómico')
        if i=='canarias' and str(r['co']) in CA and not any('Parlamento de Canarias' in o for o in D): fal.append('canarias ant.')
        out[q]=[x for x in fal if q+'|'+x not in REV]
if __name__=='__main__':
    C=collections.Counter(); P=collections.Counter()
    for q,f in out.items(): C[q.split('/')[0],bool(f)]+=1; [P.update([x]) for x in f]
    print({k:(C[k,False],C[k,True]) for k in('congreso','andalucia','cataluna','canarias')},'hechos',sum(not f for f in out.values()),'faltan',sum(bool(f) for f in out.values()),dict(P)); 
    if len(sys.argv)>1: print([(q,f) for q,f in out.items() if f and q.startswith(sys.argv[1])])
