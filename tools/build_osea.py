"""Gera work/osea/index.html (case OSEA Undaria Algae Body Oil). Uso: python tools/build_osea.py (na raiz do repo)."""
import os, re, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "work/osea/img")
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
                  "--g-roxo:#1D4D41; --g-lavanda:#B4740F; --g-noite:#4A2C10; --g-claro:#FCF8DD; --g-vinho:#1D4D41; --st-carvao:#4A2C10; --st-ouro:#ECC657; --st-bronze:#C8871E;")

CSS_OSEA = """
  [hidden]{display:none!important}
  h1 .ponto{color:var(--g-lavanda)}
  h1 small{color:var(--g-lavanda)}
  .noite{background:var(--g-noite);color:#FCF8DD}
  .noite .num{color:#ECC657}
  .noite .legenda,.noite .legenda-p{color:#E8D3AC}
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
  .visor{position:relative;max-height:min(78vh,860px);overflow-y:auto;background:#fff;box-shadow:0 0 0 1px var(--verniz),0 30px 60px -30px rgba(74,44,16,.45);scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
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
  .ig{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font:400 14px/1.35 var(--ui);color:#000;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 24px 48px -24px rgba(74,44,16,.45)}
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
  .igs{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;position:relative;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#111;font:400 14px/1.3 var(--ui);color:#fff;box-shadow:0 24px 48px -24px rgba(74,44,16,.55)}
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
  .noite .passos li::before{color:#ECC657}
  .noite .passos li{border-color:rgba(255,255,255,.15)}
  .noite .passos span{color:#E8D3AC}
  .citacao{font:800 clamp(26px,3.8vw,54px)/1.05 var(--f-display);letter-spacing:-.01em;max-width:24ch}
  .citacao em{font-style:normal;color:var(--g-lavanda)}
  /* video vertical + storyboard */
  .filme{display:grid;gap:24px;align-items:start}
  .filme video{display:block;width:100%;height:auto;object-fit:cover;max-width:420px;margin-inline:auto;aspect-ratio:9/16;border-radius:20px;background:#4A2C10;box-shadow:0 30px 60px -30px rgba(74,44,16,.6)}
  .filme figure{margin:0}
  .filme img{display:block;width:100%;height:auto}
  @media(min-width:900px){.filme{grid-template-columns:minmax(0,400px) minmax(0,1fr);gap:40px;align-items:center}.filme video{margin:0;max-width:none}}
  .making{grid-column:1/-1;display:block;width:100%;height:auto;aspect-ratio:16/9;margin-top:clamp(28px,4vw,56px);border-radius:14px;background:#000}
  .noite p{color:#FCF8DD}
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
  .filmes video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:20px;background:#4A2C10;box-shadow:0 30px 60px -30px rgba(74,44,16,.6)}
  .filmes h3{font:800 clamp(22px,2vw,30px)/1.05 var(--f-display);letter-spacing:-.01em;margin:0;text-transform:none}
  .filmes p{margin:0;font-size:15px;line-height:1.55;color:var(--grafite)}
  @media(min-width:900px){.filmes{grid-template-columns:repeat(2,minmax(0,400px));justify-content:center;gap:56px}}
  @media(max-width:899px){.filmes video{max-width:420px;margin-inline:auto}}
  @media(min-width:900px){.mosaico .cheio{grid-column:1/-1;aspect-ratio:6/1}}
  @media(max-width:899px){.mosaico .cheio{grid-column:span 2;aspect-ratio:2/1}}
  .rot{font:400 14px/1.45 var(--f-body);color:var(--grafite);margin:12px 0 0}
  .regras{list-style:none;padding:0;display:grid;gap:14px;margin-top:8px}
  .regras li{padding:16px 18px;background:#fff;box-shadow:0 0 0 1px var(--verniz)}
  .regras b{display:block;font:700 17px/1.3 var(--f-body);color:var(--g-roxo);margin-bottom:4px}
"""

