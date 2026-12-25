"""Gera work/smalls/index.html (case Smalls Freeze-dried Puffy Bird). Uso: python tools/build_smalls.py (na raiz do repo)."""
import os, re, html, json, zlib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "work/smalls/img")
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
                  "--g-roxo:#141414; --g-lavanda:#CF2E25; --g-noite:#141414; --g-claro:#F8F7F3; --g-vinho:#141414; --st-carvao:#141414; --st-ouro:#FEE880; --st-bronze:#CF2E25;")

CSS_SMALLS = """
  [hidden]{display:none!important}
  h1 .ponto{color:var(--g-lavanda)}
  h1 small{color:var(--g-lavanda)}
  .noite{background:var(--g-noite);color:#F8F7F3}
  .noite .num{color:#FEE880}
  .noite .legenda,.noite .legenda-p{color:#D9D5C6}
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
  .visor{position:relative;max-height:min(78vh,860px);overflow-y:auto;background:#fff;box-shadow:0 0 0 1px var(--verniz),0 30px 60px -30px rgba(20,20,20,.45);scrollbar-width:thin;scrollbar-color:var(--g-lavanda) transparent}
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
  .ig{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font:400 14px/1.35 var(--ui);color:#000;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 24px 48px -24px rgba(20,20,20,.45)}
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
  .igs{--ui:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;position:relative;aspect-ratio:9/16;border-radius:18px;overflow:hidden;background:#111;font:400 14px/1.3 var(--ui);color:#fff;box-shadow:0 24px 48px -24px rgba(20,20,20,.55)}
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
  .noite .passos li::before{color:#FEE880}
  .noite .passos li{border-color:rgba(255,255,255,.15)}
  .noite .passos span{color:#D9D5C6}
  .citacao{font:800 clamp(26px,3.8vw,54px)/1.05 var(--f-display);letter-spacing:-.01em;max-width:24ch}
  .citacao em{font-style:normal;color:var(--g-lavanda)}
  /* video vertical + storyboard */
  .filme{display:grid;gap:24px;align-items:start}
  .filme video{display:block;width:100%;height:auto;object-fit:cover;max-width:420px;margin-inline:auto;aspect-ratio:9/16;border-radius:20px;background:#141414;box-shadow:0 30px 60px -30px rgba(20,20,20,.6)}
  .filme figure{margin:0}
  .filme img{display:block;width:100%;height:auto}
  @media(min-width:900px){.filme{grid-template-columns:minmax(0,400px) minmax(0,1fr);gap:40px;align-items:center}.filme video{margin:0;max-width:none}}
  .making{grid-column:1/-1;display:block;width:100%;height:auto;aspect-ratio:16/9;margin-top:clamp(28px,4vw,56px);border-radius:14px;background:#000}
  .noite p{color:#F8F7F3}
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
  .filmes video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:20px;background:#141414;box-shadow:0 30px 60px -30px rgba(20,20,20,.6)}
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
  /* Smalls: fonte do projeto, regras, comodos, gatos e tipografia */
  @font-face{font-family:"Puffy House";src:url("fonts/puffy-house.woff2") format("woff2");font-display:swap}
  .regras5 .n,.regras5 .r,.tipo,.tipo p{letter-spacing:.012em!important;font-weight:400!important;font-synthesis:none}
  @media(max-width:699px){.duo.larga{grid-template-columns:1fr}}
  .loop.abertura{aspect-ratio:16/9;border-radius:14px}
  .regras5{list-style:none;padding:0;margin:0;display:grid;gap:var(--gap)}
  .regras5 li{position:relative;overflow:hidden;color:#fff;border-radius:14px;padding:clamp(20px,2.4vw,34px);display:grid;grid-template-columns:auto 1fr;column-gap:clamp(16px,2vw,28px);align-content:space-between;row-gap:28px;min-height:clamp(230px,22vw,310px)}
  .regras5 .n{font:400 clamp(84px,9vw,136px)/.8 "Puffy House",var(--f-display)}
  .regras5 .r{font:400 clamp(24px,2.1vw,31px)/1.08 "Puffy House",var(--f-display);margin:0;color:#fff}
  .regras5 .f{grid-column:1/-1;margin:0;padding-top:12px;border-top:1px solid rgba(255,255,255,.45);font:500 15px/1.4 var(--f-body);color:#fff;max-width:none}
  .regras5 .f{position:relative}.regras5 .f svg{position:absolute;right:0;bottom:calc(100% - 1px);height:clamp(62px,6.4vw,92px);width:auto;overflow:visible}
  @media(min-width:900px){.regras5{grid-template-columns:repeat(6,1fr)}.regras5 li{grid-column:span 2}.regras5 li:nth-child(n+4){grid-column:span 3}}
  .tela img{border-radius:12px;box-shadow:0 0 0 1px var(--verniz)}
  .doze{display:grid;gap:var(--gap);grid-template-columns:repeat(2,1fr)}
  .doze figure{margin:0}.doze img{display:block;width:100%;height:auto;border-radius:10px}
  @media(min-width:900px){.doze{grid-template-columns:repeat(4,1fr)}}
  .palco{display:grid;gap:var(--gap)}
  @media(min-width:900px){.palco{grid-template-columns:1.15fr 1fr}}
  .bando{background:#1F57C4;border-radius:14px;padding:clamp(22px,3.4vw,52px);display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(22px,3vw,44px) clamp(18px,2.6vw,38px);align-items:center;justify-items:center}
  .bando svg{width:100%;height:clamp(64px,8vw,118px);overflow:visible;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
  @media(hover:hover){.bando svg:hover{transform:translateY(-8px) rotate(-3deg)}}
  @media(min-width:600px){.bando{grid-template-columns:repeat(4,1fr)}}
  .tipo{background:#CF2E25;color:#fff;border-radius:14px;padding:clamp(24px,3.4vw,52px);display:flex;flex-direction:column;justify-content:space-between;gap:36px;font-family:"Puffy House",var(--f-display);font-weight:400}
  .tipo p{margin:0;max-width:none;color:#fff}
  .tipo .g{font-size:clamp(54px,6.6vw,108px);line-height:.95}
  .tipo .a{font-size:clamp(21px,2.05vw,31px);line-height:1.3;overflow-wrap:anywhere}
  .visor.celular{max-width:430px;margin-inline:auto}
  .visor.pagina{border-radius:12px}
  .filmes.h video{aspect-ratio:16/9;border-radius:14px}
  @media(min-width:900px){.filmes.h{grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}}
  @media(max-width:899px){.filmes.h video{max-width:none}}
"""

