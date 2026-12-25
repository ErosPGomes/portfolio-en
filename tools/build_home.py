"""Gera index.html (home generalista). Uso: python tools/build_home.py (na raiz do repo)."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
man = json.load(open(os.path.join(ROOT, "assets/work/manifest.json"), encoding="utf-8"))
EMAIL = "eros.pgomes@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/eros-pereira-rosa/"
CV = "assets/Erosnei_Pereira_Rosa_Resume.pdf"

CASES = [
  dict(slug="smalls", focus="100% 50%", line="House rules, written by the cat.",
       name="Smalls Freeze-dried Puffy Bird", short="Smalls Puffy Bird", disc="Concept · 3D · Product page · Meta Ads · Email · Film", year="2026",
       brief="A self-initiated DTC concept: Smalls' product page for its freeze-dried cat food shows the bag and two photos, with the facts inside closed accordions. Give the product a page, ads, emails and films with one idea.",
       idea="The cat owns the house, so the cat writes the rules. Some are about living with a cat, others lead to a fact about the food.",
       formats=["3D product", "Product page", "Desktop and mobile", "9 Meta ads", "Feed and Stories", "3 emails", "Two 15-second films", "Typeface"],
       thumbs=[("page", "Product page"), ("ad", "Meta ad"), ("film", "Film"), ("email", "Email")]),
  dict(slug="osea", focus="70% 50%", line="A seaweed oil that finally shows the seaweed.",
       name="OSEA Undaria Algae Body Oil", short="OSEA Body Oil", disc="Concept · 3D · Amazon A+ · Meta Ads · Email", year="2026",
       brief="A self-initiated DTC concept: the Amazon page for OSEA's fragrance-free body oil never shows the seaweed or a face. Put both on the page and keep every claim cosmetic.",
       idea="Backlit seaweed has the same color as the oil. Seaweed, bottle and skin share one late-sun beach across the Amazon page, ads and emails.",
       formats=["3D product", "3 Amazon A+ boards", "12 modules", "9 Meta ads", "Feed and Stories", "3 emails", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("oil", "Texture"), ("email", "Email")]),
  dict(slug="olly", focus="82% 50%", line="A jar you can finally read, carried through Amazon, ads, emails and video.",
       name="OLLY Women's Multi", disc="Concept · 3D · Amazon A+ · Meta Ads · Email · Video", year="2026",
       brief="A self-initiated DTC concept: the spin video on the Target listing scrambles the label, and the Amazon page shows other products. Sell the women's multivitamin and make its label readable.",
       idea="Rebuild the jar in Blender with the real label and use it everywhere: A+ modules, ads, emails and three videos, on the painted sets from OLLY's own films.",
       formats=["3D product", "3 Amazon A+ boards", "12 modules", "9 Meta ads", "Feed and Stories", "3 emails", "Three 15-second videos", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("video", "Video"), ("email", "Email")]),
  dict(slug="seed", focus="78% 60%", line="An Amazon page that keeps the science and adds the people.",
       name="Seed DS-01", disc="Concept · Amazon A+ · Meta Ads · Email · Video", year="2026",
       brief="A self-initiated DTC concept: Seed's Amazon page for its daily probiotic explains the science well but shows no people. Redesign it without losing the evidence.",
       idea="Keep Seed's green and add a person, plants and the pomegranate that is the real prebiotic. In the video, 24 seeds turn into the 24 strains.",
       formats=["3 Amazon A+ boards", "14 modules", "9 Meta ads", "Feed and Stories", "3 emails", "15-second video", "Storyboard", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("video", "Video"), ("email", "Email")]),
  dict(slug="goli", focus="85% 50%", line="A purple dream world built around the real bottle.",
       name="Goli Dreamy Sleep", disc="Concept · Amazon A+ · Meta Ads · Email", year="2026",
       brief="A self-initiated DTC concept: take one product of a brand that already exists, a sleep gummy, and build everything that sells it, in the brand's current look and within supplement claim rules.",
       idea="A soft purple dream world made with the real bottle. The wine-red gummy is the only warm spot in every frame, and product shots alternate with text so the page keeps breathing.",
       formats=["3 Amazon A+ boards", "13 modules", "9 Meta ads", "Feed and Stories", "3 emails", "Icon set", "AI asset library", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("stories", "Stories"), ("email", "Email")]),
  dict(slug="strawplast", focus="50% 50%", line="Disposable cutlery dressed like steakhouse gear.",
       name="Strawplast", disc="Product packaging · Retail · Launch", year="2023",
       brief="Heavy-duty black cutlery for barbecues sat on the same shelf as cheap, clear party disposables. The pack had to prove strength before anyone touched it.",
       idea="Dress it like steakhouse gear: a crest-style seal, charred wood and bronze, and a clear window where the black cutlery shows its thickness.",
       formats=["Seal", "Packaging family", "Die lines", "Shipping boxes that become displays", "Sales folder", "Key visual", "Social launch"],
       thumbs=[("p04_faca_kitbox", "Die line"), ("g11", "Retail display"), ("p07_folder_spread", "Sales folder"), ("g08", "Product family")]),
  dict(slug="miraculuz", focus="50% 40%", line="A new name and a new brand for a seven-year-old bakery.",
       name="Miraculuz", disc="Product brand · Packaging · Social", year="2023–24",
       brief="A seven-year-old bakery had outgrown its look. It needed a name that told the founder's story and a brand that stood out from a market of browns and pastels.",
       idea="Miraculum (Latin for miracle) + Luz, the founder's last name and the word for light. A star dots the i, and the palette comes from light through a prism.",
       formats=["Naming", "Logo, monogram and seal", "Brand guide", "A4 menu", "Boxes, bags and stickers", "Uniforms", "Shop concept", "Instagram grid"],
       thumbs=[("m1_cardapio_mockup", "Menu"), ("03_cake_box_set_4x5", "Packaging"), ("p07_grid_redes", "Social grid"), ("p03_padrao", "Pattern")]),
  dict(slug="copagro", focus="50% 50%", line="A rice cooperative from 1967, made current on the shelf.",
       name="Copagro", disc="Consumer packaging · Shelf · Campaign", year="2023",
       brief="A rice cooperative founded in 1967 needed to look current on the shelf without losing the trust of its 190 members and its long-time customers.",
       idea="The C wraps around the O: the cooperative around its member, the husk around the seed. The gap in the C stands for free membership.",
       formats=["12 logo versions", "Pattern", "Rice packaging", "Shelf strips", "Billboards", "Trade-fair booth", "Fleet", "Stationery", "Giveaways"],
       thumbs=[("p07_embalagens", "Packaging"), ("outdoor_arroz", "Billboard"), ("09_stand", "Trade fair"), ("08_papelaria", "Stationery")]),
  dict(slug="mochon", focus="50% 50%", line="A glass engineering company that people took for pest control.",
       name="Mochon", disc="Research · Naming · Identity · Rollout", year="2024",
       brief="A glass engineering company was read as a regular glazier. In a survey, 42 people looked at its old logo and not one said glass. Several said pest control.",
       idea="Drop “Resolve” from the name and sell thinking before glass. The symbol is one line that draws a tilted pane and the letters M and N.",
       formats=["Survey", "Naming", "Positioning", "Logo", "41-page brand guide", "Stationery", "Uniforms", "Fleet wraps", "Trade-show booth", "Manifesto film"],
       thumbs=[("g03", "Stationery"), ("r_gol_foto", "Fleet"), ("g05", "Booth"), ("r_man01_capa", "Brand guide")]),
  dict(slug="happy-kids", focus="60% 40%", line="One school brand for the parents and for the kids.",
       name="Happy Kids", disc="Visual identity · Environment", year="2021",
       brief="An early-learning school needed one brand for two audiences: reassuring for the parents who choose it, playful enough to belong to the kids.",
       idea="A dolphin, the local animal, jumps out of a circle at sunrise. A kit of geometric pieces builds patterns the way kids build with blocks.",
       formats=["Symbol and logo", "Color system", "Two patterns", "Uniforms", "Stationery and badges", "Signage and murals", "Social templates"],
       thumbs=[("13_papelaria-sistema", "Stationery"), ("03_flatlay-uniformes", "Uniforms"), ("22_corredor", "Signage"), ("05_mochila-hero-amarelo", "Kids' gear")]),
]

# (chave do manifesto, titulo por setor, formatos, 3 pecas da capa: esquerda, centro, direita)
SOCIAL = [
  ("nursing", "Career program for nurses", "Webinar ads, carousels, reels", ("s12", "s13", "s15")),
  ("pet", "Veterinary hospital", "Health plan campaign", ("s08", "s09", "s10")),
  ("saas", "SEO software", "3D ad system", ("s08", "s11", "s13")),
  ("pediatric", "Pediatric therapy center", "Ads, carousels", ("s07", "s02", "s03")),
  ("education", "After-school tutoring", "Seasonal campaigns, motion", ("s14", "s15", "s05")),
  ("hospitality", "Fine-dining restaurant", "Private events campaign", ("s05", "s04", "s01")),
]
WEB_PEEK = ("p13", "p05", "p18", "p09")

def peek(key, f):
    """Miniatura leve (640 px) das pecas que aparecem nas capas."""
    rel = f"assets/other/peek-{key}-{f}.webp"
    dst = os.path.join(ROOT, rel)
    if not os.path.exists(dst):
        from PIL import Image
        im = Image.open(os.path.join(ROOT, f"assets/work/{key}/{f}.webp")).convert("RGB")
        im.thumbnail((640, 800)); im.save(dst, quality=84, method=6)
    return rel

def gallery(key, cap):
    out = []
    for it in man[key]:
        if it["type"] == "video":
            out.append(f'<a hidden data-group="o-{key}" data-video="assets/work/{it["src"]}" data-full="assets/work/{it["poster"]}" data-cap="{E(cap)}" href="assets/work/{it["src"]}"></a>')
        else:
            full = it["src"].replace(".webp", "_full.webp") if key == "web" else it["src"]
            if key == "web" and not os.path.exists(os.path.join(ROOT, "assets/work", full)): full = it["src"]
            out.append(f'<a hidden data-group="o-{key}" data-full="assets/work/{full}" data-cap="{E(cap)}" data-alt="{E(cap)}" href="assets/work/{full}"></a>')
    return "".join(out)

HERO_SWAP = {"strawplast": 1, "mochon": 4}

def hero_sets():
    """Um conjunto por case: a capa e quatro formatos da mesma marca."""
    sets = bars = ""
    for i, c in enumerate(CASES):
        files = [(f'assets/cases/{c["slug"]}.webp', c["focus"])] + [(f'assets/cases/thumbs/{c["slug"]}-{f}.webp', "50% 50%") for f, _ in c["thumbs"]]
        if c["slug"] in HERO_SWAP:   # miniatura propria do topo no lugar de uma que perde leitura em tamanho pequeno
            n = HERO_SWAP[c["slug"]]; files[n] = (f'assets/cases/thumbs/{c["slug"]}-hero.webp', "50% 50%")
        attr = "src" if i == 0 else "data-src"
        tiles = "".join(f'<span class="tile t{n}"><img {attr}="{f}" alt="" style="object-position:{pos}"></span>' for n, (f, pos) in enumerate(files))
        on = " on" if i == 0 else ""
        tab = "" if i == 0 else ' tabindex="-1" aria-hidden="true"'
        sets += f'<a class="set{on}" href="work/{c["slug"]}/" data-name="{E(c.get("short", c["name"]))}" aria-label="{E(c["name"])} case study"{tab}>{tiles}</a>'
        bars += f'<button type="button" class="{on.strip()}" aria-label="Show {E(c["name"])}"><i></i></button>'
    return sets, bars

def case_card(i, c):
    wide = i in (1, 4, 7, 10)
    return f'''
<a class="card rv{' wide' if wide else ''}" href="work/{c["slug"]}/">
  <span class="cover"><img src="assets/cases/{c["slug"]}.webp" alt="" loading="lazy" style="object-position:{c["focus"]}"></span>
  <span class="cap"><b>{E(c["name"])}</b><span class="yr">{E(c["year"])}</span><span class="line">{E(c["line"])}</span><span class="disc">{E(c["disc"])}</span></span>
</a>'''

def others():
    cards = hidden = ""
    for key, title, fm, trio in SOCIAL:
        first = man[key][0]
        full = first["src"] if first["type"] == "img" else first["poster"]
        imgs = "".join(f'<img src="{peek(key, f)}" alt="" loading="lazy">' for f in trio)
        cards += f'<button class="set-card rv k-{key}" type="button" data-group="o-{key}" data-full="assets/work/{full}" data-cap="{E(title)}" aria-label="Open gallery: {E(title)}"><span class="panel">{imgs}</span><span class="cap"><b>{E(title)}</b><span class="yr">{len(man[key])} pieces</span><span class="disc">{E(fm)}</span></span></button>'
        g = gallery(key, title); hidden += g[g.find("</a>") + 4:]   # a primeira peca ja e o botao
    title = "Landing pages and websites"
    imgs = "".join(f'<img src="{peek("web", f)}" alt="" loading="lazy">' for f in WEB_PEEK)
    cards += f'<button class="set-card web rv" type="button" data-group="o-web" data-full="assets/work/web/p01_full.webp" data-cap="{title}" aria-label="Open gallery: {title}"><span class="panel">{imgs}</span><span class="cap"><b>{title}</b><span class="yr">{len(man["web"])} pages</span><span class="disc">Designed and built, desktop and mobile</span></span></button>'
    g = gallery("web", title); hidden += g[g.find("</a>") + 4:]
    return cards, hidden

def page():
    sets, bars = hero_sets()
    cases = "".join(case_card(i + 1, c) for i, c in enumerate(CASES))
    cards, hidden = others()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Erosnei Pereira Rosa · Graphic Designer for product brands &amp; e-commerce</title>
<meta name="description" content="Portfolio of Erosnei Pereira Rosa, graphic designer for product brands and e-commerce: Amazon A+ and product pages, Meta ads, email and motion for DTC, plus packaging, brand identity and retail. Ten case studies from brief to every format. Remote, GMT-3.">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/">
<meta property="og:title" content="Erosnei Pereira Rosa · Graphic Designer for product brands &amp; e-commerce">
<meta property="og:description" content="Amazon A+ pages, Meta ads, packaging and brand identity for product brands. Ten case studies, from the brief to every format.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://portfolio.erosgomes.com.br/">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/smalls-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-48.png" sizes="48x48">
<link rel="apple-touch-icon" href="favicon-180.png">
<link rel="preload" href="assets/fonts/libre-franklin-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="home.css?v=12">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Erosnei Pereira Rosa","alternateName":"Eros","jobTitle":"Graphic Designer, product brands and e-commerce","url":"https://portfolio.erosgomes.com.br/","email":"mailto:{EMAIL}","sameAs":["{LINKEDIN}"],"knowsAbout":["Brand identity","Packaging design","Editorial design","Typography","Print production","Signage","Campaign design"]}}</script>
</head>
<body>
<a class="skip" href="#work">Skip to case studies</a>
<header class="top"><div class="wrap">
  <a class="logo" href="#top">Erosnei Pereira Rosa</a>
  <nav class="nav" aria-label="Main">
    <a href="#work">Case studies</a><a href="#other">Other work</a><a href="#about">About</a>
    <a class="btn small" href="mailto:{EMAIL}">Get in touch</a>
  </nav>
</div></header>

<main id="top">
<section class="hero"><div class="wrap">
  <div class="stage" id="stage">{sets}</div>
  <div class="say">
    <h1>From the brief to every format.</h1>
    <p>I’m Erosnei, a graphic designer for product brands and <span class="nb">e-commerce</span>. I find one idea and carry it from the pack to the ad.</p>
    <div class="cta"><a class="btn" href="#work">See the case studies</a><a class="btn soft" href="{CV}" download>Résumé</a></div>
  </div>
  <div class="now" id="now"><a href="work/{CASES[0]["slug"]}/">{E(CASES[0].get("short", CASES[0]["name"]))}</a><div class="bars">{bars}</div><button type="button" class="pause" aria-label="Pause slideshow" aria-pressed="false"><svg viewBox="0 0 12 12" aria-hidden="true"><path class="p1" d="M3 2v8M9 2v8" stroke="currentColor" stroke-width="2"/><path class="p2" d="M3 1.5l7 4.5-7 4.5z" fill="currentColor"/></svg></button></div>
</div></section>

<section class="sec" id="work"><div class="wrap">
  <div class="head"><h2>Case studies</h2><p>Five DTC concepts for pet food, skincare and supplement brands, then packaging, retail and identity work for five clients.</p></div>
  <div class="cards">{cases}</div>
</div></section>

<section class="sec" id="reel"><div class="wrap">
  <div class="head"><h2>Showreels</h2><p>Two short films, one for product and brand work, one for ads and motion.</p></div>
  <div class="reels">
    <figure class="rv"><video class="reel" controls playsinline preload="none" poster="assets/reel/brand-product-poster.jpg" width="1280" height="720" aria-label="Showreel: Brand &amp; product"><source src="assets/reel/brand-product-720.mp4" type="video/mp4"></video><figcaption class="cap"><b>Brand &amp; product</b><span class="yr">2026</span><span class="disc">Eight product and brand case studies, from three self-initiated DTC concepts to packaging, retail and identity, plus landing pages. 58 seconds, with sound.</span></figcaption></figure>
    <figure class="rv"><video class="reel" controls playsinline preload="none" poster="assets/reel/ads-motion-poster.jpg" width="1280" height="720" aria-label="Showreel: Ads &amp; motion"><source src="assets/reel/ads-motion-720.mp4" type="video/mp4"></video><figcaption class="cap"><b>Ads &amp; motion</b><span class="yr">2026</span><span class="disc">Films, feed ads and stories for three self-initiated DTC concepts, then campaign work for five clients. 40 seconds, with sound.</span></figcaption></figure>
  </div>
</div></section>

<section class="sec" id="other"><div class="wrap">
  <div class="head"><h2>Campaigns and pages</h2><p>Recent work for agencies, named by sector. Click a set to see every piece.</p></div>
  <div class="sets">{cards}</div>
  {hidden}
</div></section>

<section class="sec" id="process"><div class="wrap">
  <div class="head"><h2>How I work</h2><p>The same four steps, whether the output is a logo, a box or a trade-show booth.</p></div>
  <ol class="steps rv">
    <li><b>Read the brief</b><p>I talk to the client, look at the shelf and the competition, and test what exists. At Mochon, a 42-person survey showed the old logo said “pest control”.</p></li>
    <li><b>Find one idea</b><p>One idea strong enough to carry every piece: a line that is also a pane of glass, a star that is also a last name.</p></li>
    <li><b>Build the system</b><p>Grid, type, color, pattern and rules, written into a guide so other people can use the brand without me in the room.</p></li>
    <li><b>Roll it out</b><p>Packaging, print, signage, fleet, decks and social, each built from production files with die lines, bleed and seal zones.</p></li>
  </ol>
</div></section>

<section class="sec" id="about"><div class="wrap about">
  <figure class="rv"><img src="assets/eros-retrato.webp" alt="Portrait of Erosnei Pereira Rosa" loading="lazy"></figure>
  <div class="txt rv">
    <h2>I make product brands work on the shelf, in the feed and everywhere in between.</h2>
    <p>I’ve been a designer since 2010. I started in-house at a hospital, where I led the creative team and designed the fundraising decks. Then I spent several years as Senior Art Director and Creative Lead at an agency, leading a team of five designers on work for clients such as Santander and Cencosud.</p>
    <p>Today I run Cross Design Studio, my brand identity practice, where five of the case studies above were made (the other five are self-initiated DTC concepts). I also design campaign and social work for a growth marketing agency. I’m looking for a remote role with a team in the US, Canada or Europe, full-time or on contract.</p>
    <dl class="facts">
      <div><dt>10+</dt><dd>years for brands, agencies and in-house teams</dd></div>
      <div><dt>R$5M+</dt><dd>raised with the help of decks I designed</dd></div>
      <div><dt>1,000+</dt><dd>final pieces in 8 months for 40+ accounts</dd></div>
    </dl>
  </div>
  <div class="cols rv">
    <div><h3>Disciplines</h3><ul><li>Packaging and die lines</li><li>Brand identity and guides</li><li>Retail, POS and print</li><li>Product imagery and compositing</li><li>Ads, landing pages, social and motion</li></ul></div>
    <div><h3>Tools</h3><ul><li>Illustrator, InDesign, Photoshop</li><li>Figma</li><li>After Effects, Premiere Pro</li><li>Remotion (video in code)</li><li>Firefly, Gemini, ChatGPT, Claude</li></ul></div>
    <div><h3>Working with me</h3><ul><li>GMT-3, full overlap with US Eastern</li><li>English: advanced (C1)</li><li>Portuguese: native</li><li>Full-time, or contract via Deel / Remote</li><li>Bachelor’s in Advertising</li></ul></div>
  </div>
</div></section>

<section class="sec contact" id="contact"><div class="wrap">
  <h2>Have a brief? Let’s talk.</h2>
  <p>Open to remote full-time and contract roles: graphic designer for <span class="nb">e-commerce</span> and DTC brands, packaging designer, brand designer or art director.</p>
  <div class="cta"><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a><a class="btn soft" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn soft" href="{CV}" download>Résumé (PDF)</a></div>
</div></section>
</main>
<footer><div class="wrap"><span>© 2026 Erosnei Pereira Rosa</span><span>Mockup images are marked on each case page.</span></div></footer>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Image viewer">
  <button class="x" aria-label="Close">✕</button><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button>
  <figure></figure>
</div>
<script src="app.js?v=3" defer></script>
<script src="hero.js?v=2" defer></script>
</body>
</html>
'''

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n").write(page())
print("index.html ok")
