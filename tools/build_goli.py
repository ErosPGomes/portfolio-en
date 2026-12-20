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
  .mosaico div{aspect-ratio:1;display:flex;flex-direction:column;justify-content:flex-end;padding:clamp(14px,2vw,28px);color:#fff;font:600 10px/1.5 var(--f-body);letter-spacing:.14em;text-transform:uppercase}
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
  /* anúncios */
  .grade-ads{display:grid;grid-template-columns:repeat(2,1fr);gap:var(--gap)}
  .grade-ads figure{margin:0}
  .grade-ads img{border-radius:10px;box-shadow:0 18px 40px -18px rgba(60,10,87,.5)}
  .grade-ads figcaption{font:600 10px/1.5 var(--f-body);letter-spacing:.14em;text-transform:uppercase;color:var(--grafite);margin-top:10px}
  .grade-ads figcaption b{display:block;color:var(--tinta);letter-spacing:.06em}
  @media(min-width:900px){.grade-ads{grid-template-columns:repeat(3,1fr)}.grade-ads.stories{grid-template-columns:repeat(5,1fr)}}
  .funil{display:inline-block;margin-left:6px;padding:2px 8px;border-radius:999px;background:var(--g-claro);color:var(--g-roxo)}
  /* e-mails lado a lado */
  .emails{display:grid;grid-template-columns:1fr;gap:var(--gap)}
  .emails .visor{height:min(72vh,760px)}
  @media(min-width:900px){.emails{grid-template-columns:repeat(3,1fr)}}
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
  .antes-depois{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
  .antes-depois figcaption{font:600 10px/1.5 var(--f-body);letter-spacing:.14em;text-transform:uppercase;color:var(--grafite);margin-top:10px}
  .regras{list-style:none;padding:0;display:grid;gap:14px;margin-top:8px}
  .regras li{padding:16px 18px;background:#fff;box-shadow:0 0 0 1px var(--verniz)}
  .regras b{display:block;font:600 13px var(--f-body);letter-spacing:.08em;text-transform:uppercase;color:var(--g-roxo);margin-bottom:4px}
"""

ADS = [("1_1", "Sleep Better &amp; Longer.†", "Top of funnel", "Taste first"),
       ("1_2", "Made for Every Sleep Style", "Top of funnel", "The brand's sleep-position quiz"),
       ("1_3", "Chew. Unwind. Wake Up Refreshed.†", "Middle", "Three steps, one gummy"),
       ("2_1", "Ingredients You Can Pronounce", "Middle", "Formula, in plain words"),
       ("2_2", "All Dream. Zero Artificial Extras.", "Middle", "What's left out"),
       ("2_3", "More Than Just Melatonin.†", "Top / middle", "Five ingredients in orbit"),
       ("3_1", "Upgrade Your Bedtime Pill Today", "Retargeting", "Pill vs. gummy"),
       ("3_2", "Try It, Risk-Free!", "Retargeting", "Reviews + refund"),
       ("3_3", "Two Gummies. Thirty Dreamy Nights.", "Retargeting", "The ritual, the guarantee")]

def ads(kind):
    out = []
    for k, t, f, a in ADS:
        n = f"ad_{k}_{kind}"
        out.append(f'<figure><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="Meta ad, {kind}: {E(html.unescape(t))}"><figcaption><b>{t}</b>{E(a)}<span class="funil">{E(f)}</span></figcaption></figure>')
    return "".join(out)

BOARDS = [("board1", "Board 1 · Say hello", "Amazon A+ board 1: hero, benefits, brand story and bedtime ritual"),
          ("board2", "Board 2 · Ingredients", "Amazon A+ board 2: ingredient hero, dose map, plant-based badges and what's in / what's out"),
          ("board3", "Board 3 · Proof", "Amazon A+ board 3: reviews, risk-free guarantee, pill comparison, night timeline and FAQ")]

body = f"""
<header class="topo">
  <div class="wrap">
    <a class="marca-eros" href="/">EROSNEI PEREIRA ROSA.</a>
    <nav aria-label="Main"><a href="/#work">Case studies</a><a href="/#other">Other work</a><a href="/#about">About</a></nav>
    <a class="cta-topo" href="mailto:eros.pgomes@gmail.com">Get in touch →</a>
  </div>
</header>

<main>
  <a class="rolar" href="#continua" aria-label="Scroll to see the project">Scroll to see the project<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  <section class="abre">
    <div class="wrap">
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 06 / 06</span></div>
      <h1><small>Goli Dreamy Sleep · concept</small>Dreamy<br>Sleep<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A full selling kit for one product of a brand that already exists: three Amazon A+ boards, nine Meta ads in feed and Stories, and three emails. Same brand, one new world for the sleep gummy: purple, soft, a little sleepy.</p>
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
      <span class="num">01 — The brief I gave myself</span>
      <h2>Not a rebrand. A product that needs to sell.</h2>
      <div>
        <p>Goli is a gummy brand built on Amazon and paid social. Its brand is set: the bottle, the type, the playful voice. What I wanted to show is the work that comes after the brand: taking one product, Dreamy Sleep, and building everything that sells it.</p>
        <p>That means the Amazon detail page, ads for people who've never heard of it and for people who almost bought it, and emails for the list. All in the brand's current look, with supplement rules followed line by line.</p>
      </div>
    </div>
  </section>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">02 — Research</span>
      <h2>343 references, then only the purple ones.</h2>
      <div>
        <p>I collected references from Pinterest, Behance, Dribbble, The Dieline and Packaging of the World and sorted them by direction: one-color worlds, exploding ingredients, x-ray callouts, Amazon grids, studio sculpture, trust signals.</p>
        <p>Then I kept only the products packed in purple. Seeing what other sleep brands do with the same color showed what to avoid: dark, heavy, spa-like. Goli's voice is light and funny, so the night had to be soft.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("moodboard_roxo", "Moodboard of purple-packaged products collected from Pinterest, Behance and Dribbble, with Goli's own Dreamy Sleep photos on top")}</div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">03 — The product</span>
      <h2>Read the label before designing anything.</h2>
      <div>
        <p>Every number in this project comes from the real label: 5 mg melatonin, 90 mg lemon balm, 50 mg magnesium, 5 mcg vitamin D2, a 40 mg herbal blend, 60 gummies, 30 servings, not for children. Nothing invented.</p>
        <p>One detail changed the art direction: the bottle is purple, but the gummy is wine red. Against a purple world, it is the only warm spot in the frame, so it gets light of its own in every image.</p>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="mosaico rv" aria-label="Dreamy Sleep palette">
      <div class="big" style="background:#5D0173"><b>Sleep Purple</b>#5D0173 · label</div>
      <div style="background:#3C0A57"><b>Night</b>#3C0A57</div>
      <div style="background:#743D98"><b>Ad Purple</b>#743D98</div>
      <div style="background:#875292"><b>Lavender</b>#875292</div>
      <div style="background:#731E37"><b>Gummy Wine</b>#731E37 · the warm spot</div>
      <div class="claro" style="background:#E9DDF3"><b>Cloud</b>#E9DDF3</div>
      <div class="claro" style="background:#FFFFFF"><b>Cap White</b>#FFFFFF</div>
    </div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">04 — The world</span>
      <h2>A purple dream, made with the real bottle.</h2>
      <div>
        <p>I generated the scenes in Gemini with Goli's real packshot attached as the reference, so the label stays the label. No text in any image: all type is set later, live, in Figma.</p>
        <p>Sixteen assets came out of one brief: hero scenes, empty backgrounds and podiums for compositing, and loose elements (clouds, moon, stars, gummies, lemon balm, chamomile, passionflower, tart cherries) on green so they could be cut out cleanly in Adobe.</p>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="tri rv">
      {fig("gen_03_gomas", "Bottle tipped over on a cloud, wine-red gummies spilling out", "")}
      {fig("gen_05_portal", "Giant circular portal with a crescent moon and a cloud staircase leading to the bottle", "")}
      {fig("gen_06A_janela", "A hand holding the bottle at an airplane window, purple dream sky outside", "")}
    </div>
    <div class="par rv mod">
      {fig("gen_04_cetim", "Bottle wrapped in lavender satin with chamomile and lemon balm", "")}
      {fig("gen_08_macro", "Macro of five translucent wine-red gummies on lavender satin", "")}
    </div>
    {fig("recortes", "Twenty-five cut-out elements: clouds, moon, stars, gummies from three angles, lemon balm, chamomile, passionflower, tart cherries and bubbles")}
  </div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">04b — What I threw away</span>
      <h2>The first porthole was a washing machine.</h2>
      <div>
        <p>AI gets you 80% fast. The other 20% is noticing what's wrong. The first "window to a dream" had a hinged round door: it read as laundry, not sky. I redid it as an airplane window, with a hand holding the bottle at a believable scale.</p>
      </div>
    </div>
  </section>
  <div class="wrap">
    <div class="antes-depois rv">
      <figure>{fig("gen_06_v1_lavadora", "Rejected version: a round hinged door that looks like a washing machine", "").replace('<figure class="">','').replace('</figure>','')}<figcaption>Rejected · reads as a washing machine</figcaption></figure>
      <figure>{fig("gen_06A_janela", "Final version: airplane window with a hand holding the bottle", "").replace('<figure class="">','').replace('</figure>','')}<figcaption>Final · airplane window</figcaption></figure>
    </div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">05 — Icons and type</span>
      <h2>One icon family, two colors.</h2>
      <div>
        <p>26 icons from Phosphor (open source, duotone), picked for the topics on the label: melatonin, lemon balm, chamomile, passionflower, tart cherry, magnesium, vitamin D, the four sleep positions from Goli's quiz, and the badges. "Non-GMO" and "Gelatin-free" got a strike at the same stroke weight.</p>
        <p>Headlines in a heavy geometric sans close to Goli's, and a handwritten line for the jokes, the way the brand writes "Soooooo Yummy!" over its photos.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("icones", "Icon sheet: 26 duotone icons in brand purple and in white on purple")}</div>

  <section class="noite texto">
    <div class="wrap">
      <span class="num">06 — Words</span>
      <p class="citacao">“Bedtime shouldn’t feel like a chore. <em>It should taste like a dream.</em>”</p>
      <div>
        <p>I wrote the brief for the verbal strategy and used Gemini as a copy partner: big idea, message pillars, do/don't tone, and every headline, ad text and email. Then I edited it the way a supplement brand's legal team would.</p>
      </div>
    </div>
  </section>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">07 — Amazon A+</span>
      <h2>Three boards, thirteen modules.</h2>
      <div>
        <p>Board 1 sells the feeling, board 2 explains the formula, board 3 removes the last doubts: reviews, a refund, a comparison with the usual melatonin pill, the night step by step, and an FAQ.</p>
        <p>One rule I learned while laying them out: never put two product shots in a row. The bottle appears, then a module of text and benefits, then the bottle again in a new scene. The page breathes, and the product keeps feeling new.</p>
      </div>
    </div>
  </section>
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="A+ boards">
      {"".join(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="v-{k}" id="t-{k}">{E(t)}</button>' for i, (k, t, a) in enumerate(BOARDS))}
    </div>
    {"".join(f'<div class="visor" role="tabpanel" id="v-{k}" aria-labelledby="t-{k}" tabindex="0"{"" if i == 0 else " hidden"}><img src="img/aplus_{k}.webp" {wh("aplus_" + k)} loading="lazy" alt="{E(a)}"><span class="dica">Scroll inside the page ↓</span></div>' for i, (k, t, a) in enumerate(BOARDS))}
    <p class="legenda-p">Each module is 1464 × 600 px, Amazon A+ Premium size. Scroll inside the frame as you would on the product page.</p>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">08 — Meta Ads</span>
      <h2>Nine ads for three moments.</h2>
      <div>
        <p>Three ads come out of each board. The first ones introduce the taste and the dream; the middle ones explain the formula to people comparing labels; the last ones go to people who visited and didn't buy: reviews, the refund, a two-gummy ritual.</p>
        <p>Stories reuse the feed framing. The top 250 px and bottom 340 px, where Instagram's buttons sit, are filled with the scene's own color instead of a zoomed-in photo.</p>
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
      <span class="num">08b — The boring side</span>
      <h2>The comparison needed a dull pill.</h2>
      <div>
        <p>For the pill-versus-gummy ad I generated the opposite of the brand on purpose: an unbranded gray bottle, chalky tablets, a glass of water, flat office light. No competitor names, no claims about them, only the format.</p>
      </div>
    </div>
  </section>
  <div class="wrap">{fig("comprimido_comum", "Unbranded gray supplement bottle, chalky white tablets and a half glass of water under flat light")}</div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">09 — Email</span>
      <h2>Same story, in the inbox.</h2>
      <div>
        <p>One email per board, 600 px wide: the welcome with the three benefits and the bedtime ritual, the formula email with what stays out of the bottle, and the conversion email with reviews, the pill comparison and the guarantee. Every one ends with a P.S. in the brand's voice.</p>
      </div>
    </div>
  </section>
  <div class="wrap rv">
    <div class="emails">
      {"".join(f'<div class="visor" tabindex="0" aria-label="Email {i}"><img src="img/email_{i}.webp" {wh(f"email_{i}")} loading="lazy" alt="{E(a)}"><span class="dica">Scroll ↓</span></div>' for i, a in [(1, "Email 1: Sleep Better and Longer, three benefits and the bedtime ritual"), (2, "Email 2: Meet the Dream Team, five ingredients and what stays out"), (3, "Email 3: Try it risk-free, reviews, pill comparison and guarantee")])}
    </div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <span class="num">10 — The rules</span>
      <h2>Supplement ads live or die by the fine print.</h2>
      <ul class="regras">
        <li><b>The dagger (†)</b>Every claim about what the product does (fall asleep faster, calm the mind) carries a † that points to the FDA disclaimer. Headlines that promise nothing don't get one.</li>
        <li><b>Numbers stay true</b>The brand has 1,000,000+ reviews. That is not "millions of customers", so copy that said it was rewritten.</li>
        <li><b>Compare the format, not the competitor</b>The pill side says only "chalky &amp; dry" and "needs a glass of water". No brand names, no claims about other formulas.</li>
        <li><b>Not for children</b>Stated in the ritual module, the FAQ and every email.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <span class="num">11 — How it was made</span>
      <h2>A small pipeline, mostly me deciding.</h2>
      <ol class="passos">
        <li><div><b>Research and label reading</b><span>343 references sorted by direction; product sheet from the real label.</span></div></li>
        <li><div><b>Verbal strategy and copy</b><span>My brief, Gemini as copy partner, my edits for tone and compliance.</span></div></li>
        <li><div><b>Asset generation</b><span>Gemini with the real packshot as reference; 16 assets plus redos.</span></div></li>
        <li><div><b>Cut-outs and icons</b><span>Adobe background removal and green-spill cleanup; Phosphor icons recolored.</span></div></li>
        <li><div><b>Layouts</b><span>Built as a code-driven system so A+, ads and emails share sizes, type and spacing, then delivered as editable Figma frames.</span></div></li>
      </ol>
    </div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept, made for this portfolio. Not affiliated with, commissioned or endorsed by Goli Nutrition. Goli® and the Dreamy Sleep packaging belong to their owners; product facts were taken from the public label and site. Scenes were generated with AI using the real packshot as reference.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Need a product page, ads and emails that match? Let's talk →</a>
      <div class="navcase">
        <a href="/work/happy-kids/">← Happy Kids</a><a href="/#other">Other work →</a>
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
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/goli/index.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
