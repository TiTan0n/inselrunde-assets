"""ST-030, ST-031, ST-042, ST-044, ST-051, GE-020, HA-017, HA-018, HA-051, HA-052, HA-061."""
from stoffe import *
G = lambda v: (v, v, v)
def zyl(m, a, b, r, n, reg, **k): m.tube([a, b], r, n, reg, **k)
def torus(*a, **k): import p1_moebel as F; F.torus(*a, **k)
# ---------------------------------------------------------------- Leitplanke, Leitpfosten
def st030():
    B = 'stelvio/ST-030/st-030_guardrail_v2'; A = Atlas(B, 512); f = lambda h, w, a, s: (tfbm(h, w, a, a, seed=s)-.5)*2.3
    f1, f2 = f(256, 512, 4, 1), f(256, 512, 20, 2); sp = f(256, 512, 40, 3); C = ramp(.5+.35*f1+.25*np.sign(f2)*np.abs(f2)**.6*.5, '8d9698', 'a9b1b2', 'c3c9c8'); k = ss(.62, .85, f2+.35*f1); C = lerp(C, col('7a5a44')*np.ones(3), (.55*k)[..., None]); y = np.mgrid[0:256, 0:512][0]/256; C *= (1-.18*ss(.55, 1, y+.1*f1))[..., None]; A.put('ZINC', 0, 0, 512, 256, (C, .5*f2+.3*sp-1.2*k, np.clip(.46+.12*f1*.5+.35*k, .3, 1))); A.put('WHITE', 0, 256, 128, 256, lack(256, 128, 'dcdcd4', 'f2f1ea', 'a89a86', 5, .55, .75)); A.put('BLACK', 128, 256, 64, 128, einfach(128, 64, '1c1e20', .5, 6)); y, x = np.mgrid[0:128, 0:64]; hx = np.abs(np.sin(x*.8))*np.abs(np.sin(y*.8)); A.put('REFL', 192, 256, 64, 128, (ramp(.4+.6*hx, 'c8c8c0', 'f6f6ee'), hx, .2)); A.put('REFO', 128, 384, 64, 128, (ramp(.4+.6*hx, 'd8781c', 'f8a83c'), hx, .2)); A.put('POST', 256, 256, 256, 256, (ramp(.5+.35*f(256, 256, 4, 8)+.2*f(256, 256, 18, 9), '7f8889', '9aa3a4', 'b4bbba'), .5*f(256, 256, 18, 9), .5)); A.save()
    im = np.dstack([np.ones((512, 512)), A.R, np.where(np.mgrid[0:512, 0:512][0] < 256, 1., 0)]); im[256:, 256:, 2] = 1; save(B+'_r.png', im)
    U = felder(B); M = {0: material('st030_guardrail', B+'_f.png', B+'_n.png', B+'_r.png', metal=1.)}
    W = [(.0, .435), (.030, .45), (.042, .475), (.080, .505), (.083, .535), (.042, .565), (.030, .5925), (.042, .62), (.083, .65), (.080, .68), (.042, .71), (.030, .735), (.0, .75)]
    def planke(m, X, d, z=None, dy=None, sc=None, back=True):
        w = np.array(W if d == 0 else [W[i] for i in (0, 3, 4, 6, 8, 9, 12)] if d == 1 else [W[0], W[12]]); w = w if d < 2 else np.array([(.06, .44), (.06, .75)]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(w, axis=0), axis=1))]; L /= L[-1]; P, Q = [], []
        for i, x in enumerate(X): k = 1 if sc is None else sc[i]; P.append([(x, .5925+(y-.5925)*k+(0 if dy is None else dy[i]), zz+(0 if z is None else z[i])) for zz, y in w]); Q.append([(lerp(U['ZINC'][0], U['ZINC'][2], (x-X[0])/4), lerp(U['ZINC'][3], U['ZINC'][1], v)) for v in L])
        P, Q = np.array(P), np.array(Q); m.grid(P, Q, flip=True, crease=40); 
        if d < 2: m.grid(P-(0, 0, .006), Q, crease=40, C=G(.72))
        else: m.grid(P-(0, 0, .01), Q, C=G(.72))
    def pfosten(m, x, d, h=.70, z=0, bl=True):
        if d == 2: m.quad((x-.05, 0, -.06), (x+.05, 0, -.06), (x+.05, h, -.06), (x-.05, h, -.06), U['POST']); return
        if d == 0: m.box((x, h/2, -.10+z), (.055, h, .10), U['POST'], .8, 0, skip='y'); bl and m.box((x, .5925, -.03+z), (.05, .20, .055), U['POST'], .8, skip='zZ')
        else: m.box((x, h/2, -.08+z), (.055, h, .12), U['POST'], .8, skip='yz')
    def f_(d, k):
        m = Mesh(); 
        if k == 0: planke(m, np.linspace(-2, 2, 2), d); [pfosten(m, x, d) for x in ((-1.33, 0, 1.33) if d < 2 else (-1.0, 1.0))]; d == 0 and [m.lathe([(.018, 0), (.012, .012), (0, .014)], 5, U['POST'], (0, 0, 0)) or m.parts[-1].update(P=m.parts[-1]['P']@RX(90).T+(x, .5925, .030)) for x in (-1.33, 0, 1.33)]
        else:
            s = -1 if k == 1 else 1; X = np.linspace(-2, 2, (5, 2, 2)[d]) if d else np.array([-2, -.6, .4, 1.3, 2.]); t = ss(-.8, 2, X); dy = -.56*t; 
            if s < 0: X = -X[::-1]; dy = dy[::-1]; t = t[::-1]
            planke(m, X, d, z=-.10*t, dy=dy, sc=1-.25*t); [pfosten(m, x*s, d, .70+h, 0, h == 0) for x, h in (((-1.33, 0), (0, -.17), (1.1, -.55)) if d < 2 else ((-1.0, 0),))]
            if d == 0: a = np.linspace(0, 180, 5)
        return m
    for k, nm in enumerate(('mid', 'start', 'end')): emit('ST-030', nm, 2, lambda d: f_(d, k), M, (300, 60, 12))
    M2 = {0: material('st030_delineator', B+'_f.png', None, B+'_r.png', metal=1.)}
    def p_(d, k):
        m = Mesh(); q = [(-.06, -.03), (.06, -.03), (.055, .02), (.02, .05), (-.02, .05), (-.055, .02)] if d == 0 else [(-.06, -.03), (.06, -.03), (0, .05)]; n = len(q); ys = [0, .70, .88, 1.0]; reg = ['WHITE', 'BLACK', 'WHITE']; tp = lambda y, p: (p[0], y-(.035*(p[1]+.03)/.08 if y == 1. else 0), p[1])
        for i in range(3):
            for j in range(n): a, b = q[j], q[(j+1) % n]; r = U[reg[i]]; m.quad(tp(ys[i]+(.0 if i != 1 else 0), b), tp(ys[i], a), tp(ys[i+1], a), tp(ys[i+1], b), r, crease=30)
        for p in m.parts: p['F'] = p['F']
        m.add([tp(1., p) for p in q], [[0, j+1, j] for j in range(1, n-1)], [(U['WHITE'][0]+.01, U['WHITE'][1]+.01)]*n)
        x = (-.0, .0)[k]; w = .020; r = U['REFO' if k else 'REFL']; z = .0515
        m.quad((-w, .715, z), (w, .715, z), (w, .865, z), (-w, .865, z), r) if d == 0 else 0
        if k == 0: m.quad((w, .75, -.0315), (-w, .75, -.0315), (-w, .83, -.0315), (w, .83, -.0315), U['REFO']) if d == 0 else 0
        else: [m.quad((w, y, -.0315), (-w, y, -.0315), (-w, y+.05, -.0315), (w, y+.05, -.0315), U['REFL']) for y in (.72, .80)] if d == 0 else 0
        return m
    for k, nm in enumerate(('right', 'left')): emit('ST-031', f'delineator_{nm}', 2, lambda d: p_(d, k), M2, (100, 30))