GATOS = json.load(open(os.path.join(ROOT, "tools/smalls_gatos.json"), encoding="utf-8"))
def gato(k, rot="", extra=""):
    g = GATOS[k]; i = f"{k}{zlib.crc32((k+rot+extra).encode()) % 997}"; s = re.sub(r'(id="|url\(#)(\w+)', lambda m: m[1] + m[2] + i, g["svg"])
    return f'<svg viewBox="0 0 {g["w"]} {g["h"]}"{extra} ' + (f'role="img" aria-label="{E(rot)}"' if rot else 'aria-hidden="true"') + f'>{s}</svg>'

ADS = [("1", "Top of funnel", "The 3 a.m. run", "Learn more", "Your roommate runs at 3 a.m. Puffy Bird is freeze-dried food made with 95% chicken, organs and bone.", "#6B5690"),
       ("2", "Top of funnel", "The closed door", "Learn more", "They already own every room. Fill the bowl with freeze-dried chicken food, complete and balanced for all life stages.", "#0B4C9C"),
       ("3", "Top of funnel", "The new lease", "Learn more", "The kitchen is theirs now. So is the yellow bag. Meet Freeze-dried Puffy Bird from Smalls.", "#3E4C5B"),
       ("4", "Middle", "The label", "Learn more", "45% min crude protein, 28% min crude fat, 0.25% min taurine. It is all on the back of the bag.", "#B8261D"),
       ("5", "Middle", "Dry or rehydrated", "Learn more", "Dry from the bag, or soft in one minute with warm water or broth. Your cat will tell you which.", "#8A3A14"),
       ("6", "Middle", "The automatic feeder", "Learn more", "Puffy Bird is perfectly sized for automatic feeders. Breakfast is served and you are still asleep.", "#5A1420"),
       ("7", "Retargeting", "The landlord", "Subscribe", "They picked the couch. You pick up the food. Add Puffy Bird to your Smalls subscription.", "#17482F"),
       ("8", "Retargeting", "The box", "Subscribe", "The cats have made their choice. Add Freeze-dried Puffy Bird to your Smalls subscription.", "#1E4DBB"),
       ("9", "Retargeting", "The glass", "Subscribe", "Meal, treat or topper. Dry or rehydrated. One yellow bag. Add it to your Smalls subscription.", "#A3214A")]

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
    return f'<figcaption><b>Ad {k}</b> · {E(f)} · {E(a)}</figcaption>'

