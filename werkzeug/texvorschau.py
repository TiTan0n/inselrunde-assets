"""python3 texvorschau.py ID...: Vorschau fuer reine Texturen (Kacheln 2x2, Atlanten auf Grau, Panorama geschichtet)."""
import sys, glob
from kit import *
from PIL import ImageOps
VERS = {'HE-001': 'v3', 'GE-012': 'v2', 'ST-002': 'v2'}
def auf(im, g=(178, 182, 182)): im = im.convert('RGBA'); return Image.alpha_composite(Image.new('RGBA', im.size, g+(255,)), im).convert('RGB')
def mach(a):
    fs = sorted(f for f in glob.glob(os.path.join(ROOT, folder(a), '*_f.png')) if VERS.get(a, '') in f); W = 960
    if a == 'ST-001':
        S = None
        for n in ('far', 'mid', 'near'): im = Image.open([f for f in fs if n in f][0]).convert('RGBA'); im = im.resize((W*2, int(im.height*W*2/im.width))); S = Image.new('RGBA', im.size, (176, 204, 226, 255)) if S is None else S; S.alpha_composite(im, (0, S.height-im.height))
        out = Image.new('RGB', (W, S.height*2)); out.paste(S.crop((0, 0, W, S.height)).convert('RGB'), (0, 0)); out.paste(S.crop((W, 0, 2*W, S.height)).convert('RGB'), (0, S.height))
    else:
        ims = []
        for f in fs:
            im = Image.open(f); al = im.mode == 'RGBA'; im = auf(im) if al else im.convert('RGB')
            if not al: q = im.resize((512, 512*im.height//im.width), 3); t = Image.new('RGB', (q.width*2, q.height*2)); [t.paste(q, (i*q.width, j*q.height)) for i in (0, 1) for j in (0, 1)]; im = t
            ims.append(im)
        c = min(len(ims), 3); w = W//c; ims = [i.resize((w, i.height*w//i.width), 3) for i in ims]; out = Image.new('RGB', (W, max(i.height for i in ims)), (178, 182, 182)); [out.paste(i, (k*w, 0)) for k, i in enumerate(ims[:c])]
    out.save(path(f'previews/{folder(a)}/preview.jpg'), quality=86)
for a in sys.argv[1:]: mach(a)
