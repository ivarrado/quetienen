# Declaraciones en ayuntamientos y diputaciones, leídas a mano de los documentos oficiales -> locales.json (institución/id -> declaraciones)
# No se copian direcciones, aunque el documento las lleve. Si un PDF lleva la dirección de su casa, se enlaza la página oficial que lo publica y no el PDF.
import json,os
G='https://transparencia.granada.org//images/gallerys/pages/files/'; D='https://www.dipgra.es/diputacion/organizacion-provincial/presidencia/secretaria-general/declaracion-de-actividades-bienes-e-intereses-corporacion/'
AG=('Ayuntamiento de Granada','Ayto. Granada'); DG=('Diputación de Granada','Dip. Granada'); O={}
def viv(l,vc,**k): return {'t':{'vivienda':1},'p':'Granada',**({'l':l} if l else {}),'vc':vc,**k}
def bien(t,l,vc,p='Granada',**k): return {'t':{t:1},'p':p,**({'l':l} if l else {}),**({'vc':vc} if vc else {}),**k}
def dec(q,f,t,u,org,dep=None,inm=(),val=(),seg=(),veh=(),pre=(),irpf=None,reg=None):
    s={'inm':list(inm),'val':[{'d':d,'v':v} for d,v in val],'otros':[{'d':d,'v':v,'n':'seguro'} for d,v in seg],'veh':[{'d':d,**({'y':y} if y else {}),'v':v} for d,y,v in veh],'pre':[{'d':d,**({'y':y} if y else {}),'p':p} for d,y,p in pre],'dep':{'d':'Saldo total de cuentas bancarias','v':dep} if dep is not None else None,'irpf':irpf}
    c=lambda t=None:sum(v for x in s['inm'] for a,v in x['t'].items() if t in(None,a)); su=lambda L,k:round(sum(x[k] for x in L),2) or None
    m={'dep':dep,'inv':su(s['val'],'v'),'deu':su(s['pre'],'p'),'inm':c(),'viv':c('vivienda'),'veh':len(s['veh']),'irpf':irpf}
    O.setdefault(q,[]).append({'f':f,'t':t,'u':u,'oi':'local','o':org[0],'oc':org[1],'ren':[],**({'civ':'Casado','reg':reg} if reg else {}),'s':s,'m':m})
