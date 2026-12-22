"""Gera work/goli/index.html (case Goli Dreamy Sleep). Uso: python tools/build_goli.py (na raiz do repo)."""
import os, re, html
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "work/goli/img")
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
                  "--g-roxo:#5D0173; --g-lavanda:#743D98; --g-noite:#3C0A57; --g-claro:#E9DDF3; --g-vinho:#731E37; --st-carvao:#3C0A57; --st-ouro:#D9B8F0; --st-bronze:#B98BE0;")

CSS_GOLI = """
  [hidden]{display:none!important}
  h1 .ponto{color:var(--g-lavanda)}
  h1 small{color:var(--g-lavanda)}
  .noite{background:var(--g-noite);color:#f1e8f8}
  .noite .num{color:#d9b8f0}
  .noite .legenda,.noite .legenda-p{color:#bfa6d6}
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
  .visor{position:relative;height:min(78vh,860px);overflow-y:auto;background:#fff;box-shadow:0 0 0 1px var(--verniz),0 30px 60px -30px rgba(60,10,87,.45);scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
  .visor img{display:block;width:100%;height:auto}
  .visor[hidden]{display:none}
  .dica{position:sticky;bottom:14px;display:block;width:max-content;margin:-58px auto 14px;padding:10px 16px;border-radius:999px;background:var(--g-noite);color:#fff;font:600 11px var(--f-body);letter-spacing:.14em;text-transform:uppercase;pointer-events:none;transition:opacity .4s}
  .visor.rolou .dica{opacity:0}
  /* corte: imagens do Goli mostram o quadro inteiro */
  .mod.full img,.par img{aspect-ratio:auto;object-fit:contain;height:auto}
  .par{align-items:start}
  /* anúncios simulados no Instagram */
  .grade-ads{display:grid;grid-auto-flow:column;grid-auto-columns:min(84%,360px);gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 18px;scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
  .grade-ads>figure{margin:0;scroll-snap-align:start}
  @media(min-width:900px){.grade-ads{grid-auto-flow:row;grid-template-columns:repeat(3,1fr);grid-auto-columns:auto;gap:40px 32px;overflow:visible;padding:0}}
  .grade-ads figcaption{font:400 14px/1.45 var(--f-body);color:var(--grafite);margin-top:14px}
  .grade-ads figcaption b{font-weight:600;color:var(--tinta)}
  .ig{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font:400 14px/1.35 var(--ui);color:#000;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 24px 48px -24px rgba(60,10,87,.45)}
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
  .igs{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;position:relative;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#111;font:400 14px/1.3 var(--ui);color:#fff;box-shadow:0 24px 48px -24px rgba(60,10,87,.55)}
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
  .noite .passos span{color:#cdb8e0}
  .citacao{font:800 clamp(26px,3.8vw,54px)/1.05 var(--f-display);letter-spacing:-.01em;max-width:24ch}
  .citacao em{font-style:normal;color:var(--g-lavanda)}
  .regras{list-style:none;padding:0;display:grid;gap:14px;margin-top:8px}
  .regras li{padding:16px 18px;background:#fff;box-shadow:0 0 0 1px var(--verniz)}
  .regras b{display:block;font:700 17px/1.3 var(--f-body);color:var(--g-roxo);margin-bottom:4px}
"""

