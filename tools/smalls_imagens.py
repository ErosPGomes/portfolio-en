"""Converte os exports do Figma congelado e as fontes do projeto Smalls para work/smalls/img. Uso: python tools/smalls_imagens.py"""
import os, glob, json, re
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S = r"G:\Meu Drive\Cross Design Studio\Clientes Cross\Ativos\Smalls"; X = os.path.join(S, "08 Case Portfolio", "Exports Figma (25-12)")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "work/smalls/img"); C = os.path.join(R, "assets/cases")
CO, GE = os.path.join(S, "06 Assets", "Compostas", "Campanha v3"), os.path.join(S, "06 Assets", "Gemini (originais)")
os.makedirs(O, exist_ok=True); os.makedirs(os.path.join(C, "thumbs"), exist_ok=True)
o = lambda *p: Image.open(os.path.join(*p)).convert("RGB")
um = lambda *p: glob.glob(os.path.join(glob.escape(X), *p))[0]
def sv(im, n, w=None, q=84):
    if w and im.width > w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(os.path.join(O, n+".webp"), quality=q, method=6)
# anuncios
for i in range(1, 10): sv(o(um("ads", f"0{i}-*-feed.png")), f"ad_{i}_feed", 1080); sv(o(um("ads", f"0{i}-*-stories.png")), f"ad_{i}_stories", 1080)
# e-mails
for i in (1, 2, 3): sv(o([p for p in glob.glob(os.path.join(glob.escape(X), "emails", f"e-mail-{i}-*.png")) if "inbox" not in p][0]), f"email_{i}", 1200)
# pagina de produto em fatias (o webp tem limite de 16383 px de altura e a pagina carrega aos poucos)
def fatias(im, n, w, k):
    im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS); h = -(-im.height//k)
    for i in range(k): im.crop((0, i*h, w, min(im.height, (i+1)*h))).save(os.path.join(O, f"{n}_{i+1}.webp"), quality=84, method=6)
fatias(o(um("pdp", "*desktop*")), "pdp_desktop", 1800, 6); fatias(o(um("pdp", "*mobile*")), "pdp_mobile", 780, 5)
# pagina atual da marca (duas alturas da rolagem), sem o cursor da captura
for i, f in enumerate(("01_topo.jpg", "02_meio.jpg")):
    im = o(S, "08 Case Portfolio", "Pagina atual da Smalls", f); z = im.crop((540, 640, 578, 672)) if i == 0 else im.crop((540, 480, 578, 512)); im.paste(z, (554-14, 526)); sv(im, f"atual_{i+1}", 1120, 86)
# doze comodos
for i, p in enumerate(sorted(glob.glob(os.path.join(glob.escape(CO), "*.jpg")))[:12]): sv(o(p), f"cena_{i+1:02d}", 720, 82)
# saco liso x saco 3D, no mesmo corte
a, b = o(GE, "Cenas ludicas", "M6_bar.jpg"), o(CO, "05_bar.jpg").resize(o(GE, "Cenas ludicas", "M6_bar.jpg").size, Image.LANCZOS); w, h = a.size; cx = (0, round(h*.27), round(w*.86), round(h*.27)+round(w*.86*1.0))
sv(a.crop(cx), "saco_liso", 1100, 88); sv(b.crop(cx), "saco_real", 1100, 88)
# avatar do mockup (ig_avatar.webp): gato desenhado sobre azul, sem o logo da marca, feito a parte
# capa e miniaturas da home
cp = o(CO, "Horizontais 16x9", "02_proprietario.jpg")
def corta(im, w, hh, fx): r = max(w/im.width, hh/im.height); z = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS); x = round((z.width-w)*fx); y = (z.height-hh)//2; return z.crop((x, y, x+w, y+hh))
corta(cp, 1600, 893, 1).save(os.path.join(C, "smalls.webp"), quality=86, method=6); corta(cp, 1200, 630, 1).save(os.path.join(C, "smalls-og.jpg"), quality=88)
def th(im, n, fy=0): hh = round(im.width*3/4); y = round((im.height-hh)*fy); im.crop((0, y, im.width, y+hh)).resize((640, 480), Image.LANCZOS).save(os.path.join(C, "thumbs", f"smalls-{n}.webp"), quality=84, method=6)
th(o(um("pdp", "*desktop*")), "page", 0); th(o(um("ads", "03-*-feed.png")), "ad", .78)
# e-mails lado a lado; filme: quadro do final sem texto (sai do mp4 ja comprimido)
em = Image.new("RGB", (640, 480), "#F2EFE6")
for i in (1, 2, 3): z = Image.open(os.path.join(O, f"email_{i}.webp")).convert("RGB"); z = z.resize((190, round(z.height*190/z.width)), Image.LANCZOS); em.paste(z.crop((0, 0, 190, 452)), (17+(i-1)*208, 28))
em.save(os.path.join(C, "thumbs", "smalls-email.webp"), quality=86, method=6)
import subprocess, io
q = Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", "13.3", "-i", os.path.join(R, "work/smalls/video/they-got-out.mp4"), "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout)).convert("RGB")
w, h = q.size; lw = round(h*.86*4/3); q.crop((w-lw-20, round(h*.14), w-20, h)).resize((640, 480), Image.LANCZOS).save(os.path.join(C, "thumbs", "smalls-film.webp"), quality=86, method=6)
print(len(os.listdir(O)), "imagens,", round(sum(os.path.getsize(os.path.join(O, f)) for f in os.listdir(O))/1e6, 1), "MB")
