H=lambda s,t,l,p,y,pc,h,d=None:{'s':s,'t':{t:1},'l':l,'p':p,'y':y,'pc':pc,'h':h,'d':d,'_c':'','_r':''}
MANUAL={
'000071_001_e_0102207_20260224':dict(irpf=16930.07,rentas=[],inm=[H('u','vivienda','Sevilla','Sevilla',2024,None,'compra'),H('u','vivienda','Cantabria','Cantabria',2007,50,'compra'),H('u','vivienda','Cantabria','Cantabria',2008,6.66,'herencia'),H('u','vivienda','Sevilla','Sevilla',2008,6.66,'herencia'),H('u','garaje','Sevilla','Sevilla',2008,6.66,'herencia')],
 dep={'d':'Cuenta corriente / Renta fija / Renta variable / Cartera','v':138764.36,'_e':'','_a':[38611,30098.77,50021.36,20033.23],'_d':''},val=[{'d':'Acciones Real Betis Balompié SAD','v':2800,'_c':'','_e':'','_n':1}],otros=[],part=None,veh=[{'d':'Smart Two','y':2008}],pre=[{'d':'Préstamo hipotecario - La Caixa','y':2007,'c':90000,'p':5027.27}],od=None,obs='ESTA DECLARACION SUSTITUYE A LAS ANTERIORES'),
'000277_001_e_0046638_20241030':dict(irpf=None,rentas=[],inm=[H('u','vivienda','Málaga','Málaga',2015,100,'compra'),H('u','vivienda','Málaga','Málaga',2024,100,'compra')],dep=None,val=[],otros=[],part=None,veh=[],pre=[{'d':'Préstamo hipotecario Cajasur','y':2015,'c':300000,'p':232910.99},{'d':'Préstamo hipotecario Cajasur','y':2024,'c':106190.22,'p':104475.70}],od=None,obs='La modificación en los bienes inmuebles de naturaleza urbana se debe al cambio en mi estado civil, así como la adquisición de un nuevo préstamo.'),
'000077_001_e_0103185_20260226':dict(irpf=None,rentas=[],inm=[],dep=None,val=[],otros=[],part=None,veh=[{'d':'Motocicleta BMW F650GS','y':2005},{'d':'Ford Mustang Ecoboost 2.3 2020','y':2025}],pre=[],od=None,obs=''),
'000052_000_e_0000232_20230803':dict(pre=[],od=None,obs=''),
'000084_001_e_0123619_20260731':dict(inm=[{'s':'s','t':{'terreno':1},'l':'Cádiz','p':'Cádiz','y':2023,'pc':None,'h':None,'d':None,'_c':'','_r':''}],dep={'d':'Cuentas corrientes a 31.07.2026','v':11651.31,'_e':'','_a':[11651.31],'_d':''}),
'000149_001_e_0123791_20260805':dict(irpf=16788.22,rentas=[]),
'000192_001_e_0076590_20250723':dict(irpf=23687.38,rentas=[{'k':'salario','c':'Universidad de Santiago, trienios','v':1119.58},{'k':'salario','c':'Colaboración en medios de comunicación','v':2100}]),
'000388_002_e_0130578_20261022':dict(irpf=12176.68,rentas=[{'k':'salario','c':'Indemnizaciones por asistencia a órganos colegiados en el Ayuntamiento de Òdena','v':2406.19},{'k':'dividendos','c':'Dividendos','v':197.27}]),
}
def HH(rows):
    o=[]
    for r in rows:
        s,t,l,p,y,pc,h=r[:7]; o.append({'s':s,'t':t if isinstance(t,dict) else {t:1},'l':l,'p':p,'y':y,'pc':pc,'h':h,'d':r[7] if len(r)>7 else None,'_c':'','_r':''})
    return o
V,G,TR,LO,TE='vivienda','garaje','trastero','local','terreno'
INM={
'000008_000':HH([('u',V,'Málaga','Málaga',2003,None,'compra'),('u',V,'Málaga','Málaga',2004,None,'compra'),('u',V,'Málaga','Málaga',2005,50,'compra','gananciales'),('u',G,'Málaga','Málaga',2003,None,'compra'),('u',{G:2},'Málaga','Málaga',2005,50,'compra','gananciales'),('u',{G:2},'Málaga','Málaga',2023,50,'compra','gananciales')]),
'000049_000':HH([('u',V,'Córdoba','Córdoba',1994,50,'compra'),('u',G,'Córdoba','Córdoba',1994,50,'compra'),('u',V,'Málaga','Málaga',1990,50,'compra'),('u',V,'Madrid','Madrid',2014,50,'compra'),('u',V,'Marruecos','Extranjero',2007,50,'compra'),('u',V,'Córdoba','Córdoba',2015,50,'compra'),('r',TE,'Córdoba','Córdoba',2015,50,'compra')]),
'000183_000':HH([('u',V,'Bélgica','Extranjero',2021,None,'compra')]+[('u',V,'Illes Balears','Baleares',2020,None,'donación','multipropiedad')]*5+[('u',G,'Illes Balears','Baleares',2020,None,'donación','multipropiedad')]),
'000308_000':HH([('u',V,'Palencia','Palencia',2012,None,'donación'),('u',G,'Palencia','Palencia',2007,None,'compra'),('u',V,'Madrid','Madrid',2008,50,'compra')]),
'000358_002':HH([('u',V,'Zaragoza','Zaragoza',2009,100,'compra'),('u',V,'Zaragoza','Zaragoza',1994,100,'compra'),('u',LO,'Zaragoza','Zaragoza',2000,50,'compra'),('u',V,'Zaragoza','Zaragoza',2024,50,'herencia'),('u',V,'Zaragoza','Zaragoza',2024,50,'herencia'),('u',LO,'Zaragoza','Zaragoza',2024,12.5,'herencia')]),
'000128_000':HH([('u',V,'Pontevedra','Pontevedra',1987,None,'compra'),('u',G,'Pontevedra','Pontevedra',1987,None,'compra'),('u',TR,'Pontevedra','Pontevedra',1987,None,'compra'),('u',V,'Pontevedra','Pontevedra',2018,None,'herencia'),('u',V,'Pontevedra','Pontevedra',2018,50,'herencia')]),
'000063_002':HH([('u',V,'Jaén','Jaén',2003,None,'compra'),('u',V,'Jaén','Jaén',2020,25,'herencia','nuda propiedad'),('u',G,'Jaén','Jaén',2020,25,'herencia','nuda propiedad'),('u',G,'Jaén','Jaén',2020,25,'herencia','nuda propiedad')]),
'000067_000':HH([('u',V,'Lleida','Lleida',2009,50,'compra'),('u',{V:1,G:1,TR:1},'Lleida','Lleida',2016,100,'compra'),('u',V,'Vila-seca','Tarragona',2005,50,'herencia','nuda propiedad')]),
'000114_000':HH([('u',V,'Asturias','Asturias',2016,50,'compra'),('u',V,'Asturias','Asturias',2018,33.33,'herencia'),('u',V,'Asturias','Asturias',2023,50,'donación','nuda propiedad'),('u',V,'Asturias','Asturias',2023,50,'herencia'),('r',V,'Asturias','Asturias',2023,33.33,'herencia'),('r',{TE:6},'Asturias','Asturias',2023,33.33,'herencia')]),
}
