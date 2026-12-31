"""python3 bilder.py ziel.jpg spalten kante datei...: Kontaktbogen, Alpha auf Grau."""
import sys
from PIL import Image, ImageDraw
o, c, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); L = []
for f in sys.argv[4:]:
    im = Image.open(f); im = Image.alpha_composite(Image.new('RGBA', im.size, (150, 150, 150, 255)), im.convert('RGBA')).convert('RGB') if im.mode in ('RGBA', 'P') else im.convert('RGB')
    im.thumbnail((k, k)); ImageDraw.Draw(im).text((3, 2), f.split('/')[-1], fill='yellow', stroke_width=1, stroke_fill='black'); L.append(im)
R = [L[i:i+c] for i in range(0, len(L), c)]; H = [max(i.height for i in r) for r in R]; S = Image.new('RGB', (c*k, sum(H))); y = 0
for r, h in zip(R, H):
    for j, im in enumerate(r): S.paste(im, (j*k, y))
    y += h
S.save(o, quality=88)
