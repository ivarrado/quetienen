# Todo lo que se lee en la web va en castellano. Las biografías del Parlament están traducidas en cataluna/bios-castellano.json; el resto son nombres de instituciones y frases sueltas de las declaraciones.
# No se tocan los nombres propios de personas, municipios y empresas.
import json,re,os,glob
B=os.path.dirname(os.path.abspath(__file__)); D=B+'/../data/'; BIO=json.load(open(B+'/cataluna/bios-castellano.json'))
R=[(r"\bajuntament del ",'Ayuntamiento de El '),(r"\bajuntament (de |d['’])",'Ayuntamiento de '),(r'\bajuntament\b','Ayuntamiento'),(r"\bdiputaci[óo] (de |d['’])",'Diputación de '),
(r'\bconsell comarcal (de |del )',r'Consejo Comarcal \1'),(r'\bconsell com garraf','Consejo Comarcal del Garraf'),(r'\bconsell comarcal\b','Consejo Comarcal'),(r'\bconsell esportiu\b','Consejo Deportivo'),(r'\bconsell insular\b','Consejo Insular'),
(r'\bparlament de catalunya','Parlamento de Cataluña'),(r'\bparlament de les illes balears','Parlamento de las Illes Balears'),(r'\bparlament\b(?! europeo)','Parlamento'),(r'\bgovern de les illes balears','Gobierno de las Illes Balears'),(r'\bgeneralitat mde catalunya','Generalitat de Cataluña'),(r'\bgeneralitat de catalunya','Generalitat de Cataluña'),(r'\bgeneralital jove','Generalitat Joven'),
(r'\bcorts valencianes','Cortes Valencianas'),(r'\bconseller[ií]a\b','Consejería'),(r'\buniversitat polit[eèé]cnica de val[eèé]ncia','Universidad Politécnica de Valencia'),(r'\buniversitat de val[eèé]ncia','Universidad de Valencia'),(r'\buniversitat aut[óòo]noma de','Universidad Autónoma de'),(r'\buniversitat\b','Universidad'),(r'\buniversidade d[ae] ','Universidad de '),(r'\bfundaci[óo] universidad','Fundación Universidad'),
(r'\bpartit dels socialistes de catalunya','Partido de los Socialistas de Cataluña'),(r'en com[úu]-?podem','En Comú Podem'),(r'\bpla de pensions del personal al serve de la','Plan de pensiones del personal de la'),(r'\bpensions caixa','Pensiones Caixa'),(r'\ballianz pensions','Allianz Pensiones'),
(r"\bcaixa d['’] ?enginye ?r?s\b",'Caja de Ingenieros'),(r'\bbanc (de )?sabadell','Banco Sabadell'),(r'\bcaixa banc\b','CaixaBank'),(r'\bescola d[’\']administració pública','Escuela de Administración Pública'),(r'\binstitut municipal d[’\']educació','Instituto Municipal de Educación'),(r'\binstitut valenci[áà] de la joventut','Instituto Valenciano de la Juventud'),
(r'\bdepartament d[ \']educació formació professional\.','Departamento de Educación y Formación Profesional.'),(r'\bconsorci per a la gestió de residus del vallés oriental','Consorcio para la Gestión de Residuos del Vallès Oriental'),(r'\bmancomunitat per a la gestió integral de residus urbans','Mancomunidad para la Gestión Integral de Residuos Urbanos'),(r'\bmancomunitat residus urbans','Mancomunidad de residuos urbanos'),(r'\bmancomunitat\b','Mancomunidad'),(r'\bintermunicipal de serveis mancomunats','Intermunicipal de Servicios Mancomunados'),
(r'\bautoritat portu[aà]ria','Autoridad Portuaria'),(r'\bentitat aut[óò]noma diari oficial publicacions','Entidad Autónoma del Diario Oficial y de Publicaciones'),(r'\bcorporacio catalana de mitjans audiov\.sa','Corporación Catalana de Medios Audiovisuales, S.A.,'),(r'\bemissions digitals de catalunya','Emissions Digitals de Catalunya'),(r'\bports de les illes balears','Puertos de las Illes Balears'),(r'\balcaldessa\b','Alcaldesa'),(r'\badquisició\b','adquisición'),(r'\bhipotecari\b','hipotecario'),(r'\bhipotecacio\b','hipotecario'),(r'\bsecretaria general més compromís','Secretaria general de Més Compromís'),(r'\bconferencia ateneu barcelon[éè]s','Conferencia en el Ateneo Barcelonés'),(r'\bembarcaci[óo]\b','Embarcación'),
(r'\bconcello de ','Ayuntamiento de '),(r'\bvivenda\b','Vivienda'),(r'\bestudi general\b','Estudi General')]
F={"Cotxe 'renting'":'Coche de renting','Animals (bovins i equins)':'Animales (bovinos y equinos)','54000 en lletres del tresor':'54.000 € en letras del Tesoro','Visc de lloguer a un pis de 900€ al mes':'Vive de alquiler en un piso de 900 € al mes.','Dret de crèdit valorat en 175.597 euros.':'Derecho de crédito valorado en 175.597 euros.','Drets ajuda bàsica a la renta i sostenibilitat':'Derechos de ayuda básica a la renta y sostenibilidad',
"HABITATGE DE PROPIETAT 100% ADQUIRIT L'ANY 1998 EN SITUACIÓ D'ARRENDAMENT":'Vivienda de propiedad al 100 %, adquirida en 1998, que tiene alquilada.','Sobre el segon inmoble, hi ha una hipoteca pendent de liquidar de 53716,10euros':'Sobre el segundo inmueble hay una hipoteca pendiente de 53.716,10 euros.',"Actualment tinc al 50% una propietat d'una participació a una piscina comunitària.":'Tiene al 50 % una participación en una piscina comunitaria.',
"L'habitatge del 100% és habitatge habitual. L'habitatge al 33% és propietat familiar compartida, i habitatge habitual d'un dels propietaris.":'La vivienda del 100 % es la habitual. La del 33 % es propiedad familiar compartida y vivienda habitual de uno de los propietarios.',
"L'habitatge en construcció, encara falta finalitzar-la, final d'obra i la declaració d'obra nova. El Preu és l'import fixat pel permís d'obres.":'La vivienda está en construcción: faltan el final de obra y la declaración de obra nueva. El precio es el importe fijado por el permiso de obras.',
"Tots dos habitatges inclouen garatge. L'adquirit el 2007 és l'habitatge habitual i té un valor cadastral de 39.549,97€ (corresponent al 50% de la propietat)":'Las dos viviendas incluyen garaje. La adquirida en 2007 es la habitual y tiene un valor catastral de 39.549,97 € (su 50 %).',
"Referent al 50% de l'habitatge adquirit en l'any 2002, es va procedir a adquirir el terreny i es va realitzar l'obra nova com auto-promotor. Referent a l'immoble urbà, cal tenir en compte que tinc la nua-propietat del 50% per herència .":'Sobre el 50 % de la vivienda adquirida en 2002: compró el terreno e hizo la obra nueva como autopromotor. Del inmueble urbano tiene la nuda propiedad del 50 % por herencia.',
"Habitatge adquirit a Barcelona ciutat per servir com a domicili familiar. Els préstecs de familiars per a l'adquisició de l'habitatge estan constituïts en escriptura pública i s'ha presentat la corresponent liquidació davant l'Agència Tributària de Catalunya.":'Vivienda adquirida en Barcelona como domicilio familiar. Los préstamos de familiares para comprarla están en escritura pública y se ha presentado la liquidación ante la Agencia Tributaria de Cataluña.'}
R+=[(r"\bInstitut de Govern i Pol[ií]tiques P[uú]bliques",'Instituto de Gobierno y Políticas Públicas'),(r"\bInstitut d['’]Estudis Internacionals de Barcelona",'Instituto de Estudios Internacionales de Barcelona'),(r'\bGovern Balear\b','Gobierno balear'),(r'\bGovern de les\b','Gobierno de las'),(r'\bGovern de las\b','Gobierno de las'),
(r'\bUniversidad Oberta de Catalunya','Universidad Abierta de Cataluña'),(r'\bMobilitat i Habitatge\b','Movilidad y Vivienda'),(r'\bConsell de Joventud','Consejo de la Juventud'),(r'\bConsell (?=de|Nacional)','Consejo '),(r'\bFederaci[óo] de Barcelona','Federación de Barcelona'),(r'\bConsejo de la Joventut','Consejo de la Juventud'),(r'\bJoventut Socialista de C','Juventud Socialista de C'),(r'\bJoventuts? Socialistas?\b','Juventud Socialista'),
(r'\bJunts per Catalunya','Junts'),(r'\bEsquerra Republicana( de)? Catalunya','ERC'),(r'\bconselleir([oa])\b',r'Consejer\1'),(r'\bConsello de Contas','Consejo de Cuentas'),(r'\bconsello da cultura galega','Consejo de la Cultura Gallega'),(r'\bConsello Galego de Relaci[óo]ns Laborais','Consejo Gallego de Relaciones Laborales'),(r'\bsociedade galega do medio ambiente','Sociedad Gallega del Medio Ambiente'),(r'\buniversidade senior','Universidad Sénior'),(r'\bvivendas\b','viviendas'),(r'\bXunta de Galiza','Xunta de Galicia'),(r"(?<!Federalistes d'Esquerres de )(?<!Emissions Digitals de )\bCatalunya\b(?! en Com)",'Cataluña')]
R+=[(r"^modul camping ubicat a camping mas sant josep\. santa cristina d'aro \(girona\)\. propietat 50%",'Módulo en el camping Mas Sant Josep, en Santa Cristina d’Aro (Girona). Propiedad del 50 %')]
R=[(re.compile(a,re.I),b) for a,b in R]; G={'Socialistes i Units per Avançar':'Socialistas','Junts per Catalunya':'Junts','Esquerra Republicana':'ERC','Mixt':'Mixto'}
NO={'u','id','url','src','foto','n','ap','lu','l','co','f','tb','pr'}; n=0
def cas(o,k=''):
    global n
    if isinstance(o,str):
        if k in NO or re.match(r'^(https?:|/)',o): return o
        x=F.get(o.strip(),o)
        if k=='g': x=G.get(x,x)
        for a,b in R:
            x=a.sub(lambda m:(lambda s:s[0].upper()+s[1:] if m.start()==0 else s)(m.expand(b)),x)
        n+=x!=o; return x
    if isinstance(o,list): return [cas(x,k) for x in o]
    if isinstance(o,dict): return {a:cas(v,a) for a,v in o.items()}
    return o
for f in sorted(glob.glob(D+'*.json')):
    b=os.path.basename(f)
    if b.startswith('escanos'): continue
    J=json.load(open(f)); a=json.dumps(J,ensure_ascii=False,separators=(',',':'))
    if b=='cataluna-15.json':
        for r in J:
            if BIO.get(r['id']): r['bio']=BIO[r['id']]
    J=cas(J); c=json.dumps(J,ensure_ascii=False,separators=(',',':'))
    if a!=c: open(f,'w').write(c)
print('castellano',n,'textos')
