# Nombres de lugares en castellano (Gerona, Lérida, La Coruña...). Va al final de todo.sh, porque los cálculos usan los nombres oficiales; con «vuelta» los deja como estaban y va al principio.
import json,re,os,glob,sys
D=os.path.dirname(os.path.abspath(__file__))+'/../data/'
P={'Girona':'Gerona','Lleida':'Lérida','A Coruña':'La Coruña','Ourense':'Orense','Bizkaia':'Vizcaya','Gipuzkoa':'Guipúzcoa','Illes Balears':'Islas Baleares'}
PT={'Comuns':'Comunes','Aliança':'Alianza'}
if 'vuelta' in sys.argv: P={b:a for a,b in P.items()}; PT={b:a for a,b in PT.items()}
R=[(r'\bGirona\b','Gerona'),(r'\bLleida\b','Lérida'),(r'\b(de|en|a|A|por) A Coruña\b',r'\1 La Coruña'),(r'\bA Coruña\b','La Coruña'),(r'\bA coruña\b','La Coruña'),(r'\bOurense\b','Orense'),(r'\bBizkaia\b(?! Kopuru)','Vizcaya'),(r'\bGipuzkoa\b','Guipúzcoa'),
(r"\b(?:de les|de las) Illes Balears\b",'de las Islas Baleares'),(r'\blas Illes Balears\b','las Islas Baleares'),(r'\billes balears\b','Islas Baleares'),(r'\bIlles Balears\b','Islas Baleares'),
(r"\b(la )?Seu d['’]Urgell",'Seo de Urgel'),(r"\bl['’]Hospitalet\b",'Hospitalet'),(r"\bl['’](Albi|Aldea|Escala|Arboç)\b",r'La \1'),(r'\bles Borges del Camp\b','Las Borjas del Campo'),(r'\bVilanova i la Geltr[uú]\b','Villanueva y Geltrú'),
(r'\bBaix Llobregat','Bajo Llobregat'),(r'\bBaix Camp\b','Bajo Campo'),(r'\bAlt Camp\b','Alto Campo'),(r'\bBaix Ebre\b','Bajo Ebro'),(r'\bTerres de l[’\']Ebre\b','Tierras del Ebro'),(r'\bAlt Empordà','Alto Ampurdán'),(r'\bBaix Empordà','Bajo Ampurdán'),(r'\bAlt Penedès','Alto Penedés'),(r'\bBaix Penedès','Bajo Penedés'),(r'\bPenedès','Penedés'),(r'\bAlt Urgell','Alto Urgel'),(r'\bAlta Ribagorça','Alta Ribagorza'),(r'\bCamp de Tarragona','Campo de Tarragona'),
(r'\bVallès\b','Vallés'),(r'\bTarragonès\b','Tarragonés'),(r'\bRipollès\b','Ripollés'),(r'\bMoianès\b','Moyanés'),(r'\bGironès\b','Gironés'),(r'\bSegrià\b','Segriá'),(r'\bAnoia\b','Noya'),(r'\bValència\b','Valencia'),(r'\bCornellà\b','Cornellá'),(r'\bSabadell Sud\b','Sabadell Sur'),
(r'Hospital de Santo Pablo','Hospital de la Santa Cruz y San Pablo'),(r'Restaurando Nelson','Restaurante Nelson'),(r'Trabajó al Restaurante','Trabajó en el Restaurante'),(r'San Miquel de los Sants','San Miguel de los Santos'),(r'\bconveni especial','convenio especial'),(r'Convergència Democrática','Convergencia Democrática'),(r'música al Conservatorio','música en el Conservatorio'),(r'\bAudioviduals','Audiovisuales'),(r'Medianos Audiov','Medios Audiov'),(r'Compromís Verd','Compromiso Verde'),(r'Valors, Compromís y Liderazgo','Valores, Compromiso y Liderazgo'),(r'Estudis\b','Estudios'),(r'\bGovern\b','Gobierno')]
R=[(re.compile(a),b) for a,b in R]; TX={'d','o','oc','bio','no','l','ob','t','cargo','g'}
def f(x,k):
    if isinstance(x,str):
        if k in('p','pr','r'): return P.get(x,x)
        if k in('pt','t') and x in PT: return PT[x]
        if 'vuelta' in sys.argv or k not in TX or x.startswith(('/','http')): return x
        for a,b in R: x=a.sub(b,x)
        return x
    if isinstance(x,list): return [f(y,k) for y in x]
    if isinstance(x,dict): return {a:f(v,a) for a,v in x.items()}
    return x
for a in sorted(glob.glob(D+'*.json')):
    s=open(a).read(); c=json.dumps(f(json.loads(s),''),ensure_ascii=False,separators=(',',':'))
    if c!=s: open(a,'w').write(c)
