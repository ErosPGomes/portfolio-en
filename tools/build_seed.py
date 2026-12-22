"""Gera work/seed/index.html (case Seed DS-01). Uso: python tools/build_seed.py (na raiz do repo)."""
import os, re, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "work/seed/img")
E = html.escape

def wh(name):
    w, h = Image.open(os.path.join(IMG, name + ".webp")).size
    return f'width="{w}" height="{h}"'

def fig(name, alt, cls="mod full rv", eager=False):
    return f'<figure class="{cls}"><img src="img/{name}.webp" {wh(name)} {"fetchpriority=\"high\"" if eager else "loading=\"lazy\""} alt="{E(alt)}"></figure>'

# CSS base: o mesmo dos outros cases (Strawplast), sem os blocos específicos dele
src = open(os.path.join(ROOT, "work/strawplast/index.html"), encoding="utf-8").read()
css = re.search(r"<style>\n(.*?)</style>", src, re.S).group(1)
css = re.sub(r"/\* 02 linguagem.*?/\* celular com feed rolando \*/", "", css, flags=re.S)
css = css.replace("--st-carvao:#111111; --st-madeira:#3D2E28; --st-bronze:#AB7D40; --st-ouro:#B9945A; --st-azul:#0C1595; --st-planta:#0E1B2C;",
                  "--g-roxo:#1D3911; --g-lavanda:#4E7A33; --g-noite:#0F1F0B; --g-claro:#E6EDD8; --g-vinho:#A3182E; --st-carvao:#0F1F0B; --st-ouro:#CFE3B4; --st-bronze:#8DB566;")