def ads(kind):
    out = []
    for k, f, a, cta, txt, cor in ADS:
        n = f"ad_{k}_{kind}"
        alt = f"Instagram {kind} ad mockup for Smalls Freeze-dried Puffy Bird, ad {k}: {a}"
        if kind == "feed":
            card = (f'<div class="ig"><div class="ig-top">{AV}<div><div class="ig-nome">smalls</div><div class="ig-sub">Sponsored</div></div>{I_MAIS}</div>'
                    f'<img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="ig-cta" style="background:{cor}">{cta}{I_SETA}</div>'
                    f'<div class="ig-acoes">{I_ACOES}</div>'
                    f'<div class="ig-txt"><p><b>smalls</b> {txt}</p></div></div>')
        else:
            card = (f'<div class="igs"><img src="img/{n}.webp" {wh(n)} loading="lazy" alt="{E(alt)}">'
                    f'<div class="igs-top"><div class="igs-barra"><i></i><i></i><i></i></div><div class="linha">{AV}<div><div class="ig-nome">smalls</div><div class="ig-sub">Sponsored</div></div><div class="dir">{I_MAIS_B}{I_X}</div></div></div>'
                    f'<div class="igs-bx">{I_SOBE}<span>{cta}</span></div></div>')
        out.append(f'<figure>{card}{legenda(k, f, a)}</figure>')
    return "".join(out)

