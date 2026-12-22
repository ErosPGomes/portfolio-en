"""Converte os exports do Figma e as fontes do projeto Olly para work/olly/img. Uso: python tools/olly_imagens.py"""
import os, glob
from PIL import Image
S = r"G:\Meu Drive\Cross Design Studio\Clientes Cross\Ativos\Olly"; X = os.path.join(S, "08 Case Portfolio", "Exports Figma (22-12)")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "work/olly/img"); C = os.path.join(R, "assets/cases")
o = lambda *p: Image.open(os.path.join(*p)).convert("RGB")
def sv(im, n, w=None, q=84):
    if w and im.width > w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(os.path.join(O, n+".webp"), quality=q, method=6)
um = lambda *p: glob.glob(os.path.join(X, *p))[0]
for i in (1, 2, 3): sv(o(X, "aplus", f"Board_{i}.jpg"), f"aplus_board{i}", 1464, 86); sv(o(um("emails", f"E_mail_{i}_*")), f"email_{i}", 1200)
for k in ("1.1","1.2","1.3","2.1","2.2","2.3","3.1","3.2","3.3"):
    n = k.replace(".", "_"); sv(o(um("feed", k+"_*")), f"ad_{n}_feed", 1080); sv(o(um("stories", k+"_*")), f"ad_{n}_stories", 1080)
# referencia principal: 12 quadros dos filmes da propria OLLY
mb = Image.new("RGB", (4*640+3*16, 3*360+2*16), "white")
for i, n in enumerate("A_02 A_04 A_07 A_08 A_10 A_11 A_13 A_15 C_01 C_06 C_03 C_14".split()): im = o(glob.glob(os.path.join(S, "02 Referencias", "01 Frames videos Target", f"VID_{n}.*"))[0]); mb.paste(im.resize((640, 360), Image.LANCZOS), (i%4*656, i//4*376))
sv(mb, "moodboard", 2200, 84)
for i, n in enumerate(("05", "09", "16")): sv(o(S, "03 Olly atual", "Giro IA (Target)", f"GIRO_IA_{n}.png"), f"giro_{i+1}", 900)
# A+ atual: 01 + 03 em cima, 02 + 04 embaixo
A = [o(S, "03 Olly atual", "Amazon", f"AMZ_APLUS_0{i}.png") for i in (1, 3, 2, 4)]; W, G = 2000, 20
def linha(a, b): h = (W-G)/(a.width/a.height+b.width/b.height); return [im.resize((round(h*im.width/im.height), round(h)), Image.LANCZOS) for im in (a, b)]
L1, L2 = linha(A[0], A[1]), linha(A[2], A[3]); g = Image.new("RGB", (W, L1[0].height+G+L2[0].height), "white")
for y, L in ((0, L1), (L1[0].height+G, L2)): g.paste(L[0], (0, y)); g.paste(L[1], (W-L[1].width, y))
sv(g, "aplus_atual", 2000)
sv(o(S, "10 3D Blender", "Rotulo_360_planificado.jpg"), "rotulo360", 2200, 86)
GE, CO = os.path.join(S, "06 Assets", "Gemini (originais)"), os.path.join(S, "06 Assets", "Compostas")
for d, n, a in ((GE, "H1_H", "branco"), (CO, "H1_H_produto", "rotulo")): sv(o(d, n+".jpg").crop((1540, 0, 2790, 1312)), "frasco_"+a, 1250, 86)
def c45(im, fy=.5): h = round(im.width*1.25); y = round((im.height-h)*fy); return im.crop((0, y, im.width, y+h)) if h < im.height else im
sv(c45(o(GE, "P2_V_v2.jpg"), .62), "gen_1", 1000); sv(c45(o(GE, "P4_V_v2.jpg")), "gen_2", 1000); sv(c45(o(CO, "P6_V_produto.jpg")), "gen_3", 1000)
sv(o(CO, "B1_H_produto.jpg"), "gen_4", 2000)
sv(o(S, "09 Motion", "01 Pranchas", "Storyboard_B.jpg"), "storyboard", 2200, 86)
av = Image.new("RGB", (192, 192), "#F6C33C"); f = Image.open("W:/Claude/renders/Olly/motion/public/c/gv/0000.png").convert("RGBA").resize((184, 184), Image.LANCZOS); av.paste(f, (4, 4), f); av.resize((96, 96), Image.LANCZOS).save(os.path.join(O, "ig_avatar.webp"), quality=90)
# capa e miniaturas da home
h = o(CO, "H2_H_produto.jpg")
def corta(im, w, hh, fx): r = max(w/im.width, hh/im.height); z = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS); x = round((z.width-w)*fx); y = (z.height-hh)//2; return z.crop((x, y, x+w, y+hh))
corta(h, 1600, 893, .82).save(os.path.join(C, "olly.webp"), quality=84, method=6); corta(h, 1200, 630, .85).save(os.path.join(C, "olly-og.jpg"), quality=86)
def th(im, n, fy=0): hh = round(im.width*3/4); y = round((im.height-hh)*fy); im.crop((0, y, im.width, y+hh)).resize((640, 480), Image.LANCZOS).save(os.path.join(C, "thumbs", f"olly-{n}.webp"), quality=84, method=6)
th(o(X, "aplus", "Board_1.jpg"), "aplus"); th(o(um("feed", "2.1_*")), "ad", .75); th(o(um("emails", "E_mail_2_*")), "email"); th(o(R, "work/olly/video/olly-fine-print-poster.jpg"), "video", .55)
