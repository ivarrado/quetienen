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
# Bienes y deudas anotados fuera de las tablas (observaciones y "otras deudas")
def PR(d,y,c,p): return {'d':d,'y':y,'c':c,'p':p}
def OT(d,v): return {'d':d,'v':v,'_c':'','_e':'','_n':1}
_S='s'
EX={
'000014_000':dict(inm=HH([('u',V,'Madrid','Madrid',2019,None,'compra')]+[('u',V,'Madrid','Madrid',2021,None,'compra')]*3+[('u',V,'Madrid','Madrid',2022,None,'compra')]+[('r',TE,'Granada','Granada',2017,None,'herencia','multipropiedad')]*2),pre=[PR('6- Préstamo hipotecario Santander',2022,95000,91025),PR('7- Préstamo hipotecario Santander',2021,60000,56419)]),
'000335_000':dict(inm=HH([('u',V,'Huelva','Huelva',2001,8.33,'herencia','nuda propiedad'),('u',V,'Huelva','Huelva',2002,16.66,'herencia','nuda propiedad')])),
'000335_002':dict(inm=HH([('u',V,'Huelva','Huelva',2001,8.33,None),('u',V,'Huelva','Huelva',2001,16.66,None)])),
'000309_000':dict(inm=HH([('u',TE,'Castropol','Asturias',2019,1.4,'herencia'),('u',TE,'Castropol','Asturias',2000,8,'herencia'),('u',TE,'Castropol','Asturias',2016,50,'compra'),('u',TE,'Castropol','Asturias',2016,50,'compra'),('u',TE,'Castropol','Asturias',2019,8.33,'herencia'),('u',LO,'Madrid','Madrid',2000,25,'herencia')])),
'000309_001':dict(inm=HH([('u',TE,'Castropol','Asturias',2019,2.8,'herencia'),('u',LO,'Castropol','Asturias',2019,24.99,'herencia'),('u',TE,'Castropol','Asturias',2023,25,'herencia'),('u',V,'Madrid','Madrid',2023,12.5,'herencia')])),
'000187_000':dict(inm=HH([('u',V,'Ourense','Ourense',2023,50,'compra'),('u',V,'Pereiro de Aguiar','Ourense',2020,None,'herencia'),('r',TE,'Ourense','Ourense',2018,None,'herencia')])),
'000056_000':dict(inm=HH([('u',V,'Valladolid','Valladolid',2022,None,'compra'),('u',G,'Valladolid','Valladolid',2023,None,'compra')])),
'000180_000':dict(inm=HH([(_S,LO,'Murcia','Murcia',2022,None,'compra'),(_S,G,'Murcia','Murcia',2022,None,'compra'),(_S,LO,'Murcia','Murcia',2020,None,'compra'),(_S,{G:2},'Murcia','Murcia',2021,None,'compra'),(_S,G,'Murcia','Murcia',2021,None,'compra')]),veh=[{'d':'Range Rover Velar (propiedad de su sociedad)','y':2023}]),
'000081_000':dict(inm=HH([('u',TR,'Ciudad Real','Ciudad Real',2011,50,'compra')])),
'000081_002':dict(inm=HH([('u',TR,'Ciudad Real','Ciudad Real',2011,50,'compra')])),
'000229_000':dict(inm=HH([('u',V,'Las Palmas','Las Palmas',2020,None,'herencia'),('u',G,'Las Palmas','Las Palmas',2020,None,'herencia'),('u',V,'Madrid','Madrid',2021,50,'compra')])),
'000269_000':dict(inm=HH([('r',TE,'Calanda','Teruel',None,50,'herencia'),('r',TE,'Calanda','Teruel',None,50,'herencia')])),
'000272_000':dict(inm=HH([(_S,LO,'A Coruña','A Coruña',2020,25,'herencia'),(_S,V,'A Coruña','A Coruña',2020,25,'herencia'),(_S,V,'A Coruña','A Coruña',2020,25,'herencia'),(_S,LO,'A Coruña','A Coruña',2020,25,'herencia'),(_S,LO,'A Coruña','A Coruña',2020,25,'herencia'),(_S,{G:4},'A Coruña','A Coruña',2020,25,'herencia'),(_S,G,'A Coruña','A Coruña',2020,25,'herencia'),(_S,V,'Cacabelos','León',2020,25,'herencia'),(_S,LO,'Cacabelos','León',2020,25,'herencia'),(_S,TE,'Cacabelos','León',2020,25,'herencia'),(_S,{TE:8},'Laracha','A Coruña',2020,25,'herencia'),(_S,TE,'Miño','A Coruña',2020,25,'herencia'),(_S,{'otro':2},'Cambre','A Coruña',2020,25,'herencia'),(_S,TE,'Cambre','A Coruña',2020,25,'herencia')])),
'000110_000':dict(inm=HH([('u',{V:1,G:2},'Valencia','Valencia',None,50,None,'gananciales')])),
'000109_000':dict(inm=HH([('u',V,'Salamanca','Salamanca',1991,12.5,'herencia','nuda propiedad')])),
'000041_000':dict(otros=[OT('Plan de pensiones Universidad de Vigo',9035),OT('Seguro de vida Colegio de Economistas',19437),OT('Seguro de vida AXA',120000)]),
'000041_002':dict(otros=[OT('Plan de pensiones Universidad de Vigo',11818.07),OT('Seguro de vida Colegio de Economistas',19437),OT('Seguro de vida Generali',120000)]),
'000009_000':dict(otros=[OT('Plan de pensiones del Congreso (aportación de la institución)',15726.26),OT('Plan de pensiones del Congreso (aportación personal)',8000)]),
'000003_000':dict(pre=[PR('Cuotas pendientes de un vehículo',None,None,1357.26)]),
'000042_000':dict(pre=[PR('Retenciones de obra por devolver al contratista',None,None,8500)]),
'000094_000':dict(pre=[PR('Deuda con una sociedad de estudios jurídicos',None,None,78384.44)]),
'000117_000':dict(pre=[PR('Financiera Sofinco, compra de vehículo',None,None,34225)]),
'000192_000':dict(pre=[PR('Financiación de vehículo, VW Finance',2020,14000,None)]),
'000308_000':dict(pre=[PR('Préstamo personal en Bankinter',2023,15700,15700)]),
'000361_000':dict(pre=[PR('Carta de deuda Convisur',None,None,12000)]),
'000361_001':dict(pre=[PR('Carta de deuda Convisur',None,None,1000)]),
}
OBL={'000009_000':['Pensión de alimentos y pensión compensatoria'],'000068_002':['Renting de un Ford Puma, 396,35 € al mes'],'000073_000':['Pensión de alimentos, 607,58 € de media'],'000073_002':['Pensión de alimentos, 607,58 € de media'],
'000090_000':['Pensión de alimentos, 7.200 € al año'],'000090_002':['Pensión de alimentos, 7.200 € al año'],'000092_000':['Pensión de alimentos'],'000117_000':['Pensión de alimentos, 1.500 € al mes'],'000192_001':['Pensión de alimentos'],
'000221_000':['Pensión de alimentos, 15.600 € al año','Alquiler de una vivienda en Almería, 10.710 € al año'],'000246_000':['Aval a una sociedad participada: 45.000 € concedidos y 36.060,73 € pendientes','Aval a una sociedad participada: 73.000 € concedidos y 50.439,76 € pendientes'],
'000281_000':['Pensión fijada por sentencia de divorcio, 760 € al mes'],'000147_000':['Carga sobre un piso en Madrid: un alquiler que data de 1960'],'000377_000':['Financiación de un vehículo con Volkswagen Bank, firmada en octubre de 2021']}
# observaciones que se resumen (ya convertidas en bienes, o con datos de otras personas)
OBSM={'000014_000':None,'000335_000':None,'000335_002':None,'000309_000':None,'000309_001':None,'000187_000':None,'000056_000':None,'000180_000':None,'000081_000':None,'000081_002':None,'000229_000':None,'000269_000':None,'000272_000':None,'000041_000':None,'000041_002':None,'000009_000':None,'000094_000':None,'000286_001':None,
'000110_000':'Al estar en régimen de gananciales incluye el 50 % del domicilio familiar, una vivienda con dos plazas de garaje en Valencia.',
'000142_000':'Dos vehículos, un Mercedes 180 CDI y un BMW 118d, los compró él y los tiene cedidos a sus hijos.',
'000143_002':'Tiene desde el 29-12-2020 un plan leasing de un Peugeot 508 con opción a compra hasta el 31-12-2024. En el saldo de los depósitos se incluye también dinero de su cónyuge, por estar en gananciales.',
'000049_002':'Declaración final por cese. Me remito a mi última declaración presentada.','000084_001':'El resto de lo declarado nos remitimos a la anterior declaración.'}