# ---------------------------------------------------------------- Schilder, Zaun
def st042():
    B = 'stelvio/ST-042/st-042_signs_v1'; A = Atlas(B, 512); A.put('STONE', 0, 0, 256, 256, stein(256, 256, ('8d8a82', 'b4b0a4', 'd2cdc0'), 1)); A.put('PLATE', 256, 0, 256, 128, putz(128, 256, 'dedacd', 'f0ede2', 'a8a08c', 2, .3)); A.put('SIGN', 256, 128, 256, 128, holz(128, 256, ('8a6a44', 'b08a5c', 'c8a478'), 1, 'h', 3)); A.put('WOOD', 0, 256, 256, 256, holz(256, 256, ('4e4236', '7c6a56', 'a08c72'), 2, 'v', 4)); A.put('BROWN', 256, 256, 256, 128, lack(128, 256, '5a3a26', '74503a', 'a89272', 5, .6, .7)); A.put('IRON', 256, 384, 128, 128, lack(128, 128, '3a3c3e', '505356', '7a5a44', 6, .5, .6)); A.put('RED', 384, 384, 128, 128, lack(128, 128, 'a83428', 'c04434', None, 7)); A.save(); U = felder(B); M = {0: mat('st042_signs', B)}
    def f(d, k):
        m = Mesh(); b = .012 if d == 0 else 0
        if k == 0:  # Kehrentafel: Steinblock mit weisser Tafel
            if d == 2: m.box((0, .35, 0), (.62, .7, .2), U['STONE'], 1, skip='yz'); return m
            pr = [(-.32, 0), (.32, 0), (.31, .56), (.24, .70), (-.24, .70), (-.31, .56)] if d == 0 else [(-.32, 0), (.32, 0), (.29, .7), (-.29, .7)]; m.prism(pr, -.10, .10, U['STONE'], .8, crease=20); m.box((0, .40, .104), (.48, .36, .018), U['PLATE'], .5, .005 if d == 0 else 0, skip='z', off=(0, 0)); d == 0 and m.box((0, .03, 0), (.80, .09, .34), U['STONE'], .9, .015, skip='y')
        elif k == 1:  # Wegweiser
            m.box((0, 1.1, 0), (.11, 2.2, .11) if d < 2 else (.11, 2.2, .06), U['WOOD'], 2.2, b if d == 0 else 0, skip='y' if d < 2 else 'yYxX'); 
            if d == 0: m.lathe([(.085, 2.2), (0, 2.27)], 4, U['WOOD'], a0=45, a1=405, flat=True)
            for i, (y, s, w) in enumerate(((1.98, 1, .85), (1.72, -1, .75), (1.46, 1, .62))[:3 if d < 2 else 1]):
                p = [(0-.12, -.09), (w-.10, -.09), (w, 0), (w-.10, .09), (-.12, .09)]; p = [(s*x, y+v) for x, v in p]; p = p if s > 0 else p[::-1]; m.prism(p, .056, .085, U['SIGN'], .9, side_r=U['WOOD'], caps='Zz' if d == 0 else 'Z', sides=d == 0, crease=20)
        else:  # Passschild
            for x in (-.62, .62): m.box((x, 1.05, 0), (.10, 2.1, .10), U['WOOD'], 2.1, b if d == 0 else 0, skip='yY' if d == 0 else 'yYxX' if d == 2 else 'yYz') if d < 2 else 0
            m.box((0, 1.52, .02), (1.42, .72, .05), U['BROWN'], 1.42, b, skip='' if d == 0 else 'z', off=(0, 0)); m.box((0, 1.52, .05), (1.26, .56, .012), U['PLATE'], 1.26, 0, skip='zxXyY' if d else 'z', off=(0, 0)) if d < 2 else 0
            if d == 0:
                for s in (-1, 1): R = RZ(-s*20); m.box((s*.42, 2.16, .0), (.92, .035, .34), U['WOOD'], 1, 0, R)
                for x in (-.62, .62): m.box((x, .10, 0), (.26, .22, .26), U['STONE'], .8, .02, skip='y')
            else: m.quad((-.8, 2.05, .15), (.8, 2.05, .15), (.8, 2.3, -.1), (-.8, 2.3, -.1), U['WOOD']) if d == 2 else [m.box((s*.42, 2.16, 0), (.92, .035, .34), U['WOOD'], 1, 0, RZ(-s*20), skip='xXyzZ') for s in (-1, 1)]
        return m
    for k, nm in enumerate(('hairpin', 'waypost', 'pass')): emit('ST-042', nm, 1, lambda d: f(d, k), M, (300, 80, 12))
