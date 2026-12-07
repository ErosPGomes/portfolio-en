"""Gera index.html a partir de assets/work/manifest.json + textos abaixo.
Uso: python tools/build.py  (rodar na raiz do repo)"""
import json, os, html, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, "assets/work/manifest.json"), encoding="utf-8"))
E = html.escape

PROJECTS = [
  dict(key="torkair", title="Power Tools Retailer: Promo Ads",
       brief="Weekly promo ads for a store selling welders, compressors and shop equipment. Two visual systems for the same catalog, a blue industrial look and a black-and-yellow one, adapted to feed and stories. Black Friday Reels feature the store's salesman, with price overlays added in the edit.",
       industry="Retail / e-commerce", platform="Meta Ads (Instagram, Facebook)", formats="1080×1080 · 1080×1920 · Reels",
       tags=["Photoshop", "AI image generation", "Premiere Pro", "After Effects"]),
  dict(key="pelvic", title="Pelvic Health Clinic: Lead-Gen Ads",
       brief="Ads for a pelvic physiotherapy clinic covering postpartum recovery and men's sexual health. The topics are sensitive, so the layouts use editorial type, a warm palette and a low-pressure WhatsApp CTA. I also edit the physiotherapist's talking-head videos into short-form clips with captions and a hook in the first seconds.",
       industry="Healthcare", platform="Meta Ads · Instagram Reels", formats="Feed · Stories · Reels",
       tags=["Photoshop", "Premiere Pro", "Captions", "Hook writing"]),
  dict(key="pediatric", title="Pediatric Therapy Center: Ads & Carousels",
       brief="Ads and carousels for a kids' therapy center offering speech, physical and occupational therapy and neuropsychology. Each ad leads with a question parents ask themselves. AI-assisted image direction keeps the scenes consistent, and one layout system covers every service.",
       industry="Healthcare / family", platform="Meta Ads · Instagram", formats="Feed · Stories · Carousel",
       tags=["Photoshop", "AI image direction", "Layout system"]),
  dict(key="pet", title="Veterinary Hospital: Pet Health Plan",
       brief="Ads for a 24-hour veterinary hospital and its monthly pet health plan, from awareness pieces about emergencies to direct offers with the plan's price. The brand's blue arc and type hierarchy repeat in every ad, so they stay recognizable as you scroll.",
       industry="Pet care / subscription", platform="Meta Ads", formats="Feed · Stories",
       tags=["Photoshop", "AI image generation", "Offer ads"]),
  dict(key="legal", title="Business Debt Lawyer: Ads, Carousels & Reels",
       brief="Lead-gen ads for a banking lawyer who renegotiates company debt. The audience is business owners with debt above R$100k: direct-response statics, a navy and gold carousel series, and talking-head Reels with kinetic captions.",
       industry="Legal / B2B", platform="Meta Ads · Instagram", formats="Feed · Carousel · Reels",
       tags=["Photoshop", "Premiere Pro", "Carousel design"]),
  dict(key="hospitality", title="Fine-Dining Restaurant: Private Events",
       brief="Ads selling private and corporate events at a fine-dining restaurant set in a historic house. Dark photography, gold accents and serif type match the room and the price point.",
       industry="Hospitality", platform="Meta Ads · Instagram", formats="Feed · Stories · Reels",
       tags=["Photoshop", "Art direction"]),
]

BRANDS = [
  dict(key="mochon", cls="wide", title="Mochon", cat="Positioning & visual identity",
       text="A rebrand for an auto-glass and car-care company: positioning, manifesto, logo, color system, signage, vehicles and uniforms."),
  dict(key="strawplast", cls="", title="Strawplast", cat="Packaging & product line",
       text="Packaging and the launch kit for a premium barbecue product line, done at Cross."),
  dict(key="miraculuz", cls="", title="Miraculuz", cat="Naming & identity",
       text="Name, identity and packaging system for an artisan bakery, from the wax seal to the storefront."),
  dict(key="copagro", cls="", title="Copagro", cat="Cooperative brand & packaging",
       text="Brand system for a rice cooperative: symbol, packaging, retail, fleet and trade-show materials."),
  dict(key="happy-kids", cls="", title="Happy Kids", cat="Kids' school identity",
       text="Naming and identity for an early-learning school: symbol, pattern, uniforms, stationery and signage."),
]

def tile(item, group, cap):
    if item["type"] == "video":
        return (f'<button class="phone" data-group="{group}" data-video="assets/work/{item["src"]}" data-cap="{E(cap)}" aria-label="Play video: {E(cap)}">'
                f'<video muted loop playsinline preload="none" poster="assets/work/{item["poster"]}" data-src="assets/work/{item["src"]}" width="{item["w"]}" height="{item["h"]}"></video></button>')
    return (f'<button class="tile" data-group="{group}" data-full="assets/work/{item["src"]}" data-cap="{E(cap)}" data-alt="{E(cap)} ad">'
            f'<img src="assets/work/{item["src"]}" alt="{E(cap)} ad" loading="lazy" width="{item["w"]}" height="{item["h"]}"></button>')

def project(p):
    items = man[p["key"]]
    vids = [i for i in items if i["type"] == "video"]
    imgs = [i for i in items if i["type"] == "img"]
    order = imgs[:1] + vids[:1] + imgs[1:3] + vids[1:2] + imgs[3:7] + vids[2:3] + imgs[7:] + vids[3:]
    rail = "\n".join(tile(i, p["key"], p["title"].split(":")[0]) for i in order)
    tags = "".join(f"<li>{E(t)}</li>" for t in p["tags"])
    return f'''
<article class="project reveal" id="{p["key"]}">
  <div class="p-head">
    <div><h3>{E(p["title"])}</h3><p class="brief">{E(p["brief"])}</p></div>
    <dl class="meta">
      <dt>Industry</dt><dd>{E(p["industry"])}</dd>
      <dt>Platform</dt><dd>{E(p["platform"])}</dd>
      <dt>Formats</dt><dd>{E(p["formats"])}</dd>
      <dt>My role</dt><dd>Concept, design &amp; editing</dd>
      <dt>Tools</dt><dd><ul class="tags">{tags}</ul></dd>
    </dl>
  </div>
  <div class="rail" tabindex="0" aria-label="{E(p["title"])} creatives">{rail}</div>
  <p class="rail-hint">{len(imgs)} statics{f" · {len(vids)} videos" if vids else ""} · scroll sideways or click to enlarge</p>
</article>'''

def brand(b):
    d = os.path.join(ROOT, "assets/brand", b["key"])
    imgs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(d, "b*.webp")))
    hidden = "".join(f'<a hidden data-group="b-{b["key"]}" data-full="assets/brand/{b["key"]}/{f}" data-cap="{E(b["title"])}" href="assets/brand/{b["key"]}/{f}"></a>' for f in imgs)
    return f'''<button class="brand {b["cls"]} reveal" data-group="b-{b["key"]}" data-full="assets/brand/{b["key"]}/cover.webp" data-cap="{E(b["title"])}">
  <div class="cover"><img src="assets/brand/{b["key"]}/cover.webp" alt="{E(b["title"])}: {E(b["cat"])}" loading="lazy"></div>
  <div class="cap"><b>{E(b["title"])}</b><span>{E(b["cat"])} · {len(imgs)+1} images</span><p>{E(b["text"])}</p></div>
</button>{hidden}'''

tpl = open(os.path.join(ROOT, "tools/template.html"), encoding="utf-8").read()
out = tpl.replace("{{PROJECTS}}", "\n".join(project(p) for p in PROJECTS)).replace("{{BRANDS}}", "\n".join(brand(b) for b in BRANDS))
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
