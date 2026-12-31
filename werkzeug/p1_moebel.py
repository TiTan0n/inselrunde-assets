"""Moebelatlas (HA-040) und HA-040 bis HA-050. Obere Atlashaelfte Pflanzenkarten aus p0_laub.py, untere Materialfelder."""
from fassade_uv import *
from p0_mauer import wallbox, caps_, WALL, G
from laub import icosphere
MB = 'hafenstadt/HA-040/ha-040_furniture_v2'
NAMES = ['IRONG', 'IRONB', 'WOODL', 'WOODD', 'TERRA', 'WICKER', 'CREAMF', 'YELLOWF', 'STEEL', 'ROPE', 'SOIL', 'LAMP', 'MARBLE', 'WHITE', 'GREENP', 'BOARD', 'STONEF', 'REDP', 'BULB', 'LEAFY', 'BRASSF', 'CLOTH', 'BLUEP', 'RUST', 'TERRAD', 'WATER', 'BREAD', 'GRATE', 'CORK', 'PINK', 'GLASSF', 'NAVYF']
R_ = {n: ((i % 8*128+5)/1024, (512+i//8*128+5)/1024, (i % 8*128+123)/1024, (512+i//8*128+123)/1024) for i, n in enumerate(NAMES)}
CELL = {n: (i % 4*256/1024+.005, i//4*256/1024+.005, (i % 4+1)*256/1024-.005, (i//4+1)*256/1024-.005) for i, n in enumerate(['oleander', 'geranium', 'lavender', 'rosemary', 'hang-red', 'hang-pink', 'hang-white', 'bush'])}
globals().update(R_)
FUR = material('ha040_furniture', MB+'_f.png', MB+'_n.png', MB+'_r.png', double=False)
FURA = material('ha040_furniture_cutout', MB+'_f.png', MB+'_n.png', MB+'_r.png', alpha=.5, double=False)
FURD = material('ha040_furniture_double', MB+'_f.png', MB+'_n.png', MB+'_r.png', double=True)
LAMPM = material('ha040_glass_light', MB+'_f.png', None, MB+'_r.png', e=MB+'_e.png', ecolor=(1, 1, 1))
M_ = {0: FUR, 1: FURA, 2: LAMPM, 3: FURD}
def atlas():
    z = np.load('/tmp/w/moebelpflanzen.npz'); F = np.zeros((1024, 1024, 4)); N = np.tile([.5, .5, 1.], (1024, 1024, 1)); R = np.full((1024, 1024), .8); E = np.zeros((1024, 1024, 3)); F[:512] = z['F']; N[:512] = z['N']; R[:512] = .74
    y, x = np.mgrid[0:128, 0:128]/128.; tau = 2*np.pi
    for i, n in enumerate(NAMES):
        s = 700+i*11; f1 = (tfbm(128, 128, 4, seed=s)-.5)*2.2; f2 = (tfbm(128, 128, 14, seed=s+1)-.5)*2.2; H = .4*f2; r = .8; e = None; gr = (tfbm(128, 128, 3, 40, seed=s+2, octv=2)-.5)*2
        def paint(a, b, wear, w=.55): c = ramp(.5+.6*f1, a, b); k = ss(w, w+.2, f2*.9+.35*f1); return lerp(c, col(wear)*np.ones(3), k[..., None]*.8), k
        if n == 'IRONG': c, k = paint('26402f', '34543d', '5a5c4c'); r = .52+.2*k
        elif n == 'IRONB': c, k = paint('2a2c2e', '3c3f41', '6a5a4c'); r = .55+.2*k
        elif n == 'WOODL': c = ramp(.5+.75*gr+.25*f1, '8a5a30', 'b07a44', 'cc9a60'); H = gr*1.2; r = .68
        elif n == 'WOODD': c = ramp(.5+.75*gr+.25*f1, '4a3222', '664630', '80593c'); H = gr*1.2; r = .72
        elif n in ('TERRA', 'TERRAD'): c = ramp(.5+.55*f1+.2*f2, 'a04f30', 'c06a44', 'd48a62'); k = ss(.25, .6, f1+.3*f2); c = lerp(c, col('d8c0a8')*np.ones(3), .28*k[..., None]); c = c*(1 if n == 'TERRA' else .62); r = .86
        elif n == 'WICKER':
            u, v = np.sin(x*tau*8), np.sin(y*tau*16); ch = np.sign(np.sin(x*tau*8))*np.sign(np.sin(y*tau*8)); h = np.where(ch > 0, np.abs(u)**.6*(.6+.4*np.abs(v)), np.abs(v)**.6*(.6+.4*np.abs(u))); H = h*4; c = ramp(.15+.7*h+.2*f1, '6a4526', 'a87844', 'd0a468'); r = .66
        elif n in ('CREAMF', 'YELLOWF', 'CLOTH', 'NAVYF'): a, b = {'CREAMF': ('e4d8bc', 'f2e9d2'), 'YELLOWF': ('e0a82c', 'f0c044'), 'CLOTH': ('ece8dc', 'f8f5ec'), 'NAVYF': ('2f4a6e', '3f5e86')}[n]; H = np.sin(x*tau*32)*.25+np.sin(y*tau*32)*.25+f1*1.5; c = ramp(.5+.7*f1+.03*H, a, b); r = .9; H = H*.5
        elif n == 'STEEL': c = ramp(.5+.5*f1, '8a9092', 'aeb4b4'); r = .42+.1*f2
        elif n == 'ROPE': h = np.abs(np.sin((x*2+y*8)*np.pi)); H = h*4; c = ramp(.2+.7*h+.2*f2, '7a6242', 'b0946a', 'd4bc92'); r = .9
        elif n == 'SOIL': c = ramp(.5+.6*f2+.2*f1, '3a2a1e', '56402e', '6e5540'); H = f2*2.5; r = .95
        elif n == 'LAMP': g = np.exp(-(((x-.5)/.32)**2+((y-.55)/.36)**2)); c = lerp(col('d8c8a0')*np.ones(3), col('fff0c8')*np.ones(3), g[..., None]); e = col('ffc874')*(.35+.65*g[..., None]); r = .2; H = 0*f1
        elif n == 'BULB': c = np.ones((128, 128, 3))*col('ffe8b8'); e = np.ones((128, 128, 3))*col('ffd890'); r = .25; H = 0*f1
        elif n == 'MARBLE': v = np.abs(np.sin((x*2+y+.9*f1)*np.pi*2)); c = ramp(.55+.35*f1, 'dcd6ca', 'f0ece2'); c = lerp(c, col('a8a298')*np.ones(3), (.4*ss(.12, 0, v))[..., None]); r = .3; H = 0*f1
        elif n == 'WHITE': c = ramp(.5+.5*f1, 'e6e2d6', 'f4f1e8'); r = .4
        elif n == 'GREENP': c, k = paint('3f6a56', '528068', '9a8464', .6); H = gr*.8; r = .6
        elif n == 'BLUEP': c, k = paint('2f6690', '4480ac', 'a89880', .6); H = gr*.8; r = .55
        elif n == 'REDP': c, k = paint('b03426', 'c84a34', 'd8a090', .65); r = .5
        elif n == 'BOARD': c = ramp(.5+.4*f1+.15*f2, '262b2a', '363d3b'); r = .85
        elif n == 'STONEF': c = ramp(.5+.6*f1+.25*f2, 'b09c7c', 'cdbb9a', 'e2d4b8'); H = f2*1.5; r = .85
        elif n == 'LEAFY':
            rg = np.random.default_rng(9); d, ii = voronoi(128, 128, rg.random((110, 2))); k = rg.random(110)[ii[..., 0]]; h = ss(0, .05, d[..., 1]-d[..., 0]); H = h*3; c = ramp(k, '3a6428', '4f7e36', '6a9a48')*(.6+.4*h[..., None]); r = .75
        elif n == 'BRASSF': c = ramp(.5+.6*f1, '9a7434', 'c89c50'); r = .4
        elif n == 'RUST': c = ramp(.5+.6*f2+.3*f1, '5a3424', '844a2c', 'a8683c'); r = .85
        elif n == 'WATER': c = ramp(.5+.6*f1, '3f8290', '68a8b0'); r = .08
        elif n == 'BREAD': c = ramp(.5+.6*f2, 'b87a3c', 'd8a058'); r = .8
        elif n == 'GRATE': h = ss(.25, .4, np.abs(((x*10) % 1)-.5)*2); H = h*3; c = ramp(.5+.3*f1, '30343a', '4a4e52')*(.35+.65*h[..., None]); r = .55
        elif n == 'CORK': c = ramp(.5+.6*f2, 'b0885c', 'd0aa7c'); r = .9
        elif n == 'PINK': c = ramp(.5+.6*f2, 'd4588a', 'ec8fb4'); r = .7
        elif n == 'GLASSF': c = ramp(.5+.5*f1, 'a8c4c8', 'cfe0e0'); r = .12; H = 0*f1
        c = np.asarray(c)[..., :3]*(1+.10*cavity(H+1e-6*f1, 4))[..., None] if np.ptp(H) > 0 else c; yy, xx = 512+i//8*128, i % 8*128
        F[yy:yy+128, xx:xx+128] = np.dstack([np.clip(c, 0, 1), np.ones((128, 128))]); N[yy:yy+128, xx:xx+128] = normal_from_height(ndi.gaussian_filter(H, .6), .8); R[yy:yy+128, xx:xx+128] = r if np.isscalar(r) else r
        if e is not None: E[yy:yy+128, xx:xx+128] = e
    F[512:516, :, 3] = 0; F[-6:, :, 3] = 0  # Kachelrand: Karten am oberen Bildrand sonst mit Saum
    save(MB+'_f.png', F); save(MB+'_n.png', N); save(MB+'_r.png', R); save(MB+'_e.png', E)
    json.dump({'texture': 'ha-040_furniture_v2_f.png', 'normal': 'ha-040_furniture_v2_n.png', 'roughness': 'ha-040_furniture_v2_r.png', 'emissive': 'ha-040_furniture_v2_e.png', 'uv': '[left,top,right,bottom], V down', 'regions': {**{k: [round(v, 5) for v in r] for k, r in R_.items()}, **{'CARD_'+k: list(r) for k, r in CELL.items()}}}, open(path('hafenstadt/HA-040/ha-040_furniture_v2.json'), 'w'), indent=1)
# ---------------------------------------------------------------- Helfer
def fib(n): i = np.arange(n)+.5; y = 1-2*i/n; a = i*2.399963; r = np.sqrt(1-y*y); return np.c_[r*np.cos(a), y, r*np.sin(a)]
def card(m, base, up, right, w, h, cell, N=None, mat=1, C=None, flip=False):
    b, u, r = V(*base), unit(np.array(up, float)), unit(np.array(right, float)); q = CELL[cell] if isinstance(cell, str) else cell; q = (q[2], q[1], q[0], q[3]) if flip else q
    P = [b-r*w/2, b+r*w/2, b+r*w/2+u*h, b-r*w/2+u*h]; N = np.array([unit(p-N) for p in P]) if N is not None else np.tile(unit(V(0, 1, .4)), (4, 1))
    m.quad(*P, q, mat=mat, C=C, N=N); p = m.parts[-1]; m.add(p['P'], p['F'][:, ::-1], p['UV'], mat=mat, C=C, N=N)  # zweite Seite mit gleicher Normale, damit die Rueckseite nicht schwarz wird
def crown(m, c, rad, cell, n, size, seed=0, lo=-.35, asp=1., inner=.2, tone=.18):
    """Runder Busch aus Karten, Staengel zur Mitte, Normalen nach aussen."""
    rng = np.random.default_rng(seed); c = V(*c); rad = V(*rad); D = fib(int(n/(1-(lo+1)/2))+1); D = D[D[:, 1] > lo][:n]
    for d in D:
        d = unit(d+rng.normal(0, .12, 3)); r = unit(np.cross(d, rng.normal(size=3))); b = c+d*rad*inner; s = size*rng.uniform(.88, 1.1); t = 1-tone+tone*(d[1]+1)/2*1.6; card(m, b, d*rad, r, s*asp, s, cell, c-(0, .3*rad[1], 0), C=G(min(1, t)), flip=rng.random() < .5)
def pot(m, d, R=.24, H=.42, c=(0, 0, 0), r=TERRA, soil=True):
    p = [(R*.62, 0), (R*.70, .03*H), (R*.88, .30*H), (R*.97, .58*H), (R*.92, .80*H), (R*.90, .86*H), (R*1.08, .88*H), (R*1.10, .99*H), (R*.98, H), (R*.92, .93*H)] if d == 0 else ([(R*.62, 0), (R*.97, .55*H), (R*.9, .86*H), (R*1.08, .9*H), (R*.98, H)] if d == 1 else [(R*.62, 0), (R*1.02, H)]); n = (18, 9, 5)[d]
    m.lathe(p, n, r, c, C=None)
    if soil: m.lathe([(R*.95, H*(.93 if d == 0 else .98)), (.001, H*(.95 if d == 0 else 1.0))], n if d else 12, SOIL, c, C=G(.8))
def torus(m, c, R, r, n, k, reg, C=None, ax='y', vm=.4, a0=0, a1=2*np.pi, dy=0., mat=0):
    a = np.linspace(a0, a1, n+1); P = np.c_[np.cos(a)*R, np.linspace(0, dy, n+1), np.sin(a)*R]; P = P if ax == 'y' else (P[:, [0, 2, 1]] if ax == 'z' else P[:, [1, 0, 2]]); m.tube(P+V(*c), r, k, reg, vm=vm, C=C, mat=mat)
# ---------------------------------------------------------------- Teile
def ha040(d, k):
    m = Mesh(); cell, top, n, s = [('oleander', .82, (46, 15, 2), .62), ('geranium', .62, (42, 14, 2), .42), ('lavender', .60, (36, 14, 2), .60)][k]; pot(m, d)
    p = Mesh()
    if k == 0: crown(p, (0, .72, 0), (.44, .40, .44), cell, n[d], .50 if d == 0 else .62, 3, -.45, .92, .12); [p.tube([(0, .36, 0), (x, .70, z)], [.018, .012], 4, WOODD) for x, z in ((.1, .05), (-.08, .08), (0, -.1))] if d == 0 else 0
    elif k == 1: crown(p, (0, .50, 0), (.34, .30, .34), cell, n[d], .40 if d == 0 else .50, 5, -.2, .95, .10)
    else:
        rng = np.random.default_rng(8)
        for i in range(n[d]): a = i*2.4; q = np.sqrt((i+.5)/n[d]); D = V(np.cos(a)*q*.75, 1, np.sin(a)*q*.75); card(p, (np.cos(a)*q*.13, .38, np.sin(a)*q*.13), D, (np.cos(a*1.7), 0, np.sin(a*1.7)), .55, rng.uniform(.52, .66), cell, V(0, .1, 0), C=G(rng.uniform(.85, 1)))
    return {'pot': (m, (0, 0, 0)), 'plant': (p, (0, 0, 0))}
def ha041(d, k):
    m = Mesh(); cell = ('hang-red', 'hang-pink', 'hang-white')[k]; h, w, t = .20, 1.0, .22; z0 = .0
    if d < 2:
        P = np.array([[(-w/2+.02, 0, .03), (w/2-.02, 0, .03), (w/2-.02, 0, t-.03), (-w/2+.02, 0, t-.03)], [(-w/2, h, 0), (w/2, h, 0), (w/2, h, t), (-w/2, h, t)]]); L = [(3, 2), (2, 1), (0, 3)]+([(1, 0)] if d == 0 else [])
        for a, b in L: m.quad(P[0][a], P[0][b], P[1][b], P[1][a], TERRA if k != 1 else GREENP)
        if d == 0: m.quad(P[0][0], P[0][1], P[0][2], P[0][3], TERRA); m.box((0, h-.01, t-.0), (w+.03, .035, .03), TERRA, .5, .006); [m.box((s*(w/2), h-.01, t/2), (.03, .035, t), TERRA, .5, .0, skip='y') for s in (-1, 1)]
        m.quad((-w/2, h-.02, t), (w/2, h-.02, t), (w/2, h-.02, 0), (-w/2, h-.02, 0), SOIL)
    else: m.box((0, h/2, t/2), (w, h, t), TERRA, 1, skip='zyY')
    rng = np.random.default_rng(41+k); n = (26, 8, 1)[d]
    for i in range(n):
        x = (i+.5)/n-.5; row = i % 3 if d == 0 else 1; z = t*(.35+.35*row) if d < 2 else t*.9; s = (.50 if d < 2 else .60)*rng.uniform(.9, 1.1); ry = rng.uniform(-35, 35) if d < 2 else 0; lean = (.10+.16*row)
        card(m, (x*.86 if d < 2 else x*.9, h-s*.44, z+.02), (0, 1, -lean*.4 if row == 2 else lean*.2), (np.cos(np.radians(ry)), 0, np.sin(np.radians(ry))), s*(.95 if d < 2 else 1.9), s, cell, V(x, h-.1, -.25), C=G(rng.uniform(.84, 1)), flip=i % 2)
    return m
def lantern_head(m, d, c, s=1.):
    """Sechseckiger Laternenkopf, Unterkante bei c."""
    n = 6 if d < 2 else 4; c = V(*c); f = lambda p: [(r*s, y*s) for r, y in p]
    m.lathe(f([(.115, .03), (.17, .36)]), n, LAMP, c, mat=2, flat=True)
    if d == 2: m.lathe(f([(.20, .36), (.0, .56)]), n, IRONG, c, flat=True); return
    m.lathe(f([(.0, -.05), (.05, -.03), (.12, .0), (.125, .035)] if d == 0 else [(.03, -.03), (.125, .035)]), n, IRONG, c, flat=True); m.lathe(f([(.165, .35), (.215, .36), (.20, .39), (.09, .50), (.075, .53), (.085, .55), (.03, .60), (.0, .66)] if d == 0 else [(.165, .35), (.21, .37), (.08, .51), (.0, .64)]), n, IRONG, c, flat=True)
    if d == 0:
        for i in range(6): a = 2*np.pi*i/6; q = V(np.sin(a), 0, np.cos(a)); m.tube([c+q*.12*s+(0, .03*s, 0), c+q*.176*s+(0, .36*s, 0)], .009*s, 4, IRONG, vm=.5)
        P, F = icosphere(0); m.add(P*.018*s+c+(0, .67*s, 0), F, np.full((12, 2), IRONG[:2])+.01)
def ha042(d, k):
    m = Mesh()
    if k == 0:
        n = (12, 7, 4)[d]; pr = [(.17, 0), (.17, .08), (.13, .11), (.13, .34), (.15, .37), (.10, .43), (.075, .52), (.062, 1.1), (.075, 1.13), (.075, 1.18), (.055, 1.22), (.042, 3.7), (.065, 3.74), (.06, 3.80), (.035, 3.86), (.03, 4.0)] if d == 0 else ([(.16, 0), (.13, .36), (.065, .5), (.042, 3.75), (.03, 4.0)] if d == 1 else [(.12, 0), (.04, 4.0)])
        m.lathe(pr, n, IRONG, vm=None); a = np.radians(np.linspace(180, 20, (9, 5, 2)[d]))
        P = np.c_[.30+.30*np.cos(a), 3.92+.36*np.sin(a), 0*a]; P = P if d < 2 else np.array([(0, 3.95, 0), (.58, 4.2, 0)]); P = np.r_[P, [(.60, 3.93, 0)]] if d < 2 else P; m.tube(P, .022, (7, 4, 3)[d], IRONG, vm=.5)
        if d == 0:
            t = np.linspace(0, 1, 15); q = np.radians(200-560*t); rr = .13*(1-.75*t); m.tube(np.c_[.21+rr*np.cos(q), 3.98+rr*np.sin(q), 0*t], .011, 5, IRONG, vm=.5); P_, F_ = icosphere(1); m.add(P_*.045+(0, 4.03, 0), F_, np.full((len(P_), 2), IRONG[:2])+.02); m.tube([(.045, 3.55, 0), (.24, 3.72, 0), (.30, 3.9, 0)], .012, 5, IRONG, vm=.5)
        lantern_head(m, d, (.60, 3.26, 0) if d < 2 else (.58, 3.55, 0), 1.0)
        m.map(lambda P: P[:, [2, 1, 0]]*[-1, 1, 1])  # Arm zeigt nach +Z
    else:
        if d < 2: m.box((0, .28, .012), (.12, .42, .024), IRONG, .5, .008 if d == 0 else 0, skip='z')
        a = np.radians(np.linspace(180, 0, (9, 5, 2)[d])); P = np.c_[0*a, .30+.20*np.sin(a)**1, .15+.13*np.cos(a)] if d < 2 else np.array([(0, .4, 0), (0, .5, .26)]); P = np.r_[P, [(0, .25+.42*.0+.04, .28)]] if d < 2 else P; m.tube(P, .013, (6, 4, 3)[d], IRONG, vm=.5)
        if d == 0: t = np.linspace(0, 1, 12); q = np.radians(180+470*t); rr = .075*(1-.75*t); m.tube(np.c_[0*t, .24+rr*np.sin(q), .10+rr*np.cos(q)], .008, 4, IRONG, vm=.5)
        lantern_head(m, d, (0, -.17, .28), .72)
    return m
def ha043(d, k):
    m = Mesh(); L = 1.8; bv = .007 if d == 0 else 0; ns = (5, 3 if k == 0 else 3, 1)[d]
    for i in range(ns): z = lerp(-.17, .19, (i+.5)/ns); sag = -.012*np.sin(np.pi*(i+.5)/ns); m.box((0, .435+sag, z), (L, .03, .36/ns-(.016 if d < 2 else 0)), WOODL, 1.8, bv*(k == 1 or 1), C=G([1, .9, .97, .86, .95][i]), skip='y', uvrot=True)
    if k == 0:
        nb = (4, 2, 1)[d]
        for i in range(nb): t = (i+.5)/nb; y = .56+t*.32; z = -.20-.085*t; m.box((0, y, z), (L, .32/nb-(.018 if d < 2 else 0), .026), WOODL, 1.8, bv, R=RX(-15), uvrot=True, C=G([.93, 1, .88, .97][i]), skip='' if d == 0 else 'xX')
    for x in ((-.72, .72) if d else (-.72, .72)):
        n = (4, 3, 3)[d]; r = .016
        if d == 2: m.box((x, .21, 0), (.04, .42, .34), IRONB, 1, skip='yY' if k else 'yYz'); continue
        f = lambda q, w=r: m.tube(np.array([(x, y, z) for z, y in q]), w, n, IRONB, vm=.6)
        arc = lambda *c: [tuple(p) for p in catmull(c, (2, 1)[d])]
        f(arc((.24, .0), (.17, .10), (.20, .28), (.18, .405))); 
        if k == 0: f(arc((-.27, .0), (-.17, .12), (-.17, .38), (-.225, .60), (-.31, .90)))
        else: f(arc((-.24, .0), (-.17, .10), (-.20, .28), (-.18, .405)))
        f([(.19, .405), (-.18, .405)], .014) if d == 0 else 0
        if d == 0:
            f(arc((.15, .15), (0, .24), (-.15, .15)), .011)
            if k == 0: f(arc((-.205, .60), (-.02, .66), (.17, .62), (.23, .52), (.19, .41)), .014)
    return m
def catmull(P, n):
    P = np.array(P, float); Q = np.r_[[2*P[0]-P[1]], P, [2*P[-1]-P[-2]]]; o = []
    for i in range(len(P)-1):
        a, b, c, e = Q[i:i+4]
        for t in np.arange(n)/n: o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3))
    return np.array(o+[P[-1]])
def ha044(d, k):
    m, p = Mesh(), Mesh(); rng = np.random.default_rng(44+k); W, D, H, T = [(2, 1, .6, .22), (3, 3, .6, .3), (4, 1, .6, .22)][k]
    if k != 1:
        x, z = W/2-.04, D/2-.04
        if d == 2: wallbox(m, -x, x, 0, H, -z, z, d, 1, 'yY', False); p.quad((-x, H-.03, z), (x, H-.03, z), (x, H-.03, -z), (-x, H-.03, -z), LEAFY, mat=2)
        else:
            wallbox(m, -x, x, 0, H-.08, -z, z, d, 1, 'yY'); 
            for s in (-1, 1): caps_(m, -W/2, W/2, H-.08, s*(D/2-T/2)-T/2, s*(D/2-T/2)+T/2, d, th=.08, ov=0, skip='y' if d else ''); caps_(m, -(D/2-T), D/2-T, H-.08, s*(W/2-T/2)-T/2, s*(W/2-T/2)+T/2, d, th=.08, ov=0, axis='z', skip='yzZ' if d else '')
            p.quad((-x, H-.05, z), (x, H-.05, z), (x, H-.05, -z), (-x, H-.05, -z), SOIL, mat=2)
        n = {0: (84, 26, 2), 2: (71, 36, 4)}[k][d]
        for i in range(n):
            u = (i+.5)/n-.5; w = (i % 3-1)*.18 if d < 2 else 0; cell = ('lavender', 'rosemary')[int((u+.5)*(3 if k == 0 else 6)) % 2]; a = rng.uniform(0, np.pi) if d < 2 else 0; s = rng.uniform(.50, .68) if d < 2 else .62; card(p, (u*(W-2*T-.25), H-.07, w*(D-2*T)*1.1), (rng.normal(0, .15), 1, rng.normal(0, .15)+w), (np.cos(a), 0, np.sin(a)), s*1.0 if d < 2 else W/n*1.0, s, cell, V(u*W, H-.5, 0), C=G(rng.uniform(.84, 1)), flip=i % 2)
    else:
        n = (24, 12, 8)[d]; R = 1.46; 
        def ring(r, y0, y1, reg, mat, u=1., **q): a = np.linspace(0, 2*np.pi, n+1); P = np.array([[(np.sin(t)*r, y, np.cos(t)*r) for t in a] for y in (y0, y1)]); U = np.array([[(t*r/2 if reg is None else lerp(reg[0], reg[2], (i % 4)/4 if False else (i % 2)), 1-(y/2) if reg is None else lerp(reg[3], reg[1], j)) for i, t in enumerate(a)] for j, y in enumerate((y0, y1))]); m.grid(P, U, mat=mat, crease=50, **q)
        ring(R, 0, .52, None, 0)
        if d < 2: 
            for i in range(n//2 if d == 0 else n):
                a0, a1 = 2*np.pi*i/(n//2 if d == 0 else n), 2*np.pi*(i+1)/(n//2 if d == 0 else n); g = .0015 if d == 0 else 0; t = np.linspace(a0+g, a1-g, 3 if d == 0 else 2); r0, r1 = 1.2, 1.5; pr = [(r1, .52), (r1, .588), (r1-.014, .6), (r0+.014, .6), (r0, .588), (r0, .52)] if d == 0 else [(r1, .52), (r1, .6), (r0, .6)]
                P = np.array([[(np.sin(q)*r, y, np.cos(q)*r) for q in t] for r, y in pr]); L_ = np.linspace(0, 1, len(pr)); U = np.array([[(lerp(STONE[0], STONE[2], .1+.5*j), lerp(STONE[3], STONE[1], v)) for j in range(len(t))] for v in L_]); m.grid(P, U, mat=1, C=G([1, .94, .97, .9][i % 4]), crease=30)
        a = np.linspace(0, 2*np.pi, n+1)[:-1]; rr = 1.25 if d < 2 else 1.46; hh = .55 if d < 2 else .6; m2 = p; m2.add(np.r_[np.c_[np.sin(a)*rr, np.full(n, hh), np.cos(a)*rr], [(0, hh, 0)]], [[i, (i+1) % n, n] for i in range(n)], np.r_[np.c_[.5+.5*np.sin(a), .5+.5*np.cos(a)]*[SOIL[2]-SOIL[0], SOIL[3]-SOIL[1]]+SOIL[:2], [(SOIL[0]/2+SOIL[2]/2, SOIL[1]/2+SOIL[3]/2)]], mat=2)
        N = (121, 40, 5)[d]
        for i in range(N): a = i*2*np.pi/N+rng.normal(0, .05); r = (1.08, .92, .74)[i % 3] if d < 2 else .95; s = rng.uniform(.48, .62); b = a+rng.uniform(-.7, .7) if d < 2 else a; card(p, (np.sin(a)*r, .53, np.cos(a)*r), (np.sin(a)*.25, 1, np.cos(a)*.25), (np.cos(b), 0, -np.sin(b)), s if d < 2 else 1.0, s, ('lavender', 'rosemary')[(i//4) % 2], V(np.sin(a)*r*.7, .1, np.cos(a)*r*.7), C=G(rng.uniform(.84, 1)), flip=i % 2)
    for q in p.parts: q['mat'] = 2
    return {'bed': (m, (0, 0, 0)), 'plants': (p, (0, 0, 0))}
def chair(d, sp=False):
    m = Mesh(); n = (4, 3, 3)[d]
    if d == 2: m.box((0, .45, 0), (.42, .06, .42), WICKER, .5, skip='xXzZy'); m.quad((-.2, .46, -.2), (.2, .46, -.2), (.2, .88, -.26), (-.2, .88, -.26), WICKER, mat=3); return m
    s = (12, 7)[d]; m.lathe([(.17, .425), (.215, .44), (.215, .465), (.19, .475), (.0, .47)] if d == 0 else [(.215, .44), (.21, .47), (0, .472)], s, WICKER)
    if sp and d == 1: m.quad((-.17, .5, -.18), (.17, .5, -.18), (.13, .87, -.265), (-.13, .87, -.265), WICKER, mat=3); [m.quad((x*.2-.014, 0, z), (x*.2+.014, 0, z), (x*.17+.014, .44, z*.8), (x*.17-.014, .44, z*.8), WOODL, mat=3) for x in (-1, 1) for z in (.2, -.22)]; return m
    for x in (-1, 1): m.tube([(x*.20, 0, .20), (x*.165, .44, .15)], .013, n, WOODL, vm=.5); m.tube(catmull([(x*.21, 0, -.23), (x*.18, .42, -.16), (x*.185, .70, -.22), (x*.12, .88, -.27)], 1) if d == 0 else [(x*.21, 0, -.23), (x*.18, .45, -.17), (x*.15, .86, -.26)], .013, n, WOODL, vm=.5)
    X = np.linspace(-1, 1, (5, 3)[d]); P = np.array([[(x*w, y, z-.03*(1-x*x)) for x in X] for y, z, w in ((.52, -.175, .17), (.70, -.215, .175), (.86, -.262, .125))]); U = np.array([[(lerp(WICKER[0], WICKER[2], (x+1)/2), lerp(WICKER[3], WICKER[1], v)) for x in X] for v in (0, .5, 1)]); m.grid(P, U, mat=3, crease=80)
    if d == 0 and not sp: a = np.linspace(180, 0, 6); m.tube(np.c_[.125*np.cos(np.radians(a)), .875+.035*np.sin(np.radians(a)), -.268-.03*np.sin(np.radians(a))], .014, 4, WOODL, vm=.5); torus(m, (0, .24, 0), .185, .008, 8, 3, WOODL)
    return m
def table(d, cloth=False):
    m = Mesh(); s = (20, 10, 6)[d]
    if d == 2: m.lathe([(.35, .72), (0, .75)], s, CLOTH if cloth else MARBLE); m.tube([(0, 0, 0), (0, .72, 0)], .03, 3, IRONB); return m
    m.lathe([(.0, .705), (.335, .71), (.35, .72), (.35, .742), (.342, .75)] if d == 0 else [(.33, .71), (.35, .75)], s, BRASSF); m.lathe([(.342, .75), (0, .75)], s, MARBLE)
    m.lathe([(.035, .03), (.028, .10), (.02, .16), (.018, .60), (.03, .64), (.05, .705)] if d == 0 else [(.03, .03), (.02, .7)], 8 if d == 0 else 4, IRONB)
    for i in range(3): a = i*2.0944+.5; c, q = np.cos(a), np.sin(a); m.tube([(0, .12, 0), (c*.12, .10, q*.12), (c*.24, .015, q*.24)] if d == 0 else [(0, .1, 0), (c*.24, .01, q*.24)], .014, 4 if d == 0 else 3, IRONB, vm=.5)
    if cloth:
        n = 24 if d == 0 else 12; a = np.linspace(0, 2*np.pi, n+1); f = .5+.5*np.cos(a*6); P = np.array([[(np.sin(t)*r, y, np.cos(t)*r) for t, r, y in zip(a, rr, yy)] for rr, yy in (((.36+.05*f), .54+0*f), (.356+0*f, .752+0*f))]); U = np.array([[(lerp(CLOTH[0], CLOTH[2], (i % 7)/7), lerp(CLOTH[3], CLOTH[1], v)) for i in range(n+1)] for v in (0, .8)]); m.grid(P, U, mat=3, crease=70); m.lathe([(.356, .752), (0, .753)], n, CLOTH)
        if d == 0:
            for x in (-.17, .17): m.lathe([(.0, .757), (.05, .757), (.085, .768)], 10, WHITE, (x, 0, 0), mat=3); m.lathe([(.02, .765), (.034, .80), (.036, .83)], 7, WHITE, (x, 0, .13), mat=3)
            m.lathe([(.022, .755), (.03, .80), (.015, .84), (.02, .86)], 7, BLUEP, (0, 0, -.12)); card(m, (0, .82, -.12), (0, 1, 0), (1, 0, 0), .16, .16, 'oleander', mat=3 if False else 1); 0
    return m
def ha045(d, k):
    G_ = {}
    if k == 3: return chair(d)
    if k == 4: return table(d)
    n = 4 if k == 1 else 2; dd = d; t = table(d, k == 2); m = Mesh()
    G_['table'] = (t, (0, 0, 0))
    for i in range(n): a = (90, -90, 0, 180)[i] if n == 4 else (75, -75)[i]; c = Mesh().join(chair(dd, k == 1), RY(a+180)); q = np.radians(a); G_[f'chair_{i+1}'] = (c, (np.sin(q)*.60, 0, np.cos(q)*.60))
    if d == 0 and k == 2: pass
    return G_
def ha046(d, k):
    m = Mesh(); fab = YELLOWF if k == 1 else CREAMF; H = 2.7
    if d < 2:
        m.box((0, .05, 0), (.55, .10, .55), STONEF, .8, .015 if d == 0 else 0, skip='y'); m.lathe([(.045, .1), (.045, .32), (.03, .33)], 8 if d == 0 else 4, IRONB)
    m.tube([(0, .05 if d < 2 else 0, 0), (0, H-.02, 0)], .026, (10, 5, 3)[d], WOODL, vm=2.7)
    if d == 0: m.lathe([(.026, H-.06), (.035, H-.03), (.02, H+.03), (.0, H+.06)], 8, WOODL)
    if k < 2:
        n = (4, 2, 1)[d]; W = 1.5; y0 = 2.18
        for s in range(4):
            R = RY(90*s); q = Mesh(); u = np.linspace(-1, 1, n+1); T_ = np.linspace(0, 1, (4, 2, 1)[d]+1); P = np.array([[(x*W*t, H-.02-(H-.02-y0)*t**.93-(.05 if d < 2 else 0)*t*(1-x*x)*np.sin(np.pi*min(t*.8+.1, 1)), W*t) for x in u] for t in T_[::-1]]); U = np.array([[(lerp(fab[0], fab[2], (x*t+1)/2), lerp(fab[1], fab[3], t)) for x in u] for t in T_[::-1]]); q.grid(P, U, mat=3, crease=50)
            if d < 2:
                e = P[0]; nn = n*2 if d == 0 else n; x = np.linspace(-1, 1, nn+1); top = np.c_[x*W, np.interp(x, u, e[:, 1]), np.full(nn+1, W)]; bot = top-np.c_[0*x, .15+.045*np.where(np.arange(nn+1) % 2, 1, 0)*(d == 0), -.004*np.ones(nn+1)]; q.grid(np.array([bot, top]), np.array([[(lerp(fab[0], fab[2], (a+1)/2), fab[1]+.02) for a in x], [(lerp(fab[0], fab[2], (a+1)/2), fab[1]) for a in x]]), mat=3, C=G(.92), crease=60)
            if d == 0: q.tube([(0, H-.10, .02), (W*.98, y0-.02, W*.98)], .010, 4, WOODL, vm=2); q.tube([(0, 1.75, 0), (W*.5, 2.38, W*.5)], .009, 3, WOODL, vm=2); q.tube([(0, H-.1, .02), (0, y0-.05, W*.98)], .008, 3, WOODL, vm=2)
            m.join(q, R)
    else:
        n = (16, 8, 5)[d]; a = np.linspace(0, 2*np.pi, n+1); f = np.where(np.arange(n+1) % 2, 1, .62 if d < 2 else 1); L = [(1.02, .085), (1.35, .13), (1.62, .085), (1.70, .083), (2.2, .10), (2.62, .035)] if d == 0 else ([(1.02, .10), (1.35, .13), (1.66, .085), (2.62, .035)] if d == 1 else [(1.02, .12), (2.62, .035)]); P = np.array([[(np.sin(t)*r*(g if r > .084 else .9), y+(0 if y > 1.1 else -.10*(g < .9)), np.cos(t)*r*(g if r > .084 else .9)) for t, g in zip(a, f)] for y, r in L]); U = np.array([[(lerp(fab[0], fab[2], (i % 4)/4), lerp(fab[3], fab[1], (y-1)/1.7)) for i in range(n+1)] for y, r in L]); m.grid(P, U, mat=3, crease=35)
        if d == 0: torus(m, (0, 1.66, 0), .088, .008, 8, 3, ROPE)
    return m
def ha047(d, k):
    m, t = Mesh(), Mesh(); n = (10 if k == 0 else 8, 7)[d]
    m.lathe([(.20, 0), (.20, .03), (.165, .045), (.11, .10), (.105, .32), (.165, .385), (.17, .44), (.10, .49), (0, .5)] if d == 0 else [(.20, 0), (.11, .08), (.10, .32), (.17, .41), (0, .5)], n if d == 0 else 6, IRONB)
    if d == 0: [m.lathe([(.017, .03), (.014, .052), (0, .054)], 4, IRONB, (np.sin(a)*.178, 0, np.cos(a)*.178), C=G(.8)) for a in np.radians((45, 135, 225, 315))] if k == 0 else 0
    if k:
        if d == 0:
            for i in range(2): torus(t, (0, .17+.05*i, 0), .13, .021, 8, 3, ROPE, vm=.12)
            t.tube([(.12, .19, .05), (.20, .09, .16), (.22, .02, .34), (.10, .018, .50)], .02, 3, ROPE, vm=.12, caps=(0, 1))
        else: t.lathe([(.12, .15), (.16, .19), (.12, .24)], 4, ROPE)
        return {'bollard': (m, (0, 0, 0)), 'rope': (t, (0, 0, 0))}
    return m
def ha048(d, k):
    m = Mesh(); bv = .006 if d == 0 else 0
    if k == 0:  # Menuetafel
        for s in (1, -1):
            R = RY(0 if s > 0 else 180); q = Mesh(); T_ = RX(-12); g = Mesh(); 
            if d == 2: g.box((0, .5, 0), (.62, 1.0, .03), BOARD, 1.2, skip='yY')
            else:
                g.box((0, .58, 0), (.54, .80, .015), BOARD, 1.0, skip='yYxX' if d == 0 else 'yYxXz'); [g.box((x*.29, .5, 0), (.045, 1.0, .035), WOODL, 1, bv, skip='' if d == 0 else 'yYz') for x in (-1, 1)]; [g.box((0, y, 0), (.54, .045, .032), WOODL, 1, bv, skip='xX' if d == 0 else 'xXyz') for y in (.17, .98)]
            m.join(Mesh().join(g, T_, (0, 0, .24)), R)
        if d == 0: [m.tube([(x*.27, .28, .16), (x*.27, .28, -.16)], .005, 3, BRASSF) for x in (-1, 1)]
    elif k == 1:  # Pflanzkuebel als Trennwand
        W, T, H = 1.5, .36, .52
        if d == 2: m.box((0, H/2, 0), (W, H, T), WOODD, 1.5, skip='yY'); card(m, (0, H-.05, 0), (0, 1, 0), (1, 0, 0), 1.5, .8, 'bush'); card(m, (0, H-.05, 0), (0, 1, 0), (0, 0, 1), .6, .8, 'bush') if False else 0; return m
        ns = 4 if d == 0 else 1
        if d == 0:
            m.box((0, H/2-.03, 0), (W-.03, H-.07, T-.02), WOODD, 1.5, skip='yY', C=G(.35))
            for i in range(ns):
                y = .06+(H-.08)*(i+.5)/ns; h = (H-.08)/ns-.012; c = G([1, .9, .96, .87][i]); [m.box((0, y, s*T/2), (W-.05, h, .025), WOODD, 1.5, C=c, skip='xX') for s in (1, -1)]; [m.box((s*W/2, y, 0), (.025, h, T-.05), WOODD, 1.5, C=c, skip='zZ') for s in (1, -1)]
            [m.box((x*W/2, H/2, z*T/2), (.055, H, .055), WOODD, 1, C=G(.8), skip='y') for x in (-1, 1) for z in (-1, 1)]
        else: m.box((0, H/2, 0), (W, H, T), WOODD, 1.5, skip='yY')
        m.quad((-W/2, H-.05, T/2), (W/2, H-.05, T/2), (W/2, H-.05, -T/2), (-W/2, H-.05, -T/2), SOIL); rng = np.random.default_rng(3); n = (24, 12)[d]
        for i in range(n): u = (i+.5)/n-.5; a = rng.uniform(0, np.pi); z = rng.uniform(-.06, .06); s = rng.uniform(.62, .85); card(m, (u*(W-.35), H-.06, z), (rng.normal(0, .08), 1, z*1.5), (np.cos(a), 0, np.sin(a)), s*1.15, s, 'bush', V(u*W, H, 0), C=G(rng.uniform(.82, 1)), flip=i % 2)
    elif k == 2:  # Heizpilz
        n = (12, 7, 4)[d]
        if d == 2: m.tube([(0, 0, 0), (0, 2.0, 0)], .08, 3, STEEL); m.lathe([(.42, 2.02), (0, 2.2)], 4, STEEL); return m
        m.lathe([(.22, 0), (.23, .03), (.21, .06), (.18, .10), (.18, .68), (.15, .74), (.04, .76)] if d == 0 else [(.22, 0), (.18, .7), (.03, .75)], n, STEEL, C=G(.85)); m.tube([(0, .7, 0), (0, 1.72, 0)], .028, 6 if d == 0 else 4, STEEL); m.lathe([(.06, 1.68), (.10, 1.72), (.10, 1.76), (.075, 1.78), (.085, 2.0), (.10, 2.02)] if d == 0 else [(.09, 1.7), (.09, 2.02)], 10 if d == 0 else 5, STEEL, C=G(.9)); m.lathe([(.077, 1.785), (.087, 1.99)], 10, GRATE, C=(1, .62, .4)) if d == 0 else 0
        m.lathe([(.10, 2.03), (.41, 2.05), (.42, 2.07), (.30, 2.14), (.06, 2.2), (0, 2.21)] if d == 0 else [(.1, 2.03), (.42, 2.05), (0, 2.21)], n, STEEL)
    else:  # Servierwagen
        W, T = .8, .45
        for y in ((.32, .80) if d < 2 else (.78,)): m.box((0, y, 0), (W, .028, T), WOODL, 1, bv if y > .5 else 0, skip='' if d == 0 else 'y')
        if d == 2: m.box((0, .4, 0), (W-.06, .75, T-.06), WOODD, 1, skip='yYz', C=G(.7)); return m
        for x in (-1, 1):
            for z in (-1, 1): m.tube([(x*.37, .08, z*.2), (x*.37, .92 if x < 0 else .82, z*.2)], .013, 5 if d == 0 else 3, BRASSF, vm=.6)
            if d == 0: [m.lathe([(0, -.014), (.05, -.012), (.05, .012), (0, .014)], 6, IRONB) and m.parts[-1].update(P=m.parts[-1]['P']@RX(90).T+(x*.37, .05, z*.2)) for z in (-1, 1)]
        m.tube([(-.37, .92, -.2), (-.37, .92, .2)], .013, 5 if d == 0 else 3, BRASSF)
        if d == 0:
            [m.lathe([(.03, 0), (.032, .13), (.012, .18), (.012, .23)], 5, r, (x, .815, z)) for x, z, r in ((-.2, -.08, GREENP), (-.1, -.1, GLASSF), (-.17, .06, REDP))]; m.lathe([(.06, 0), (.12, .03)], 9, WHITE, (.17, .815, .02), mat=3); P, F = icosphere(0); m.add(P*[.08, .05, .065]+(.17, .85, .02), F, np.tile([(BREAD[0]+BREAD[2])/2, (BREAD[1]+BREAD[3])/2], (len(P), 1))+P[:, :2]*.04)
    return m
def ha049(d, k):
    m = Mesh(); n = (12, 7, 4)[d]
    if k == 0:  # Muelleimer
        if d == 2: m.lathe([(.22, .1), (.24, .9), (0, 1.0)], 4, IRONG); return m
        m.lathe([(.23, .0), (.23, .03), (.08, .05), (.08, .1), (.20, .12)] if d == 0 else [(.2, 0), (.2, .1)], n, IRONB)
        if d == 0:
            for i in range(10): a = 2*np.pi*i/10; q = Mesh().box((0, .45, .225), (.115, .66, .018), WOODL, 1.2, C=G([1, .9, .95][i % 3]), skip='yzY'); m.join(q, RY(np.degrees(a)))
            m.lathe([(.205, .12), (.205, .78)], 10, IRONB, C=G(.5)); [m.lathe([(.242, y), (.242, y+.04)], 12, IRONB) for y in (.2,)]
        else: m.lathe([(.22, .1), (.23, .78)], n, WOODL)
        m.lathe([(.2, .79), (0, .79)], n, IRONB, C=G(.35)) if d == 0 else 0; m.lathe([(.24, .78), (.25, .80), (.25, .83), (.17, .84), (.17, .79)] if d == 0 else [(.24, .78), (.24, .83), (.1, .84)], n, IRONG)
        if d == 0: [m.tube([(np.sin(a)*.2, .83, np.cos(a)*.2), (np.sin(a)*.2, .95, np.cos(a)*.2)], .01, 3, IRONG) for a in np.radians((30, 150, 270))]
        m.lathe([(.25, .95), (.24, .97), (.12, 1.03), (0, 1.05)] if d == 0 else [(.25, .95), (0, 1.05)], n, IRONG)
    elif k == 1:  # Fahrradstaender
        for i in range((4, 4, 0)[d]):
            x = (i-1.5)*.55; a = np.linspace(0, 180, 6 if d == 0 else 4); P = np.r_[[(0, 0, .33)], np.c_[0*a, .48+.33*np.sin(np.radians(a)), .33*np.cos(np.radians(a))], [(0, 0, -.33)]]+(x, 0, 0); m.tube(P, .022, 6 if d == 0 else 3, STEEL, vm=.7) if d == 0 else m.tube(P[[0, 2, 4 if len(P) > 5 else 3, -1]], .022, 3, STEEL, vm=.7)
        if d == 2: [m.quad((x-.02, 0, .33), (x+.02, 0, .33), (x+.02, .8, 0), (x-.02, .8, 0), STEEL, mat=3) or m.quad((x+.02, 0, -.33), (x-.02, 0, -.33), (x-.02, .8, 0), (x+.02, .8, 0), STEEL, mat=3) for x in (-.8, -.27, .27, .8)]; return m
        [m.box((0, .018, z), (2.1, .025, .06), STEEL, 2.1, skip='y' if d == 0 else 'yxX') for z in (-.33, .33)]
    elif k == 2:  # Trinkbrunnen
        if d == 2: m.box((0, .5, 0), (.36, 1.0, .36), STONEF, 1, skip='yY'); m.quad((-.18, 1, .18), (.18, 1, .18), (.18, 1, -.18), (-.18, 1, -.18), WATER); return m
        b = .014 if d == 0 else 0; m.box((0, .06, 0), (.56, .12, .56), STONEF, .8, b, skip='y'); m.box((0, .45, 0), (.36, .68, .36), STONEF, 1, b, skip='y'); m.lathe([(.0, .775), (.18, .78), (.30, .86), (.32, .92), (.32, .98), (.28, 1.0), (.25, .96)] if d == 0 else [(.0, .78), (.32, .92), (.31, 1.0), (.24, .95), (0, .94)], (16, 8)[d], STONEF); m.lathe([(.245, .965), (0, .966)], (16, 8)[d], WATER)
        m.tube(catmull([(0, .95, -.27), (0, 1.14, -.26), (0, 1.19, -.16), (0, 1.12, -.10)], 2) if d == 0 else [(0, .95, -.27), (0, 1.17, -.2), (0, 1.12, -.1)], .016, 6 if d == 0 else 3, BRASSF); m.box((0, .5, .183), (.16, .16, .012), BRASSF, .5, .004, skip='z') if d == 0 else 0
    else:  # Absperrpfosten
        m.lathe([(.075, 0), (.08, .03), (.06, .08), (.05, .14), (.045, .70), (.06, .72), (.06, .75), (.04, .78), (.062, .83), (.055, .88), (0, .91)] if d == 0 else ([(.075, 0), (.05, .12), (.045, .75), (.06, .84), (0, .91)] if d == 1 else [(.06, 0), (.05, .8), (0, .9)]), (12, 6, 4)[d], IRONG)
        if d == 0: m.lathe([(.0475, .60), (.0475, .66)], 12, WHITE)
    return m
def ha050(d, k):
    m = Mesh(); L = (6, 10)[k]; sag = (.45, .8)[k]; f = lambda t: V((t-.5)*L, -sag*4*t*(1-t), 0); n = ((10, 12), (3, 3), (4, 4))[d][k]; m.tube([f(t) for t in np.linspace(0, 1, n+1)], .009 if d == 0 else .012, 3 if d < 2 else 3, IRONB, vm=1) if d < 2 else [m.quad(f(a)-(0, .012, 0), f(b)-(0, .012, 0), f(b)+(0, .012, 0), f(a)+(0, .012, 0), IRONB, mat=0) for a, b in zip(np.linspace(0, 1, 4)[:-1], np.linspace(0, 1, 4)[1:])]
    nb = ((10, 11), (10, 10), (4, 4))[d][k]
    for i in range(nb):
        c = f((i+.5)/nb)
        if d == 0: m.lathe([(0, -.145), (.034, -.115), (.034, -.085), (.012, -.045)], 4, BULB, c, mat=2, crease=80)
        elif d == 1: m.lathe([(0, -.145), (.038, -.1), (0, -.045)], 3, BULB, c, mat=2, crease=80) if True else 0
        else: m.lathe([(0, -.15), (.04, -.09)], 3, BULB, c, mat=2)
    return m
BED = {0: WALL[0], 1: WALL[1], 2: FURA}
JOB = {'HA-040': (ha040, ('oleander', 'geranium', 'lavender'), 2, (900, 200, 30)), 'HA-041': (ha041, ('red', 'pink', 'white'), 2, (300, 60, 12)), 'HA-042': (ha042, ('post', 'wall'), 2, (1200, 300, 50)), 'HA-043': (ha043, ('back', 'plain'), 2, (800, 200, 30)), 'HA-044': (ha044, ('rect', 'round', 'long'), 1, (800, 300, 60)), 'HA-045': (ha045, ('table_2', 'table_4', 'table_laid', 'chair', 'table'), 2, (1200, 250, 40)), 'HA-046': (ha046, ('cream', 'yellow', 'closed'), 2, (400, 100, 20)), 'HA-047': (ha047, ('plain', 'rope'), 1, (250, 60)), 'HA-048': (ha048, ('menu', 'planter', 'heater', 'cart'), 1, (400, 100, 16)), 'HA-049': (ha049, ('bin', 'bikerack', 'fountain', 'post'), 1, (400, 100, 16)), 'HA-050': (ha050, ('6m', '10m'), 1, (300, 80, 20))}
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or 'atlas' in a: atlas()
    for k, (f, vs, ver, bud) in JOB.items():
        if a and k not in a and 'alle' not in a: continue
        for i, v in enumerate(vs): emit(k, v, ver, lambda d: f(d, i), BED if k == 'HA-044' else M_, bud)