FB = 'stelvio/ST-044/st-044_fence_v1'
def st044():
    A = Atlas(FB, 512); A.put('POST', 0, 0, 128, 512, holz(512, 128, ('564b40', '887a68', 'b0a28c'), 1, 'v', 1)); A.put('RAIL', 128, 0, 384, 128, holz(128, 384, ('62564a', '948672', 'bcae98'), 1, 'h', 2)); A.put('RAIL2', 128, 128, 384, 128, holz(128, 384, ('5a4e42', '847662', 'aa9c86'), 1, 'h', 3)); r = np.hypot(*(np.mgrid[0:128, 0:128]/64-1)); A.put('END', 128, 256, 128, 128, (ramp(.55+.25*np.sin(r*38)-.2*r, '7a6248', 'b0966e', 'd0b88e'), np.sin(r*38), .9)); A.put('IRON', 256, 256, 128, 128, lack(128, 128, '3a3a3a', '525252', '80543a', 5, .6, .5)); A.put('BENCH', 128, 384, 256, 128, holz(128, 256, ('6a5a46', '9a8466', 'bca888'), 2, 'h', 6)); A.put('MARK', 384, 256, 128, 128, lack(128, 128, 'c43a2c', 'd84c38', 'b8a890', 7, .7, .6)); A.put('WMARK', 384, 384, 128, 128, lack(128, 128, 'e8e4d8', 'f6f2e8', 'b8a890', 8, .7, .6)); A.save(); U = felder(FB); M = {0: mat('st044_fence', FB)}
    def post(m, x, d, h=1.1, k=0):
        if d == 2: return
        n = 6 if d == 0 else 3; m.tube([(x, -.05, 0), (x+k, h, 0)], [.062, .052], n, U['POST'], vm=1.6, caps=(0, d == 0), capr=U['END'])
    def rail(m, a, b, d, reg='RAIL', w=.10, t=.035):
        a, b = V(*a), V(*b); L = np.linalg.norm(b-a); an = np.degrees(np.arctan2(b[1]-a[1], b[0]-a[0])); yw = 0; m.box((a+b)/2, (L, w, t), U[reg], 3, .006 if d == 0 and L > 2 and False else 0, RZ(an), skip='' if d == 0 else ('yxX' if d == 1 else 'yYxX'))
    def f(d, k):
        m = Mesh(); z = .065
        if k == 0: [post(m, x, d) for x in ((-1.5, 0) if d == 0 else (-1.5,))]; rail(m, (-1.55, .48, z), (1.5, .45, z), d, 'RAIL2'); rail(m, (-1.55, .88, z), (1.5, .91, z), d)
        elif k == 1: post(m, -1.5, d); d == 0 and post(m, .05, d, .92, .16); rail(m, (-1.55, .48, z), (1.5, .46, z), d, 'RAIL2') if d else rail(m, (-1.55, .48, z), (.25, .45, z), d, 'RAIL2'); d == 0 and rail(m, (.10, .40, z), (1.45, .06, z+.05), d, 'RAIL2'); rail(m, (-1.55, .90, z), (.10, .62, z), d); d == 0 and rail(m, (.75, .03, z+.18), (1.5, .85, z), d)
        else:  # Gatter
            for x in ((-1.5, 1.42) if d < 2 else ()): post(m, x, d, 1.25)
            for i, y in enumerate((.25, .50, .75, 1.0) if d == 0 else ((.35, .9) if d == 1 else (.35, .9))): rail(m, (-1.36, y, 0), (1.30, y, 0), d, ('RAIL', 'RAIL2')[i % 2], .09, .03)
            if d == 0: rail(m, (-1.30, .22, .03), (1.25, 1.02, .03), d, 'RAIL2', .08, .025); [m.box((x, .62, .02), (.09, .86, .03), U['POST'], 1.6) for x in (-1.32, 1.26)]; [m.box((-1.42, y, .045), (.16, .035, .012), U['IRON'], .5, skip='z') for y in (.3, .95)]
        return m
    for k, nm in enumerate(('straight', 'broken', 'gate')): emit('ST-044', nm, 1, lambda d: f(d, k), M, (200, 40, 8))