CSS_SEED = """
  [hidden]{display:none!important}
  h1 .ponto{color:var(--g-lavanda)}
  h1 small{color:var(--g-lavanda)}
  .noite{background:var(--g-noite);color:#eef3e6}
  .noite .num{color:#cfe3b4}
  .noite .legenda,.noite .legenda-p{color:#a9bb98}
  /* paleta em mosaico */
  .mosaico{display:grid;grid-template-columns:repeat(2,1fr);gap:var(--gap);margin-top:var(--gap)}
  .mosaico div{aspect-ratio:1;display:flex;flex-direction:column;justify-content:flex-end;padding:clamp(14px,2vw,28px);color:#fff;font:400 13px/1.45 var(--f-body)}
  .mosaico div b{display:block;font:800 clamp(18px,2.2vw,30px)/1.05 var(--f-display);letter-spacing:-.01em;text-transform:none;margin-bottom:6px}
  .mosaico .claro{color:var(--tinta);box-shadow:inset 0 0 0 1px var(--verniz)}
  .mosaico .big{grid-column:span 2;aspect-ratio:2/1}
  @media(min-width:900px){.mosaico{grid-template-columns:repeat(4,1fr)}.mosaico .big{grid-row:span 2;aspect-ratio:auto}}
  /* abas e visor rolável (A+ e e-mail) */
  .abas{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
  .abas button{font:600 11px var(--f-body);letter-spacing:.14em;text-transform:uppercase;padding:12px 16px;border:1px solid var(--tinta);background:none;color:var(--tinta);cursor:pointer;border-radius:999px}
  .abas button[aria-selected="true"]{background:var(--g-roxo);border-color:var(--g-roxo);color:#fff}
  .visor{position:relative;max-height:min(78vh,860px);overflow-y:auto;background:#fff;box-shadow:0 0 0 1px var(--verniz),0 30px 60px -30px rgba(15,31,11,.45);scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
  .visor img{display:block;width:100%;height:auto}
  .visor[hidden]{display:none}
  .dica{position:sticky;bottom:14px;display:block;width:max-content;margin:-58px auto 14px;padding:10px 16px;border-radius:999px;background:var(--g-noite);color:#fff;font:600 11px var(--f-body);letter-spacing:.14em;text-transform:uppercase;pointer-events:none;transition:opacity .4s}
  .visor.rolou .dica{opacity:0}
  /* corte: imagens mostram o quadro inteiro */
  .mod.full img,.par img{aspect-ratio:auto;object-fit:contain;height:auto}
  .par{align-items:start}
  /* anúncios simulados no Instagram */
  .grade-ads{display:grid;grid-auto-flow:column;grid-auto-columns:min(84%,360px);gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 18px;scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
  .grade-ads>figure{margin:0;scroll-snap-align:start}
  @media(min-width:900px){.grade-ads{grid-auto-flow:row;grid-template-columns:repeat(3,1fr);grid-auto-columns:auto;gap:40px 32px;overflow:visible;padding:0}}
  .grade-ads figcaption{font:400 14px/1.45 var(--f-body);color:var(--grafite);margin-top:14px}
  .grade-ads figcaption b{font-weight:600;color:var(--tinta)}
  .ig{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font:400 14px/1.35 var(--ui);color:#000;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 24px 48px -24px rgba(15,31,11,.45)}
  .ig-top{display:flex;align-items:center;gap:10px;padding:10px 12px}
  .ig-av{width:32px;height:32px;border-radius:50%;flex:none}
  .ig-nome{font-weight:600;font-size:14px;line-height:1.15;display:flex;align-items:center;gap:4px}
  .ig-nome svg{width:13px;height:13px}
  .ig-sub{font-size:12px;color:#444}
  .ig-mais{margin-left:auto;width:20px;height:20px}
  .ig>img{display:block;width:100%;height:auto;border-radius:0!important;box-shadow:none!important}
  .ig-cta{display:flex;align-items:center;justify-content:space-between;padding:11px 14px;color:#fff;font-weight:600;font-size:14px}
  .ig-cta svg{width:16px;height:16px}
  .ig-acoes{display:flex;gap:16px;padding:10px 14px 6px}
  .ig-acoes svg{width:24px;height:24px}
  .ig-acoes .sv{margin-left:auto}
  .ig-txt{padding:0 14px 14px;font-size:14px}
  .ig-txt p{margin:0 0 4px}
  .ig-txt .cinza{color:#737373}
  /* stories */
  .igs{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;position:relative;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#111;font:400 14px/1.3 var(--ui);color:#fff;box-shadow:0 24px 48px -24px rgba(15,31,11,.55)}
  .igs>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:0!important;box-shadow:none!important}
  .igs-top{position:absolute;inset:0 0 auto;padding:10px 12px 0;background:linear-gradient(rgba(0,0,0,.28),transparent)}
  .igs-barra{display:flex;gap:3px;margin-bottom:10px}
  .igs-barra i{flex:1;height:2px;border-radius:2px;background:rgba(255,255,255,.4);overflow:hidden}
  .igs-barra i:first-child{background:#fff}
  .igs-barra i:nth-child(2)::before{content:"";display:block;width:40%;height:100%;background:#fff}
  .igs-top .linha{display:flex;align-items:center;gap:8px;padding-bottom:12px}
  .igs-top .ig-av{width:30px;height:30px}
  .igs-top .ig-sub{color:rgba(255,255,255,.85)}
  .igs-top svg{width:22px;height:22px}
  .igs-top .dir{margin-left:auto;display:flex;gap:14px}
  .igs-bx{position:absolute;inset:auto 0 0;display:flex;flex-direction:column;align-items:center;gap:6px;padding:0 0 22px;background:linear-gradient(transparent,rgba(0,0,0,.22))}
  .igs-bx svg{width:18px;height:18px}
  .igs-bx span{background:#fff;color:#000;font-weight:600;font-size:14px;padding:9px 20px;border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.18)}
  /* e-mails: um por vez, no tamanho de leitura */
  .visor.email{max-width:680px;margin-inline:auto}
  /* processo */
  .passos{list-style:none;padding:0;display:grid;gap:0;counter-reset:p;margin-top:8px}
  .passos li{display:grid;grid-template-columns:44px 1fr;gap:16px;padding:18px 0;border-top:1px solid var(--verniz)}
  .passos li::before{counter-increment:p;content:counter(p,decimal-leading-zero);font:800 22px/1 var(--f-display);color:var(--g-lavanda)}
  .passos b{display:block;font:600 15px/1.3 var(--f-body)}
  .passos span{color:var(--grafite);font-size:15px}
  .noite .passos li{border-color:rgba(255,255,255,.15)}
  .noite .passos span{color:#c9d3be}
  .citacao{font:800 clamp(26px,3.8vw,54px)/1.05 var(--f-display);letter-spacing:-.01em;max-width:24ch}
  .citacao em{font-style:normal;color:var(--g-lavanda)}
  /* video vertical + storyboard */
  .filme{display:grid;gap:24px;align-items:start}
  .filme video{display:block;width:100%;height:auto;object-fit:cover;max-width:420px;margin-inline:auto;aspect-ratio:9/16;border-radius:20px;background:#0f1f0b;box-shadow:0 30px 60px -30px rgba(15,31,11,.6)}
  .filme figure{margin:0}
  .filme img{display:block;width:100%;height:auto}
  @media(min-width:900px){.filme{grid-template-columns:minmax(0,400px) minmax(0,1fr);gap:40px;align-items:center}.filme video{margin:0;max-width:none}}
  .making{grid-column:1/-1;display:block;width:100%;height:auto;aspect-ratio:16/9;margin-top:clamp(28px,4vw,56px);border-radius:14px;background:#000}
  .noite p{color:#dce6cf}
  .tres{display:grid;gap:var(--gap);grid-template-columns:repeat(3,1fr)}
  .tres figure{margin:0}.tres img{display:block;width:100%;height:auto}
  @media(min-width:900px){.mosaico .largo{grid-column:span 2;aspect-ratio:3/1}}
  .rot{font:400 14px/1.45 var(--f-body);color:var(--grafite);margin:12px 0 0}
  .regras{list-style:none;padding:0;display:grid;gap:14px;margin-top:8px}
  .regras li{padding:16px 18px;background:#fff;box-shadow:0 0 0 1px var(--verniz)}
  .regras b{display:block;font:700 17px/1.3 var(--f-body);color:var(--g-roxo);margin-bottom:4px}
"""

