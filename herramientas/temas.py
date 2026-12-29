# Genera los colores de cada institución al final de css/app.css. Uso: python3 herramientas/temas.py
import math,re
def oklch(L,C,h):
    def lin(L,C):
        a,b=C*math.cos(math.radians(h)),C*math.sin(math.radians(h)); l,m,s=(L+.3963377774*a+.2158037573*b)**3,(L-.1055613458*a-.0638541728*b)**3,(L-.0894841775*a-1.291485548*b)**3
        return 4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s
    while C>0 and not all(-1e-4<=x<=1.0001 for x in lin(L,C)): C-=.004
    return '#'+''.join(f'{round(255*max(0,min(1,(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055) if x>0 else 0))):02x}' for x in lin(L,max(C,0)))
def lum(c): 
    v=[int(c[i:i+2],16)/255 for i in(1,3,5)]; v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def con(a,b): a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
def franja(*t): # (color, partes)
    s=sum(p for _,p in t); o=[]; x=0
    for c,p in t: o.append(f'{c} {x/s*100:.4g}% {(x+p)/s*100:.4g}%'); x+=p
    return f'linear-gradient({",".join(o)})'
ESP=franja(('#c60b1e',1),('#ffc400',2),('#c60b1e',1)); W='#ffffff'
# id: tono de los fondos, tono de la escala, marca clara, marca oscura, cabecera, texto de cabecera, franja, alto
T={
 'todo':(285,258,'#4b34d8','#a99bff','#2c1d96',W,'linear-gradient(90deg,#c60b1e 0 16.6%,#ffc400 16.6% 33.3%,#00723b 33.3% 50%,#ffffff 50% 66.6%,#64288c 66.6% 83.3%,#12336b 83.3%)',10),
 'comision':(265,265,'#003399','#94bfff','#003399',W,franja(('#ffcc00',1),('#003399',2)),10),
 'europa':(265,265,'#003399','#94bfff','#003399',W,franja(('#ffcc00',1),('#003399',2)),10),
 'congreso16':(262,258,'#123e8c','#8fb4ff','#12336b',W,ESP,12),
 'congreso':(255,250,'#3d5a80','#a8c4e8','#3b4f6b',W,ESP,12),
 'senado':(12,12,'#8c1d33','#f8a0b0','#6f1428',W,ESP,12),
 'casareal':(308,308,'#64288c','#d5abf5','#4b1d6d',W,franja(('#e0b43c',1),('#a87a12',1)),8),
 'andalucia':(152,152,'#00703a','#5fd696','#00723b',W,franja(('#00723b',1),(W,1),('#00723b',1)),24),
 'canarias':(232,240,'#0a5fb4','#8cc4ff','#0b57a4',W,'linear-gradient(90deg,#ffffff 0 33.3%,#0768a9 33.3% 66.6%,#ffcc00 66.6%)',14),
 'cataluna':(88,28,'#b0101a','#ffcf45','#ffd02e','#3a0a0c',franja(*[(c,1) for c in ['#ffd02e','#d4121c']*4]),32),
 'galicia':(222,226,'#00699e','#7fd0f7','#00699e',W,'linear-gradient(174deg,#ffffff 0 34%,#0099cc 35% 65%,#ffffff 66%)',26),
 'extremadura':(140,146,'#0b6b3c','#6fd69b','#14241b',W,franja(('#00a651',1),(W,1),('#000000',1)),21),
 'madrid':(24,24,'#b3131f','#ff9f9a','#b80f1f',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 40 24%27%3E%3Cpath fill=%27%23d5142a%27 d=%27M0 0h40v24H0z%27/%3E%3Cpolygon fill=%27%23fff%27 points=%2720.0,5.0 21.7,10.3 27.2,10.3 22.8,13.5 24.5,18.7 20.0,15.5 15.5,18.7 17.2,13.5 12.8,10.3 18.3,10.3%27/%3E%3C/svg%3E")',24),
 'navarra':(16,20,'#a5101f','#ffa39c','#7d0d18',W,franja(('#c8102e',5),('#f1c40f',1),('#c8102e',5)),18),
 'cyl':(352,352,'#a01450','#ff9dbd','#86103f',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23b0122e%27 d=%27M0 0h28v24H0z%27/%3E%3Cpath fill=%27%23fff%27 d=%27M28 0h28v24H28z%27/%3E%3Cpath fill=%27%23f2c230%27 d=%27M7 19V8h2v2h2V6h2v2h2V6h2v4h2V8h2v11h-5v-4h-4v4z%27/%3E%3Cpath fill=%27%236d2077%27 d=%27M35 18V8l4 4 3-6 3 6 4-4v10z%27/%3E%3C/svg%3E")',24),
 'clm':(20,20,'#8f1232','#ff9aa8','#7a0f2b',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23a3123a%27 d=%27M0 0h28v24H0z%27/%3E%3Cpath fill=%27%23fff%27 d=%27M28 0h28v24H28z%27/%3E%3Cpath fill=%27%23f2c230%27 d=%27M7 19V8h2v2h2V6h2v2h2V6h2v4h2V8h2v11h-5v-4h-4v4z%27/%3E%3C/svg%3E")',24),
 'baleares':(275,275,'#5b2a86','#cdb0ff','#4a2170',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23f2c230%27 d=%27M0 0h56v24H0z%27/%3E%3Cpath fill=%27%23c8102e%27 d=%27M0 2.7h56v2.6H0zM0 8h56v2.6H0zM0 13.3h56v2.6H0zM0 18.7h56v2.6H0z%27/%3E%3Cpath fill=%27%235b2a86%27 d=%27M0 0h24v24H0z%27/%3E%3Cpath fill=%27%23fff%27 d=%27M5 19v-8h2V6h2v2h2V5h2v3h2V6h2v5h2v8h-5v-4h-4v4z%27/%3E%3C/svg%3E")',24),
 'murcia':(4,4,'#a31226','#ff9d9a','#87091c',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23a01528%27 d=%27M0 0h56v24H0z%27/%3E%3Cg fill=%27%23f2c230%27%3E%3Cpath d=%27M4 10V6h2v1h1V5h2v2h1V6h2v4zM14 19v-4h2v1h1v-2h2v2h1v-1h2v4zM14 10V6h2v1h1V5h2v2h1V6h2v4zM4 19v-4h2v1h1v-2h2v2h1v-1h2v4z%27/%3E%3Cpath d=%27M32 5h4l2 3 2-3h4l2 3 2-3h4v3H32zM32 14h20v3H32z%27/%3E%3C/g%3E%3C/svg%3E")',24),
 'cantabria':(322,322,'#701d57','#ff9ad6','#5c1547',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23fff%27 d=%27M0 0h56v12H0z%27/%3E%3Cpath fill=%27%23d0132b%27 d=%27M0 12h56v12H0z%27/%3E%3Cpath fill=%27%23701d57%27 d=%27M16 3h24v18H16z%27/%3E%3Cpath fill=%27none%27 stroke=%27%23f2c230%27 stroke-width=%271.8%27 d=%27M20 8a5 4 0 0 0 8 3 5 4 0 0 0 8-3M20 17a5 4 0 0 1 8-3 5 4 0 0 1 8 3%27/%3E%3C/svg%3E")',24),
 'paisvasco':(150,150,'#0f6b3c','#7fe0a8','#0b5530',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23c8202f%27 d=%27M0 0h56v24H0z%27/%3E%3Cpath stroke=%27%23118a4a%27 stroke-width=%275%27 d=%27M0 0l56 24M56 0L0 24%27/%3E%3Cpath stroke=%27%23fff%27 stroke-width=%275%27 d=%27M28 0v24M0 12h56%27/%3E%3C/svg%3E")',24),
 'valencia':(26,26,'#9b2518','#ffa28f','#972417',W,franja(('#ffcc00',1),('#bb231b',1)),10),
 'asturias':(246,246,'#005897','#86ccff','#005898',W,franja(('#ffcc00',1),('#0072bc',3)),10),
 'aragon':(38,38,'#8a5a12','#ffcf70','#6e460c',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23f9c514%27 d=%27M0 0h56v24H0z%27/%3E%3Cpath fill=%27%23cf1026%27 d=%27M0 2.7h56v2.7H0zM0 8h56v2.7H0zM0 13.3h56V16H0zM0 18.7h56v2.6H0z%27/%3E%3C/svg%3E")',24),
 'ceuta':(250,250,'#3d3a4d','#c9c4e6','#2a2838',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%23fff%27 d=%27M0 0h56v24H0z%27/%3E%3Cpath fill=%27%23111%27 d=%27M0 0h14v12H0zM28 0h14v12H28zM14 12h14v12H14zM42 12h14v12H42z%27/%3E%3C/svg%3E")',24),
 'melilla':(205,205,'#1c6a9c','#8fd0f5','#13547d',W,'url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 56 24%27%3E%3Cpath fill=%27%236ab2e2%27 d=%27M0 0h56v24H0z%27/%3E%3Cpath fill=%27%23fff%27 d=%27M22 4h12v9a6 6 0 0 1-12 0z%27/%3E%3Cpath fill=%27%23c9a227%27 d=%27M24.5 6.5h7V13a3.5 3.5 0 0 1-7 0z%27/%3E%3C/svg%3E")',24),
 'larioja':(18,18,'#a3122b','#ff9aa8','#8e1026',W,franja(('#d4121c',1),(W,1),('#1f8a3b',1),('#ffc400',1)),20),
}
o=[]
for k,(h,r,b,bd,he,hi,fr,al) in T.items():
    cl=dict(bg=oklch(.972,.014 if h!=88 else .024,h),card='#ffffff',ink=oklch(.22,.04,h),mut=oklch(.46,.035,h),line=oklch(.9,.024,h),soft=oklch(.943,.022 if h!=88 else .035,h),brand=b,**{'brand-ink':W,'brand-soft':oklch(.915,.05,h)},**{f'r{i+1}':oklch(L,C,r) for i,(L,C) in enumerate(((.9,.045),(.79,.095),(.66,.15),(.51,.155),(.34,.105)))},hero=he,**{'hero-ink':hi},bandera=fr,alto=f'{al}px',r0=oklch(.875,.012,h))
    os=dict(bg=oklch(.19,.035,h),card=oklch(.245,.04,h),ink=oklch(.95,.012,h),mut=oklch(.74,.03,h),line=oklch(.36,.045,h),soft=oklch(.3,.045,h),brand=bd,**{'brand-ink':oklch(.19,.035,h),'brand-soft':oklch(.35,.07,h)},**{f'r{i+1}':oklch(L,C,r) for i,(L,C) in enumerate(((.36,.08),(.48,.12),(.63,.15),(.77,.11),(.92,.045)))},r0=oklch(.35,.02,h))
    for q,v in(('claro',cl),('oscuro',os)):
        for a,c,m in(('ink','bg',7),('mut','bg',4.5),('mut','card',4.5),('brand','bg',4.5),('brand','card',4.5),('brand-ink','brand',4.5),('ink','brand-soft',4.5),('mut','soft',4.5)):
            if con(v[a],v[c])<m: print('POCO CONTRASTE',k,q,a,c,round(con(v[a],v[c]),2))
    if con(he,hi)<5.5: print('CABECERA',k,round(con(he,hi),2))
    J=lambda v:';'.join(f'--{a}:{c}' for a,c in v.items())
    o.append(f'[data-inst={k}]{{{J(cl)}}}\n@media (prefers-color-scheme:dark){{[data-inst={k}]{{{J(os)}}}}}')
s=open('css/app.css').read(); s=s.split('/* temas:')[0].rstrip()+'\n/* temas: los escribe herramientas/temas.py */\n'+'\n'.join(o)+'\n'; open('css/app.css','w').write(s); print(len(T),'temas')
