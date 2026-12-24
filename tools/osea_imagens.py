"""Converte os exports do Figma congelado e as fontes do projeto OSEA para work/osea/img. Uso: python tools/osea_imagens.py"""
import os, glob
from PIL import Image
S = r"G:\Meu Drive\Cross Design Studio\Clientes Cross\Ativos\OSEA"; X = os.path.join(S, "08 Case Portfolio", "Exports Figma (23-12)")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "work/osea/img"); C = os.path.join(R, "assets/cases")
GE, CO = os.path.join(S, "06 Assets", "Gemini (originais)"), os.path.join(S, "06 Assets", "Compostas")
os.makedirs(O, exist_ok=True)
o = lambda *p: Image.open(os.path.join(*p)).convert("RGB")
um = lambda *p: glob.glob(os.path.join(glob.escape(X), *p))[0]
def sv(im, n, w=None, q=84):
    if w and im.width > w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(os.path.join(O, n+".webp"), quality=q, method=6)
def junta(fundo, frasco): a = Image.open(os.path.join(CO, fundo)).convert("RGBA"); a.alpha_composite(Image.open(os.path.join(CO, frasco)).convert("RGBA").resize(a.size)); return a.convert("RGB")
def corte(im, x0, y0, x1, y1): return im.crop((round(im.width*x0), round(im.height*y0), round(im.width*x1), round(im.height*y1)))
def c45(im, fy=.5, fx=.5):
    w, h = (im.width, round(im.width*1.25)) if im.width*1.25 <= im.height else (round(im.height*.8), im.height); x, y = round((im.width-w)*fx), round((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
# pecas
for i in (1, 2, 3): sv(o(um("aplus", f"board-a+{i}-*")), f"aplus_board{i}", 1464, 86); sv(o(um("emails", f"e-mail-{i}-*")), f"email_{i}", 1200)
for k in ("1.1","1.2","1.3","2.1","2.2","2.3","3.1","3.2","3.3"):
    n = k.replace(".", "_"); sv(o(um("feed", k+"-*")), f"ad_{n}_feed", 1080); sv(o(um("stories", k+"-*")), f"ad_{n}_stories", 1080)
sv(o(um("aplus", "modulos", "2.1-*")), "abertura", 2400, 86)
# A+ atual: seis modulos em duas colunas, na ordem da pagina
W, G = 2000, 20; w = (W-G)//2; h = round(w*600/1464); g = Image.new("RGB", (W, 3*h+2*G), "#e9e6dc")
for i, f in enumerate(sorted(glob.glob(os.path.join(S, "03 OSEA atual", "Amazon", "Aplus_0*")))): g.paste(o(f).resize((w, h), Image.LANCZOS), (i%2*(w+G), i//2*(h+G)))
sv(g, "aplus_atual", 2000)
# direcao: a alga e o oleo na mesma luz
sv(c45(o(um("feed", "2.1-*")).crop((900, 900, 2160, 2475))), "dir_alga", 1000)
con = junta("Ads_contraluz_V_fundo.jpg", "Ads_contraluz_V_frascos.png"); sv(con.crop((560, 960, 1600, 2260)), "dir_oleo", 1000)
# frasco 3D
are = junta("Areia_com_sombra.jpg", "Frascos_areia.png"); sv(are, "frascos", 2400, 86)
# frasco liso x rotulo real, no mesmo corte
for d, n, a in ((GE, "P1_V", "liso"), (CO, "P1_V_produto", "rotulo")): im = o(d, n+".jpg"); sv(im.crop((300, 560, 1500, 2060)), "frasco_"+a, 1200, 88)
pb = o(GE, "P2_B.jpg"); sv(corte(pb, .14, .03, .86, .75), "gen_1", 1000); sv(c45(o(CO, "AD33_V_produto.jpg")), "gen_2", 1000); sv(c45(o(GE, "P4_V.jpg")), "gen_3", 1000)
# avatar do mockup: gota de oleo, sem o logo da marca
gt = Image.open(os.path.join(S, "06 Assets", "Renders 3D", "Oleo_gotas_e_S.png")).convert("RGBA").crop((160, 720, 380, 940)); a = Image.new("RGBA", (192, 192), "#E8D3AC"); a.alpha_composite(gt.resize((156, 156), Image.LANCZOS), (18, 18)); a.convert("RGB").resize((96, 96), Image.LANCZOS).save(os.path.join(O, "ig_avatar.webp"), quality=90)
# capa e miniaturas da home
cp = junta("Contraluz_com_reflexo.jpg", "Frasco_contraluz.png")
def corta(im, w, hh, fx): r = max(w/im.width, hh/im.height); z = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS); x = round((z.width-w)*fx); y = (z.height-hh)//2; return z.crop((x, y, x+w, y+hh))
corta(cp, 1600, 893, .85).save(os.path.join(C, "osea.webp"), quality=86, method=6); corta(cp, 1200, 630, .9).save(os.path.join(C, "osea-og.jpg"), quality=88)
def th(im, n, fy=0): hh = round(im.width*3/4); y = round((im.height-hh)*fy); im.crop((0, y, im.width, y+hh)).resize((640, 480), Image.LANCZOS).save(os.path.join(C, "thumbs", f"osea-{n}.webp"), quality=84, method=6)
th(o(um("aplus", "board-a+1-*")), "aplus"); th(o(um("feed", "2.2-*")), "ad", 1); fio = o(GE, "N7_fio_S.jpg"); th(fio.crop((1250, 0, 2999, 1312)), "oil", .5); th(o(um("emails", "e-mail-1-*")), "email", 0)
print(len(os.listdir(O)), "imagens,", round(sum(os.path.getsize(os.path.join(O, f)) for f in os.listdir(O))/1e6, 1), "MB")
