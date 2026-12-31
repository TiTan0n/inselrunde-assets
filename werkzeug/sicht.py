"""python3 sicht.py ID [ID...]: Vorschau je Asset (LOD0) und Stufenvergleich nach /tmp/w."""
import sys, glob
from kit import *
import blend
OPT = {}
def run(a, lods=False, **k):
    fs = sorted(glob.glob(os.path.join(ROOT, folder(a), '*_lod0.glb'))); fs = [os.path.relpath(f, ROOT) for f in fs]
    if not lods: blend.preview(f'previews/{folder(a)}/preview.jpg', fs, **{**OPT.get(a, {}), **k})
    else:
        al = [f.replace('lod0', f'lod{i}') for f in fs[:1] for i in range(3) if os.path.exists(os.path.join(ROOT, f.replace('lod0', f'lod{i}')))]
        blend.preview(os.path.relpath(f'/tmp/w/lod_{a}.jpg', ROOT), al, **{**OPT.get(a, {}), 'person': False, 'spp': 16, **k})
def job(a, lods, fin):
    blend.THREADS = 1; run(a, lods, **({} if fin or lods else dict(spp=10, w=OPT.get(a, {}).get('w', 1160)*6//10, h=OPT.get(a, {}).get('h', 580)*6//10)))
def bogen(ids, out, cols=3, lods=False, w=640):
    ims = []
    from PIL import ImageDraw
    for a in ids:
        p = f'/tmp/w/lod_{a}.jpg' if lods else os.path.join(ROOT, f'previews/{folder(a)}/preview.jpg'); im = Image.open(p).convert('RGB'); im = im.resize((w, int(im.height*w/im.width))); ImageDraw.Draw(im).text((4, 2), a, fill='yellow'); ims.append(im)
    rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]; H = [max(i.height for i in r) for r in rows]; S = Image.new('RGB', (cols*w, sum(H))); y = 0
    for r, h in zip(rows, H):
        for j, im in enumerate(r): S.paste(im, (j*w, y))
        y += h
    S.save(out, quality=86)
if __name__ == '__main__':
    lods = '-l' in sys.argv; fin = '-f' in sys.argv; ids = [a for a in sys.argv[1:] if a[0] != '-']
    from multiprocessing import Pool
    with Pool(4, maxtasksperchild=6) as p: p.starmap(job, [(a, lods, fin) for a in ids], 1)
    bogen(ids, '/tmp/w/bogen.jpg', 2 if len(ids) < 5 else 3, lods)
