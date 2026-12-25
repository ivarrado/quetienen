import re,os,json,subprocess,glob
from concurrent.futures import ThreadPoolExecutor
J=json.load(open('andalucia-13.json')); B='https://www.parlamentodeandalucia.es/webdinamica/portal-web-parlamento/utilidades/graficos.do?contenido=plenoescindividual&nlegis=13&codmie='
def g(c):
    f=f'esc/{c}.svg'
    if not os.path.exists(f) or os.path.getsize(f)<500: subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0','-o',f,B+str(c)])
with ThreadPoolExecutor(3) as x: list(x.map(g,[r['co'] for r in J]))
