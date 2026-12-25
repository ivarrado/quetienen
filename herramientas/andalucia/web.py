import re,subprocess,html,sys,time
B='https://www.parlamentodeandalucia.es/webdinamica/portal-web-parlamento/composicionyfuncionamiento/'
def get(u,f):
    subprocess.run(['curl','-sS','-L','-m','50','-b','./ck','-c','./ck','-o','./w/'+f,u if u.startswith('http') else B+u]); time.sleep(.4)
    b=open('./w/'+f,'rb').read(); 
    try: return b.decode('utf8')
    except: return b.decode('latin-1')
def links(h): return [(html.unescape(u),html.unescape(re.sub(r'<[^>]+>|\s+',' ',t)).strip()) for u,t in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',h,re.S)]
def text(h):
    h=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->','',h,flags=re.S); h=re.sub(r'</?(p|div|li|tr|h\d|br|td|th|ul|table)[^>]*>','\n',h); h=html.unescape(re.sub(r'<[^>]+>',' ',h)); return re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t\xa0]+',' ',h))