def st051():
    from p2_steine import stein_, ROCK; U = felder(FB); M = {0: ROCK[0], 1: mat('st044_fence', FB)}
    def f(d, k):
        m = Mesh()
        if k == 0:
            y = 0; r = np.random.default_rng(3)
            for i in range((8, 4, 0)[d]): s = lerp(.30, .07, i/((9, 4, 2)[d]-1 or 1))*r.uniform(.9, 1.1); h = s*(.36 if d == 0 else (.55 if d == 1 else 1.0)); q, g, U_, C = stein_(np.random.default_rng(i+30), s, 1 if d or i > 3 else 0, flat=.42 if d == 0 else (.62 if d == 1 else 1.1), m=2.); q = q+V(r.normal(0, .02), y+h, r.normal(0, .02)); m.add(q, g, U_, C=C, crease=40); y += h*1.75
            if d == 2: m.lathe([(.32, 0), (.10, .95)], 4, (0, 0, .2, .3)); m.lathe([(.10, .95), (0, 1.0)], 4, (0, 0, .1, .1))
        elif k == 1:
            m.tube([(0, -.05, 0), (0, 1.35, 0)], [.05, .045], (7, 4, 3)[d], U['POST'], vm=1.6, caps=(0, d == 0), capr=U['END'], mat=1); 
            if d < 2: m.tube([(0, 1.02, 0), (0, 1.10, 0)], .049, (7, 4)[d], U['WMARK'], vm=.2, mat=1); m.tube([(0, 1.10, 0), (0, 1.18, 0)], .049, (7, 4)[d], U['MARK'], vm=.2, mat=1); m.tube([(0, 1.18, 0), (0, 1.26, 0)], .049, (7, 4)[d], U['WMARK'], vm=.2, mat=1)
            if d == 0: m.prism([(-.10, .78), (.34, .78), (.42, .85), (.34, .92), (-.10, .92)], .048, .07, U['BENCH'], .6, mat=1); [m.add(*(lambda q: (q[0]+V(np.cos(a)*.14, .02, np.sin(a)*.14), q[1], q[2]))(stein_(np.random.default_rng(int(a*9)), .10, 1, m=2.)), crease=40) for a in (0.3, 1.6, 2.9, 4.2, 5.4)]
        else:
            if d == 2: m.box((0, .42, 0), (1.8, .08, .4), U['BENCH'], 1.8, mat=1, skip='xXzy'); [m.box((x, .2, 0), (.2, .4, .3), U['POST'], 1.6, mat=1, skip='yYzxX') for x in (-.6, .6)]; return m
            m.box((0, .43, 0), (1.8, .075, .40), U['BENCH'], 1.8, .012 if d == 0 else 0, mat=1); 
            for x in (-.62, .62):
                if d == 0: q, g, U_, C = stein_(np.random.default_rng(int(x*10)+20), .24, 0, flat=1.0, m=2.); m.add(q*[.75, .88, .85]+V(x, .19, 0), g, U_, C=C, crease=40)
                else: m.box((x, .2, 0), (.26, .4, .3), (0, 0, .3, .3), 1, skip='yY')
        return m
    for k, nm in enumerate(('cairn', 'marker', 'bench')): emit('ST-051', nm, 1, lambda d: f(d, k), M, (400, 100, 16))
# ---------------------------------------------------------------- Bodenaufkleber
def ge020():
    F = np.zeros((1024, 1024, 4)); N = np.tile([.5, .5, 1.], (1024, 1024, 1)); L = []; w, h = 256, 512; y, x = np.mgrid[0:h, 0:w]; u, v = x/w*2-1, y/h*2-1; t = lambda a, b, s, o=5: (tfbm(h, w, a, b, seed=s, octv=o)-.5)*2.4; names = ['cracks_fine', 'cracks_net', 'patch_square', 'patch_long', 'tar_seam', 'tar_seams_cross', 'tire_marks', 'tire_curve']
    rand = lambda s, b=.16: ss(0, b, 1-np.abs(u)-.05-.05*t(4, 4, s))*ss(0, b*.6, 1-np.abs(v)-.03-.03*t(4, 4, s+1))
    from PIL import ImageDraw
    def linien(s, n, br, aeste=.35, breit=3, nur=None):
        im = Image.new('L', (w*2, h*2)); D = ImageDraw.Draw(im); r = np.random.default_rng(s)
        def weg(p, a, L_, b):
            while L_ > 0 and b > .6: q = p+V(np.cos(a), np.sin(a), 0)*r.uniform(8, 20); D.line([tuple(p[:2]), tuple(q[:2])], fill=255, width=max(1, int(b))); p = q; L_ -= 14; a += r.normal(0, .35); b *= .992; (r.random() < aeste*.12 and L_ > 60) and weg(p, a+r.choice([-1, 1])*r.uniform(.6, 1.2), L_*.5, b*.75)
        for i in range(n): weg(V(r.uniform(.2, .8)*w*2, r.uniform(.05, .25)*h*2, 0), r.uniform(1.2, 1.9), h*1.6, breit)
        return ndi.gaussian_filter(np.asarray(im.resize((w, h), Image.LANCZOS)).astype(float)/255, .4)
    for k in range(8):
        f1, f2, f3 = t(6, 3, 10*k), t(30, 15, 10*k+1), t(120, 60, 10*k+2, 2); C = np.ones((h, w, 3))*col('2a2a2c'); H = 0*f1
        if k == 0: a = np.clip(linien(3, 3, 0, .5, 4)*1.5, 0, 1); C = C*.75; H = -3*a; a = a*rand(1)
        elif k == 1: rg = np.random.default_rng(4); d, _ = voronoi(h, w, np.c_[rg.random(90), rg.random(90)], metric=(1, 2)); e = d[..., 1]-d[..., 0]+.012*f2; a = ss(.030, .008, e)*ss(-.2, .5, 1-np.hypot(u, v)*1.05+.25*f1); H = -3*a; C = C*.7
        elif k in (2, 3): b = np.maximum(np.abs(u)*(1.10 if k == 2 else 1.45), np.abs(v)*(1.5 if k == 2 else 1.08))+.012*f1; a = ss(.97, .94, b); C = ramp(.5+.35*f3+.2*f2, '38383a', '4a4a4b', '5c5b59'); ed = ss(.045, .02, np.abs(b-.93)); C = lerp(C, col('1c1c1e')*np.ones(3), (ed*.9)[..., None]); H = 1.2*f3+2.5*ed
        elif k in (4, 5): c = .07*np.sin(v*4)+.06*f1; e = np.abs(u-c); a = ss(.085, .06, e+.02*f2); H = 5*ss(.08, .02, e); C = ramp(.5+.4*f2, '17181a', '26272a'); 
        if k == 5: e2 = np.abs(v+.1-.10*f1-.25*u); q = ss(.045, .03, e2+.01*f2); a = np.maximum(a, q); H = np.maximum(H, 5*ss(.04, .01, e2))
        if k in (4, 5): a = a*rand(k*3+1, .05)
        if k >= 6: 
            cc = 0 if k == 6 else .30*(v+.2)**2-.12; a = 0*f1
            for s in (-1, 1): e = np.abs(u-cc-s*.42); a = np.maximum(a, ss(.20, .13, e)*(.72+.28*(np.sin((u-cc)*85) > -.3)))
            a = a*(.62+.30*f1+.25*f3)*ss(1, .35, np.abs(v)); a = np.clip(a, 0, 1)*.62; C = np.ones((h, w, 3))*col('1a1a1c')
        X, Y = k % 4*256, k//4*512; e = np.minimum(np.minimum(x, w-1-x), np.minimum(y, h-1-y)); a = a*ss(3, 9, e); F[Y:Y+h, X:X+w] = np.dstack([np.clip(C, 0, 1), np.clip(a, 0, 1)]); N[Y:Y+h, X:X+w] = normal_from_height(ndi.gaussian_filter(H, .6), .6); L.append(dict(name=names[k], uv=[X/1024, Y/1024, (X+w)/1024, (Y+h)/1024], sizeMeters=[(1, 2), (1.5, 3), (1.2, 2.4), (1, 2), (.5, 1), (2, 4), (2, 4), (2, 4)][k]))
    b = 'gemeinsam/GE-020/ge-020_asphalt_details_v1'; save(b+'_f.png', F); save(b+'_n.png', N); json.dump({'texture': 'ge-020_asphalt_details_v1_f.png', 'normal': 'ge-020_asphalt_details_v1_n.png', 'alphaMode': 'BLEND', 'hint': 'Decal: transparent, depthWrite=false, polygonOffset', 'fields': L}, open(path(b+'.json'), 'w'), indent=1)
