"""Correcciones hechas a ojo, mirando el PDF. Las claves llevan el numero del documento: vaciar al cambiar de legislatura."""
OV={}      # ('000123_000','4','prestamos.0.pend'): 1234.56
MANUAL={}  # nombre completo del documento: dict(inm=[...], dep={...}, ...)
INM={}     # '000123_000': HH([...])  sustituye los inmuebles
EX={}      # '000123_000': dict(inm=HH([...]), pre=[PR(...)])  bienes escritos fuera de las tablas
OBL={}     # '000123_000': ['Pensión de alimentos, 500 € al mes']
OBSM={}    # '000123_000': observacion resumida, sin direcciones ni nombres de familiares
ADD=set()  # ('000123_001','inm'): la modificacion añade en vez de sustituir
H=lambda s,t,l,p,y,pc,h,d=None:{'s':s,'t':{t:1},'l':l,'p':p,'y':y,'pc':pc,'h':h,'d':d,'_c':'','_r':''}
def HH(rows):
    o=[]
    for r in rows:
        s,t,l,p,y,pc,h=r[:7]; o.append({'s':s,'t':t if isinstance(t,dict) else {t:1},'l':l,'p':p,'y':y,'pc':pc,'h':h,'d':r[7] if len(r)>7 else None,'_c':'','_r':''})
    return o
V,G,TR,LO,TE='vivienda','garaje','trastero','local','terreno'
def PR(d,y,c,p): return {'d':d,'y':y,'c':c,'p':p}
def OT(d,v): return {'d':d,'v':v,'_c':'','_e':'','_n':1}
_S='s'
