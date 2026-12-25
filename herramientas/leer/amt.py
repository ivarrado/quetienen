import re
def norm(s):
    s=s.replace('O','0') if re.fullmatch(r"[\dO.,'’ ´`€E]+",s) else s
    return s
NUM=re.compile(r"\d[\d.,'’´` ]*")
def parse(tok):
    """devuelve float o None para un token numerico con formato español irregular"""
    t=re.sub(r"[ ]","",tok).strip(".,'’´`"); t=re.sub(r"[’´`]","'",t)
    if not re.search(r'\d',t): return None
    m=re.fullmatch(r"(\d{1,3}(?:[.,']\d{3})*|\d+)(?:([.,'])(\d{1,2}))?",t)
    if m:
        return float(re.sub(r'\D','',m.group(1))+('.'+m.group(3) if m.group(3) else ''))
    m=re.fullmatch(r"(\d+)[.,'](\d{3})",t)
    if m: return float(m.group(1)+m.group(2))
    m=re.fullmatch(r"([\d.,']+)[.,'](\d{1,2})",t)
    if m: return float(re.sub(r'\D','',m.group(1))+'.'+m.group(2))
    return float(re.sub(r'\D','',t)) if re.search(r'\d',t) else None
def amounts(s):
    out=[]
    for l in s.split('\n'):
        l=norm(l.strip())
        l=re.sub(r'(\d)\s*[Ee€]\b',r'\1€',l); l=re.sub(r"(?<=\d) (?=\d{3}\b)",'.',l) if re.fullmatch(r"\d{1,3}( \d{3})+([.,']\d{1,2})?\s*€?",l) else l
        l=re.sub(r"([.,'’]) (?=\d)",r'\1',l); l=re.sub(r"(?<=\d) ([.,'’]\d)",r'\1',l)
        for m in NUM.finditer(l):
            v=parse(m.group(0))
            if v is not None: out.append((v,l[m.end():m.end()+22].strip(),l[max(0,m.start()-12):m.start()].strip()))
    return out