def ha017():
    w = 512; y, x = np.mgrid[0:w, 0:w]/256-1; r = np.hypot(x, y); an = np.arctan2(y, x); F = np.zeros((1024, 1024, 4)); N = np.tile([.5, .5, 1.], (1024, 1024, 1)); R = np.full((1024, 1024), .85); L = []; t = lambda a, s, o=5: (tfbm(w, w, a, a, seed=s, octv=o)-.5)*2.4
    def kranz(r0, r1, n, seed, f2):
        q = (an/(2*np.pi)+.5)*n; i = np.floor(q); u = np.abs(q-i-.5)*2; m = (r > r0) & (r < r1); d = np.minimum((1-u)*np.pi*r/n, np.minimum(r-r0, r1-r)); k = np.where(m, ss(.004, .022, d+.004*f2), 0); return m, k, hashn(seed, i)
    for k, nm in enumerate(('palm_ring', 'tree_grate', 'manhole', 'gutter')):
        f1, f2, f3 = t(4, 10*k+1), t(16, 10*k+2), t(60, 10*k+3, 3); fug = ramp(.5+.4*f2, '9a8c72', 'b8a888'); C = fug.copy(); H = .5*f2; Rg = np.full((w, w), .9); stein3 = ('b09a76', 'cdb994', 'e2d2b0'); a = np.ones((w, w))
        eisen = ramp(.45+.4*f1+.2*f2, '2e3032', '4a4d4f', '6a6260')
        if k == 0:
            C = ramp(.5+.5*f2+.3*f3, '6a543c', '8a7052', 'a88c68')
            for r0, r1, n in ((.60, .78, 26), (.785, .955, 34)): m, kk, q = kranz(r0, r1, n, int(n), f2); c = ramp(np.clip(q*.8+.1+.15*f1+.12*f2, 0, 1), *stein3); C = lerp(np.where(m[..., None], fug, C), c, kk[..., None]); H = np.where(m, 4*kk+.6*f2, H)
            a = ss(.965, .95, r)
        elif k == 1:
            a = ss(.965, .95, r)*ss(.225, .24, r); q = (an/(2*np.pi)*40) % 1; sl = ss(.62, .72, np.abs(q-.5)*2+.10*0); ring = np.maximum.reduce([ss(.035, .025, np.abs(r-c)) for c in (.27, .50, .72, .92)]); k_ = np.maximum(1-ss(.50, .62, np.abs(q-.5)*2), ring); C = lerp(ramp(.5+.4*f2, '1c1a16', '2c261e'), eisen, k_[..., None]); H = 6*k_; Rg = lerp(.95, .55, k_)
        elif k == 2:
            a = ss(.965, .95, r); g = 5.; ca, sa = np.cos(.785), np.sin(.785); X, Y = (x*ca-y*sa)*g*1.6, (x*sa+y*ca)*g*1.6; ch = (np.floor(X)+np.floor(Y)) % 2; ri = np.where(ch > 0, np.abs((X % 1)-.5), np.abs((Y % 1)-.5)); p = ss(.30, .22, ri*1.0)*(r < .74); ring = np.maximum(ss(.030, .02, np.abs(r-.79)), 0); rahmen = ss(.86, .875, r); fg = ss(.02, .01, np.abs(r-.855)); C = eisen*(.72+.38*np.maximum(p, np.maximum(ring, rahmen)))[..., None]*(1-.75*fg)[..., None]; H = 4*np.maximum(np.maximum(p, ring), rahmen)-5*fg; Rg = .52+.1*f2; [None for _ in ()]
        else:
            q = (y*.5+.5)*4; i = np.floor(q); s = np.abs(q-i-.5)*2; mi = ss(.30, .27, np.abs(x)); sch = np.abs(((y*.5+.5)*24 % 1)-.5)*2; sl = ss(.55, .65, sch)*ss(.225, .20, np.abs(x)); ei = lerp(eisen, col('17161a')*np.ones(3), sl[..., None]); st = np.minimum((1-s)*.25, np.minimum(np.abs(x)-.30, .98-np.abs(x))); kk = ss(.005, .03, st+.004*f2); c = ramp(np.clip(hashn(5, i, np.sign(x))*.7+.15+.15*f1+.12*f2, 0, 1), *stein3); C = lerp(fug, c, kk[..., None]); C = lerp(C, ei, mi[..., None]); H = lerp(4*kk+.6*f2, 5-6*sl, mi); Rg = lerp(.88, .55, mi); a = np.ones((w, w))
        X, Y = k % 2*512, k//2*512; C = np.clip(C*(1+.12*cavity(H, 6, False))[..., None], 0, 1); F[Y:Y+w, X:X+w] = bleed(np.dstack([C, a])); N[Y:Y+w, X:X+w] = normal_from_height(ndi.gaussian_filter(H, .7), .8); R[Y:Y+w, X:X+w] = Rg; L.append(dict(name=nm, uv=[X/1024, Y/1024, X/1024+.5, Y/1024+.5], sizeMeters=[(2, 2), (1.6, 1.6), (.7, .7), (.8, .8)][k], repeat=k == 3))
    b = 'hafenstadt/HA-017/ha-017_paving_details_v1'; save(b+'_f.png', F); save(b+'_n.png', N); save(b+'_r.png', np.clip(R, 0, 1)); json.dump({'texture': 'ha-017_paving_details_v1_f.png', 'normal': 'ha-017_paving_details_v1_n.png', 'roughness': 'ha-017_paving_details_v1_r.png', 'alphaMode': 'MASK', 'alphaCutoff': .5, 'fields': L}, open(path(b+'.json'), 'w'), indent=1)
