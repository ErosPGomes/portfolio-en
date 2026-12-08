"""Gera index.html a partir de assets/work/manifest.json + textos abaixo.
Uso: python tools/build.py  (rodar na raiz do repo)"""
import json, os, html, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, "assets/work/manifest.json"), encoding="utf-8"))
E = html.escape

PROJECTS = [
  dict(key="nursing", title="US Nursing Career Program: Webinar Ads, Carousels & Reels",
       brief="Ads for a mentorship that guides Brazilian nurses through licensing and getting hired in the United States. Each offer runs in many A/B variations (hook, model, layout). There is a 6-slide carousel with a progress bar that explains the steps in order, editorial statics over AI-generated hospital scenes, and Reels: hook tests, talking-head clips and split-screen nurse testimonials.",
       industry="Career services · US market", platform="Meta Ads · Instagram", formats="Feed · Stories · Carousel · Reels",
       tags=["Photoshop", "AI image direction", "Premiere Pro", "A/B creative testing"]),
  dict(key="saas", title="SEO SaaS: Link-Building Ads",
       brief="Ads for a link-building platform. Dark layouts with iridescent 3D objects generated and refined with AI, glass-style carousel cards, and isolated renders the team reuses across campaigns.",
       industry="Tech / SaaS", platform="Paid social", formats="Feed · Carousel",
       tags=["Photoshop", "AI 3D visuals", "Carousel design"]),
  dict(key="ai", title="AI-Assisted Image Workflow",
       brief="How I use AI without losing the real product. For a tools retailer, a phone photo taken in the store is cut out, placed in a generated scene, and finished as the ad. For a kids' therapy center and a nursing program, I built libraries of AI scenes with consistent settings, uniforms and light, so dozens of ads look like one photo shoot.",
       industry="Process, across clients", platform="Meta Ads", formats="Store photo → AI scene → ad",
       tags=["AI image generation", "Photoshop", "Retouching", "Art direction"]),
  dict(key="web", title="Landing Pages & Websites",
       brief="Pages I designed and built. For the nursing mentorship I rebuilt the WordPress site as a fast static site and made its funnel pages (webinar, masterclass, diagnosis, app download). I also made lead pages for two clinics, a barber, a private school, a lash-designer community and a fine-dining restaurant. Click a page to see it in full, desktop and mobile.",
       industry="Healthcare · education · services", platform="Web", formats="Desktop · Mobile",
       tags=["HTML/CSS", "Responsive design", "Landing page UX", "AI-assisted coding"]),
  dict(key="aesthetics", title="Aesthetics Clinic: Premium Treatment Ads",
       brief="Ads for an aesthetics clinic and lash studio: lip filler, botox, nose contouring, before-and-after. A brown and gold palette, serif type and AI-assisted imagery keep a premium look across many test variations.",
       industry="Beauty / aesthetics", platform="Meta Ads · Instagram", formats="Feed · Stories",
       tags=["Photoshop", "AI image direction", "A/B variations"]),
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
  dict(key="accounting", title="Accounting Firms: Social Content Systems",
       brief="Social content for two accounting firms, each with its own system: navy and orange for one, blue, green and orange with 3D icons for the other. Carousels turn tax changes (Brazil's 2027 tax reform, new limits for small businesses, which tax regime a doctor should choose) into clear step-by-step posts.",
       industry="Professional services / B2B", platform="Instagram", formats="Feed · Carousel",
       tags=["Photoshop", "Carousel design", "3D icons", "Layout systems"]),
  dict(key="fitness", title="Cross-Training Gym: Social & Reels Ad",
       brief="Feed, stories and a Reels ad for a cross-training gym. Black and neon green, the logo's shape used as a frame, and real photos from the gym. Series for beginners, a 30-day summer challenge, events and pricing posts.",
       industry="Fitness", platform="Instagram · Meta Ads", formats="Feed · Stories · Reels",
       tags=["Photoshop", "Premiere Pro", "Motion graphics"]),
  dict(key="services", title="Pest Control & Sanitation: New Social Look",
       brief="A new look for a pest control, drain cleaning and event-structure company: red, black and sand, with isometric 3D illustrations for each service. Educational carousels explain the problem before selling the visit.",
       industry="Home & business services", platform="Instagram · Meta Ads", formats="Feed · Carousel",
       tags=["Photoshop", "AI 3D illustration", "Carousel design"]),
  dict(key="education", title="After-School Tutoring: Campaign Ads",
       brief="Paid social for two units of an after-school tutoring franchise, campaign after campaign: Children's Day, the end-of-year \"final stretch\" push, robotics and coding classes, and Black Friday. Loud yellow, magenta and purple with real kids' photos, aimed at parents. Some pieces and short motion videos use licensed characters from a classic Brazilian comic (with authorization).",
       industry="Education / franchise", platform="Meta Ads · Instagram", formats="Feed · Stories · Motion",
       tags=["Photoshop", "After Effects", "Campaign design"]),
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
    return (f'<button class="tile" data-group="{group}" data-full="assets/work/{item.get("full", item["src"])}" data-cap="{E(cap)}" data-alt="{E(cap)} ad">'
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
  <p class="rail-hint">{len(imgs)} {"page views" if p["key"] == "web" else "statics"}{f" · {len(vids)} videos" if vids else ""} · scroll sideways or click to enlarge</p>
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
