"""Converte os exports do Figma e as fontes do projeto Seed para work/seed/img. Uso: python tools/seed_imagens.py"""
import os, numpy as np
from PIL import Image, ImageDraw
S = r"G:\Meu Drive\Cross Design Studio\Clientes Cross\Ativos\Seed"; X = os.path.join(S, "08 Case Portfolio", "Exports Figma (21-12)")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "work/seed/img")
def sv(im, n, w=None, q=84):
    im = im.convert("RGB")
    if w and im.width > w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(os.path.join(O, n+".webp"), quality=q, method=6)
o = lambda *p: Image.open(os.path.join(*p)).convert("RGB")
for i in (1, 2, 3):
    b = o(X, "aplus", f"Board_A+{i}.png"); sv(b, f"aplus_board{i}", 1464, 86)
    if i == 1: sv(b.crop((0, 0, 2928, 1200)), "aplus_hero", 2200, 86)
    sv(o(X, "emails", f"Email_{i}.png"), f"email_{i}", 1200)
for k in ("1.1","1.2","1.3","2.1","2.2","2.3","3.1","3.2","3.3"):
    n = k.replace(".", "_"); sv(o(X, "feed", f"Ad_{k}_Feed.png"), f"ad_{n}_feed", 1080); sv(o(X, "stories", f"Ad_{k}_Stories.png"), f"ad_{n}_stories", 1080)
# moodboard: as 22 refs escolhidas em colunas (21 arquivos + o banner que so existe no Figma)
import glob
ref = [o(p) for p in sorted(glob.glob(os.path.join(S, "02 Referencias", "02 Escolhidas pelo Eros", "*.*"))) if not p.endswith(".md")]
c = o(X, "outros", "Choices.png"); K = .6; bn = o(X, "outros", "banner.png") if os.path.exists(os.path.join(X, "outros", "banner.png")) else None
if bn: ref.append(bn)
CW, GP, NC = 380, 16, 5; col = [[] for _ in range(NC)]; alt = [0]*NC
for im in sorted(ref, key=lambda im: -im.height/im.width):
    k = alt.index(min(alt)); h = round(im.height*CW/im.width); col[k].append((im, h)); alt[k] += h+GP
Hm = max(alt)-GP; mb = Image.new("RGB", (NC*CW+(NC+1)*GP, Hm+2*GP), "#F6F7EF")
for k, cc in enumerate(col):
    f_ = (Hm-GP*(len(cc)-1))/sum(h for _, h in cc); y = GP
    for q, (im, h) in enumerate(cc):
        hh = round(h*f_) if q < len(cc)-1 else Hm+GP-y; r_ = max(CW/im.width, hh/im.height); z = im.resize((round(im.width*r_)+1, round(im.height*r_)+1), Image.LANCZOS); x0 = (z.width-CW)//2; y0 = (z.height-hh)//2
        mb.paste(z.crop((x0, y0, x0+CW, y0+hh)), (GP+k*(CW+GP), y)); y += hh+GP
sv(mb, "moodboard", 2000, 80)
sv(o(X, "outros", "Storyboard.png"), "storyboard", 2200, 84)
CUT = os.path.join(S, "06 Assets", "Recortes PNG", "Elementos separados")
fl = Image.new("RGB", (2000, 1000), "#F6F7EF")
def pe(n, cx, cy, h):
    im = Image.open(os.path.join(CUT, n+".png")).convert("RGBA"); im = im.crop(im.getbbox()); im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS); fl.paste(im, (round(cx-im.width/2), round(cy-im.height/2)), im)
for n, cx, h in (("capsula_topo", 170, 300), ("capsula_interna", 390, 365), ("capsula_base", 610, 455), ("capsula_fechada", 850, 560)): pe(n, cx, 370, h)
pe("roma_inteira", 1230, 360, 480); pe("roma_meia", 1700, 370, 480)
for i in range(6): pe(f"semente_0{i+1}", 160+i*165, 830, 110)
for n, cx, h in (("folha_01", 1230, 250), ("folha_02", 1490, 270), ("folha_03", 1770, 240)): pe(n, cx, 810, h)
sv(fl, "recortes", 2000, 86)
# A+ atual da Seed: 4 modulos em grade 2x2
G = 24; g = Image.new("RGB", (1464*2+G, 600*2+G), "white")
for i in range(4): g.paste(o(S, "03 Seed atual", "Amazon", f"AMZ_APLUS_0{i+1}.jpg").resize((1464, 600), Image.LANCZOS), ((i % 2)*(1464+G), (i//2)*(600+G)))
sv(g, "aplus_atual", 2000)
GEN = os.path.join(S, "06 Assets", "Gemini (originais)")
for n, d in (("A01_V_v2","gen_mulher1"),("A02_V","gen_mulher2"),("A10_V_v2","gen_mulher3"),("A06_H","gen_roma"),("A12_H","gen_folhas"),("A03_H","gen_mao")): sv(o(GEN, n+".jpg"), d, 1100 if "_V" in n else 1800)
av = Image.new("RGB", (96, 96), "#1D3911"); f = Image.open(os.path.join(S, "06 Assets", "Recortes PNG", "Elementos separados", "capsula_fechada.png")).convert("RGBA").rotate(-25, expand=True, resample=Image.BICUBIC); f.thumbnail((74, 74)); lum = Image.new("RGB", (96, 96), "#CFE3B4"); lum.paste(f, ((96-f.width)//2, (96-f.height)//2), f); lum.save(os.path.join(O, "ig_avatar.webp"), quality=90)
# capa e miniaturas da home
C = os.path.join(R, "assets/cases"); h = o(X, "aplus", "Board_A+1.png").crop((0, 0, 2928, 1200))
bg = o(GEN, "A12_H.jpg"); r = 1600/893; w = round(bg.height*r); cp = bg.crop((bg.width-w, 0, bg.width, bg.height)).resize((1600, 893), Image.LANCZOS); cp.save(os.path.join(C, "seed.webp"), quality=84, method=6)
og = bg.crop((bg.width-round(bg.height*1200/630), 0, bg.width, bg.height)).resize((1200, 630), Image.LANCZOS); og.save(os.path.join(C, "seed-og.jpg"), quality=86)
def th(im, n, fy=.0):
    im = im.convert("RGB"); hh = round(im.width*3/4); y = round((im.height-hh)*fy); im.crop((0, y, im.width, y+hh)).resize((640, 480), Image.LANCZOS).save(os.path.join(C, "thumbs", f"seed-{n}.webp"), quality=84, method=6)
th(o(X, "aplus", "Board_A+1.png"), "aplus", 0); th(o(X, "feed", "Ad_3.1_Feed.png"), "ad", .7); th(o(X, "emails", "Email_2.png"), "email", 0)
fr = o(S, "09 Motion", "02 Final", "Seed_DS-01_Ad_15s_capa.jpg"); th(fr, "video", .12)