# Francisco Cuenca. El régimen de gananciales lo pone en la Diputación.
q='andalucia/francisco-cuenca-rodriguez'; g='Gananciales'; C=D+'corporacion-2023-2027/diputados/Cuenca-Rodriguez-Francisco/'
dec(q,'2019-06-07',0,G+'5_psoe_DECL_BIENES_ACTIV_NOMBRAMIENTO%202019_Francisco%20Cuenca%20Rodr%c3%adguez.pdf',AG,40500,[bien('terreno','Ogíjares',10000,y=2009)],seg=[('Seguro de vida ING Direct',50000)],veh=[('Nissan Qashqai',2010,8000)],irpf=-2039.37)
H=lambda a,b,y=2000:[viv(None,a,h='compra',d='nuda propiedad',**({'y':y} if y else {})),viv('Polopos',b,h='compra',d='nuda propiedad',y=2019)]; T=bien('terreno','Ogíjares',30000,pc=33.33,h='herencia',d='nuda propiedad')
dec(q,'2023-06-14',0,G+'PSOE%201%20REGISTRO%20INTERESES%20BIENES_ACTIVIDADES%20Francisco%20Cuenca(1).pdf',AG,None,H(200000,75000)+[T],seg=[('Seguro Nationale-Nederlanden',60000)],veh=[('Nissan Qashqai',2009,8000)],pre=[('Hipoteca del piso',2000,150000),('Hipoteca del piso',2019,60000)],reg=g)
dec(q,'2023-07-11',0,C,DG,40000,[viv(None,200000,h='compra'),viv('Polopos',60000,h='compra'),T],veh=[('Nissan Qashqai',2008,5000)],pre=[('Hipoteca de la vivienda habitual',None,80000),('Hipoteca de la segunda vivienda',None,40000)],reg=g)
dec(q,'2023-09-14',1,G+'14-09-2023%20ACTUALIZACION-REGISTRO%20INTERESES%20BIENES%20Francisco%20Cuenca%20Rodriguez_-.pdf',AG,30000,H(200000,75000)+[T],seg=[('Seguro Nationale-Nederlanden',60000)],veh=[('Nissan Qashqai',2009,8000)],pre=[('Hipoteca del piso',2000,150000),('Hipoteca del piso',2019,60000)],irpf=-91.69,reg=g)
dec(q,'2026-06-24',2,G+'DECLARACION%20BIENES%20Y%20ACTIVI-%20FCO_%20CUENCA_%20por%20renuncia%2021%20mayo%202026-(1).pdf',AG,90000,H(200000,80000,2002),veh=[('Omoda 7',2026,25000),('Nissan Qashqai',2006,5000),('Moto Daelim 125',2026,400)],pre=[('Hipoteca',2019,60000)],irpf=441,reg=g)
dec(q,'2026-07-22',2,C,DG,80000,H(250000,70000,None),seg=[('Seguro de vida',60000)],veh=[('Omoda 7',None,31000),('Nissan Qashqai',None,5000)],pre=[('Hipoteca de la vivienda',None,30000)],reg=g)
# Beatriz Sánchez Agustino. El valor de sus inmuebles ya es solo el de su parte.
q='andalucia/beatriz-sanchez-agustino'; I=[bien('vivienda',None,8568.41,'Jaén',y=2020,d='nuda propiedad',q='Su parte, el 10 %'),bien('vivienda',None,2812.85,'Jaén',y=2020,d='nuda propiedad',q='Su parte, el 6,67 %'),bien('vivienda','Almuñécar',1865.11,y=2020,d='nuda propiedad',q='Su parte, el 10 %'),bien('otro','Almuñécar',735.16,y=2020,d='nuda propiedad',q='Su parte, el 10 %'),bien('otro',None,211.67,'Jaén',y=2020,d='nuda propiedad',q='Su parte, el 10 %')]
S=[('Seguro de vida El Corte Inglés',67500),('Seguro de vida del Colegio de Ingenieros de Caminos',268000)]; PP=lambda a,b:[('Plan de pensiones Caja Rural/RGA',a),('Seguro de ahorro Aviva',b)]
dec(q,'2019-06-14',0,G+'29_vox_DECL_BIENES_ACTIV_NOMBRAMIENTO%202019_%20Beatriz%20Sanchez%20Agustino.pdf',AG,26480,val=PP(14954,34919),seg=S+[('Seguro de vida Allianz Popular',160000)],veh=[('Volvo XC90 (50%)',2018,12096),('Moto Kymco People 125 (50%)',2018,600)])
dec(q,'2021-06-11',1,G+'29_vox_DECL_BIENES_ACTIV_MODIFICACION%20JUNIO%202021_Beatriz%20Sanchez%20Agustino.pdf',AG,28322.47,I,PP(17298.04,35197.90),S,[('Volvo XC90 (50%)',2018,4104),('Moto Kymco People 125 (50%)',2018,462)])
dec(q,'2023-06-12',2,G+'29_vox_DECL_BIENES_ACTIV_CESE%202023_Beatriz%20Sanchez%20Agustino.pdf',AG,15652.61,I,PP(17824.67,35197.90)+[('Pharol',666.66)],S,pre=[('Hipoteca, su parte del 6,67 por ciento',None,508.24)])
dec(q,'2023-06-16',0,G+'VOX%201%20REGISTRO%20INTERERESES_BIENES_ACTIVIDADES%20Beatriz%20Schez%20Agustino.pdf',AG,15652,I,PP(17904,35197.90)+[('Pharol',666.66)],S,pre=[('Hipoteca, su parte del 6,67 por ciento',None,508.24)])
dec(q,'2026-08-12',2,G+'Beatriz%20Sanchez%20Agustino_DECLARACION%20BIENES%20Y%20ACTIV_-RENUNCIA%2031%20JULIO%202026-(1).pdf',AG,89198.11,val=PP(23557.69,35197.90)+[('Aportaciones a Caja Rural',75)],seg=S,veh=[('Volkswagen Golf',2024,1970)],irpf=-1141.61)
# Olvido de la Rosa
q='congreso/olvido-de-la-rosa-baena'; C=D+'corporacion-temp/diputados-as-temp/'; V=lambda vc,**k:viv('Cúllar Vega',vc,**k); R=lambda vc,**k:bien('terreno','Cúllar Vega',vc,**k); X=dict(pc=16.67)
b=[V(95530.50,d='multipropiedad'),V(35368.06,pc=50.0),V(25849.84),V(32524.22,**X),bien('local','Cúllar Vega',28591.86,**X),V(22764.67,**X),R(1181.77,**X),R(4923.06),R(3167.37,**X),bien('terreno',None,29829.48,**X),R(None,q='1/6 parte. No pone el valor',**X)]
a=[dict(x) for x in b]; a[1].pop('vc'); A=[('Seguro de vida de la Diputación (AXA)',36060.63)]
dec(q,'2019-06-25',0,C,DG,10074.51,a,[('Bankia Small and Mid',2726.05)],A,[('Toyota Verso 130 Advance 7P',None,17900)],[('Hipoteca Bankia',None,69718),('Hipoteca Bankia',None,37345.5),('Préstamo Bankia',None,5636.17),('Préstamo del concesionario Toyota',None,4266)])
dec(q,'2020-02-03',1,C,DG,6710.64,b,[('Bankia Small and Mid',1515.27)],A,[('Toyota Verso 130 Advance 7P',None,17900)],[('Hipoteca Bankia',None,68634.99),('Hipoteca Bankia',None,36224.45),('Préstamo del concesionario Toyota',None,3160)])
dec(q,'2023-06-13',2,C,DG,33733.10,[b[0],b[1],b[2],b[5],R(4923.06,**X),b[8],b[10]],[('Mapfre',4000),('Nationale-Nederlanden Contigo Familia',3099.37),('Nationale-Nederlanden Creciente SIALP',4869.86)],A,[('Toyota Verso 130 Advance 7P',None,8413)],[('Hipoteca Caixa',None,57080.5),('Hipoteca Caixa',None,29871.27)])
json.dump(O,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'locales.json'),'w'),ensure_ascii=False,indent=0); print({k:len(v) for k,v in O.items()})
