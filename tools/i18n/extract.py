"""Extrai strings traduzíveis de uma página de case (texto, atributos, strings JS).
Uso: python extract.py <index.html> <saida.json>"""
import sys, json, re
from html.parser import HTMLParser
src = open(sys.argv[1], encoding='utf-8').read()
out = []
seen = set()
def add(s):
    s = s.strip()
    if not s or s in seen: return
    if not re.search(r'[A-Za-zÀ-ú]{2,}', s): return
    seen.add(s); out.append(s)
ATTRS = {'alt','aria-label','title','content','placeholder','data-cap','data-tag','data-dif','data-t','data-x','data-txt','data-tit','label'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.stack=[]
    def handle_starttag(s, tag, attrs):
        s.stack.append(tag)
        for k,v in attrs:
            if v and (k in ATTRS or (k.startswith('data-') and re.search(r'[a-zà-ú]{3,} [a-zà-ú]{2,}', v))): add(v)
    def handle_endtag(s, tag):
        if s.stack and s.stack[-1]==tag: s.stack.pop()
    def handle_data(s, d):
        if s.stack and s.stack[-1] in ('style','script'):
            if s.stack[-1]=='script':
                for m in re.finditer(r"(['\"`])((?:(?!\1).){3,}?)\1", d):
                    t=m.group(2)
                    if re.search(r'[a-zà-ú]{3,}[ ,.]', t) and not re.search(r'^[\w.#\[\]=:\-\s>*,()"]+$', t) or re.search(r'[ãçõáéíóúâêô]', t): add(t)
            return
        if s.stack and s.stack[-1] in ('path','defs'): return
        add(d)
P().feed(src)
json.dump(out, open(sys.argv[2],'w',encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out), sum(len(x) for x in out))