ADS = [("1_1", "Top of funnel", "Bloating, with a date on it", "Shop now", "DS-01® Daily Synbiotic delivers 24 live strains to support relief from bloating in as little as 7 days.**†"),
       ("1_2", "Middle", "Skin, beyond digestion", "Learn more", "DS-01® pairs 24 probiotic strains with an Indian pomegranate prebiotic that supports skin appearance in 4 weeks.†"),
       ("1_3", "Retargeting", "How it fits a day", "Shop now", "Shelf-stable and easy to keep on your counter. Take 2 capsules of DS-01® daily, with or without food."),
       ("2_1", "Top of funnel", "Capsule in a capsule", "Learn more", "DS-01® uses ViaCap® capsule-in-capsule delivery so 24 live probiotic strains are delivered to the colon.*"),
       ("2_2", "Middle", "Where the prebiotic comes from", "Shop now", "Two capsules deliver 53.6B AFU across 4 targeted blends plus an Indian pomegranate prebiotic biotransformed in the gut.†"),
       ("2_3", "Retargeting", "Testing and the refill", "Shop now", "No binders or preservatives. Third-party tested for heavy metals, glyphosate/AMPA, and allergens. Refillable glass jar."),
       ("3_1", "Top of funnel", "The study result", "Learn more", "In the largest probiotic trial in healthy adults,µ 72% reported never or rarely feeling bloated.†"),
       ("3_2", "Middle", "DS-01 vs. other probiotics", "Shop now", "24 strains vs. 10 or less. Precision colon delivery* vs. rarely validated. Compare DS-01® to standard probiotics."),
       ("3_3", "Retargeting", "Category claim and guarantee", "Shop now", "16,203 reviews and a 30-day risk-free guarantee. Try the #1 Digestive Health Probiotic* for $49.99/mo.")]
COR = {"1": "#1D3911", "2": "#1D3911", "3": "#1D3911"}

