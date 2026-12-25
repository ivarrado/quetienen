import asyncio,json,re
from playwright.async_api import async_playwright
J=json.load(open('andalucia-13.json')); E=json.load(open('escano.json'))
JS="""()=>{const o=[];const s=document.querySelector('svg').getBoundingClientRect();for(const e of document.querySelectorAll('path,rect,polygon')){const r=e.getBoundingClientRect();if(!r.width||r.width>60)continue;const c=getComputedStyle(e).fill;const m=e.getCTM();o.push([(r.x+r.width/2-s.x),(r.y+r.height/2-s.y),r.width,r.height,c,Math.atan2(m.b,m.a)*180/Math.PI,e.id])}return [s.width,s.height,o]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); m=await b.new_page(); A=None; D={}
        for r in J:
            t=open(f"esc/{r['co']}.svg",encoding='latin-1').read(); t=t[t.find('<svg'):]
            await m.set_content('<body style="margin:0"><style>svg{width:1000px!important;height:1500px!important}</style>'+t); W,H,o=await m.evaluate(JS)
            P=[(round(x[0],1),round(x[1],1)) for x in o]
            if A is None: A=P; print(W,H,len(o),o[:2],len(set(P)))
            assert P==A,r['n']
            k=[i for i,x in enumerate(o) if x[4] not in('none','rgba(0, 0, 0, 0)','rgb(0, 0, 0)')]; 
            if len(k)!=1: print(r['n'],k,{x[4] for x in o}); continue
            D[r['co']]=k[0]
        print(len(D),len(set(D.values()))); xs=[a for a,_ in A]; ys=[b for _,b in A]; print(min(xs),max(xs),min(ys),max(ys))
        json.dump({'a':A,'d':D,'e':E},open('plano.json','w')); print([(E[str(c)],D[c],A[D[c]]) for c in sorted(D,key=lambda c:E[str(c)])][:45]); await b.close()
asyncio.run(main())