ADS = [("1_1", "Top of funnel", "The tagline", "Shop now", "Seaweed-infused body oil for visibly firmer, glowing skin. Fragrance free."),
       ("1_2", "Middle", "A study result, with its footnote", "Learn more", "53 women, 2 weeks. 100% agreed their skin looked firmer.*"),
       ("1_3", "Top of funnel", "The tattoo tip", "Shop now", "Massage it over body art to increase vibrancy. Seaweed-infused, fragrance free."),
       ("2_1", "Top of funnel", "Where the oil starts", "Learn more", "Hand-harvested Undaria seaweed, soaked in barrels of oils. Then it goes on your skin."),
       ("2_2", "Middle", "Why the color changes", "Learn more", "Light gold, deep gold or green. Each seaweed harvest gives the oil its own color."),
       ("2_3", "Middle", "Fragrance free", "Shop now", "No fragrance or essential oils added. Hypoallergenic and dermatologist tested."),
       ("3_1", "Middle", "The texture", "Shop now", "A rich body oil that absorbs fast and leaves skin silky."),
       ("3_2", "Retargeting", "One use", "Shop now", "96% agreed it gave skin a healthy, youthful glow after 1 use.*"),
       ("3_3", "Retargeting", "The routine", "Shop now", "Massage a generous amount into dry or damp skin. Morning, night, all over.")]
COR = {"1": "#1D4D41", "2": "#7A4A17", "3": "#1D4D41"}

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
        alt = f"Instagram {kind} ad mockup for OSEA Undaria Algae Body Oil, ad {k.replace('_', '.')}: {a}"
        if kind == "feed":
            card = (f'<div class="ig"><div class="ig-top">{AV}<div><div class="ig-nome">osea</div><div class="ig-sub">Sponsored</div></div>{I_MAIS}</div>'
                    f'<img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="ig-cta" style="background:{COR[k[0]]}">{cta}{I_SETA}</div>'
                    f'<div class="ig-acoes">{I_ACOES}</div>'
                    f'<div class="ig-txt"><p><b>osea</b> {txt}</p></div></div>')
        else:
            card = (f'<div class="igs"><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="igs-top"><div class="igs-barra"><i></i><i></i><i></i></div><div class="linha">{AV}<div><div class="ig-nome">osea</div><div class="ig-sub">Sponsored</div></div><div class="dir">{I_MAIS_B}{I_X}</div></div></div>'
                    f'<div class="igs-bx">{I_SOBE}<span>{cta}</span></div></div>')
        out.append(f'<figure>{card}{legenda(k, f, a)}</figure>')
    return "".join(out)

EM = [(1, 'Email 1 · Wear the sea', 'Email 1: Wear the sea, a welcome email with how to use the oil and the tattoo tip'), (2, 'Email 2 · From seaweed to oil', 'Email 2: How seaweed becomes body oil, with the ingredients and the three oil colors'), (3, 'Email 3 · The study', 'Email 3: 53 women tried it for two weeks, with results after one use and after two weeks')]
BOARDS = [("board1", "Board 1 · Wear the sea", "Amazon A+ board 1: woman at the shoreline with the bottle, three ingredients, how to use the oil, and the fragrance-free module on a stone"),
          ("board2", "Board 2 · It starts with a soak", "Amazon A+ board 2: backlit Undaria seaweed, study results next to a portrait, three bottles in different oil colors, and a tattooed arm"),
          ("board3", "Board 3 · Look closer", "Amazon A+ board 3: the bottle against the sunset, a timeline of study results, oil on skin in close-up, and five common questions")]