ADS = [("1_1", "Top of funnel", "Taste first", "Shop now", "Say hello to the sleep of your dreams. Two heavenly little Goli® gummies help you Fall Asleep Faster &amp; Stay Asleep Longer.†"),
       ("1_2", "Top of funnel", "The brand's sleep-position quiz", "Learn more", "Starfish or Free Faller? Chew 2 Goli® Dreamy Sleep Gummies at bedtime and drift off into the sleep of your dreams tonight."),
       ("1_3", "Middle", "Three steps, one gummy", "Shop now", "Skip the pills. Two delicious Goli® Dreamy Sleep Gummies help you Relax &amp; Calm the Mind† and Wake Up Rested.†"),
       ("2_1", "Middle", "The formula, in plain words", "Learn more", "Melatonin 5 mg, Lemon Balm 90 mg, Magnesium 50 mg, Vitamin D2 &amp; a 40 mg Herbal Blend, all in 2 heavenly Goli® gummies."),
       ("2_2", "Middle", "What's left out", "Shop now", "Vegan, gluten-free, non-GMO &amp; gelatin-free. Zero artificial sweeteners or synthetic colors, just 2 delicious gummies."),
       ("2_3", "Top / middle", "Five ingredients in orbit", "Shop now", "5 mg Melatonin meets 90 mg Lemon Balm, 50 mg Magnesium, Vitamin D2 &amp; Tart Cherry, Chamomile &amp; Passionflower in 2 gummies.†"),
       ("3_1", "Retargeting", "Pill vs. gummy, format only", "Shop now", "Typical melatonin pill: chalky &amp; dry. Goli® Dreamy Sleep: 2 delicious vegan gummies with Lemon Balm &amp; Magnesium.†"),
       ("3_2", "Retargeting", "Reviews and the refund", "Shop now", "1,000,000+ brand reviews, 100K+ retailers &amp; a 100% hassle-free refund. Ready to meet the sleep of your dreams?"),
       ("3_3", "Retargeting", "The ritual and the guarantee", "Shop now", "Two Goli® Dreamy Sleep Gummies at bedtime help you Wake Up Rested &amp; Refreshed.† Backed by a 100% hassle-free refund.")]
COR = {"1": "#743D98", "2": "#5D0173", "3": "#3C0A57"}
LIKES = {"1_1": "2,184", "1_2": "1,906", "1_3": "1,347", "2_1": "988", "2_2": "1,122", "2_3": "1,415", "3_1": "1,731", "3_2": "2,560", "3_3": "1,268"}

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
        alt = f"Instagram {kind} ad mockup for Goli Dreamy Sleep, ad {k.replace('_', '.')}"
        if kind == "feed":
            card = (f'<div class="ig"><div class="ig-top">{AV}<div><div class="ig-nome">goli {I_VER}</div><div class="ig-sub">Sponsored</div></div>{I_MAIS}</div>'
                    f'<img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="ig-cta" style="background:{COR[k[0]]}">{cta}{I_SETA}</div>'
                    f'<div class="ig-acoes">{I_ACOES}</div>'
                    f'<div class="ig-txt"><p><b>{LIKES[k]} likes</b></p><p><b>goli</b> {txt}</p><p class="cinza">View all comments</p></div></div>')
        else:
            card = (f'<div class="igs"><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="igs-top"><div class="igs-barra"><i></i><i></i><i></i></div><div class="linha">{AV}<div><div class="ig-nome">goli {I_VER}</div><div class="ig-sub">Sponsored</div></div><div class="dir">{I_MAIS_B}{I_X}</div></div></div>'
                    f'<div class="igs-bx">{I_SOBE}<span>{cta}</span></div></div>')
        out.append(f'<figure>{card}{legenda(k, f, a)}</figure>')
    return "".join(out)

EM = [(1, 'Email 1 · Welcome', 'Email 1: Sleep Better and Longer, three benefits and the bedtime ritual'), (2, 'Email 2 · Formula', 'Email 2: Meet the Dream Team, five ingredients and what stays out'), (3, 'Email 3 · Proof', 'Email 3: Try it risk-free, reviews, pill comparison and guarantee')]