I_VER = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0095F6" d="M12 1.5l2.6 1.9 3.2-.1 1 3.1 2.6 1.9-1 3.1 1 3.1-2.6 1.9-1 3.1-3.2-.1L12 22.5l-2.6-1.9-3.2.1-1-3.1-2.6-1.9 1-3.1-1-3.1 2.6-1.9 1-3.1 3.2.1z"/><path fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M7.8 12.2l2.8 2.8 5.6-5.8"/></svg>'
I_MAIS = '<svg class="ig-mais" viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/></svg>'
I_SETA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
_st = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'
I_ACOES = (f'<svg viewBox="0 0 24 24" aria-hidden="true"><path {_st} d="M16.8 3.6c-2 0-3.7 1.2-4.8 2.9C10.9 4.8 9.2 3.6 7.2 3.6 4.3 3.6 2 6 2 9c0 5.7 9.1 11 10 11.4.9-.4 10-5.7 10-11.4 0-3-2.3-5.4-5.2-5.4z"/></svg>'
           f'<svg viewBox="0 0 24 24" aria-hidden="true"><path {_st} d="M20.7 16.4A9.5 9.5 0 1 0 17 20.3L21.5 21.5z"/></svg>'
           f'<svg viewBox="0 0 24 24" aria-hidden="true"><path {_st} d="M22 3L9.2 10.1M22 3l-7 18-4.6-8.9L2 8.6z"/></svg>'
           f'<svg class="sv" viewBox="0 0 24 24" aria-hidden="true"><path {_st} d="M19.5 21l-7.5-6.6L4.5 21V3h15z"/></svg>')
I_X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/></svg>'
I_MAIS_B = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="#fff"><circle cx="5" cy="12" r="1.7"/><circle cx="12" cy="12" r="1.7"/><circle cx="19" cy="12" r="1.7"/></svg>'
I_SOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 15l7-7 7 7" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AV = '<img class="ig-av" src="img/ig_avatar.webp" width="32" height="32" alt="">'

def legenda(k, f, a):
    return f'<figcaption><b>Ad {k.replace("_", ".")}</b> · {E(f)} · {E(a)}</figcaption>'

def ads(kind):
    out = []
    for k, f, a, cta, txt in ADS:
        n = f"ad_{k}_{kind}"
        alt = f"Instagram {kind} ad mockup for Seed DS-01, ad {k.replace('_', '.')}: {a}"
        if kind == "feed":
            card = (f'<div class="ig"><div class="ig-top">{AV}<div><div class="ig-nome">seed</div><div class="ig-sub">Sponsored</div></div>{I_MAIS}</div>'
                    f'<img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="ig-cta" style="background:{COR[k[0]]}">{cta}{I_SETA}</div>'
                    f'<div class="ig-acoes">{I_ACOES}</div>'
                    f'<div class="ig-txt"><p><b>seed</b> {txt}</p></div></div>')
        else:
            card = (f'<div class="igs"><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="igs-top"><div class="igs-barra"><i></i><i></i><i></i></div><div class="linha">{AV}<div><div class="ig-nome">seed</div><div class="ig-sub">Sponsored</div></div><div class="dir">{I_MAIS_B}{I_X}</div></div></div>'
                    f'<div class="igs-bx">{I_SOBE}<span>{cta}</span></div></div>')
        out.append(f'<figure>{card}{legenda(k, f, a)}</figure>')
    return "".join(out)

EM = [(1, 'Email 1 · Welcome', 'Email 1: You are more than human, results timeline and the two-capsule routine'), (2, 'Email 2 · Product', 'Email 2: A capsule built to survive, pomegranate, four blends drawn to scale, testing and refill'), (3, 'Email 3 · Proof', 'Email 3: Proof that builds over time, study results, comparison and the offer')]
BOARDS = [("board1", "Board 1 · Feel it in 7 days", "Amazon A+ board 1: woman holding the jar, four benefits over a pomegranate, brand story and daily routine"),
          ("board2", "Board 2 · Built to survive", "Amazon A+ board 2: open capsule diagram, four blends drawn to scale, pomegranate, what's in and out, refill"),
          ("board3", "Board 3 · Proof that builds", "Amazon A+ board 3: study results, timeline, comparison table, category claim and FAQ")]

