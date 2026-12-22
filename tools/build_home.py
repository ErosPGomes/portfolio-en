"""Gera index.html (home generalista). Uso: python tools/build_home.py (na raiz do repo)."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
man = json.load(open(os.path.join(ROOT, "assets/work/manifest.json"), encoding="utf-8"))
EMAIL = "eros.pgomes@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/eros-pereira-rosa/"
CV = "assets/Erosnei_Pereira_Rosa_Resume.pdf"

CASES = [
  dict(slug="olly", name="OLLY Women's Multi", disc="Concept · 3D · Amazon A+ · Meta Ads · Email · Video", year="2026",
       brief="A self-initiated DTC concept: the spin video on the Target listing scrambles the label, and the Amazon page shows other products. Sell the women's multivitamin and make its label readable.",
       idea="Rebuild the jar in Blender with the real label and use it everywhere: A+ modules, ads, emails and three videos, on the painted sets from OLLY's own films.",
       formats=["3D product", "3 Amazon A+ boards", "12 modules", "9 Meta ads", "Feed and Stories", "3 emails", "Three 15-second videos", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("video", "Video"), ("email", "Email")]),
  dict(slug="seed", name="Seed DS-01", disc="Concept · Amazon A+ · Meta Ads · Email · Video", year="2026",
       brief="A self-initiated DTC concept: Seed's Amazon page for its daily probiotic explains the science well but shows no people. Redesign it without losing the evidence.",
       idea="Keep Seed's green and add a person, plants and the pomegranate that is the real prebiotic. In the video, 24 seeds turn into the 24 strains.",
       formats=["3 Amazon A+ boards", "14 modules", "9 Meta ads", "Feed and Stories", "3 emails", "15-second video", "Storyboard", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("video", "Video"), ("email", "Email")]),
  dict(slug="goli", name="Goli Dreamy Sleep", disc="Concept · Amazon A+ · Meta Ads · Email", year="2026",
       brief="A self-initiated DTC concept: take one product of a brand that already exists, a sleep gummy, and build everything that sells it, in the brand's current look and within supplement claim rules.",
       idea="A soft purple dream world made with the real bottle. The wine-red gummy is the only warm spot in every frame, and product shots alternate with text so the page keeps breathing.",
       formats=["3 Amazon A+ boards", "13 modules", "9 Meta ads", "Feed and Stories", "3 emails", "Icon set", "AI asset library", "Claim compliance"],
       thumbs=[("aplus", "Amazon A+"), ("ad", "Meta ad"), ("stories", "Stories"), ("email", "Email")]),
  dict(slug="strawplast", name="Strawplast", disc="Product packaging · Retail · Launch", year="2023",
       brief="Heavy-duty black cutlery for barbecues sat on the same shelf as cheap, clear party disposables. The pack had to prove strength before anyone touched it.",
       idea="Dress it like steakhouse gear: a crest-style seal, charred wood and bronze, and a clear window where the black cutlery shows its thickness.",
       formats=["Seal", "Packaging family", "Die lines", "Shipping boxes that become displays", "Sales folder", "Key visual", "Social launch"],
       thumbs=[("p04_faca_kitbox", "Die line"), ("g11", "Retail display"), ("p07_folder_spread", "Sales folder"), ("g08", "Product family")]),
  dict(slug="miraculuz", name="Miraculuz", disc="Product brand · Packaging · Social", year="2023–24",
       brief="A seven-year-old bakery had outgrown its look. It needed a name that told the founder's story and a brand that stood out from a market of browns and pastels.",
       idea="Miraculum (Latin for miracle) + Luz, the founder's last name and the word for light. A star dots the i, and the palette comes from light through a prism.",
       formats=["Naming", "Logo, monogram and seal", "Brand guide", "A4 menu", "Boxes, bags and stickers", "Uniforms", "Shop concept", "Instagram grid"],
       thumbs=[("m1_cardapio_mockup", "Menu"), ("03_cake_box_set_4x5", "Packaging"), ("p07_grid_redes", "Social grid"), ("p03_padrao", "Pattern")]),
  dict(slug="copagro", name="Copagro", disc="Consumer packaging · Shelf · Campaign", year="2023",
       brief="A rice cooperative founded in 1967 needed to look current on the shelf without losing the trust of its 190 members and its long-time customers.",
       idea="The C wraps around the O: the cooperative around its member, the husk around the seed. The gap in the C stands for free membership.",
       formats=["12 logo versions", "Pattern", "Rice packaging", "Shelf strips", "Billboards", "Trade-fair booth", "Fleet", "Stationery", "Giveaways"],
       thumbs=[("p07_embalagens", "Packaging"), ("outdoor_arroz", "Billboard"), ("09_stand", "Trade fair"), ("08_papelaria", "Stationery")]),
  dict(slug="mochon", name="Mochon", disc="Research · Naming · Identity · Rollout", year="2024",
       brief="A glass engineering company was read as a regular glazier. In a survey, 42 people looked at its old logo and not one said glass. Several said pest control.",
       idea="Drop “Resolve” from the name and sell thinking before glass. The symbol is one line that draws a tilted pane and the letters M and N.",
       formats=["Survey", "Naming", "Positioning", "Logo", "41-page brand guide", "Stationery", "Uniforms", "Fleet wraps", "Trade-show booth", "Manifesto film"],
       thumbs=[("g03", "Stationery"), ("r_gol_foto", "Fleet"), ("g05", "Booth"), ("r_man01_capa", "Brand guide")]),
  dict(slug="happy-kids", name="Happy Kids", disc="Visual identity · Environment", year="2021",
       brief="An early-learning school needed one brand for two audiences: reassuring for the parents who choose it, playful enough to belong to the kids.",
       idea="A dolphin, the local animal, jumps out of a circle at sunrise. A kit of geometric pieces builds patterns the way kids build with blocks.",
       formats=["Symbol and logo", "Color system", "Two patterns", "Uniforms", "Stationery and badges", "Signage and murals", "Social templates"],
       thumbs=[("13_papelaria-sistema", "Stationery"), ("03_flatlay-uniformes", "Uniforms"), ("22_corredor", "Signage"), ("05_mochila-hero-amarelo", "Kids' gear")]),
]

# disciplina -> {slug: nota}
MATRIX_COLS = ["Strategy & naming", "Identity system", "Packaging", "Print & editorial", "Signage & space", "Social & motion"]
MATRIX = {
  "mochon":     ["Survey, renaming", "Logo, guide", None, "Guide, stationery", "Booth, fleet, office", "Manifesto film"],
  "strawplast": ["Brand language", "Line seal", "Full line", "Sales folder", "Retail displays", "Launch posts"],
  "miraculuz":  ["Naming", "Logo, monogram", "Boxes, bags", "Menu", "Shop concept", "Instagram grid"],
  "copagro":    ["Archetype", "12 versions", "Rice range", "Billboards", "Fair, fleet", "Stories"],
  "happy-kids": [None, "Symbol, patterns", None, "Stationery", "Signage, murals", "Templates"],
  "goli":       ["Verbal strategy", None, None, "Emails", None, "A+, Meta ads"],
  "olly":       ["Verbal strategy", None, None, "Emails", None, "3D, A+, ads, videos"],
  "seed":       ["Verbal strategy", None, None, "Emails", None, "A+, ads, video"],
}

SOCIAL = [  # (chave do manifesto, título por setor, formatos)
  ("ai", "Product photo to finished ad", "Phone photo → cut-out → scene → ad"),
  ("torkair", "Power tools retailer", "Weekly product promos · Reels"),
  ("nursing", "Career program for nurses", "Webinar ads · Carousels · Reels"),
  ("aesthetics", "Aesthetics clinic", "Premium treatment ads"),
  ("pediatric", "Pediatric therapy center", "Ads · Carousels"),
  ("legal", "Business debt lawyer", "Ads · Carousel series · Reels"),
  ("pelvic", "Pelvic health clinic", "Lead-gen ads · Reels"),
  ("pet", "Veterinary hospital", "Health plan campaign"),
  ("saas", "SEO software", "3D ad system"),
  ("hospitality", "Fine-dining restaurant", "Private events campaign"),
  ("education", "After-school tutoring", "Seasonal campaigns · Motion"),
]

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

def case_block(i, c):
    th = "".join(f'<figure><img src="assets/cases/thumbs/{c["slug"]}-{f}.webp" width="640" height="480" loading="lazy" alt="{E(c["name"])}: {E(lbl.lower())}"><figcaption>{E(lbl)}</figcaption></figure>' for f, lbl in c["thumbs"])
    fm = " ".join(f"<span>{E(x)}</span>" for x in c["formats"])
    return f'''
<a class="case rv" href="work/{c["slug"]}/" aria-label="Case study {i:02d}: {E(c["name"])}. {E(c["disc"])}">
  <div class="bar"><span class="eyebrow">Case {i:02d} / {len(CASES):02d}</span><span class="eyebrow">{E(c["year"])}</span></div>
  <div class="cover"><img src="assets/cases/{c["slug"]}.webp" alt="" loading="{'eager' if i == 1 else 'lazy'}"{' fetchpriority="high"' if i == 1 else ''}><span class="ver">Read the case →</span></div>
  <div class="meta g12">
    <span class="num">{i:02d}</span>
    <h3>{E(c["name"])}<span class="disc eyebrow red">{E(c["disc"])}</span></h3>
    <dl>
      <div><dt>Brief</dt><dd>{E(c["brief"])}</dd></div>
      <div><dt>Idea</dt><dd>{E(c["idea"])}</dd></div>
      <div><dt>Formats</dt><dd class="formats">{fm}</dd></div>
    </dl>
    <div class="strip">{th}</div>
  </div>
</a>'''

def matrix():
    head = "".join(f"<th scope=\"col\">{E(x)}</th>" for x in MATRIX_COLS)
    rows = ""
    for c in CASES:
        cells = "".join(f'<td><i aria-label="Yes"></i><small>{E(n)}</small></td>' if n else '<td class="o"><i aria-label="No"></i></td>' for n in MATRIX[c["slug"]])
        rows += f'<tr><th scope="row"><a href="work/{c["slug"]}/">{E(c["name"])}</a></th>{cells}</tr>'
    return f'<div class="mx-wrap rv"><table class="matrix"><caption class="eyebrow" style="text-align:left;caption-side:bottom;padding-top:14px">What each case covers. Every row is one brand, carried across formats.</caption><thead><tr><th scope="col">Case</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'

def others():
    cards = ""
    for key, title, fm in SOCIAL:
        n = len(man[key])
        cards += f'<button class="other rv" type="button" data-group="o-{key}" data-full="assets/work/{man[key][0]["src"] if man[key][0]["type"]=="img" else man[key][0]["poster"]}" data-cap="{E(title)}" aria-label="Open gallery: {E(title)}"><span class="th"><img src="assets/other/social-{key}.webp" alt="" loading="lazy"></span><b>{E(title)}</b><span>{E(fm)}</span><span class="n">{n} pieces</span></button>' + gallery(key, title)[0:0]
    # galerias: a primeira peça já é o botão; o resto vai escondido
    hidden = ""
    for key, title, fm in SOCIAL:
        g = gallery(key, title); first = g.find("</a>") + 4
        hidden += g[first:]
    web_n = len([x for x in man["web"]])
    web = f'<button class="other rv" type="button" data-group="o-web" data-full="assets/work/web/p01_full.webp" data-cap="Landing pages and websites" aria-label="Open gallery: Landing pages and websites"><span class="th"><img src="assets/work/web/p01.webp" alt="" loading="lazy" style="object-position:top"></span><b>Landing pages and websites</b><span>Designed and built · desktop and mobile</span><span class="n">{web_n} pages</span></button>'
    g = gallery("web", "Landing pages and websites"); hidden += g[g.find("</a>") + 4:]
    return cards + web, hidden

def page():
    cases = "".join(case_block(i + 1, c) for i, c in enumerate(CASES))
    cards, hidden = others()
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Erosnei Pereira Rosa · Graphic Designer for product brands &amp; e-commerce</title>
<meta name="description" content="Portfolio of Erosnei Pereira Rosa, graphic designer for product brands and e-commerce: Amazon A+ pages, Meta ads, email and motion for DTC, plus packaging, brand identity and retail. Eight case studies from brief to every format. Remote, GMT-3.">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/">
<meta property="og:title" content="Erosnei Pereira Rosa · Graphic Designer for product brands &amp; e-commerce">
<meta property="og:description" content="Amazon A+ pages, Meta ads, packaging and brand identity for product brands. Eight case studies, from the brief to every format.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://portfolio.erosgomes.com.br/">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/olly-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-48.png" sizes="48x48">
<link rel="apple-touch-icon" href="favicon-180.png">
<link rel="preload" href="assets/fonts/bricolage-grotesque-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="home.css?v=5">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Erosnei Pereira Rosa","alternateName":"Eros","jobTitle":"Graphic Designer, product brands and e-commerce","url":"https://portfolio.erosgomes.com.br/","email":"mailto:{EMAIL}","sameAs":["{LINKEDIN}"],"knowsAbout":["Brand identity","Packaging design","Editorial design","Typography","Print production","Signage","Campaign design"]}}</script>
</head>
<body>
<a class="skip" href="#work">Skip to case studies</a>
<header class="top"><div class="wrap">
  <a class="logo" href="#top">Erosnei Pereira Rosa<i>.</i></a>
  <nav class="nav" aria-label="Main">
    <a href="#work">Case studies</a><a href="#other">Other work</a><a href="#process">Process</a><a href="#about">About</a>
    <a class="pill" href="mailto:{EMAIL}">Get in touch</a>
  </nav>
</div></header>

<main id="top">
<section class="hero"><div class="wrap">
  <div class="folio eyebrow"><span>Portfolio · 2026</span><span>Graphic Designer · Product brands &amp; e&#8209;commerce</span><span class="avail">Open to remote roles · GMT-3</span></div>
  <div class="g12">
    <h1><span>From the brief</span><span>to every</span><span><em>format.</em></span></h1>
    <div class="intro"><p><b>I'm Erosnei, a graphic designer for product brands and e-commerce.</b> For 10+ years I've designed brands, packaging and campaigns. I read the brief, find one idea that holds it together, and carry it from the pack and the shelf to product images, ads, landing pages and social.</p></div>
    <div class="cta"><a class="btn" href="#work">See the case studies ↓</a><a class="btn ghost" href="{CV}" download>Résumé (PDF)</a><a class="btn ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
    <div class="facts" role="list">
      <div role="listitem"><b>10+</b><span>years designing for brands, agencies and in-house teams</span></div>
      <div role="listitem"><b>5</b><span>brand systems shown here, each from brief to rollout</span></div>
      <div role="listitem"><b>R$5M+</b><span>raised with the help of fundraising decks I designed</span></div>
      <div role="listitem"><b>1,000+</b><span>final pieces in 8 months for 40+ accounts</span></div>
    </div>
  </div>
</div></section>

<section class="sec" id="work" style="padding-top:clamp(24px,3vw,48px)"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow red">Selected case studies</span><h2>Eight briefs,<br>eight systems</h2></div><p>Three DTC concepts first: Amazon pages, Meta ads, emails and video for supplement brands. Then packaging, retail and launch work for three consumer brands, and two full identity systems. Each case shows the brief, the layout and type decisions, and the final pieces across formats.</p></div>
  {cases}
  {matrix()}
  <div class="sub" id="reel" style="margin-top:clamp(40px,5vw,72px)"><h3>Showreel · Brand &amp; web</h3><span class="eyebrow">68 s · sound on</span></div>
  <div class="g12 reel-row rv"><video class="reel" controls playsinline preload="none" poster="assets/reel/brand-web-poster.jpg" width="1280" height="720"><source src="assets/reel/brand-web-720.mp4" type="video/mp4"></video><p>The five brand cases above plus ten more identities, then the websites and landing pages I designed and built. Edited in Remotion.</p></div>
</div></section>

<section class="sec" id="other"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow red">Other work</span><h2>Product images,<br>ads and pages</h2></div><p>Recent work for agencies, shown as covers. Clients are named by sector. Click a cover to see the pieces.</p></div>
  <div class="sub"><h3>Product imagery, retail ads and social</h3><span class="eyebrow">2025–2026</span></div>
  <div class="others">{cards}</div>
  {hidden}
  <div class="sub" id="reel-social"><h3>Showreel · Social &amp; motion</h3><span class="eyebrow">56 s · sound on</span></div>
  <div class="g12 reel-row rv"><video class="reel" controls playsinline preload="none" poster="assets/reel/poster.jpg" width="1280" height="720"><source src="assets/reel/showreel-720.mp4" type="video/mp4"></video><p>Motion and short-form video from the campaign work above: kinetic type, product reels and edits built in After Effects, Premiere and Remotion.</p></div>
</div></section>

<section class="sec" id="process"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow red">Process</span><h2>How a brief<br>becomes a system</h2></div><p>The same four steps run through every case above, whether the output is a logo, a box or a trade-show booth.</p></div>
  <ol class="steps rv">
    <li><span class="eyebrow red">01</span><b>Read the brief</b><p>Who has to understand what, and where. I talk to the client, look at the shelf and the competition, and test what exists. At Mochon, a 42-person survey showed the old logo said “pest control”.</p></li>
    <li><span class="eyebrow red">02</span><b>Find one idea</b><p>One idea strong enough to carry every piece: a line that is also a pane of glass, a star that is also a last name, a C that hugs an O.</p></li>
    <li><span class="eyebrow red">03</span><b>Build the system</b><p>Grid, type, color, pattern and rules, written into a guide so other people can use the brand without me in the room.</p></li>
    <li><span class="eyebrow red">04</span><b>Roll it out</b><p>Packaging, print, signage, fleet, decks and social, each built from production files: die lines, bleed, seal zones and wrap measurements.</p></li>
  </ol>
</div></section>

<section class="sec" id="about"><div class="wrap g12 about">
  <figure class="rv"><img src="assets/eros-retrato.webp" alt="Portrait of Erosnei Pereira Rosa" loading="lazy"></figure>
  <div class="txt rv">
    <span class="eyebrow red">About</span>
    <p class="lead" style="margin-top:14px">Hi, I'm Erosnei. I make product brands work on the shelf, in the feed and everywhere in between.</p>
    <p>I've been a designer since 2010. I started in-house at a hospital, where I led the creative team and designed the fundraising decks. Then I spent several years as Senior Art Director and Creative Lead at an agency, leading a team of five designers on work for clients such as Santander and Cencosud.</p>
    <p>Today I run Cross Design Studio, my brand identity practice, where five of the case studies above were made (the other two are self-initiated DTC concepts). I also design campaign and social work for a growth marketing agency. I'm looking for a remote role with a team in the US, Canada or Europe, full-time or on contract.</p>
    <div class="cols">
      <div><h4>Disciplines</h4><ul><li>Packaging and die lines</li><li>Brand identity and guides</li><li>Retail, POS and print</li><li>Product imagery and compositing</li><li>Ads, landing pages, social and motion</li></ul></div>
      <div><h4>Tools</h4><ul><li>Illustrator · InDesign · Photoshop</li><li>Figma</li><li>After Effects · Premiere Pro</li><li>Remotion (video in code)</li><li>Firefly · Gemini · ChatGPT · Claude</li></ul></div>
      <div><h4>Working with me</h4><ul><li>GMT-3, full overlap with US Eastern</li><li>English: advanced (C1)</li><li>Portuguese: native</li><li>Full-time, or contract via Deel / Remote</li><li>Bachelor's in Advertising</li></ul></div>
    </div>
  </div>
</div></section>

<section class="contact" id="contact"><div class="wrap">
  <span class="eyebrow" style="color:#f0a196">Get in touch</span>
  <h2 style="margin-top:16px"><a href="mailto:{EMAIL}">Have a brief?<br>Let's talk.</a></h2>
  <p>Open to remote full-time and contract roles: graphic designer for e-commerce and DTC brands, packaging designer, brand designer or art director.</p>
  <div class="cta"><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a><a class="btn ghost" href="{CV}" download>Résumé (PDF)</a><a class="btn ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></section>
</main>
<footer><div class="wrap"><span>© 2026 Erosnei Pereira Rosa</span><span>Case studies made at Cross Design Studio. Mockup images are marked on each case page.</span></div></footer>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Image viewer">
  <button class="x" aria-label="Close">✕</button><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button>
  <figure></figure>
</div>
<script src="app.js?v=3" defer></script>
<script>
  (() => {{
    const io = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('on'); io.unobserve(e.target); }} }}), {{ rootMargin: '0px 0px -8% 0px' }});
    document.querySelectorAll('.rv').forEach(el => io.observe(el));
  }})();
</script>
</body>
</html>
'''

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n").write(page())
print("index.html ok")
