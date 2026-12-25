"""Gera work/olly/index.html (case Olly Women's Multi). Uso: python tools/build_olly.py (na raiz do repo)."""
import os, re, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "work/olly/img")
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
                  "--g-roxo:#900045; --g-lavanda:#C2185B; --g-noite:#4A0024; --g-claro:#FBD3DA; --g-vinho:#900045; --st-carvao:#4A0024; --st-ouro:#F6C33C; --st-bronze:#F2799A;")

CSS_OLLY = """
  [hidden]{display:none!important}
  h1 .ponto{color:var(--g-lavanda)}
  h1 small{color:var(--g-lavanda)}
  .noite{background:var(--g-noite);color:#fdeef1}
  .noite .num{color:#F6C33C}
  .noite .legenda,.noite .legenda-p{color:#e7b3c4}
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
  .visor{position:relative;max-height:min(78vh,860px);overflow-y:auto;background:#fff;box-shadow:0 0 0 1px var(--verniz),0 30px 60px -30px rgba(74,0,36,.45);scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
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
  .ig{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font:400 14px/1.35 var(--ui);color:#000;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 24px 48px -24px rgba(74,0,36,.45)}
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
  .igs{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;position:relative;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#111;font:400 14px/1.3 var(--ui);color:#fff;box-shadow:0 24px 48px -24px rgba(74,0,36,.55)}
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
  .noite .passos li::before{color:#F6C33C}
  .noite .passos li{border-color:rgba(255,255,255,.15)}
  .noite .passos span{color:#f0c9d5}
  .citacao{font:800 clamp(26px,3.8vw,54px)/1.05 var(--f-display);letter-spacing:-.01em;max-width:24ch}
  .citacao em{font-style:normal;color:var(--g-lavanda)}
  /* video vertical + storyboard */
  .filme{display:grid;gap:24px;align-items:start}
  .filme video{display:block;width:100%;height:auto;object-fit:cover;max-width:420px;margin-inline:auto;aspect-ratio:9/16;border-radius:20px;background:#4A0024;box-shadow:0 30px 60px -30px rgba(74,0,36,.6)}
  .filme figure{margin:0}
  .filme img{display:block;width:100%;height:auto}
  @media(min-width:900px){.filme{grid-template-columns:minmax(0,400px) minmax(0,1fr);gap:40px;align-items:center}.filme video{margin:0;max-width:none}}
  .making{grid-column:1/-1;display:block;width:100%;height:auto;aspect-ratio:16/9;margin-top:clamp(28px,4vw,56px);border-radius:14px;background:#000}
  .noite p{color:#fbe1e8}
  .tres{display:grid;gap:var(--gap);grid-template-columns:repeat(3,1fr)}
  .tres figure{margin:0}.tres img{display:block;width:100%;height:auto}
  @media(min-width:900px){.mosaico .largo{grid-column:span 2;aspect-ratio:3/1}}
  /* abertura com os tres filmes, comparacao e trio de videos */
  .loop{display:block;width:100%;height:auto;background:var(--g-noite)}
  .loop.abre3{aspect-ratio:27/16}.loop.cmp{aspect-ratio:9/8;max-width:980px;margin-inline:auto;border-radius:14px}
  .rot.meio{max-width:980px;margin-inline:auto}
  .duo{display:grid;gap:var(--gap);grid-template-columns:repeat(2,1fr)}.duo figure,.tres figure{margin:0}.duo img{display:block;width:100%;height:auto}
  .wrap>*+figure.mod{margin-top:var(--gap)}
  .filmes{display:grid;gap:36px}
  .filmes article{display:grid;gap:18px;align-content:start}
  .filmes video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:20px;background:#4A0024;box-shadow:0 30px 60px -30px rgba(74,0,36,.6)}
  .filmes h3{font:800 clamp(22px,2vw,30px)/1.05 var(--f-display);letter-spacing:-.01em;margin:0;text-transform:none}
  .filmes p{margin:0;font-size:15px;line-height:1.55;color:var(--grafite)}
  @media(min-width:900px){.filmes{grid-template-columns:repeat(3,1fr);gap:32px}}
  @media(max-width:899px){.filmes video{max-width:420px;margin-inline:auto}}
  .rot{font:400 14px/1.45 var(--f-body);color:var(--grafite);margin:12px 0 0}
  .regras{list-style:none;padding:0;display:grid;gap:14px;margin-top:8px}
  .regras li{padding:16px 18px;background:#fff;box-shadow:0 0 0 1px var(--verniz)}
  .regras b{display:block;font:700 17px/1.3 var(--f-body);color:var(--g-roxo);margin-bottom:4px}
"""