# ---------------------------------------------------------------- Steg, Hafendetails
def ha018():
    B = 'hafenstadt/HA-018/ha-018_pier_v1'; A = Atlas(B, 1024, 512); A.put('PLANK', 0, 0, 768, 256, holz(256, 768, ('6a5c4a', '988670', 'bcaa90'), 4, 'h', 1, .88)); f = (tfbm(512, 256, 5, 3, seed=5)-.5)*2; C, H, R = holz(512, 256, ('4a4034', '7a6a56', 'a08e76'), 1, 'v', 2); y = np.linspace(0, 1, 512)[:, None]; k = ss(.50, .62, y+.06*f); C = lerp(C, ramp(.5+.5*f, '1e241a', '34402a', '4c5a34'), (k*.85)[..., None]); C = lerp(C, col('b8b4a0')*np.ones(3), (.5*ss(.5, .8, f)*k)[..., None]); A.put('PILE', 768, 0, 256, 512, (C, H, .8)); A.put('BEAM', 0, 256, 512, 128, holz(128, 512, ('4e4234', '7a6852', '9c8a70'), 1, 'h', 3)); r = np.hypot(*(np.mgrid[0:128, 0:128]/64-1)); A.put('END', 0, 384, 128, 128, (ramp(.5+.3*np.sin(r*36)-.15*r, '6a563e', '9a8262', 'bca684'), np.sin(r*36), .9)); A.put('ROPE', 128, 384, 128, 128, seil(128, 128, 8)); A.put('IRON', 256, 384, 128, 128, lack(128, 128, '4a3a30', '6a4c3a', '94603c', 6, .8, .4)); A.save(); U = felder(B); M = {0: mat('ha018_pier', B)}
    def pf(m, x, z, d, h=1.15, t=-1.6): 
        n = (7, 4, 3)[d]; m.tube([(x, t, z), (x, h, z)], [.13, .115] if d < 2 else .12, n, U['PILE'], vm=None, caps=(0, d == 0), capr=U['END'])
    def f_(d, k):
        m = Mesh()
        if k == 2:
            m.tube([(0, -2, 0), (0, 0, 0), (0, 1.3, 0)] if d == 0 else [(0, -2, 0), (0, 1.3, 0)], [.15, .14, .125] if d == 0 else .14, (10, 6, 4)[d], U['PILE'], vm=None, caps=(0, 1), capr=U['END'])
            if d == 0: [torus(m, (0, .92+.045*i, 0), .148, .024, 9, 4, U['ROPE'], vm=.15) for i in range(3)]; m.tube([(.12, .92, .09), (.16, .6, .12), (.14, .35, .11)], .02, 4, U['ROPE'], vm=.15)
            return m
        rg = np.random.default_rng(18+k); n = (16, 5, 1)[d]; L = 4; y = .78
        for i in range(n):
            z = -L/2+L*(i+.5)/n; w = L/n-(.018 if d == 0 else (.03 if d == 1 else 0)); o = rg.normal(0, .02) if d == 0 else 0; u = (i % 4)/4; r = U['PLANK']; r = (r[0], lerp(r[1], r[3], u), r[2], lerp(r[1], r[3], u+.25)) if d == 0 else r; m.box((o, y+rg.normal(0, .004)*(d == 0), z), (2.0, .055, w), r, 2, 0, off=(0, 0), skip='' if d == 0 else ('y' if d == 1 else 'yxX'), C=G(rg.uniform(.82, 1)))
        for x in (-.72, .72): m.box((x, y-.12, 0), (.12, .18, L), U['BEAM'], 4, skip='Y' if d == 0 else 'YyzZ', uvrot=False) if d < 2 else 0
        zs = (-1.6, 1.6) if k == 0 else (-1.6, 1.85)
        [pf(m, s*.98, z, d, 1.15 if k == 1 and z > 0 else .85, -1.6) for z in (zs if d < 2 else (zs[1],)) for s in (-1, 1)]
        if d == 0:
            [m.box((0, y-.27, z), (2.1, .13, .13), U['BEAM'], 4) for z in zs]
            if k == 1: m.box((0, y-.02, 2.02), (2.0, .16, .06), U['BEAM'], 4); [m.tube([(x, .95, 2.06), (x, -.9, 2.06)], .025, 4, U['IRON'], vm=.5) for x in (.25, .65)]; [m.tube([(.25, h, 2.06), (.65, h, 2.06)], .018, 3, U['IRON']) for h in (.6, .3, 0, -.3, -.6)]
        return m
    for k, nm in enumerate(('segment', 'end', 'pile')): emit('HA-018', nm, 1, lambda d: f_(d, k), M, (500, 120, 24))