EM = [(1, "Email 1 · House rules", "Email 1: Your house. Their rules. Rules 3, 5 and 7 in color blocks, and a P.S. from the cat at a broken door"), (2, "Email 2 · Inside the bag", "Email 2: Chicken first. Liver right behind. The recipe, the numbers and what the food supports"), (3, "Email 3 · How to serve", "Email 3: Dry or soft? Ask the cat. Meal, treat or topper, how to rehydrate, and automatic feeders")]
CENAS = ["Orange cat standing next to a blue door with a cat-shaped hole in it", "White cat with glasses stamping a lease at a green desk", "Maine Coon judge with a gavel in a burgundy courtroom", "Hairless cat studying one freeze-dried piece in a teal lab", "Tortoiseshell cat pushing a glass off a pink bar", "Tuxedo cat sitting on a laptop at the head of a gray-blue meeting table", "Black cat walking down a turquoise kitchen counter lined with mugs", "Gray cat in a hairnet inspecting a small coral conveyor belt", "Cream Persian ringing the bell at a wine-red hotel desk", "Bengal cat with a tie timing an orange kettle", "Siamese cat running upright on a treadmill in a lilac bedroom at night", "Silver tabby sunk into a red velvet sofa"]
R5 = [("3", "Bring chicken, organs and bone. Keep the rest.", "95% chicken, organs &amp; bone", "#BF5438", "empurra"), ("5", "Set the automatic feeder. Do not make me ask.", "Pieces sized for automatic feeders", "#571527", "sentado"), ("7", "Warm water, one minute. I have a schedule.", "Rehydrates in one minute", "#A04619", "dorme"), ("9", "No artificial flavors. I can tell.", "No artificial preservatives or flavors", "#174D58", "anda"), ("11", "Dinner, treat or topper. I decide.", "Complete and balanced as a meal, and also a treat or topper", "#17482F", "barriga")]
BANDO = [("dorme", "Cat asleep"), ("buraco", "Cat coming out of a black hole"), ("salta", "Cat jumping"), ("empurra", "Cat pushing"), ("espia", "Cat peeking over an edge"), ("anda", "Cat walking"), ("mergulho", "Cat diving into a black hole"), ("barriga", "Cat on its back"), ("sentado", "Cat sitting"), ("prega", "Cat stretching up"), ("passa", "Cat passing through a hole between two rooms")]
PUFF = '<svg viewBox="-60 -56 240 224" role="img" aria-label="Freeze-dried puff"><path d="M14 40C12 30 16 24 26 21L58 9C64 7 70 7 76 10L104 24C110 27 112 32 111 38L107 78C106 85 103 89 97 92L66 105C60 107 55 107 49 104L20 90C14 87 12 83 12 77Z" fill="#E3BE8B" stroke="#111" stroke-width="5" stroke-linejoin="round"/><path d="M16 36C30 44 46 50 60 54C76 50 92 42 108 32M60 54C61 72 61 88 59 104" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>'
FILMES = [("house-rules", "House rules", "Five rules in five rooms. The real cats only blink, turn an ear or move a paw, and the camera moves around them."), ("they-got-out", "They got out", "Two drawn cats peel off the bag, cross the house and go back. One stays outside with a puff.")]
PDP = [("desktop", "Desktop 1440", 6, 1800, "Product page, desktop"), ("mobile", "Mobile 390", 5, 780, "Product page, mobile")]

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
      <div class="folio"><a href="/#work">← Case studies</a><span>Case 01 / 10</span></div>
      <h1>Smalls<br>Freeze-dried Puffy Bird<span class="ponto">.</span></h1>
      <div class="lede">
        <p>A concept for Smalls' freeze-dried chicken food for cats, built on twelve house rules written from the cat's point of view. It covers a product page, nine Meta ads, three emails and two short films.</p>
        <dl class="ficha">
          <div><dt>Brand</dt><dd>Smalls (self-initiated concept, not affiliated)</dd></div>
          <div><dt>Sector</dt><dd>Pet food · Product page · Meta Ads</dd></div>
          <div><dt>Deliverables</dt><dd>Product page for desktop and mobile · 9 ads for feed and Stories · 3 emails · Two 15-second films in 9:16 and 16:9 · 3D bag · Typeface</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="wrap" id="continua"><video class="loop abertura" autoplay muted loop playsinline preload="metadata" poster="video/opening-poster.jpg" width="1600" height="900" aria-label="Silent loop of five scenes: a white cat stamps a lease, a Persian rings a bell, an orange cat breaks through a door, a tortoiseshell pushes a glass and a Siamese runs on a treadmill"><source src="video/opening.mp4" type="video/mp4"></video></div>

  {sec("What the current page shows.",
       "Smalls sells Puffy Bird on its own site. The page shows the front and back of the bag, one photo of a cat eating and one of bags on a shelf. Ingredients, guaranteed analysis and feeding instructions sit inside closed accordions.",
       "The bag itself is full of drawn cats that jump, dive into black holes and hold up a sign that says FOR CATS. On the page they stay on the bag.")}
  <div class="wrap">
    <div class="duo larga rv">
      {fig("atual_1", "Top of the current Smalls product page: front and back of the bag, price, quantity and a photo of a cat eating", "tela")}
      {fig("atual_2", "The same page scrolled down: six closed accordions, a photo of bags on a shelf and recommendations", "tela")}
    </div>
    <p class="rot">Current product page on smalls.com, December 2026.</p>
  </div>

  {sec("Twelve house rules, written by the cat.",
       "I collected 358 references. Several pet ads repeated the same parts: a CGI paw, a gradient and a pun. I started from something cat owners already say, that the cat owns the place.",
       "Seven rules are about living with a cat. The other five lead to a fact about the food.")}
  <div class="wrap">
    <ul class="regras5 rv">{"".join(f'<li style="background:{c}"><span class="n">{n}</span><p class="r">{r}</p><p class="f">{f}{gato(g, "", " data-r")}</p></li>' for n, r, f, c, g in R5)}</ul>
  </div>

  {sec("Rooms where the cat is in charge.",
       "My first three test photos showed a cat on the counter, on an armchair and behind a door. They looked real but plain, so I kept the direct flash and staged scenes that could not happen.",
       "The final set has twelve rooms, each in one color.")}
  <div class="wrap">
    <div class="doze rv">{"".join(fig(f"cena_{i+1:02d}", a, "") for i, a in enumerate(CENAS))}</div>
  </div>

  {sec("A 3D bag for every room.",
       "I modeled the bag in Blender and rebuilt its label from product photos.",
       "I generated the rooms in Gemini with a blank bag or no bag, so the AI never had to draw the label. Then I added the 3D bag to each room, lit to match, with its shadow and reflection.")}
  <div class="wrap">
    <div class="duo rv">
      {fig("saco_liso", "Tortoiseshell cat on a pink bar next to a blank yellow bag, as generated", "")}
      {fig("saco_real", "The same scene with the 3D Smalls Puffy Bird bag and its label", "")}
    </div>
    <p class="rot">Left, as generated. Right, with the 3D bag.</p>
  </div>

  {sec("The cats leave the bag.",
       "Four of the drawn cats come from the packaging. I added eight poses in the same line so they could work inside the layout: one peeks over the button, another sleeps on top of the numbers.",
       "Headlines use Puffy House, an 87-character typeface I made for this project with the same rounded shapes.")}
  <div class="wrap">
    <div class="palco rv">
      <div class="bando">{"".join(gato(k, a) for k, a in BANDO)}{PUFF}</div>
      <div class="tipo" lang="en"><p class="g">Your house. Their rules.</p><p class="a" aria-label="Puffy House alphabet, numbers and punctuation">ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789 &amp;?!%#()+/:;.,</p></div>
    </div>
  </div>

  {sec("A product page with ten sections.",
       "Each section pairs a house rule with one thing a buyer needs to know. The guaranteed analysis sits open in large type instead of inside an accordion.",
       "Buttons say &ldquo;Add to my subscription&rdquo; because Smalls sells its freeze-dried Puffs to subscribers.")}
  <div class="wrap rv">{abas("Product page", [(k, t, a) for k, t, n, w, a in PDP], "p")}{"".join(f'<div class="visor pagina{" celular" if k == "mobile" else ""}" role="tabpanel" id="p-{k}" aria-labelledby="tp-{k}" tabindex="0"{"" if i == 0 else " hidden"}>' + "".join(f'<img src="img/pdp_{k}_{q}.webp" {wh(f"pdp_{k}_{q}")} loading="lazy" alt="{E(a) if q == 1 else ""}">' for q in range(1, n+1)) + '<span class="dica">Scroll inside the page ↓</span></div>' for i, (k, t, n, w, a) in enumerate(PDP))}</div>

  {sec("Nine Meta ads across the funnel.",
       "Three ads introduce the cat's point of view, three answer product questions and three bring people back.",
       "In Stories, text stays clear of Instagram's interface.")}
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Ad format">
      <button role="tab" aria-selected="true" aria-controls="g-feed" id="t-feed">Feed 1080 × 1350</button>
      <button role="tab" aria-selected="false" aria-controls="g-stories" id="t-stories">Stories 1080 × 1920</button>
    </div>
    <div class="grade-ads" id="g-feed" role="tabpanel" aria-labelledby="t-feed">{ads("feed")}</div>
    <div class="grade-ads stories" id="g-stories" role="tabpanel" aria-labelledby="t-stories" hidden>{ads("stories")}</div>
  </div>

  {sec("Three emails.",
       "Three 600 px emails for new customers, about the house rules, what is in the bag and how to serve it. Each one closes with a P.S. from the cat.")}
  <div class="wrap rv">{abas("Emails", EM, "e")}{visor(EM, "e", "email_", " email", "Scroll inside the email")}</div>

  {sec("Two films, 15 seconds each.",
       "Both films are cut to the beat of a 160 BPM track, in 9:16 and 16:9.")}
  <div class="wrap rv">
    <div class="abas" role="tablist" aria-label="Film format">
      <button role="tab" aria-selected="true" aria-controls="f-v" id="t-fv">Vertical 9:16</button>
      <button role="tab" aria-selected="false" aria-controls="f-h" id="t-fh">Horizontal 16:9</button>
    </div>
    <div class="filmes" id="f-v" role="tabpanel" aria-labelledby="t-fv">{"".join(f'<article><video controls playsinline preload="none" poster="video/{n}-vertical-poster.jpg" width="720" height="1280" aria-label="{E(t)}, 15-second vertical video with sound"><source src="video/{n}-vertical.mp4" type="video/mp4"></video><h3>{E(t)}</h3><p>{x}</p></article>' for n, t, x in FILMES)}</div>
    <div class="filmes h" id="f-h" role="tabpanel" aria-labelledby="t-fh" hidden>{"".join(f'<article><video controls playsinline preload="none" poster="video/{n}-poster.jpg" width="1280" height="720" aria-label="{E(t)}, 15-second horizontal video with sound"><source src="video/{n}.mp4" type="video/mp4"></video><h3>{E(t)}</h3><p>{x}</p></article>' for n, t, x in FILMES)}</div>
  </div>

  <section class="texto rv">
    <div class="wrap">
      <h2>Keeping pet food claims straight.</h2>
      <ul class="regras">
        <li><b>The 95%</b>Written as &ldquo;95% chicken, organs &amp; bone&rdquo;, never as &ldquo;95% chicken&rdquo;.</li>
        <li><b>Preservatives</b>The recipe has mixed tocopherols, so the copy says &ldquo;no artificial preservatives&rdquo; and never &ldquo;preservative-free&rdquo;.</li>
        <li><b>Health</b>The copy says what the food supports, in the words printed on the bag. It makes no claim to treat or prevent anything.</li>
        <li><b>Other brands</b>Dry food comes up only for its crunch. No competitor is named.</li>
      </ul>
    </div>
  </section>

  <section class="noite texto">
    <div class="wrap">
      <h2>Production workflow.</h2>
      <ol class="passos">
        <li><div><b>Research and product sheet</b><span>References, the Smalls site, the bag, and one sheet with every fact I allowed myself to use.</span></div></li>
        <li><div><b>Rules and copy</b><span>Drafted with AI from that sheet, then checked against it.</span></div></li>
        <li><div><b>Scenes</b><span>Rooms and cats in Gemini.</span></div></li>
        <li><div><b>Bag</b><span>Modeled in Blender and lit again for each room.</span></div></li>
        <li><div><b>Type and cats</b><span>Drawn as vectors. Puffy House is an installable font.</span></div></li>
        <li><div><b>Layout</b><span>Built in code and placed in Figma as native, editable layers.</span></div></li>
        <li><div><b>Film</b><span>Google Flow for the real cats. Camera moves, drawn cats, titles and music in code.</span></div></li>
      </ol>
    </div>
    <div class="wrap"><video class="making" controls playsinline preload="none" poster="video/breakdown-poster.jpg" width="1280" height="720" aria-label="54-second process video for the Smalls Freeze-dried Puffy Bird concept, with music"><source src="video/breakdown.mp4" type="video/mp4"></video><p class="rot">The process in 54 seconds, with the 3D passes, the type skeletons and the layers behind a film shot.</p></div>
  </section>

  <div class="wrap">
    <p class="nota">Self-initiated concept made for this portfolio. Not affiliated with, commissioned by or endorsed by Smalls. The Smalls name, logo and packaging belong to their owner. Product facts come from smalls.com and the bag. Cats and rooms were generated with AI.</p>
  </div>

  <section class="fim">
    <div class="wrap">
      <a class="grande" href="mailto:eros.pgomes@gmail.com">Working on a product page, ads or launch emails? Get in touch</a>
      <div class="navcase">
        <a href="/#work">← All case studies</a><a href="/work/osea/">OSEA Undaria Algae Body Oil →</a>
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
      tabs.forEach(o => { o.setAttribute('aria-selected', o === t); const p = document.getElementById(o.getAttribute('aria-controls')); p.hidden = o !== t; if (o !== t) p.querySelectorAll('video').forEach(v => v.pause()); });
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

TITLE = "Smalls Freeze-dried Puffy Bird · Product Page, Meta Ads, Email & Film concept · Erosnei Pereira Rosa"
DESC = "Smalls Freeze-dried Puffy Bird concept (2026): house rules written by the cat, a product page for desktop and mobile, nine Meta ads, three emails, two 15-second films, a 3D bag, a typeface and a process breakdown."
head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<style>@font-face{{font-family:"Bricolage Grotesque";src:url("/assets/fonts/bricolage-grotesque-var-latin.woff2") format("woff2");font-weight:200 800;font-stretch:75% 100%;font-display:swap}}@font-face{{font-family:"Libre Franklin";src:url("/assets/fonts/libre-franklin-var-latin.woff2") format("woff2");font-weight:100 900;font-display:swap}}</style>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://portfolio.erosgomes.com.br/work/smalls/">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="https://portfolio.erosgomes.com.br/assets/cases/smalls-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add('js')</script>
<style>
{css}{CSS_SMALLS}
</style>
<link rel="stylesheet" href="/case.css?v=1">
</head>
<body>
"""
out = head + body + JS + "</body>\n</html>\n"
open(os.path.join(ROOT, "work/smalls/index.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", len(out))