ADS = [("1_1", "Top of funnel", "The tagline", "Shop now", "Two gummies. Full day ahead. 14 vitamins and minerals in Blissful Berry, no food or water needed."),
       ("1_2", "Middle", "What the B, C, D and biotin are for", "Shop now", "Brilliant Bs for cellular energy, vitamins C, D and zinc for immunity, biotin for hair, skin and nails.*"),
       ("1_3", "Top of funnel", "On the way out the door", "Shop now", "Forgot your vitamins at breakfast? Keep moving. Chew two on the way out. No food or water needed."),
       ("2_1", "Top of funnel", "The gummy up close", "Shop now", "Blissful Berry, with no synthetic flavors. Color comes from carrot, black currant and blueberry juices."),
       ("2_2", "Middle", "Daily Value numbers", "Learn more", "500% DV biotin, 250% DV B12 and 100% DV of vitamins D, E, B6, folate and iodine in two gummies."),
       ("2_3", "Middle", "The seals on the back", "Shop now", "Gluten free, no synthetic flavors or colors, NSF Contents Certified, from a Certified B Corporation."),
       ("3_1", "Middle", "Gummy instead of tablet", "Shop now", "Rather chew than swallow? Two Blissful Berry gummies a day, 14 vitamins and minerals."),
       ("3_2", "Retargeting", "The whole label, opened flat", "Learn more", "The whole label, opened flat. 14 vitamins and minerals, 15 calories, 2 g added sugars, gluten free."),
       ("3_3", "Retargeting", "How long a jar lasts", "Shop now", "Still thinking it over? One bottle holds 130 gummies. That is 65 days of two.")]
COR = {"1": "#900045", "2": "#900045", "3": "#900045"}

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
        alt = f"Instagram {kind} ad mockup for OLLY Women's Multi, ad {k.replace('_', '.')}: {a}"
        if kind == "feed":
            card = (f'<div class="ig"><div class="ig-top">{AV}<div><div class="ig-nome">olly</div><div class="ig-sub">Sponsored</div></div>{I_MAIS}</div>'
                    f'<img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="ig-cta" style="background:{COR[k[0]]}">{cta}{I_SETA}</div>'
                    f'<div class="ig-acoes">{I_ACOES}</div>'
                    f'<div class="ig-txt"><p><b>olly</b> {txt}</p></div></div>')
        else:
            card = (f'<div class="igs"><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="igs-top"><div class="igs-barra"><i></i><i></i><i></i></div><div class="linha">{AV}<div><div class="ig-nome">olly</div><div class="ig-sub">Sponsored</div></div><div class="dir">{I_MAIS_B}{I_X}</div></div></div>'
                    f'<div class="igs-bx">{I_SOBE}<span>{cta}</span></div></div>')
        out.append(f'<figure>{card}{legenda(k, f, a)}</figure>')
    return "".join(out)

EM = [(1, 'Email 1 · Be unstoppable', 'Email 1: Be unstoppable, three benefits with Daily Value numbers and the two-gummy routine'), (2, 'Email 2 · The goods inside', 'Email 2: The goods inside every serving, seven nutrients at 100% Daily Value or more, flavor and what stays out'), (3, 'Email 3 · The label', 'Email 3: Real label, straight answers, with the open label and a short FAQ')]
BOARDS = [("board1", "Board 1 · Be unstoppable", "Amazon A+ board 1: laughing woman holding the jar, three benefits with Daily Value numbers, a busy day and the two-gummy routine"),
          ("board2", "Board 2 · The goods inside", "Amazon A+ board 2: the 3D jar, seven nutrients at 100% Daily Value or more, Blissful Berry flavor, what goes in and what stays out"),
          ("board3", "Board 3 · The full label", "Amazon A+ board 3: the jar from three sides, the 360-degree label opened flat, gummy versus tablet and FAQ")]

