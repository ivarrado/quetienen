"""Correcciones hechas a ojo de las declaraciones de legislaturas anteriores (X a XIV). Las claves son el nombre completo del documento."""
exec(open(AQUI+'/manual.py').read())
OV={('000203_000_e_0000676_20190514','1','otras.7.e'):0,('000245_000_e_0000992_20111212','4','prestamos.9.conc'):180000,('000303_000_e_0001904_20120110','1','irpf'):0,('000052_000_e_0000302_20111130','1','intereses.0.e'):434.03,
('000052_000_e_0000302_20111130','4','prestamos.9.pend'):330188.45,('000077_001_e_0037220_20170608','1','intereses.0.e'):504.86,('000077_001_e_0037220_20170608','1','otras.7.e'):0,('000287_000_e_0001029_20160112','1','irpf'):8904.49,
('000182_000_e_0000604_20191126','2','depositos.0.e'):7.15,('000308_000_e_0001046_20160718','1','irpf'):18061.66,('000308_000_e_0001046_20160718','1','otras.0.e'):3886.66,('000115_000_e_0000374_20191121','4','prestamos.9.pend'):327522.66,
('000115_000_e_0000374_20191121','4','prestamos.0.pend'):9966.64,('000209_000_e_0000685_20191126','1','irpf'):0,('000289_000_e_0000955_20190517','1','irpf'):5092.64,('000289_000_e_0000955_20190517','1','salario.0.e'):24089.54,
('000289_000_e_0000955_20190517','1','salario.1.e'):382.50,('000272_002_e_0010763_20191031','1','irpf'):-15.15,('000242_002_e_0010737_20191030','1','irpf'):19482.27,('000149_000_e_0000494_20190513','1','irpf'):7777.17,
('000035_001_e_0069124_20201105','1','irpf'):6940.13,('000245_002_e_0275300_20230616','1','irpf'):66874.05}
MANUAL={}; INM={}; EX={}; OBL={}; OBSM={}; ADD=set()
BB={f[:-4] for f in os.listdir(QT+'/raw/pdf')} if os.path.isdir(QT+'/raw/pdf') else set()
_bz=lambda:[H('u',V,'Salamanca','Salamanca',1991,12.5,'herencia')]; _gl=lambda:[{**H('u',V,'Valencia','Valencia',None,50.0,None,'gananciales'),'t':{V:1,G:2}}]; _al=['Pensión de alimentos, 1.200 € al mes']
_vh=lambda n:[H('r',TE,'Calanda','Teruel',2010 if n==2 else 2011,50.0,'herencia') for _ in range(n)]; _pp=lambda:[OT('Plan de pensiones del Congreso de los Diputados',23726.26)]
EX.update({'000207_000_e_0000898_20111207':dict(inm=_bz()),'000256_000_e_0000935_20160108':dict(inm=_bz()),'000277_000_e_0000943_20160714':dict(inm=_bz()),'000265_000_e_0000864_20190516':dict(inm=_bz()),'000171_000_e_0000566_20191125':dict(inm=_bz()),
 '000398_000_e_0146926_20140908':dict(inm=_vh(1)),'000178_000_e_%':{}})
EX.pop('000178_000_e_%')
def _ex(pref,d):
    for b in BB:
        if b.startswith(pref[:10]) and b.endswith(pref[11:]): EX[b]=d
for a in('000205_000_20111207','000205_002_20160112','000303_000_20190517','000281_000_20191127'): _ex(a,dict(inm=_gl()))
for a in('000216_000_20160108','000166_000_20160711'): _ex(a,dict(inm=[H('r',TE,None,'Teruel',2012,50.0,'herencia')]))
for a in('000348_000_20190613','000348_002_20191025','000228_000_20191126','000228_002_20230612'): _ex(a,dict(inm=_vh(2)))
_ex('000178_000_20111205',dict(pre=[PR('Financiación del coche con Volkswagen Finance',2010,18650.61,9048.41)]))
for a in('000006_002_20160509','000001_000_20160704','000001_002_20190313','000001_000_20190506','000001_000_20191118','000001_001_20210204','000001_002_20230606'): _ex(a,dict(otros=_pp()))
_ex('000143_002_20230616',dict(pre=[PR('Préstamo hipotecario (50 %)',None,None,340000.0)]))
for b in list(EX):
    if b[:6] in('000207','000256','000277') and EX[b].get('inm') and EX[b]['inm'][0]['p']=='Salamanca' : OBL[b]=_al
for a in('000001_002_20190313','000001_000_20190506','000001_000_20191118','000001_001_20210204','000001_002_20230606'):
    for b in list(EX):
        if b.startswith(a[:10]) and b.endswith(a[11:]): OBL[b]=['Pensión de alimentos y pensión compensatoria']
MANUAL['000077_001_e_0037220_20170608']=dict(pre=[])
OV[('000394_000_e_0229969_20220825','1','irpf')]=12063.58
MANUAL['000296_002_e_0275517_20230714']=dict(dep=None); OBSM['000296_002_e_0275517_20230714']='En el apartado de cuentas pone «Crédito: −1.133.298,57 €». Aquí no se suma, porque no dice si es dinero que tiene o que debe.'