def ha061():
    B = 'hafenstadt/HA-061/ha-061_harbor_v1'; A = Atlas(B, 1024, alpha=True); y, x = np.mgrid[0:256, 0:512]; t = lambda h, w, a, s: (tfbm(h, w, a, a, seed=s)-.5)*2.3
    f1, f2 = t(256, 512, 5, 1), t(256, 512, 18, 2); g = np.maximum(np.abs(np.sin((x+y+9*f1)*np.pi/16)), np.abs(np.sin((x-y+9*f2)*np.pi/16))); ln = ss(.90, .97, g); A.put('NETSOLID', 0, 0, 512, 256, (lerp(ramp(.4+.5*f1, '1f4a48', '2f6a62', '4a8478')*.6, ramp(.5+.5*f2, '3a7c70', '6ea898'), ln[..., None]), 3*ln+3*f2, .9)); A.put('NET', 512, 0, 512, 256, (ramp(.5+.5*f2, '3a7c70', '6ea898'), 2*ln, .9), a=np.where(ln > .35, 1, 0)); A.put('CRATE', 0, 256, 512, 256, holz(256, 512, ('8a6a44', 'b8905e', 'd4b07c'), 3, 'h', 3)); A.put('CRATEB', 512, 256, 256, 256, lack(256, 256, '2f6a90', '4a88ae', 'b89a70', 4, .7, .5)); A.put('ROPE', 768, 256, 256, 256, seil(256, 256, 14)); a_ = (np.mgrid[0:256, 0:512][1]/512*8 % 1); A.put('RING', 0, 512, 512, 256, (lerp(ramp(.5+.4*f2, 'e8e4da', 'f6f2ea'), ramp(.5+.4*f2, 'c03426', 'd84836'), ((a_ > .5)*1.)[..., None]), .5*f2, .6)); A.put('BUOYR', 512, 512, 256, 256, lack(256, 256, 'c43a28', 'dc5038', 'e8c8b0', 6, .5, .6)); A.put('BUOYW', 768, 512, 128, 256, lack(256, 128, 'e4e0d4', 'f4f0e6', 'b8a890', 7, .5, .6)); A.put('ALGE', 896, 512, 128, 256, stein(256, 128, ('24301e', '3c4c2c', '5c6c3c'), 8)); A.put('WICKER', 0, 768, 256, 256, stoff(256, 256, 'a07a48', 'c49a62')); q = np.maximum(np.abs(np.sin(np.mgrid[0:256, 0:256][0]*np.pi/21)), np.abs(np.sin(np.mgrid[0:256, 0:256][1]*np.pi/21))); k = ss(.86, .95, q); A.put('MESH', 256, 768, 256, 256, (ramp(.5+.5*t(256, 256, 18, 9), '5a4630', '8a7048'), 2*k, .9), a=np.where(k > .35, 1, 0)); A.put('CORK', 512, 768, 128, 128, einfach(128, 128, 'd88a3c', .7, 10, .15)); A.put('IRON', 640, 768, 128, 128, lack(128, 128, '4a3e36', '66503f', '9a643e', 11, .8, .4)); A.put('DARK', 768, 768, 128, 128, einfach(128, 128, '2a241c', .9, 12)); A.put('FISH', 896, 768, 128, 128, einfach(128, 128, '9aa8ae', .35, 13, .2)); A.save(); U = felder(B); M = {0: mat('ha061_harbor', B), 1: mat('ha061_harbor_cutout', B, alpha=.5, double=True)}
    def f(d, k):
        m = Mesh(); r = np.random.default_rng(61+k)
        if k == 0:  # Netzhaufen
            nr, ns = ((6, 16), (3, 9), (1, 7))[d]; a = np.linspace(0, 2*np.pi, ns+1); T = np.linspace(1, 0, nr+1); P = np.array([[(np.cos(q)*.75*u*(1+.12*np.sin(3*q)), .42*(1-u**2)**.8*(1+.35*np.sin(q*2+1)*u+.25*np.sin(q*5)*u)+.03*np.sin(q*7+u*9)*(0 < u < 1), -np.sin(q)*.6*u*(1+.1*np.sin(2*q+1))) for q in a] for u in T]); uv = np.array([[(lerp(U['NETSOLID'][0], U['NETSOLID'][2], .5+.48*np.cos(q)*u), lerp(U['NETSOLID'][1], U['NETSOLID'][3], .5+.48*np.sin(q)*u)) for q in a] for u in T]); m.grid(P, uv, crease=70)
            if d == 0:
                for i in range(6): q = r.uniform(0, 6.28); c = V(np.cos(q)*.55, .02, np.sin(q)*.45); s = V(-np.sin(q), 0, np.cos(q))*.35; o = V(np.cos(q)*.42, .0, np.sin(q)*.36); m.quad(c-s, c+s, c+s+o, c-s+o, U['NET'], mat=1)
                for i in range(9): q = r.uniform(0, 6.28); u = r.uniform(.3, .95); m.lathe([(0, -.035), (.035, 0), (0, .035)], 5, U['CORK'], (np.cos(q)*.72*u, .42*(1-u**2)**.8+.04, np.sin(q)*.58*u))
        elif k == 1:  # Kisten
            def kiste(c, R, reg, L_=.62, H=.32, D=.42):
                q = Mesh(); t_ = .018; 
                if d == 0:
                    for i in range(3): y = H*(i+.5)/3; h = H/3-.016; [q.box((0, y, s*(D/2)), (L_, h, t_), U[reg], .62) for s in (-1, 1)]; [q.box((s*L_/2, y, 0), (t_, h, D-.02), U[reg], .62) for s in (-1, 1)]
                    q.quad((-L_/2, .02, D/2), (L_/2, .02, D/2), (L_/2, .02, -D/2), (-L_/2, .02, -D/2), U['DARK'])
                else: q.box((0, H/2, 0), (L_, H, D), U[reg], .62, skip='y'); 
                m.join(q, R, c)
            kiste((0, 0, 0), RY(4), 'CRATE'); d < 2 and kiste((.70, 0, .06), RY(-12), 'CRATEB'); d == 0 and False; kiste((.22, .325, .02), RY(18), 'CRATE' if d else 'CRATE') if d == 0 and False else 0
            if d == 1: kiste((.22, .325, .02), RY(18), 'CRATE')
            elif d == 0: m.box((.24, .49, .02), (.60, .32, .40), U['CRATE'], .62, .008, RY(18))
        elif k == 2:  # Taurolle
            for i in range(((5, 3), (2, 2), (1, 1))[d][0]): torus(m, (r.normal(0, .008), .03+.052*i if d < 2 else .12, r.normal(0, .008)), .26-.01*(i % 2), .030 if d == 0 else (.055 if d == 1 else .11), (11, 7, 4)[d], (3, 3, 2)[d], U['ROPE'], vm=.25)
            d == 0 and m.tube([(.24, .27, .05), (.10, .30, .16), (.30, .20, .30), (.42, .03, .20), (.60, .03, .36)], .028, 4, U['ROPE'], vm=.25)
        elif k == 3:  # Boje
            n = (14, 7, 3)[d]; m.lathe([(0, -.42), (.20, -.38), (.30, -.18), (.32, 0)] if d == 0 else [(0, -.4), (.32, 0)], n, U['ALGE']); m.lathe([(.32, 0), (.32, .10), (.27, .22), (.16, .40)] if d == 0 else [(.32, 0), (.15, .4)], n, U['BUOYR']); m.lathe([(.16, .40), (.10, .62), (.08, .78)] if d == 0 else [(.15, .4), (.06, .8)], n, U['BUOYW']); m.lathe([(.08, .78), (.12, .80), (.12, .92), (0, .98)] if d == 0 else [(.06, .8), (0, .95)], n, U['BUOYR']);
            if d == 2: m.parts = []; m.lathe([(0, -.4), (.32, 0)], 3, U['ALGE']); m.lathe([(.32, 0), (.08, .75), (0, .95)], 3, U['BUOYR'])
            d == 0 and torus(m, (0, 1.0, 0), .05, .012, 8, 4, U['IRON'], ax='z')
        elif k == 4:  # Rettungsring
            n, s = ((24, 8), (12, 4), (8, 1))[d]; a = np.linspace(0, 2*np.pi, n+1); b = np.linspace(0, 2*np.pi, s+1); P = np.array([[((.29+.075*np.cos(q))*np.cos(t), .37+(.29+.075*np.cos(q))*np.sin(t), .05*np.sin(q)+.05) for q in (b if d < 2 else (np.pi, 0))] for t in a]); uv = np.array([[(lerp(U['RING'][0], U['RING'][2], i/n), lerp(U['RING'][1], U['RING'][3], j/s)) for j in range(s+1)] for i in range(n+1)]); m.grid(P, uv, crease=80, flip=True)
        else:  # Reuse
            n = (8, 5, 3)[d]; a = np.radians(np.linspace(-8, 188, n+1)); L_ = .8; P = np.array([[(x, .02+.28*np.sin(q)*(1 if 0 < q < np.pi else .2), .30*np.cos(q)) for q in a] for x in (-L_/2, L_/2)]); uv = np.array([[(lerp(U['MESH'][0], U['MESH'][2], i), lerp(U['MESH'][1], U['MESH'][3], j/n)) for j in range(n+1)] for i in (0, 1)]); m.grid(P, uv, mat=1); d < 2 and m.box((0, .015, 0), (L_, .03, .60), U['CRATE'], .8, skip='y')
            if d == 0: [m.tube([(x, .02+.29*np.sin(q), .31*np.cos(q)) for q in np.linspace(0, np.pi, 8)], .014, 4, U['WICKER']) for x in (-.4, 0, .4)]; [m.tube([(-.4, .02+.29*np.sin(q), .31*np.cos(q)), (.4, .02+.29*np.sin(q), .31*np.cos(q))], .010, 3, U['WICKER']) for q in (.7, 1.57, 2.44)]
            for x in (-L_/2, L_/2): m.add([(x, .02+.28*np.sin(q), .30*np.cos(q)) for q in np.linspace(0, np.pi, n+1)], [[0, j, j+1] for j in range(1, n)], [(lerp(U['MESH'][0], U['MESH'][2], .5+.5*np.cos(q)), lerp(U['MESH'][3], U['MESH'][1], .5*np.sin(q))) for q in np.linspace(0, np.pi, n+1)], mat=1) if d < 2 else 0
        return m
    for k, nm in enumerate(('netpile', 'crates', 'ropecoil', 'buoy', 'lifering', 'trap')): emit('HA-061', nm, 1, lambda d: f(d, k), M, (400, 100, 16))
JOBS = [st030, st042, st044, st051, ge020, ha017, ha018, ha061]
if __name__ == '__main__':
    for j in JOBS:
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