FILMES = [("olly-easy-habit", "The easy habit", ["Four women, from morning to late afternoon. The O in the OLLY logo becomes a ring that opens four of the six scenes.", "I animated the photos in Google Flow, kept the usable frames and slowed two clips down. Flow scrambled the small label text too, so I tracked the real label back onto three clips."]),
          ("olly-fine-print", "The fine print", ["One continuous 3D shot. The jar spins, stops on the Supplement Facts, and the seven rows at 100% or more light up.", "Then the label peels off, lies flat and wraps back."]),
          ("olly-chew-two", "Chew two", ["Gummies modeled in 3D knock the logo away, cross out what's not in the formula and drop into the jar.", "The music cuts for the drop and returns when the lid closes."])]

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
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 03 / 10</span></div>
      <h1>OLLY<br>Women's Multi<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A redesign of OLLY's Amazon page for its women's multivitamin, extended to Meta ads, emails and three 15-second videos. I rebuilt the jar in 3D so the label stays readable from every angle.</p>
        <dl class="ficha">
          <div><dt>Brand</dt><dd>OLLY (self-initiated concept, not affiliated)</dd></div>
          <div><dt>Sector</dt><dd>DTC supplements · Amazon · Meta Ads</dd></div>
          <div><dt>Deliverables</dt><dd>3 A+ boards (12 modules) · 9 ads for feed and Stories · 3 emails · Three 15-second videos · 3D product spin</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="wrap" id="continua"><video class="loop abre3" autoplay muted loop playsinline preload="metadata" poster="video/olly-tres-poster.jpg" width="1620" height="960" aria-label="The three 15-second videos playing side by side, without sound"><source src="video/olly-tres.mp4" type="video/mp4"></video></div>

  {sec("Target's spin video scrambles the label.",
       "In the product video on Target, the jar turns and the label text breaks down. &ldquo;A Multitasking Blend of Vitamins&rdquo; turns into invented words, and &ldquo;130 gummies&rdquo; becomes &ldquo;10&rdquo;.",
       "On Amazon, the A+ section features other OLLY products instead of what's in Women's Multi.")}
  <div class="wrap">
    <div class="tres rv">
      {fig("giro_1", "Frame of the current Target video: the table title reads Nutrin Facts", "")}
      {fig("giro_2", "Frame of the current Target video: the line under Women's Multi is made of invented words", "")}
      {fig("giro_3", "Frame of the current Target video: the words Be Unstoppable cover the product name", "")}
    </div>
    {fig("aplus_atual", "Current Amazon A+ content: a bathroom shelf with other OLLY products, Hello Happy gummy worms, Bite-sized Mood Makers and The #1 Mood Supplements")}
    <p class="rot">Frames from the Target video and the Amazon A+ page, December 2026.</p>
  </div>

  {sec("Rebuilding the jar in Blender from four photos.",
       "I flattened four product photos from Target into one 360-degree label and wrapped it around a jar modeled in Blender. The 130 gummies inside match the pack count and were dropped in with a physics simulation.",
       "The spin slows on the Supplement Facts so you can read them.")}
  <div class="wrap">
    <div class="rv"><video class="loop cmp" autoplay muted loop playsinline preload="metadata" poster="video/olly-comparison-poster.jpg" width="1440" height="1280" aria-label="Side by side: the current spin video on the left and the 3D jar with a readable label on the right"><source src="video/olly-comparison.mp4" type="video/mp4"></video><p class="rot meio">Left, the current video. Right, my 3D version.</p></div>
    {fig("rotulo360", "The complete 360-degree label opened flat: seals, benefits, front, Supplement Facts and ingredients")}
  </div>

  {sec("Pulling the look from OLLY's own films.",
       "I collected 205 references. The most useful were frames from OLLY's films, with painted rooms, arches and hard late-afternoon sun. The Amazon page uses none of that look, so I brought it there.")}
  <div class="wrap">{fig("moodboard", "Twelve frames from OLLY's own films: painted pink, berry and yellow rooms, arches, a yellow kitchen and a woman at a pink counter")}<p class="rot">Frames from OLLY's films on Target. Their work, shown as reference.</p></div>

  {sec("Colors sampled from the label.",
       "Berry, pink and coral come from the label. Yellow comes from the film sets and highlights numbers and buttons.")}
  <div class="wrap">
    <div class="mosaico rv" aria-label="OLLY Women's Multi palette">
      <div class="big" style="background:#900045"><b>Berry</b>#900045<br>The label</div>
      <div class="claro" style="background:#F2799A"><b>Pink</b>#F2799A</div>
      <div class="claro" style="background:#FF665E"><b>Coral</b>#FF665E</div>
      <div class="claro" style="background:#F6C33C"><b>Yellow</b>#F6C33C<br>Numbers and buttons</div>
      <div style="background:#4A0024"><b>Deep berry</b>#4A0024<br>Text</div>
    </div>
  </div>

  {sec("Generating scenes around a blank jar.",
       "I generated 28 images in Gemini: people, sets, fruit and gummies. For product scenes I asked for a plain white jar and added the real label afterward, so the AI never drew text on it.")}
  <div class="wrap">
    <div class="duo rv">
      {fig("frasco_branco", "Laughing woman in a mustard sweater holding a plain white jar, as generated", "")}
      {fig("frasco_rotulo", "The same photo with the real OLLY Women's Multi label applied to the jar", "")}
    </div>
    <p class="rot">Left, as generated. Right, with the real label.</p>
    <div class="tres rv" style="margin-top:var(--gap)">
      {fig("gen_1", "Woman in a pink suit walking through a pink and yellow kitchen, eating a gummy", "")}
      {fig("gen_2", "Woman in a plaid sweater smiling at two gummies in her palm", "")}
      {fig("gen_3", "Woman with gray hair in a berry armchair closing the jar on a yellow table", "")}
    </div>
    {fig("gen_4", "The jar on a coral counter with two gummies on a yellow saucer, in window light")}
  </div>

  {sec("Three Amazon A+ boards.",
       "Board 1 covers the routine, board 2 the ingredients, board 3 the label itself. All 12 modules are 1464 × 600 px, the Amazon Premium A+ size.")}
  <div class="wrap rv">{abas("A+ boards", BOARDS, "v")}{visor(BOARDS, "v", "aplus_", "", "Scroll inside the page")}</div>

  {sec("Nine Meta ads across the funnel.",
       "Three ads introduce the gummy, four explain what's in it, and two bring people back with the full label and the 65-day supply.",
       "In Stories, headlines stay clear of Instagram's interface.")}
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Ad format">
      <button role="tab" aria-selected="true" aria-controls="g-feed" id="t-feed">Feed 1080 × 1350</button>
      <button role="tab" aria-selected="false" aria-controls="g-stories" id="t-stories">Stories 1080 × 1920</button>
    </div>
    <div class="grade-ads" id="g-feed" role="tabpanel" aria-labelledby="t-feed">{ads("feed")}</div>
    <div class="grade-ads stories" id="g-stories" role="tabpanel" aria-labelledby="t-stories" hidden>{ads("stories")}</div>
  </div>

  {sec("Three emails.",
       "One 600 px email per board. A welcome, a product email with the seven nutrients at 100% Daily Value or more, and a label email that answers questions on sugar, gelatin and kids.")}
  <div class="wrap rv">{abas("Emails", EM, "e")}{visor(EM, "e", "email_", " email", "Scroll inside the email")}</div>

  {sec("Three <span style='white-space:nowrap'>15-second</span> videos.",
       "I storyboarded all three and cut them to the music, at 96 BPM for the first two and 120 for the third.")}
  <div class="wrap">
    <div class="filmes rv">{"".join(f'<article><video controls playsinline preload="none" poster="video/{n}-poster.jpg" width="720" height="1280" aria-label="{E(t)}, 15-second vertical video with sound"><source src="video/{n}.mp4" type="video/mp4"></video><h3>{E(t)}</h3>{"".join(f"<p>{x}</p>" for x in ps)}</article>' for n, t, ps in FILMES)}</div>
    <div style="height:clamp(28px,4vw,56px)"></div>
    {fig("storyboard", "Storyboard of The fine print with six scenes, each with start and end frames and notes on motion, transition and sound")}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Keeping claims to the label.</h2>
      <ul class="regras">
        <li><b>Structure-function claims</b>Energy, immune and beauty claims use OLLY's wording, with the asterisk and FDA disclaimer.</li>
        <li><b>What it contains</b>The FAQ says it has gelatin and 2 g of added sugars.</li>
        <li><b>What I left out</b>The Target video mentions calcium, which isn't on the current label. I also left out OLLY's &ldquo;#1&rdquo; claim because the source I found is from 2023.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <h2>Production workflow.</h2>
      <ol class="passos">
        <li><div><b>Research and product sheet</b><span>References, the Target and Amazon listings, and one sheet with every number I allowed myself to use.</span></div></li>
        <li><div><b>Copy</b><span>Drafted in Gemini from my brief, then checked against the label.</span></div></li>
        <li><div><b>3D</b><span>Jar, label, gummies and berries in Blender.</span></div></li>
        <li><div><b>Images and clips</b><span>Gemini and Google Flow.</span></div></li>
        <li><div><b>Layout</b><span>Built in code and placed in Figma as native, editable layers.</span></div></li>
        <li><div><b>Video</b><span>Blender and Remotion, with music and sound effects from ElevenLabs.</span></div></li>
      </ol>
    </div>
    <div class="wrap"><video class="making" controls playsinline preload="none" poster="video/breakdown-poster.jpg" width="1280" height="720" aria-label="52-second process video for the OLLY Women's Multi concept, with sound"><source src="video/breakdown.mp4" type="video/mp4"></video><p class="rot">The process in 52 seconds, with the 12 passes behind the 3D render.</p></div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept made for this portfolio. Not affiliated with, commissioned by or endorsed by OLLY. OLLY® belongs to its owner. Product facts come from the label shown on Target. People and scenes were generated with AI.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Working on a product page, ads or launch video? Get in touch</a>
      <div class="navcase">
        <a href="/work/osea/">← OSEA Undaria Algae Body Oil</a><a href="/work/seed/">Seed DS-01 →</a>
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
  // loops mudos: so tocam na tela e respeitam movimento reduzido
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && !calmo) e.target.play().catch(() => {}); else e.target.pause(); }), { threshold: .15 });
  document.querySelectorAll('video.loop').forEach(v => { if (calmo) { v.removeAttribute('autoplay'); v.controls = true; } vio.observe(v); });
  // um video com som por vez
  const comSom = [...document.querySelectorAll('.filmes video, .making')]; comSom.forEach(v => v.addEventListener('play', () => comSom.forEach(o => o !== v && o.pause())));
</script>
"""

TITLE = "OLLY Women's Multi · Amazon A+, Meta Ads, Email & Video concept · Erosnei Pereira Rosa"
DESC = "OLLY Women's Multi concept (2026): a readable 3D jar, three Amazon A+ boards, nine Meta ads, three emails, three 15-second videos and a process breakdown."
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<style>@font-face{{font-family:"Bricolage Grotesque";src:url("/assets/fonts/bricolage-grotesque-var-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}}@font-face{{font-family:"Libre Franklin";src:url("/assets/fonts/libre-franklin-var-latin.woff2") format("woff2");font-weight:100 900;font-display:swap}}</style>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/work/olly/">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/olly-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js')</script>
<style>
{css}{CSS_OLLY}
</style>
<link rel="stylesheet" href="/case.css?v=1">
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/olly/index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