FILMES = [("osea-inside-the-oil", "A world inside the oil", 16, "The camera pulls back from seaweed underwater to a drop of oil, then to the bottle on the beach. The narration names the seaweed and the four oils. The sea is AI video; the oil and the bottle are 3D."),
          ("osea-wear-the-sea", "Wear the sea", 15, "The S in the logo becomes a line of oil, the spine of a seaweed blade, four drops and a ring around the study result.*")]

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
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 02 / 10</span></div>
      <h1>OSEA<br>Undaria Algae Body Oil<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A redesign of OSEA's Amazon page for its fragrance-free seaweed body oil, extended to Meta ads, emails and two short films. The current page never shows the seaweed, so I gave it a board of its own.</p>
        <dl class="ficha">
          <div><dt>Brand</dt><dd>OSEA (self-initiated concept, not affiliated)</dd></div>
          <div><dt>Sector</dt><dd>Skincare · Amazon · Meta Ads</dd></div>
          <div><dt>Deliverables</dt><dd>3 A+ boards (12 modules) · 9 ads for feed and Stories · 3 emails · Two short films · 3D bottle in three oil colors</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="wrap" id="continua">{fig("abertura", "Amazon A+ module: a backlit blade of Undaria seaweed on the beach at sunset, with the headline It starts with a soak", eager=True)}</div>

  {sec("A seaweed oil with no seaweed on the page.",
       "I reviewed the six A+ modules on Amazon. Seaweed appears only in text, no module shows a face, and the first one is the logo on white.",
       "The footnotes under the results don't say how many people took part, though OSEA's own site does: 53 women over two weeks. The tip about using the oil on tattoos is one small line under the instructions.")}
  <div class="wrap">
    {fig("aplus_atual", "The six current Amazon A+ modules: logo, product with benefits, study results, ingredients, how to use and brand story")}
    <p class="rot">Current A+ content on Amazon, December 2026.</p>
  </div>

  {sec("From underwater kelp to the beach.",
       "I collected 233 references across 12 boards. My first direction was an underwater kelp forest, which was too green for a gold oil.",
       "I moved to the beach in late sun, where backlit seaweed has the same color as the oil.")}
  <div class="wrap">
    <div class="duo rv">
      {fig("dir_alga", "Blade of Undaria seaweed lit from behind by a low sun", "")}
      {fig("dir_oleo", "Close-up of the bottle lit from behind, with the oil glowing amber", "")}
    </div>
    <p class="rot">Seaweed and oil in the same light.</p>
  </div>

  {sec("Colors taken from the oil.",
       "Cream and dark green are already OSEA's. Gold is sampled from the oil and extended with sand, amber and bronze.")}
  <div class="wrap">
    <div class="mosaico rv" aria-label="OSEA concept palette">
      <div class="big claro" style="background:#ECC657"><b>Oil gold</b>#ECC657<br>Sampled from the oil</div>
      <div class="claro" style="background:#FCF8DD"><b>Cream</b>#FCF8DD<br>From OSEA</div>
      <div class="claro" style="background:#E8D3AC"><b>Sand</b>#E8D3AC</div>
      <div style="background:#7A4A17"><b>Bronze</b>#7A4A17</div>
      <div style="background:#1D4D41"><b>OSEA green</b>#1D4D41<br>Logo, text, icons</div>
      <div class="claro cheio" style="background:#C8871E"><b>Amber</b>#C8871E</div>
    </div>
  </div>

  {sec("A 3D bottle that casts gold light.",
       "I modeled the frosted glass, white pump and fragrance-free label in Blender from product photos. Sunlight passes through the oil and tints the shadow on the sand.",
       "Each seaweed harvest changes the color of the real product, so I rendered the oil in light gold, deep gold and olive.")}
  <div class="wrap">
    {fig("frascos", "Three 3D bottles on wet sand, with light gold, deep gold and olive oil")}
  </div>

  {sec("Generating people around a blank bottle.",
       "I generated 42 images in Gemini and kept 37. For photos of people with the product, I asked for a plain glass bottle and added the real label afterward, so the AI never drew text on it.")}
  <div class="wrap">
    <div class="duo rv">
      {fig("frasco_liso", "Woman with short gray hair at the shoreline holding a plain glass bottle, as generated", "")}
      {fig("frasco_rotulo", "The same photo with the real OSEA label applied to the bottle", "")}
    </div>
    <p class="rot">Left, as generated. Right, with the real label.</p>
    <div class="tres rv" style="margin-top:var(--gap)">
      {fig("gen_1", "Woman with dark hair tied back laughing on the beach", "")}
      {fig("gen_2", "Hands massaging oil into a leg, with the bottle on a stone beside it", "")}
      {fig("gen_3", "Woman seen from behind with a seaweed tattoo on her arm", "")}
    </div>
  </div>

  {sec("Three Amazon A+ boards.",
       "Board 1 covers ingredients and routine, board 2 the seaweed and the study results, board 3 the bottle and common questions. In the first two, modules with people alternate with modules without.",
       "All 12 are 1464 × 600 px, the Amazon Premium A+ size.")}
  <div class="wrap rv">{abas("A+ boards", BOARDS, "v")}{visor(BOARDS, "v", "aplus_", "", "Scroll inside the page")}</div>

  {sec("Nine Meta ads across the funnel.",
       "Three ads introduce the oil, four explain it and two bring people back. The tattoo tip became &ldquo;Your tattoo called. It wants oil.&rdquo; The color change between harvests became &ldquo;Yours might be greener.&rdquo;",
       "In Stories, headlines stay clear of Instagram's interface.")}
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Ad format">
      <button role="tab" aria-selected="true" aria-controls="g-feed" id="t-feed">Feed 1080 × 1350</button>
      <button role="tab" aria-selected="false" aria-controls="g-stories" id="t-stories">Stories 1080 × 1920</button>
    </div>
    <div class="grade-ads" id="g-feed" role="tabpanel" aria-labelledby="t-feed">{ads("feed")}</div>
    <div class="grade-ads stories" id="g-stories" role="tabpanel" aria-labelledby="t-stories" hidden>{ads("stories")}</div>
    <p class="rot">*Third-party clinical and consumer perception study, 2 weeks, 53 women ages 25-65.</p>
  </div>

  {sec("Three emails.",
       "One 600 px email per board: a welcome, how seaweed becomes body oil, and the study results after one use and after two weeks.")}
  <div class="wrap rv">{abas("Emails", EM, "e")}{visor(EM, "e", "email_", " email", "Scroll inside the email")}</div>

  {sec("Two films, 16 and 15 seconds.",
       "Both end on &ldquo;Wear the sea&rdquo;. One follows the seaweed into the oil with a single camera move. The other is built from type, flat color and a line of oil.")}
  <div class="wrap">
    <div class="filmes rv">{"".join(f'<article><video controls playsinline preload="none" poster="video/{n}-poster.jpg" width="720" height="1280" aria-label="{E(t)}, {d}-second vertical video with sound"><source src="video/{n}.mp4" type="video/mp4"></video><h3>{E(t)}</h3><p>{x}</p></article>' for n, t, d, x in FILMES)}</div>
    <p class="rot">*Consumer perception, third-party study, 2 weeks, 53 women ages 25 to 65.</p>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Keeping claims cosmetic.</h2>
      <ul class="regras">
        <li><b>Appearance only</b>Copy says &ldquo;visibly firmer&rdquo; and &ldquo;agreed skin looked firmer&rdquo;. It makes no claim to treat or repair skin.</li>
        <li><b>Study details in view</b>Every percentage has a note with the study length, the number of women and their ages.</li>
        <li><b>The eczema seal</b>The National Eczema Association seal appears on its own, with no copy about eczema around it.</li>
        <li><b>What I left out</b>&ldquo;The healing power of the sea&rdquo;, which is on the current page.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <h2>Production workflow.</h2>
      <ol class="passos">
        <li><div><b>Research and product sheet</b><span>References, the Amazon, Ulta and OSEA pages, and one sheet with every fact I allowed myself to use.</span></div></li>
        <li><div><b>Copy</b><span>Drafted with AI from that sheet, then checked against it.</span></div></li>
        <li><div><b>3D</b><span>Bottle, oil and shadows in Blender.</span></div></li>
        <li><div><b>Images</b><span>Gemini.</span></div></li>
        <li><div><b>Layout</b><span>Built in code and placed in Figma as native, editable layers.</span></div></li>
        <li><div><b>Film</b><span>Google Flow for the underwater shot, Blender for the oil and bottle, and code for the flat-color film.</span></div></li>
      </ol>
    </div>
    <div class="wrap"><video class="making" controls playsinline preload="none" poster="video/breakdown-poster.jpg" width="1280" height="720" aria-label="53-second process video for the OSEA Undaria Algae Body Oil concept, with music"><source src="video/breakdown.mp4" type="video/mp4"></video><p class="rot">The process in 53 seconds, with the 3D passes and the camera move behind the first film.</p></div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept made for this portfolio. Not affiliated with, commissioned by or endorsed by OSEA. OSEA® and Undaria Algae™ belong to their owner. Product facts come from OSEA's site and packaging. People and scenes were generated with AI.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Working on a product page, ads or launch emails? Get in touch</a>
      <div class="navcase">
        <a href="/work/smalls/">← Smalls Freeze-dried Puffy Bird</a><a href="/work/olly/">OLLY Women's Multi →</a>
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

TITLE = "OSEA Undaria Algae Body Oil · Amazon A+, Meta Ads, Email & Film concept · Erosnei Pereira Rosa"
DESC = "OSEA Undaria Algae Body Oil concept (2026): a 3D bottle in three oil colors, three Amazon A+ boards, nine Meta ads, three emails, two short films and a process breakdown."
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<style>@font-face{{font-family:"Bricolage Grotesque";src:url("/assets/fonts/bricolage-grotesque-var-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}}@font-face{{font-family:"Libre Franklin";src:url("/assets/fonts/libre-franklin-var-latin.woff2") format("woff2");font-weight:100 900;font-display:swap}}</style>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/work/osea/">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/osea-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js')</script>
<style>
{css}{CSS_OSEA}
</style>
<link rel="stylesheet" href="/case.css?v=1">
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/osea/index.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", len(out))
