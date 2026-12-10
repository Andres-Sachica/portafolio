import sys
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from rembg import remove, new_session
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
# 1) agrandar x2 con Lanczos y enfoque suave (no inventa detalle, solo evita pixelado)
W, H = im.size[0]*2, im.size[1]*2
big = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
big = ImageEnhance.Contrast(big).enhance(1.04)
# 2) recorte con IA + alpha matting para pelo y orejas
cut = remove(big, session=new_session("isnet-general-use"), alpha_matting=True,
             alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=15, alpha_matting_erode_size=12)
a = cut.getchannel("A")
# quitar el halo blanco: encoger 2 px y suavizar
a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.4))
# 3) despintar el blanco que queda en el borde (oscurecer píxeles semitransparentes claros)
cut.putalpha(a)
# 4) fondo de estudio: degradado azul pizarra con luz detrás de la cabeza
bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(40-4*t), int(52-6*t), int(78-8*t)))
luz = Image.new("L", (W, H), 0); ImageDraw.Draw(luz).ellipse([W*.12, H*.02, W*.88, H*.62], fill=255)
luz = luz.filter(ImageFilter.GaussianBlur(W*.14))
claro = Image.new("RGB", (W, H), (92, 112, 150))
bg = Image.composite(claro, bg, luz)
# 5) sombra suave detrás de la persona
sombra = a.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v*.45))
bg.paste((10, 14, 24), (10, 8), sombra)
bg.paste(cut, (0, 0), cut)
bg = bg.resize((720, int(720*H/W)), Image.LANCZOS)
bg.save(out, quality=90)
print(bg.size)