def sec(h2, *ps):
    return f'<section class="texto rv"><div class="wrap"><h2>{h2}</h2><div>' + "".join(f"<p>{p}</p>" for p in ps) + "</div></div></section>"
def abas(rot, itens, pre): return f'<div class="abas" role="tablist" aria-label="{rot}">' + "".join(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="{pre}-{k}" id="t{pre}-{k}">{E(t)}</button>' for i, (k, t, a) in enumerate(itens)) + "</div>"
def visor(itens, pre, img, cls, dica): return "".join(f'<div class="visor{cls}" role="tabpanel" id="{pre}-{k}" aria-labelledby="t{pre}-{k}" tabindex="0"{"" if i == 0 else " hidden"}><img src="img/{img}{k}.webp" {wh(img + str(k))} loading="lazy" alt="{E(a)}"><span class="dica">{dica} ↓</span></div>' for i, (k, t, a) in enumerate(itens))

body = f"""
<header class="topo">
  <div class="wrap">
    <a class="marca-eros" href="/">Erosnei Pereira Rosa</a>
    <nav aria-label="Main"><a href="/#work">Case studies</a><a href="/#other">Other work</a><a href="/#about">About</a></nav>
    <a class="cta-topo" href="mailto:eros.pgomes@gmail.com">Get in touch</a>
  </div>
</header>

<main>
  <a class="rolar" href="#continua" aria-label="Scroll to see the project">Scroll to see the project<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  <section class="abre">
    <div class="wrap">
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 02 / 08</span></div>
      <h1>Seed<br>DS-01<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A redesign of Seed's Amazon page for its daily probiotic, extended to Meta ads, emails and a 15-second video. I kept Seed's green and added people, plants and a pomegranate.</p>
        <dl class="ficha">
          <div><dt>Brand</dt><dd>Seed Health (self-initiated concept, not affiliated)</dd></div>
          <div><dt>Sector</dt><dd>DTC supplements · Amazon · Meta Ads</dd></div>
          <div><dt>Deliverables</dt><dd>3 A+ boards (14 modules) · 9 ads × feed and Stories · 3 emails · 15-second video</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="wrap" id="continua">{fig("aplus_hero", "Amazon A+ hero: a woman in a garden holds the Seed DS-01 jar and two capsules, next to a glass panel with the headline Less bloating in as little as 7 days", eager=True)}</div>

  {sec("Seed's Amazon page has the science but no people.",
       "Seed's current A+ page has four modules built from type, line icons and product shots. There is one hand and no face.",
       "I kept the evidence and the capsule diagram. Then I added what the page leaves out: a person taking it, the fruit behind the prebiotic and a normal day with two capsules.")}
  <div class="wrap"><figure class="mod full rv"><img src="img/aplus_atual.webp" {wh("aplus_atual")} loading="lazy" alt="Seed's current Amazon A+ content: timeline, comparison table, testing panel and capsule diagram"></figure><p class="rot">Seed's current A+ content on Amazon, December 2026. Their design, shown for comparison.</p></div>

  {sec("Narrowing 261 references to 22.",
       "Three things kept coming back in the final 22: Seed's own green, living plants in natural light, and one warm fruit against the green.",
       "The references used orange and lemon. I chose pomegranate because it is the prebiotic in DS-01's outer capsule.")}
  <div class="wrap">{fig("moodboard", "Moodboard with the 22 chosen references: Seed's own ads and product photos, green packaging, plants, citrus still lifes and a glass card over banana leaves")}</div>

  {sec("Colors sampled from the jar.",
       "The greens come from Seed's product photos. Pomegranate red is the main warm accent, and it shows up where the copy talks about the ingredient.")}
  <div class="wrap">
    <div class="mosaico rv" aria-label="Seed DS-01 palette">
      <div class="big" style="background:#1D3911"><b>Seed Green</b>#1D3911<br>The jar</div>
      <div style="background:#0F1F0B"><b>Shade</b>#0F1F0B</div>
      <div style="background:#4E7A33"><b>Leaf</b>#4E7A33</div>
      <div class="claro" style="background:#CFE3B4"><b>New Leaf</b>#CFE3B4</div>
      <div style="background:#A3182E"><b>Pomegranate</b>#A3182E<br>The prebiotic</div>
      <div class="claro largo" style="background:#E6EDD8"><b>Mist</b>#E6EDD8</div>
      <div class="claro largo" style="background:#F6F7EF"><b>Paper</b>#F6F7EF</div>
    </div>
  </div>

  {sec("Generating scenes around the real jar.",
       "I generated 21 images in Gemini with Seed's real packshot attached as reference, and stock photos only for pose and light. The three women are fictional and differ in age, hair and skin tone.",
       "Before using an image I checked the label text, hands, capsule count and jar size. I also cut out 15 loose elements in Adobe, which later became the pieces of the video.")}
  <div class="wrap">
    <div class="tres rv">
      {fig("gen_mulher1", "Woman in a linen shirt looking at two capsules in her palm, holding the jar in her other hand", "")}
      {fig("gen_mulher2", "Woman with short curly hair laughing outdoors in late sun", "")}
      {fig("gen_mulher3", "Woman with gray hair holding the jar on a balcony full of plants", "")}
    </div>
    {fig("gen_folhas", "The jar on a mossy rock among banana leaves lit from behind")}
    {fig("recortes", "Fifteen cut-outs: the capsule in parts, a whole and a halved pomegranate, six seeds and three leaves")}
  </div>

  {sec("Three Amazon A+ boards.",
       "Board 1 covers how DS-01 feels, board 2 how the capsule works, board 3 the proof. The 14 modules are 1464 × 600 px, the Amazon A+ Premium size.",
       "Glass panels carry the text over photos in board 1. In boards 2 and 3 I limited glass to one module each and used charts, tables and solid blocks for the rest.")}
  <div class="wrap rv">{abas("A+ boards", BOARDS, "v")}{visor(BOARDS, "v", "aplus_", "", "Scroll inside the page")}</div>

  {sec("Nine Meta ads across the funnel.",
       "Each board feeds three ads: cold audience, comparison and retargeting. In the artwork, price, reviews and the guarantee appear only in the last retargeting ad.",
       "In Stories, headlines and disclaimers stay out of the top 250 px and bottom 340 px, where Instagram places its interface.")}
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Ad format">
      <button role="tab" aria-selected="true" aria-controls="g-feed" id="t-feed">Feed 1080 × 1350</button>
      <button role="tab" aria-selected="false" aria-controls="g-stories" id="t-stories">Stories 1080 × 1920</button>
    </div>
    <div class="grade-ads" id="g-feed" role="tabpanel" aria-labelledby="t-feed">{ads("feed")}</div>
    <div class="grade-ads stories" id="g-stories" role="tabpanel" aria-labelledby="t-stories" hidden>{ads("stories")}</div>
  </div>

  {sec("Three emails.",
       "One 600 px email per board: a welcome with the results timeline, a product email with the four blends drawn to scale, and a proof email with the study results and a short comparison.")}
  <div class="wrap rv">{abas("Emails", EM, "e")}{visor(EM, "e", "email_", " email", "Scroll inside the email")}</div>

  {sec("A 15-second ad built on one white dot.",
       "Seed's logo ends in a dot, and there is a white dot on the jar. In the video the dot opens the logo, 24 pomegranate seeds turn into 24 dots for the 24 strains, and those merge into the dot on the jar in her hand.",
       "The music runs at 96 BPM, so one bar lasts 2.5 seconds. Every scene is one bar long.")}
  <div class="wrap">
    <div class="filme rv">
      <video controls playsinline preload="none" poster="video/poster.jpg" width="720" height="1280" aria-label="15-second vertical ad for Seed DS-01, with sound"><source src="video/seed-ds-01-15s.mp4" type="video/mp4"></video>
      {fig("storyboard", "Storyboard with six scenes: hook, answer, ingredient, proof, person and close, each with start and end frames and notes on motion, transition and sound", "")}
    </div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Keeping claims to what Seed publishes.</h2>
      <ul class="regras">
        <li><b>Symbols and disclaimers</b>Structure-function claims carry a † and the FDA disclaimer. The 7-day bloating claim keeps its own note.</li>
        <li><b>Study results as reported</b>"72% reported never or rarely feeling bloated", never "72% less bloating".</li>
        <li><b>Allergens</b>Seed formulates without gluten, soy and dairy, and tests for nuts, shellfish and sesame. The copy never mixes the two.</li>
        <li><b>Sources</b>The "#1" claim carries its SPINS source and date in the artwork.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <h2>How it was made.</h2>
      <div><p>The whole process in 52 seconds, with the project's own files: references, the image brief, cut-outs, the Figma layers and the video timeline.</p>
      <p>Images were generated in Gemini and cut out in Adobe. Layouts were built in code and placed in Figma as editable layers. Both videos were animated in Remotion, with music and sound effects from ElevenLabs.</p></div>
    </div>
    <div class="wrap"><video class="making" controls playsinline preload="none" poster="video/breakdown-poster.jpg" width="1280" height="720" aria-label="52-second process video for the Seed DS-01 concept, with sound"><source src="video/breakdown.mp4" type="video/mp4"></video></div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept made for this portfolio. Not affiliated with, commissioned by or endorsed by Seed Health. Seed®, DS-01® and ViaCap® belong to their respective owners. Product facts come from Seed's public website and its Amazon and Target listings. People and scenes were generated with AI using the real packshot as reference.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Working on a product page, ads or launch video? Get in touch</a>
      <div class="navcase">
        <a href="/work/olly/">← OLLY Women's Multi</a><a href="/work/goli/">Goli Dreamy Sleep →</a>
      </div>
    </div>
  </section>
</main>
"""

JS = """
<script>
  // revela ao rolar
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));
  // abas (boards A+ e feed/stories)
  document.querySelectorAll('[role=tablist]').forEach(tl => {
    const tabs = [...tl.querySelectorAll('[role=tab]')];
    tabs.forEach(t => t.addEventListener('click', () => {
      tabs.forEach(o => { o.setAttribute('aria-selected', o === t); document.getElementById(o.getAttribute('aria-controls')).hidden = o !== t; });
    }));
  });
  // visor: some a dica depois que a pessoa rola
  document.querySelectorAll('.visor').forEach(v => v.addEventListener('scroll', () => v.classList.toggle('rolou', v.scrollTop > 40), { passive: true }));
  const semRolagem = () => document.querySelectorAll('.visor:not([hidden])').forEach(v => v.scrollHeight <= v.clientHeight + 40 && v.clientHeight > 100 && v.classList.add('rolou'));
  addEventListener('load', semRolagem); document.querySelectorAll('.visor img').forEach(i => i.addEventListener('load', semRolagem));
  const rolar = document.querySelector('.rolar');
  const dica = () => rolar.classList.toggle('some', scrollY > 140);
  addEventListener('scroll', dica, { passive: true }); dica();
  rolar.addEventListener('click', e => { e.preventDefault(); scrollBy({ top: innerHeight * .8, behavior: 'smooth' }); });
</script>
"""

TITLE = "Seed DS-01 · Amazon A+, Meta Ads, Email & Video concept · Erosnei Pereira Rosa"
DESC = "Seed DS-01 concept (2026): a redesign of Seed's Amazon A+ page with people, plants and pomegranate, plus nine Meta ads, three emails, a 15-second video and a process breakdown."
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<style>@font-face{{font-family:"Bricolage Grotesque";src:url("/assets/fonts/bricolage-grotesque-var-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}}@font-face{{font-family:"Libre Franklin";src:url("/assets/fonts/libre-franklin-var-latin.woff2") format("woff2");font-weight:100 900;font-display:swap}}</style>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/work/seed/">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/seed-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js')</script>
<style>
{css}{CSS_SEED}
</style>
<link rel="stylesheet" href="/case.css?v=1">
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/seed/index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
