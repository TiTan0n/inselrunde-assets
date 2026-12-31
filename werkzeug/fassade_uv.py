from kit import *
F12 = 'hafenstadt/HA-012/ha-012_facade_v2_'
_c = {e['name']: e['uv'] for a in json.load(open(os.path.join(ROOT, 'ASSET-MANIFEST.json')))['assets'] if a['id'] == 'HA-012' for e in a['uv']}
def g(n, i=.006): a = _c[n]; return (a[0]+i, a[1]+i, a[2]-i, a[3]-i)
STONE, IVORY, IRON, BRASS, TIMBER, OAK, GLASS, STUCCO, PINE, SLATE, SHG, SHB = [g(n) for n in ('Limestone', 'Ivory trim', 'Iron', 'Brass', 'Timber', 'Oak panels', 'Glass + E', 'Stucco', 'Pine', 'Slate', 'Pine shutters', 'Slate shutters')]
CREAM, BLUES, REDS, CLAY, SIGN = [g(n) for n in ('Cream canvas', 'Blue stripes', 'Stripes', 'Clay tiles', 'Shop sign')]
DIA, LOOP = [g(n, .001) for n in ('Diamond + A', 'Loop + A')]
FAC = material('ha012_facade', F12+'f.png', F12+'n.png', F12+'r.png', F12+'e.png')
FACA = material('ha012_facade_alpha', F12+'f.png', F12+'n.png', F12+'r.png', alpha=.5, double=True)
class W(Mesh):
    """Wandbauteile: ohne Rueckseite, Ansatz z=0."""
    def b(s, x0, y0, z0, x1, y1, z1, r=STONE, m=1.2, bev=0, C=None, skip='z', **k):
        return s.box(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (x1-x0, y1-y0, z1-z0), r, m, bev, skip=skip, C=C, **k)
    def fr(s, x0, y0, x1, y1, z, r, C=None, **k): return s.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), r, C=C, **k)