BOARDS = [("board1", "Board 1 · Say hello", "Amazon A+ board 1: hero, benefits, brand story and bedtime ritual"),
          ("board2", "Board 2 · Ingredients", "Amazon A+ board 2: ingredient hero, dose map, plant-based badges and what's in / what's out"),
          ("board3", "Board 3 · Proof", "Amazon A+ board 3: reviews, risk-free guarantee, pill comparison, night timeline and FAQ")]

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
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 03 / 08</span></div>
      <h1>Dreamy<br>Sleep<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A conversion kit for an existing product: three Amazon A+ boards, nine Meta ads in feed and Stories, and three emails. Same Goli brand, adapted into a soft purple visual system for the sleep gummy.</p>
        <dl class="ficha">
          <div><dt>Brand</dt><dd>Goli Nutrition (self-initiated concept, not affiliated)</dd></div>
          <div><dt>Sector</dt><dd>DTC supplements · Amazon · Meta Ads</dd></div>
          <div><dt>Deliverables</dt><dd>3 A+ boards (13 modules) · 9 ads × feed and Stories · 3 emails · icon set · asset library</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="wrap" id="continua">
    {fig("aplus_1_1_hero", "Amazon A+ hero: the Goli Dreamy Sleep bottle floating over a sea of lavender clouds under a crescent moon, with the headline Sleep Better and Longer", eager=True)}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Building the assets that sell the product.</h2>
      <div>
        <p>Goli already has an established identity on Amazon and paid social. Instead of redesigning the brand, I built the performance assets that come after it for one SKU, Dreamy Sleep.</p>
        <p>The kit covers the Amazon detail page, prospecting and retargeting ads, and email flows. Everything follows Goli's existing look and US supplement compliance rules.</p>
      </div>
    </div>
  </section>

  <section class="texto rv">
    <div class="wrap">
      <h2>Sorting 343 references by color.</h2>
      <div>
        <p>I pulled 343 references from Pinterest, Behance, Dribbble, The Dieline and Packaging of the World, then grouped them by approach: monochrome scenes, ingredient explosions, x-ray callouts, Amazon grids, studio compositions and trust signals.</p>
        <p>Filtering down to purple packaging showed what other sleep brands do with the color: dark, heavy, spa-like visuals. Goli's tone is light and playful, so I kept the night palette soft.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("moodboard_roxo", "Moodboard of purple-packaged products collected from Pinterest, Behance and Dribbble, with Goli's own Dreamy Sleep photos on top")}</div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Starting from the supplement facts.</h2>
      <div>
        <p>Every claim and number comes from the real label: 5 mg melatonin, 90 mg lemon balm, 50 mg magnesium, 5 mcg vitamin D2, a 40 mg herbal blend, 60 gummies, 30 servings, not for children.</p>
        <p>Checking the product closely also shaped the lighting. The bottle is purple, but the gummy is wine red. Because it is the only warm element in a purple scene, I lit it to stand out in every frame.</p>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="mosaico rv" aria-label="Dreamy Sleep palette">
      <div class="big" style="background:#5D0173"><b>Sleep Purple</b>#5D0173<br>On the label</div>
      <div style="background:#3C0A57"><b>Night</b>#3C0A57</div>
      <div style="background:#743D98"><b>Ad Purple</b>#743D98</div>
      <div style="background:#875292"><b>Lavender</b>#875292</div>
      <div style="background:#731E37"><b>Gummy Wine</b>#731E37<br>The warm spot</div>
      <div class="claro" style="background:#E9DDF3"><b>Cloud</b>#E9DDF3</div>
      <div class="claro" style="background:#FFFFFF"><b>Cap White</b>#FFFFFF</div>
    </div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Generating scenes around the real bottle.</h2>
      <div>
        <p>I generated the backgrounds in Gemini with Goli's real packshot as the reference, to keep the label accurate. All images were generated without text so I could set live type in Figma.</p>
        <p>One brief produced 16 assets: hero scenes, empty podiums for compositing, and sheets of loose elements on green (clouds, moon, stars, gummies, lemon balm, chamomile, passionflower, tart cherries), which I cut into 25 pieces in Adobe.</p>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="par rv">
      {fig("gen_03_gomas", "Bottle tipped over on a cloud, wine-red gummies spilling out", "")}
      {fig("gen_05_portal", "Giant circular portal with a crescent moon and a cloud staircase leading to the bottle", "")}
    </div>
    <div class="par rv mod">
      {fig("gen_04_cetim", "Bottle wrapped in lavender satin with chamomile and lemon balm", "")}
      {fig("gen_11_pedestal", "The bottle on a soft pedestal in an empty lavender dream set, made for compositing", "")}
    </div>
    {fig("recortes", "Twenty-five cut-out elements: clouds, moon, stars, gummies from three angles, lemon balm, chamomile, passionflower, tart cherries and bubbles")}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Icons, typography and copy.</h2>
      <div>
        <p>I selected 26 open-source duotone icons from Phosphor to cover the label ingredients, the four sleep positions from Goli's quiz and the product badges. I added a matching-weight strike to the "Non-GMO" and "Gelatin-free" icons.</p>
        <p>Headlines use a heavy geometric sans close to Goli's, paired with a handwritten accent for playful callouts, the way the brand places casual notes over product photos.</p>
        <p>I wrote the verbal brief and used Gemini to draft message pillars, headlines, ad copy and emails, then edited every line for tone and supplement compliance.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("icones", "Icon sheet: 26 duotone icons in brand purple and in white on purple")}</div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Three Amazon A+ boards.</h2>
      <div>
        <p>Board 1 leads with the product experience. Board 2 breaks down the formula. Board 3 handles objections with reviews, a refund policy, a pill comparison, a bedtime routine and an FAQ.</p>
        <p>Across all 13 modules (1464 × 600 px, Amazon A+ Premium size), I avoided placing two product shots back to back. Alternating bottle scenes with text and benefit modules keeps the page scannable.</p>
      </div>
    </div>
  </section>
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="A+ boards">
      {"".join(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="v-{k}" id="t-{k}">{E(t)}</button>' for i, (k, t, a) in enumerate(BOARDS))}
    </div>
    {"".join(f'<div class="visor" role="tabpanel" id="v-{k}" aria-labelledby="t-{k}" tabindex="0"{"" if i == 0 else " hidden"}><img src="img/aplus_{k}.webp" {wh("aplus_" + k)} loading="lazy" alt="{E(a)}"><span class="dica">Scroll inside the page ↓</span></div>' for i, (k, t, a) in enumerate(BOARDS))}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Nine Meta ads across the funnel.</h2>
      <div>
        <p>Each A+ board feeds three ads. Top-of-funnel ads introduce the taste and sleep angle, mid-funnel ads compare ingredients, and retargeting ads focus on reviews, the refund and the two-gummy routine.</p>
        <p>For Stories, I reused the feed framing and extended the scene's background color into the top 250 px and bottom 340 px safe zones, so Instagram's UI never covers the layout.</p>
      </div>
    </div>
  </section>
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Ad format">
      <button role="tab" aria-selected="true" aria-controls="g-feed" id="t-feed">Feed 1080 × 1350</button>
      <button role="tab" aria-selected="false" aria-controls="g-stories" id="t-stories">Stories 1080 × 1920</button>
    </div>
    <div class="grade-ads" id="g-feed" role="tabpanel" aria-labelledby="t-feed">{ads("feed")}</div>
    <div class="grade-ads stories" id="g-stories" role="tabpanel" aria-labelledby="t-stories" hidden>{ads("stories")}</div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Framing the pill comparison.</h2>
      <div>
        <p>For the pill-versus-gummy ad, I generated the visual opposite of Goli: an unbranded gray bottle, chalky tablets, a glass of water and flat office light. The contrast stays strictly on the format.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("comprimido_comum", "Unbranded gray supplement bottle, chalky white tablets and a half glass of water under flat light")}</div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Three emails to match the boards.</h2>
      <div>
        <p>Each board translates into one 600 px email: a welcome email covering benefits and the bedtime routine, a formula email listing what is left out, and a conversion email with reviews, the pill comparison and the guarantee. Every email closes with a P.S. in Goli's voice.</p>
      </div>
    </div>
  </section>
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Emails">
      {"".join(f'<button role="tab" aria-selected="{"true" if i == 1 else "false"}" aria-controls="e-{i}" id="te-{i}">{E(t)}</button>' for i, t, a in EM)}
    </div>
    {"".join(f'<div class="visor email" role="tabpanel" id="e-{i}" aria-labelledby="te-{i}" tabindex="0"{"" if i == 1 else " hidden"}><img src="img/email_{i}.webp" {wh(f"email_{i}")} loading="lazy" alt="{E(a)}"><span class="dica">Scroll inside the email ↓</span></div>' for i, t, a in EM)}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Supplement compliance rules.</h2>
      <ul class="regras">
        <li><b>The dagger (†)</b>Every structure-function claim (falling asleep faster, calming the mind) carries a † linked to the FDA disclaimer. Non-claim headlines do not.</li>
        <li><b>Accurate numbers</b>Goli has 1,000,000+ reviews, not "millions of customers". Any draft that stretched that number was rewritten.</li>
        <li><b>Format-only comparisons</b>The pill side only mentions "chalky &amp; dry" and "needs a glass of water", with no competitor names or formula claims.</li>
        <li><b>Age warning</b>"Not for children" appears in the routine module, the FAQ and every email.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <h2>Production workflow.</h2>
      <ol class="passos">
        <li><div><b>Research and specs</b><span>343 references sorted by direction, plus a spec sheet from the real label.</span></div></li>
        <li><div><b>Copy and compliance</b><span>My verbal brief, drafts with Gemini, and final edits for tone and FDA rules.</span></div></li>
        <li><div><b>AI assets</b><span>16 scenes and element sheets generated in Gemini with the real packshot as reference.</span></div></li>
        <li><div><b>Cleanup and icons</b><span>25 cut-outs cleaned in Adobe and 26 Phosphor icons recolored.</span></div></li>
        <li><div><b>Layout system</b><span>Built in code so A+ boards, ads and emails share grids, type and spacing, then exported as editable Figma frames.</span></div></li>
      </ol>
    </div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept made for this portfolio. Not affiliated with, commissioned by or endorsed by Goli Nutrition. Goli® and the Dreamy Sleep packaging belong to their respective owners. Product facts come from the public label and website, and scenes were generated with AI using the real packshot as reference.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Need a product page, ads and emails that work as one system? Let's talk →</a>
      <div class="navcase">
        <a href="/work/seed/">← Seed DS-01</a><a href="/work/strawplast/">Strawplast →</a>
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
  const rolar = document.querySelector('.rolar');
  const dica = () => rolar.classList.toggle('some', scrollY > 140);
  addEventListener('scroll', dica, { passive: true }); dica();
  rolar.addEventListener('click', e => { e.preventDefault(); scrollBy({ top: innerHeight * .8, behavior: 'smooth' }); });
</script>
"""

TITLE = "Goli Dreamy Sleep · Amazon A+, Meta Ads & Email concept · Erosnei Pereira Rosa"
DESC = "Goli Dreamy Sleep concept (2026): three Amazon A+ boards, nine Meta ads in feed and Stories and three emails for a DTC sleep gummy, built in the brand's current look with supplement claim rules."
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<style>@font-face{{font-family:"Bricolage Grotesque";src:url("/assets/fonts/bricolage-grotesque-var-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}}@font-face{{font-family:"Libre Franklin";src:url("/assets/fonts/libre-franklin-var-latin.woff2") format("woff2");font-weight:100 900;font-display:swap}}</style>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/work/goli/">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/goli.webp">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js')</script>
<style>
{css}{CSS_GOLI}
</style>
<link rel="stylesheet" href="/case.css?v=1">
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/goli/index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
