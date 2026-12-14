"""Gera work/<slug>/index.html em inglês a partir do case em português do erosgomes-site.
Uso (na raiz do repo): python tools/i18n/apply.py mochon [strawplast ...]
Só troca texto em contexto (>texto<, ="texto", 'texto', "texto" em JS); CSS e animações ficam intactos."""
import sys, re, os, importlib.util, html as H
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "..", "erosgomes-site", "projetos")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

EMAIL = "eros.pgomes@gmail.com"
BASE = "https://portfolio.erosgomes.com.br"

def load(slug):
    spec = importlib.util.spec_from_file_location(slug, os.path.join(os.path.dirname(__file__), slug.replace("-", "_") + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def tr(src, table):
    # ordem: maiores primeiro, para frases longas não serem quebradas por palavras curtas
    for pt in sorted(table, key=len, reverse=True):
        en = table[pt]
        if pt == en: continue
        e = re.escape(pt)
        en_attr = en.replace('"', "&quot;")
        en_js = en.replace("'", "\\'")
        src = re.sub(r'(>\s*)' + e + r'(\s*<)', lambda m: m.group(1) + en + m.group(2), src)
        src = re.sub(r'(="\s*)' + e + r'(\s*")', lambda m: m.group(1) + en_attr + m.group(2), src)
        src = re.sub(r"(')" + e + r"(')", lambda m: m.group(1) + en_js + m.group(2), src)
        # texto encostado em tag inline (ex.: "Engenharia, vista como <em>")
        src = re.sub(r'(>\s*)' + e + r'(\s+<(?:em|span|s|small|b|i|br)\b)', lambda m: m.group(1) + en + m.group(2), src)
        src = re.sub(r'(</(?:em|span|s|small|b|i|a)>\s*)' + e + r'(\s*<)', lambda m: m.group(1) + en + m.group(2), src)
    return src

def build(slug):
    m = load(slug)
    src = open(os.path.join(SRC, slug, "index.html"), encoding="utf-8").read()
    i = common.ORDER.index(slug); n = len(common.ORDER)
    prev_s = common.ORDER[i - 1] if i > 0 else None
    next_s = common.ORDER[i + 1] if i < n - 1 else None

    src = src.replace('<html lang="pt-BR">', '<html lang="en">')
    src = re.sub(r"<title>.*?</title>", "<title>" + H.escape(m.TITLE) + "</title>", src, count=1, flags=re.S)
    src = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + H.escape(m.DESC) + '">', src, count=1)
    src = re.sub(r'<link rel="canonical" href="[^"]*">',
                 f'<link rel="canonical" href="{BASE}/work/{slug}/">\n<meta property="og:title" content="{H.escape(m.TITLE)}">\n<meta property="og:description" content="{H.escape(m.DESC)}">\n<meta property="og:image" content="{BASE}/assets/cases/{slug}.webp">\n<meta name="twitter:card" content="summary_large_image">', src, count=1)
    # cabeçalho
    src = re.sub(r'<nav aria-label="Principal">.*?</nav>',
                 '<nav aria-label="Main"><a href="/#work">Case studies</a><a href="/#other">Other work</a><a href="/#about">About</a></nav>', src, count=1, flags=re.S)
    src = re.sub(r'<a class="cta-topo" href="[^"]*"[^>]*>[^<]*</a>',
                 f'<a class="cta-topo" href="mailto:{EMAIL}">Get in touch →</a>', src, count=1)
    # folio
    src = re.sub(r'<div class="folio">.*?</div>',
                 f'<div class="folio"><a href="/#work">← Case studies</a><span>Case {i+1:02d} / {n:02d}</span></div>', src, count=1, flags=re.S)
    # rodapé: contato e navegação
    src = re.sub(r'<a class="grande" href="https://wa\.me/[^"]*" target="_blank" rel="noopener">', f'<a class="grande" href="mailto:{EMAIL}">', src)
    nav = f'<a href="/work/{prev_s}/">← {common.NAMES[prev_s]}</a>' if prev_s else '<a href="/#work">← All case studies</a>'
    nav += f'<a href="/work/{next_s}/">{common.NAMES[next_s]} →</a>' if next_s else '<a href="/#other">Other work →</a>'
    src = re.sub(r'<div class="navcase">.*?</div>', '<div class="navcase">\n        ' + nav + '\n      </div>', src, count=1, flags=re.S)

    for a, b in getattr(m, "RAW", []):
        if a not in src: print("  RAW não encontrado:", a[:70])
        src = src.replace(a, b)
    table = dict(common.T); table.update(m.T)
    src = tr(src, table)

    out = os.path.join(ROOT, "work", slug, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(src)
    # sobras: linhas com cara de português
    left = []
    for ln, line in enumerate(src.splitlines(), 1):
        if re.search(r"[ãõç]|\b(?:não|você|para|com|uma|das|dos|pelo|pela|sobre|quem|também)\b", line):
            if "<path" in line or "@font-face" in line: continue
            left.append(f"  {ln}: {line.strip()[:160]}")
    print(f"{slug}: ok, {len(left)} linhas suspeitas")
    print("\n".join(left[:80]))

if __name__ == "__main__":
    for s in sys.argv[1:]: build(s)
