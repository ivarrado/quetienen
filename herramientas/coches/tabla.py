import re,html,json,collections
s=open('orden.xml',encoding='utf8').read(); O=[]
for t in re.findall(r'<table.*?</table>',s,re.S):
    m=re.search(r'Marca:\s*([^<]+)',t)
    if not m: continue
    b=html.unescape(m[1]).strip()
    for r in re.findall(r'<tr>(.*?)</tr>',t,re.S):
        d=[html.unescape(re.sub('<[^>]+>','',x)).replace('\xa0',' ').strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',r,re.S)]
        if len(d)==10 and re.match(r'[\d.]+$',d[9]): O.append([b,re.sub(r'\s+',' ',d[0]),int(d[1][:4]) if d[1][:4].isdigit() else None,int(d[2][:4]) if d[2][:4].isdigit() else None,d[5],d[8],int(d[9].replace('.',''))])
json.dump(O,open('tabla.json','w'),ensure_ascii=False)
B=collections.Counter(o[0] for o in O); print(len(O),len(B),[(k,v) for k,v in B.most_common(70)])
for b in('BMW','MERCEDES','MERCEDES-BENZ','AUDI','VOLKSWAGEN','LAND ROVER','TESLA','HARLEY-DAVIDSON','VOLVO','TOYOTA','PEUGEOT','JAGUAR'):
    L=[o for o in O if o[0].upper()==b]; print(b,len(L),[o[1][:34] for o in L[::max(1,len(L)//14)]][:15])
