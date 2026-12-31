"""Bauten: ST-043 Berghuette und Heustadel, ST-050 Kapelle, HA-062 Leuchtturm, HA-053 Marktstand, HA-054 Brunnen, HA-051 Fassadendetails, HA-052 Gaube und Dachterrasse."""
from stoffe import *
from fassade_uv import *
def torus(*a, **k): import p1_moebel as F; F.torus(*a, **k)
def _n(h, w, a, s, b=None, o=5): return (tfbm(h, w, a, b or a, seed=s, octv=o)-.5)*2.3
# ---------------------------------------------------------------- Helfer
def feld(m, o, U_, w, y0, top, r, mu, mv, knick=(), V_=(0, 1, 0), flip=False, **k):
    """Wandflaeche ab Punkt o entlang U_, Oberkante top(x); Textur waagerecht alle mu Meter wiederholt."""
    o, U_, V_ = V(*o), V(*U_), V(*V_); top = top if callable(top) else (lambda x, t=top: t); X = sorted({0, w, *[i*mu for i in range(1, int(np.ceil(w/mu-1e-6)))], *knick})
    for a, b in zip(X[:-1], X[1:]):
        if b-a < 1e-4: continue
        i = np.floor((a+1e-6)/mu); ua, ub = [r[0]+(r[2]-r[0])*(x/mu-i) for x in (a, b)]; vv = lambda y: r[3]-(r[3]-r[1])*min(1, (y-y0)/mv); ta, tb = top(a), top(b)
        P = [o+U_*a+V_*y0, o+U_*b+V_*y0, o+U_*b+V_*tb, o+U_*a+V_*ta]; T = [(ua, r[3]), (ub, r[3]), (ub, vv(tb)), (ua, vv(ta))]
        F = [t for t, c in (([0, 1, 2], tb-y0), ([0, 2, 3], ta-y0)) if c > 1e-4]; m.add(P, [f[::-1] for f in F] if flip else F, T, **k)
def haus(m, w, l, y0, y1, r, mu, mv, giebel=None, r2=None, skip=''):
    """Vier Waende um den Ursprung (Breite w in X, Laenge l in Z). giebel = Firsthoehe, Giebel an +Z/-Z."""
    for s, o, u, L in (('Z', (-w/2, 0, l/2), (1, 0, 0), w), ('X', (w/2, 0, l/2), (0, 0, -1), l), ('z', (w/2, 0, -l/2), (-1, 0, 0), w), ('x', (-w/2, 0, -l/2), (0, 0, 1), l)):
        if s in skip: continue
        feld(m, o, u, L, y0, y1, r, mu, mv)
        if giebel and s in 'zZ': feld(m, o, u, L, y1, lambda x: y1+(giebel-y1)*(1-abs(2*x/L-1)), r2 or r, mu, mv, (L/2,))
def dach(m, w, l, ye, yf, ue, uf, r, mu, unter, rand, dick=.12, z0=0, d=0, C=None):
    """Satteldach, First laeuft in Z. ye Traufe an der Wand, yf First, ue/uf Ueberstand Traufe/Giebel."""
    st = (yf-ye)/(w/2); X = w/2+ue; yk = ye-st*ue; n = np.hypot(X, yf-yk); L = l+2*uf
    for s in (-1, 1):
        q = V(s*X, yk+dick, 0); t = V(-s*X, yf-yk, 0)/n
        feld(m, (s*X, yk+dick, z0+(L/2 if s > 0 else -L/2)), (0, 0, -s), L, 0, n, r, mu, n, V_=t, C=C)
        if d < 2: m.quad((s*X, yk, z0-s*L/2), (s*X, yk, z0+s*L/2), (0, yf, z0+s*L/2), (0, yf, z0-s*L/2), unter); m.quad((s*X, yk, z0+s*L/2), (s*X, yk, z0-s*L/2), (s*X, yk+dick, z0-s*L/2), (s*X, yk+dick, z0+s*L/2), rand)
        for e in (-1, 1):
            a, b = V(s*X, yk-.05*(d == 0), z0+e*L/2), V(0, yf-.05*(d == 0), z0+e*L/2); up = V(0, dick+.05*(d == 0), 0)
            if s*e > 0: m.quad(b, a, a+up, b+up, rand)
            else: m.quad(a, b, b+up, a+up, rand)
def setz(m, teil, wand, x, y, off=0): 
    """Bauteil (Ansatz z=0, Blick +Z) an eine Wand setzen: wand = (Drehung Grad, Abstand)."""
    R = RY(wand[0]); return m.join(teil, R, R@V(x, y, wand[1]+off))
def fenster(w, h, d, G_, H_, lad=None, sims=None, kreuz=True):
    m = Mesh(); t = .07
    m.quad((-w/2, 0, .015), (w/2, 0, .015), (w/2, h, .015), (-w/2, h, .015), G_, mat=0)
    if d == 0:
        for x in (-w/2, w/2): m.box((x, h/2, .035), (t, h+t, .07), H_, 1, skip='z')
        for y in (0, h): m.box((0, y, .035), (w, t, .07), H_, 1, skip='zxX')
        if kreuz: m.box((0, h/2, .03), (.035, h, .04), H_, 1, skip='zyY'); m.box((0, h*.58, .03), (w, .035, .04), H_, 1, skip='zxX')
        if sims: m.box((0, -.07, .08), (w+.24, .07, .16), sims, 1, skip='z')
    if lad and d < 2:
        for s in (-1, 1): m.box((s*(w*.5+w*.27+.05), h/2, .03), (w*.52, h+.05, .045), lad, max(w*.52, h+.05), skip='z', off=(.5, .5)) if d == 0 else m.quad((s*(w*.77+.05)-w*.26, 0, .04), (s*(w*.77+.05)+w*.26, 0, .04), (s*(w*.77+.05)+w*.26, h, .04), (s*(w*.77+.05)-w*.26, h, .04), lad)
    return m
def bogen(w, h, d, G_, S_, t=.14, dz=.07, n=None, mg=0):
    """Rundbogenoeffnung mit Steinrahmen; h bis Kaempfer."""
    n = n or (8, 4, 2)[d]; a = np.linspace(0, np.pi, n+1); I = np.r_[[(w/2, 0)], np.c_[w/2*np.cos(a), h+w/2*np.sin(a)], [(-w/2, 0)]]; m = Mesh(); lo, sz = I.min(0), np.ptp(I, axis=0)
    uv = np.c_[lerp(G_[0], G_[2], (I[:, 0]-lo[0])/sz[0]), lerp(G_[3], G_[1], (I[:, 1]-lo[1])/sz[1])]; m.add(np.c_[I, np.full(len(I), .012)], earclip(I), uv, mat=mg)
    if d < 2:
        O = np.r_[[(w/2+t, 0)], np.c_[(w/2+t)*np.cos(a), h+(w/2+t)*np.sin(a)], [(-w/2-t, 0)]]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; L /= L[-1]
        ring = [(I, 0.012), (I, dz), (O, dz), (O, 0)] if d == 0 else [(I, dz*.5), (O, dz*.5)]; vs = [0, .2, .8, 1] if d == 0 else [0, 1]
        m.grid([np.c_[q, np.full(len(q), z)] for q, z in ring], [np.c_[lerp(S_[0], S_[2], L), np.full(len(L), lerp(S_[1], S_[3], v))] for v in vs], flip=True, crease=30)
    return m
# ---------------------------------------------------------------- Huette
def st043():
    B = 'stelvio/ST-043/st-043_hut_v1'; A = Atlas(B, 1024, emis=True)
    A.put('STEIN', 0, 0, 512, 256, mauer(256, 512, 5, ('6e6a62', '8b867c', 'a8a297', 'bdb7aa'), 3, '6b665c', moos=.35)); A.put('HOLZ', 512, 0, 512, 256, holz(256, 512, ('3a281c', '573d2a', '77573c'), 16, 'v', 5, .82))
    A.put('DACH', 0, 256, 512, 384, schindeln(384, 512, 9, 13, ('4a4642', '6e6861', '938b80'), 6)); A.put('BLOCK', 512, 256, 512, 256, holz(256, 512, ('4a3a2c', '6d5744', '917860'), 6, 'h', 8, .85, .16))
    x = np.linspace(-1, 1, 128)[None]; y = np.linspace(0, 1, 128)[:, None]; g = ramp(np.clip(.25+.55*y+.1*_n(128, 128, 3, 9), 0, 1), '2c3236', '4e4636', 'c89a52'); glow = (np.clip(1.2*y-.1, 0, 1)*np.exp(-(x*.9)**2))[..., None]*col('ffb45a')*.62
    vor = (np.abs(x) > .55+.12*y)*1.; g = lerp(g, col('c9b896')*np.ones(3), (vor*.75*(.8+.2*np.sin(x*40)))[..., None]); A.put('GLAS', 0, 640, 128, 128, (g, 0*g[..., 0], .22), emis=glow, pad=2)
    lad = lack(128, 128, '7e2e24', '9c4030', '6a5040', 11, .7); L = lad[0]*(1-.35*(np.abs((np.arange(128)/128*4) % 1-.5) > .46))[None, :, None]; yy, xx = np.mgrid[0:128, 0:128]/128; z = np.minimum(np.abs(yy-.18), np.abs(yy-.82)) < .05; L = np.where(z[..., None], L*.72, L); A.put('LADEN', 128, 640, 128, 128, (L, lad[1], .7))
    t = holz(192, 128, ('4a2f1c', '6d4629', '8c6240'), 5, 'v', 12, .7); T = t[0].copy(); yy, xx = np.mgrid[0:192, 0:128]; T[(np.abs(yy-30) < 5) | (np.abs(yy-160) < 5)] = col('2b2b2c'); T[(np.hypot(xx-104, yy-100) < 6)] = col('b0905a'); A.put('TUER', 256, 640, 128, 192, (T, t[1], .7))
    A.put('BALKEN', 384, 640, 128, 128, holz(128, 128, ('33241a', '4c3626', '664b35'), 1, 'v', 14, .8)); A.put('HELL', 512, 512, 128, 128, holz(128, 128, ('8a6a48', 'a98860', 'c4a57c'), 2, 'v', 15, .8)); A.put('ENDE', 640, 512, 128, 128, (lambda r: (ramp(np.clip(.6+.18*np.sin(r*60)-.3*(r > .92), 0, 1), '6b4c30', 'a88458', 'd0b083'), np.sin(r*60), .85))(np.hypot(*(np.mgrid[0:128, 0:128]/64-1))))
    hf = _n(128, 128, 8, 20, 60); A.put('HEU', 768, 512, 128, 128, (ramp(.5+.6*hf, '8a7436', 'b89c50', 'd8c07a'), hf*3, .95)); A.put('EISEN', 896, 512, 128, 128, lack(128, 128, '2a2c2e', '3e4042', '6a4a38', 21))
    f = _n(128, 128, 14, 22); rs = np.random.default_rng(5); bl = ramp(.4+.5*f, '2c4a22', '4a7030', '6c9444'); yy, xx = np.mgrid[0:128, 0:128]
    for i in range(70): c = rs.uniform(0, 128, 2); bl[np.hypot(yy-c[0], xx-c[1]) < rs.uniform(4, 8)] = col(('d8303a', 'e85a4a', 'c01e34')[i % 3])
    A.put('BLUME', 384, 768, 128, 128, (bl, f*3, .85)); A.put('MOOS', 512, 640, 128, 128, stein(128, 128, ('77736a', '97928a', 'b5b0a6'), 23, flecken='7a8450')); A.save({'meterProFeld': {'STEIN': [3, 1.5], 'HOLZ': [3, 1.5], 'DACH': [4, 'Dachhang'], 'BLOCK': [3, 1.5]}})
    U = felder(B); M = {0: mat('st043_hut', B, e=True)}; G = U['GLAS']
    def huette(d):
        m = Mesh(); W, L = 6., 8.
        # First laeuft in X: Haus um 90 Grad gedreht bauen
        haus(m, W+.24, L+.24, -1, 1.0, U['STEIN'], 4, 2.0); m.quad((-W/2-.12, 1, L/2+.12), (W/2+.12, 1, L/2+.12), (W/2, 1.06, L/2), (-W/2, 1.06, L/2), U['STEIN']) if d < 2 else 0
        if d < 2: [m.quad((s*(W/2+.12), 1, s*(L/2+.12)), (s*(W/2+.12), 1, -s*(L/2+.12)), (s*W/2, 1.06, -s*L/2), (s*W/2, 1.06, s*L/2), U['STEIN']) for s in (-1, 1)]; m.quad((W/2+.12, 1, -L/2-.12), (-W/2-.12, 1, -L/2-.12), (-W/2, 1.06, -L/2), (W/2, 1.06, -L/2), U['STEIN'])
        haus(m, W, L, 1, 2.75, U['BLOCK'], 3.5, 1.75, 4.6, U['HOLZ']); dach(m, W, L, 2.75, 4.62, .75, .8, U['DACH'], 3.6, U['HOLZ'], U['BALKEN'], .16, d=d, C=None)
        if d < 2:
            for s in (-1, 1):  # Eckbalken, Pfetten, Firstbrett
                for e in (-1, 1): m.box((s*W/2, 1.9, e*L/2), (.24, 1.75, .24), U['BALKEN'], 1.8, 0, skip='yY')
                for x, y in ((0, 4.42), (W/2, 2.62), (-W/2, 2.62)) if d == 0 else (): m.box((x, y, s*(L/2+.38)), (.2, .22, .78), U['BALKEN'], 1, skip='z' if s > 0 else 'Z')
                m.box((0, 2.75, s*(L/2+.03)), (W, .2, .1), U['BALKEN'], 2, skip='xX')
            m.box((0, 4.79, 0), (.34, .06, L+1.6), U['BALKEN'], 1, skip='y')
            [m.box((s*2.0, 3.55+.0, z), (.5, .22, .4), U['MOOS'], 1, .05 if d == 0 else 0, RZ(-s*32)) for s in (-1, 1) for z in (-3.6, -1.2, 1.3, 3.5)] if d == 0 else 0
        m.box((-1.1, 4.55, -1.6), (.75, 1.9, .75), U['STEIN'], 2, skip='y' if d < 2 else 'yzxY'); m.box((-1.1, 5.55, -1.6), (.95, .12, .95), U['MOOS'], 1, skip='') if d < 2 else 0
        if d == 0: [m.box((-1.1+a*.36, 5.7, -1.6+b*.36), (.12, .2, .12), U['MOOS'], 1, skip='yY') for a in (-1, 1) for b in (-1, 1)]; m.box((-1.1, 5.83, -1.6), (.98, .07, .98), U['MOOS'], 1)
        Z, X, z_, x_ = (0, L/2), (90, W/2), (180, L/2), (270, W/2); F = lambda w=.8, h=.9: fenster(w, h, d, G, U['HELL'], U['LADEN'], U['HELL'])
        t = Mesh(); t.quad((-.5, 0, .02), (.5, 0, .02), (.5, 2.05, .02), (-.5, 2.05, .02), U['TUER'])
        if d < 2: [t.box((s*.55, 1.02, .06), (.13, 2.1, .16), U['BALKEN'], 2, skip='zyY') for s in (-1, 1)]; t.box((0, 2.12, .07), (1.36, .16, .2), U['BALKEN'], 1.4, skip='z')
        setz(m, t, Z, 0, .5, .13); [m.box((0, .5-.17*(i+1)+.085-.3*(i == 2), L/2+.34+.3*i), (1.7, .17+.6*(i == 2), .34), U['MOOS'], 1.7, skip='yz') for i in range(3)] if d == 0 else (m.box((0, .0, L/2+.5), (1.7, .9, .8), U['MOOS'], 1.7, skip='yz') if d == 1 else 0)
        for x in (-1.9, 1.9): setz(m, F(), Z, x, 1.35)
        setz(m, F(.7, .75), Z, 0, 3.15)
        if d == 0:  # Blumenkaesten, Bank, Laterne, Holzstoss
            for x, y in ((-1.9, 1.1), (1.9, 1.1), (0, 2.90)): m.box((x, y, L/2+.2), (1.0, .18, .22), U['HELL'], 1, skip='z'); m.box((x, y+.15, L/2+.22), (.96, .2, .26), U['BLUME'], 1, .08, skip='yz')
            m.box((1.95, .46, L/2+.42), (1.5, .06, .36), U['HELL'], 1.5); [m.box((1.95+s*.6, .22, L/2+.42), (.1, .44, .3), U['BALKEN'], 1, skip='yY') for s in (-1, 1)]
            m.box((.95, 2.2, L/2+.17), (.14, .22, .14), G, .14, skip='z'); m.box((.95, 2.33, L/2+.17), (.2, .05, .2), U['EISEN'], 1)
            for r_ in range(4):
                for i in range(9): m.tube([(W/2+.12, .12+r_*.2, -1.9+i*.2+.1*(r_ % 2)), (W/2+.62, .12+r_*.2, -1.9+i*.2+.1*(r_ % 2))], .1, 6, U['BALKEN'], vm=None, caps=(0, 1), capr=U['ENDE'])
        for w_ in (X, x_):
            for x in ((-2.3, 0, 2.3) if w_ is x_ else (-2.6, 2.3)): setz(m, F(), w_, x, 1.35)
        for x in (-1.4, 1.4): setz(m, F(), z_, x, 1.35)
        return m
    def stadel(d):
        m = Mesh(); W, L = 4., 5.; haus(m, W+.1, L+.1, -1, .55, U['STEIN'], 4, 2)
        if d < 2: m.quad((-W/2-.05, .55, L/2+.05), (W/2+.05, .55, L/2+.05), (W/2+.05, .55, -L/2-.05), (-W/2-.05, .55, -L/2-.05), U['MOOS'])
        haus(m, W, L, .55, 2.3, U['BLOCK'], 2.5, 1.75, 3.55, U['HOLZ']); dach(m, W, L, 2.3, 3.6, .55, .6, U['DACH'], 3.6, U['HOLZ'], U['BALKEN'], .14, d=d)
        if d < 2:
            for s in (-1, 1):
                for e in (-1, 1):
                    if d == 0:  # Blockbau: gekreuzte Balkenkoepfe
                        for i in range(6): y = .70+i*.29; m.box((s*(W/2+.12), y, e*(L/2)), (.24, .17, .17), U['ENDE'], .2); m.box((s*(W/2), y+.14, e*(L/2+.12)), (.17, .17, .24), U['ENDE'], .2)
                    else: m.box((s*W/2, 1.42, e*L/2), (.25, 1.75, .25), U['BALKEN'], 1.8, skip='yY')
            m.box((0, 3.73, 0), (.3, .06, L+1.2), U['BALKEN'], 1, skip='y')
        if d == 0:
            for s in (-1, 1):
                for z in (-2.2, 0, 2.2): m.box((s*1.2, 3.03, z), (.42, .2, .36), U['MOOS'], 1, .05, RZ(-s*33))
                m.tube([(s*2.0, 2.24, -L/2-.6), (s*2.0, 2.24, L/2+.6)], .07, 5, U['BALKEN'], vm=1) if False else 0
        t = Mesh(); t.quad((-.75, 0, .02), (.75, 0, .02), (.75, 1.6, .02), (-.75, 1.6, .02), U['TUER'])
        if d < 2: [t.box((s*.82, .8, .05), (.14, 1.6, .14), U['BALKEN'], 2, skip='zyY') for s in (-1, 1)]; t.box((0, 1.68, .05), (1.78, .16, .16), U['BALKEN'], 1.8, skip='z')
        setz(m, t, (0, L/2), 0, .56)
        h = Mesh(); h.quad((-.5, 0, .02), (.5, 0, .02), (.5, .75, .02), (-.5, .75, .02), U['HEU'])
        if d == 0: h.box((0, .16, .1), (.9, .32, .3), U['HEU'], 1, .1, skip='z'); [h.box((s*.54, .37, .05), (.1, .84, .12), U['BALKEN'], 1, skip='z') for s in (-1, 1)]; h.box((0, .8, .05), (1.2, .1, .14), U['BALKEN'], 1.2, skip='z')
        setz(m, h, (0, L/2), 0, 2.45)
        if d == 0:  # Leiter und Heugabel
            for x in (1.25, 1.62): m.tube([(x, 0, L/2+.62), (x, 2.5, L/2+.08)], .03, 4, U['HELL'], vm=1)
            for i in range(7): f = (i+.7)/8; m.tube([(1.25, 2.5*f, L/2+.62-.54*f), (1.62, 2.5*f, L/2+.62-.54*f)], .02, 4, U['HELL'], vm=1)
        return m
    for n, f in (('hut', huette), ('barn', stadel)): emit('ST-043', n, 1, f, M, (2500, 700, 120))
# ---------------------------------------------------------------- Kapelle
def st050():
    B = 'stelvio/ST-050/st-050_chapel_v1'; A = Atlas(B, 1024, emis=True)
    p = putz(512, 512, 'dcd8cc', 'f3f0e6', 'a9a08a', 2, .45); f = _n(512, 512, 22, 4); k = ss(.55, .85, f+.5*_n(512, 512, 5, 5)); q = mauer(512, 512, 9, ('8a857b', 'a7a196', 'c0bab0'), 7); C = lerp(p[0], q[0], (k*.8)[..., None]); A.put('PUTZ', 0, 0, 512, 512, (C, p[1]-1.5*k, .92))
    A.put('STEIN', 512, 0, 512, 256, mauer(256, 512, 5, ('77726a', '958f85', 'b2ada2', 'c6c1b6'), 8, '716c62', moos=.25)); A.put('DACH', 512, 256, 512, 256, schindeln(256, 512, 7, 12, ('474b50', '656a70', '868b90'), 9))
    A.put('QUADER', 0, 512, 256, 128, stein(128, 256, ('b0a99b', 'cbc5b8', 'e0dbd0'), 10)); y, x = np.mgrid[0:256, 0:128]; X, Y = x/64-1, y/256
    raut = np.minimum(np.abs(((x+y*.5)/22) % 1-.5), np.abs(((x-y*.5)/22) % 1-.5)); g = hashn(4, np.floor((x+y*.5)/22), np.floor((x-y*.5)/22)); c = ramp(g, '3c5a78', '5a7e8c', 'b8904c', '8a4038', '4a6a50'); blei = raut > .43; c = np.where(blei[..., None], col('24262a'), c*.75); e = np.where(blei[..., None], 0, ramp(g, '3a4a5a', '6a6a50', 'ffb050', 'b04a30', '6a7a40'))*.5; A.put('GLAS', 256, 512, 128, 256, (c, 0*g, .3), emis=e, pad=2)
    t = holz(256, 128, ('3e2718', '5f3d25', '7e5636'), 6, 'v', 12, .72); T = t[0].copy(); T[(np.abs(y-70) < 6) | (np.abs(y-215) < 6)] = col('26282a'); T[np.abs(x-64) < 2] *= .4; T[np.hypot(x-74, y-140) < 5] = col('b0905a'); A.put('TUER', 384, 512, 128, 256, (T, t[1], .72))
    A.put('HOLZ', 512, 512, 128, 128, holz(128, 128, ('3a281c', '573d2a', '77573c'), 3, 'v', 13, .8)); A.put('BRONZE', 640, 512, 128, 128, lack(128, 128, '8a6430', 'b08848', '5a7a66', 14, .45)); A.put('EISEN', 768, 512, 128, 128, lack(128, 128, '2a2c2e', '3e4042', None, 15)); A.put('DUNKEL', 896, 512, 128, 128, einfach(128, 128, '22242a', .95)); A.put('GOLD', 512, 640, 128, 128, lack(128, 128, 'b8923c', 'dcb860', None, 16, .4)); A.save()
    U = felder(B); M = {0: mat('st050_chapel', B, e=True)}; P_, S_ = U['PUTZ'], U['QUADER']
    def f(d):
        m = Mesh(); W, L = 4.6, 6.4; haus(m, W+.3, L+.3, -1, .7, U['STEIN'], 4, 2)
        if d < 2:
            for q, r in ((0, L), (90, W), (180, L), (270, W)): a = (W if q % 180 == 0 else L); s = Mesh(); s.quad((-a/2-.15, .7, r/2+.15), (a/2+.15, .7, r/2+.15), (a/2, .8, r/2), (-a/2, .8, r/2), S_); m.join(s, RY(q))
        haus(m, W, L, .7, 3.5, P_, 4, 4, 5.25); dach(m, W, L, 3.5, 5.3, .35, .3, U['DACH'], 3, U['HOLZ'], U['HOLZ'], .13, d=d)
        if d == 0: m.tube([(0, 5.46, -L/2-.3), (0, 5.46, L/2+.3)], .1, 5, U['DACH'], vm=1, caps=(1, 1))
        # Turm vorne links, offene Glockenstube
        tw, tx, tz = 1.6, -W/2-.35, L/2-.55; T = Mesh(); haus(T, tw+.2, tw+.2, -1, .9, U['STEIN'], 4, 2); haus(T, tw, tw, .9, 5.0, P_, 4, 4.1); top = 6.55; T.quad((-.9, .9, .9), (.9, .9, .9), (.9, .9, -.9), (-.9, .9, -.9), S_) if d < 2 else 0
        if d < 2:
            for y, e in ((5.0, .12), (6.5, .14)): T.box((0, y, 0), (tw+2*e, .14, tw+2*e), S_, 2, .03 if d == 0 else 0)
            n = (8, 3)[d]; a = np.linspace(np.pi, 0, n+1); bw, k = .42, 5.75; arc = [(bw*np.cos(q), k+bw*np.sin(q)) for q in a]; w2 = tw/2
            poly = [(-w2, 5.07), (-bw, 5.07), *arc, (bw, 5.07), (w2, 5.07), (w2, 6.43), (-w2, 6.43)]
            for q in range(4): s = Mesh(); s.prism([(np.clip(x, -w2+.2, w2-.2), y) for x, y in poly] if d == 0 and q % 2 else poly, w2-.2, w2, P_, 4, caps='Z' if d else 'zZ', sides=d == 0); m2 = T.join(s, RY(90*q))
            T.quad((-w2, 5.075, w2), (w2, 5.075, w2), (w2, 5.075, -w2), (-w2, 5.075, -w2), U['DUNKEL'])
            T.lathe([(.27, 5.42), (.22, 5.5), (.17, 5.75), (.12, 5.9), (0, 5.94)] if d == 0 else [(.26, 5.45), (0, 5.95)], (12, 5)[d], U['BRONZE'], double=0) if False else T.lathe([(.27, 5.42), (.22, 5.5), (.17, 5.75), (.12, 5.9), (0, 5.94)] if d == 0 else [(.26, 5.45), (0, 5.95)], (12, 5)[d], U['BRONZE'])
            if d == 0: T.box((0, 5.99, 0), (1.3, .1, .1), U['HOLZ'], 1.3); T.lathe([(0, 5.33), (.05, 5.38), (0, 5.46)], 5, U['EISEN']); T.lathe([(0, 5.6), (.24, 5.44)], 10, U['DUNKEL'])
        else: haus(T, tw, tw, 5, 6.5, P_, 4, 4)
        r2 = np.sqrt(2); D = U['DACH']; ue = tw/2+.24; ys = [(ue, 6.5), (ue*.62, 6.85), (0, 7.75)] if d < 2 else [(ue, 6.5), (0, 7.7)]
        for q in range(4):
            s = Mesh()
            for (a0, y0), (a1, y1) in zip(ys[:-1], ys[1:]): s.add([(-a0, y0, a0), (a0, y0, a0), (a1, y1, a1), (-a1, y1, a1)], [[0, 1, 2], [0, 2, 3]] if a1 else [[0, 1, 2]], [(D[0]+(D[2]-D[0])*(.5+.5*a/ue*.6), D[3]-(D[3]-D[1])*(y-6.5)/1.25) for a, y in ((-a0, y0), (a0, y0), (a1, y1), (-a1, y1))])
            if d < 2: s.quad((ue, 6.5, ue), (-ue, 6.5, ue), (-.6, 6.5, .6), (.6, 6.5, .6), U['HOLZ'])
            T.join(s, RY(90*q))
        if d < 2: T.lathe([(0, 7.68), (.07, 7.75), (0, 7.83)] if d == 0 else [(.05, 7.7), (0, 7.8)], (6, 3)[d], U['GOLD']); T.box((0, 8.0, 0), (.035, .42, .035), U['EISEN'], 1, skip='y'); T.box((0, 8.06, 0), (.24, .035, .035), U['EISEN'], 1)
        if d < 2: [T.join(bogen(.22, .5, d, U['DUNKEL'], S_, .07, .05), RY(90*q), RY(90*q)@V(0, y, tw/2)) for q in (0, 3, 2) for y in (2.0, 3.6)]
        m.join(T, None, (tx, 0, tz))
        Z = (0, L/2); setz(m, bogen(1.05, 1.5, d, U['TUER'], S_, .2, .12), Z, .15, .55, .16 if d < 2 else .01)
        n = (14, 8, 5)[d]; a = np.linspace(0, 2*np.pi, n+1)[:-1]; r = Mesh(); r.add(np.r_[np.c_[.42*np.cos(a), .42*np.sin(a), 0*a+.02], [(0, 0, .02)]], [[n, i, (i+1) % n] for i in range(n)], [(lerp(U['GLAS'][0], U['GLAS'][2], .5+.5*np.cos(q)), lerp(U['GLAS'][1], U['GLAS'][3], .3-.25*np.sin(q))) for q in a]+[(lerp(U['GLAS'][0], U['GLAS'][2], .5), lerp(U['GLAS'][1], U['GLAS'][3], .3))])
        d == 0 and torus(r, (0, 0, .03), .47, .065, n, 5, S_, ax='z', vm=.6); setz(m, r, Z, .15, 3.7)
        for w_ in ((90, W/2), (270, W/2)):
            for x in ((-1.5, .6, 2.1) if w_[0] == 90 else (-2.1, -.3)): setz(m, bogen(.5, 1.05, d, U['GLAS'], S_, .13, .08), w_, x, 1.55)
            if d < 2: [setz(m, Mesh().prism([(-.22, -1.0), (.22, -1.0), (.22, 2.2), (-.22, 2.2)], 0, .28, P_, 4, caps='Z').quad((-.22, 2.2, .28), (.22, 2.2, .28), (.22, 2.65, 0), (-.22, 2.65, 0), S_), w_, x, 0, 0) for x in ((-.45, 1.35) if w_[0] == 90 else (-1.2, 1.0))]
        if d < 2: [m.box((.15, .47-.18*i-.2*(i == 2), L/2+.36+.34*i), (2.0-.0*i, .18+.4*(i == 2), .4), S_, 2, skip='yz') for i in range(3 if d == 0 else 1)]
        if d < 2: [setz(m, Mesh().box((x, 1.4+.72, .03), (.32, 2.8, .1), S_, 2.8, skip='zyY'), w_, 0, 0) for w_, x in ((Z, W/2-.13), ((90, W/2), -L/2+.13), ((90, W/2), L/2-.13), ((180, L/2), -W/2+.13), ((180, L/2), W/2-.13), ((270, W/2), -L/2+.13))]
        # Apsis
        n = (10, 5, 3)[d]; a = np.linspace(90, 270, n+1); R = 1.5; m.lathe([(R, -1), (R, 2.7)], n, P_, (0, 0, -L/2), um=1, vm=4, a0=90, a1=270); m.lathe([(R+.2, 2.65), (.0, 3.65)], n, U['DACH'], (0, 0, -L/2), um=1, a0=90, a1=270)
        m.map(lambda P: P+V(.35, 0, 0)); return m
    emit('ST-050', 'chapel', 1, f, M, (3000, 800, 120))
# ---------------------------------------------------------------- Leuchtturm
def ha062():
    B = 'hafenstadt/HA-062/ha-062_lighthouse_v1'; A = Atlas(B, 512, 1024, emis=True)
    A.put('TURM', 0, 0, 512, 384, putz(384, 512, 'e6e2d6', 'f7f4ea', 'b8a47e', 2, .8), pad=2); A.put('STEIN', 0, 384, 512, 256, mauer(256, 512, 4, ('9c8b6c', 'b9a783', 'd0bf9c', 'e0d2b4'), 3, '85775c')); A.put('SIMS', 0, 640, 256, 128, stein(128, 256, ('c2b390', 'd8cbac', 'e8dec6'), 4)); A.put('KUPPEL', 256, 640, 256, 128, lack(128, 256, 'a8402e', 'c25a40', '7a4a3a', 5, .55, .75))
    t = holz(192, 128, ('1f4a56', '2f6672', '427e88'), 5, 'v', 6, .65); T = t[0].copy(); yy, xx = np.mgrid[0:192, 0:128]; T[np.hypot(xx-100, yy-100) < 6] = col('c8a45a'); A.put('TUER', 0, 768, 128, 192, (T, t[1], .65)); A.put('EISEN', 128, 768, 128, 128, lack(128, 128, '2a2c2e', '3e4042', '6a4a38', 7)); g = np.ones((128, 128, 3))*col('fff0c0'); A.put('LAMPE', 256, 768, 128, 128, (g, g[..., 0]*0, .3), emis=g*col('ffd890')); s = np.linspace(0, 1, 128)[:, None]*np.ones((1, 128)); A.put('FENSTER', 384, 768, 128, 128, (ramp(s, '2a3c46', '4e6a74', '7e9aa0'), s*0, .2), pad=2); A.save()
    U = felder(B); M = {0: mat('ha062_lighthouse', B, e=True), 1: material('ha062_glass', color=(.55, .72, .76, .38), rough=.08, alpha='BLEND', double=True)}
    def f(d):
        m = Mesh(); n = (20, 12, 5)[d]; S = U['STEIN']; k = (4, 4, 1)[d]
        for i in range(k): m.lathe([(2.15, 0), (2.05, 1.5)], n//k, S, um=1, vm=None, a0=360*i/k, a1=360*(i+1)/k)
        m.lathe([(2.05, 1.5), (2.17, 1.52), (2.17, 1.7), (1.42, 1.78)] if d == 0 else [(2.05, 1.5), (1.4, 1.75)], n, U['SIMS'], um=1)
        r = lambda y: 1.36-.42*((y-1.7)/7.6)**.8; Y = (np.linspace(1.7, 9.3, 4), [1.7, 5.5, 9.3], [1.7, 9.3])[d]
        kk = (2, 2, 1)[d]
        for i in range(kk): m.lathe([(r(y), y) for y in Y], n//kk, U['TURM'], a0=360*i/kk, a1=360*(i+1)/kk)
        m.lathe([(.94, 9.2), (1.02, 9.3), (1.06, 9.42), (1.42, 9.62), (1.46, 9.66), (1.46, 9.8), (.8, 9.82)] if d == 0 else ([(.94, 9.2), (1.45, 9.65), (1.45, 9.8), (.8, 9.82)] if d == 1 else [(.95, 9.3), (1.45, 9.75), (.7, 9.82)]), n, U['SIMS'])
        if d == 0:
            for y in (4.2, 6.8): m.lathe([(r(y-.07)+.005, y-.07), (r(y)+.06, y-.05), (r(y)+.06, y+.05), (r(y+.07)+.005, y+.07)], n, U['SIMS'])
        if d < 2:
            for q in np.arange(0, 360, (36, 60)[d]): a = np.radians(q); m.tube([(1.36*np.sin(a), 9.8, 1.36*np.cos(a)), (1.36*np.sin(a), 10.6, 1.36*np.cos(a))], .02 if d == 0 else .035, 3, U['EISEN'], vm=1)
            for y in ((10.6, 10.2) if d == 0 else (10.6,)): torus(m, (0, y, 0), 1.36, .025 if d == 0 else .035, (14, 8)[d], 3, U['EISEN'], vm=1)
        ln = (10, 6, 4)[d]; m.lathe([(.72, 9.8), (.72, 10.16), (0, 10.17)] if d < 2 else [(.72, 9.8), (.72, 10.15)], ln, U['SIMS'], um=.5); m.lathe([(.70, 10.15), (.70, 11.15)], ln, (0, 0, 1, 1), mat=1, flat=True)
        if d < 2: [m.box((.71*np.sin(a), 10.65, .71*np.cos(a)), (.045, 1.0, .045), U['EISEN'], 1, 0, RY(np.degrees(a)), skip='yYz') for a in np.arange(ln)/ln*2*np.pi]; d == 0 and torus(m, (0, 10.65, 0), .71, .018, ln, 3, U['EISEN'])
        m.lathe([(0, 10.15), (.16, 10.3), (.24, 10.6), (.16, 10.9), (0, 11.05)] if d == 0 else [(0, 10.2), (.22, 10.6), (0, 11)], (6, 5, 3)[d], U['LAMPE'])
        m.lathe([(.7, 11.12), (.86, 11.12), (.86, 11.22), (.74, 11.32), (.5, 11.58), (.2, 11.73), (0, 11.76)] if d == 0 else ([(.85, 11.12), (.7, 11.35), (0, 11.75)] if d == 1 else [(.85, 11.12), (0, 11.8)]), (14, 8, 5)[d], U['KUPPEL'])
        if d == 0: m.lathe([(0, 11.72), (.09, 11.8), (0, 11.9)], 6, U['EISEN']); m.tube([(0, 11.85, 0), (0, 12.05, 0)], .015, 3, U['EISEN'])
        a = np.arctan(.42/7.6)*0
        if d < 2:
            def an(t, y, q, e=0): R = RY(q)@RX(-3); m.join(t, R, RY(q)@V(0, y, (r(y) if y > 1.7 else 2.1)+e))
            an(bogen(.85, 1.35, d, U['TUER'], U['SIMS'], .16, .16), 1.76, 0, -.05)
            for y, q in ((4.9, 0), (7.4, 0), (3.4, 120), (6.0, 120), (3.4, 240), (6.0, 240)): an(bogen(.34, .55, d, U['FENSTER'], U['SIMS'], .1, .1), y, q, -.02)
            [m.box((0, 1.7-(i+.5)*.284, 2.12+i*.29), (1.5, .284 if d else .284, .62 if i < 5 else .4), S, 3, skip='yz') for i in range(6)] if d == 0 else m.add([(-.75, 0, 3.9), (.75, 0, 3.9), (.75, 1.7, 2.0), (-.75, 1.7, 2.0), (-.75, 0, 1.9), (.75, 0, 1.9)], [[0, 1, 2], [0, 2, 3], [1, 5, 2], [4, 0, 3]], [(S[0], S[3]), (S[2], S[3]), (S[2], S[1]), (S[0], S[1]), (S[2], S[3]), (S[0], S[3])])
            if d == 0: [m.box((s*.82, .85-(i+.5)*.284+.85-.55, 2.12+i*.29), (.16, .55, .31), U['SIMS'], 1, skip='yz') for s in (-1, 1) for i in range(6)]
        return m
    emit('HA-062', 'lighthouse', 1, f, M, (2000, 500, 80))
# ---------------------------------------------------------------- Marktstand
def ha053():
    B = 'hafenstadt/HA-053/ha-053_market_stall_v1'; A = Atlas(B, 1024, alpha=True)
    st = lambda a, b, s: stoff(256, 256, a, b, 4, s); y, x = np.mgrid[0:256, 0:256]
    vol = np.abs(((x/256*8) % 1)-.5)*2; al = np.where(y > 256-44*(1-np.sqrt(np.clip(vol, 0, 1)**2*.9)), 0, 1.)
    A.put('TUCHR', 0, 0, 256, 256, st('f0e6cc', 'c8482e', 1)); A.put('TUCHG', 256, 0, 256, 256, st('f0e6cc', '3e7a5a', 2))
    for i, (c, s) in enumerate((('c8482e', 3), ('3e7a5a', 4))):
        T = st('f0e6cc', c, s); A.put(('VOLR', 'VOLG')[i], 512+256*i, 0, 256, 128, (T[0][:128], T[1][:128], .92), a=(np.mgrid[0:128, 0:256][0] < 92+30*np.sqrt(np.clip(1-(2*((x[:128]/256*8) % 1)-1)**2, 0, 1)))*1.)
    A.put('HOLZ', 512, 128, 256, 128, holz(128, 256, ('7a5230', 'a07044', 'c09262'), 3, 'h', 5, .75)); A.put('KISTE', 768, 128, 128, 128, holz(128, 128, ('9a7a50', 'bc9a6a', 'd8bc8c'), 1, 'h', 6, .8)); A.put('BALKEN', 896, 128, 128, 128, holz(128, 128, ('5a3c24', '7a5434', '98704a'), 1, 'v', 7, .75))
    def obst(cs, n, s, blatt=0):
        rg = np.random.default_rng(s); h = 128; yy, xx = np.mgrid[0:h, 0:h]; C = np.ones((h, h, 3))*col('3a2a1c'); Z = np.zeros((h, h)); r = h/n*.62
        P = [((i+.5*(j % 2)+rg.uniform(-.12, .12))*h/n, (j+rg.uniform(-.12, .12))*h/n*.9, rg.uniform(0, .5)) for j in range(int(n*1.15)+2) for i in range(-1, n+1)]; rg.shuffle(P)
        for px, py, z in P:
            q = ((xx-px)**2+(yy-py)**2)/r**2; H = np.where(q < 1, np.sqrt(np.clip(1-q, 0, 1))+z, -1); b = H > Z; c = col(cs[rg.integers(len(cs))])*rg.uniform(.88, 1.08); sh = .55+.5*np.sqrt(np.clip(1-q, 0, 1)); hl = np.exp(-((xx-px+r*.3)**2+(yy-py+r*.35)**2)/(r*.22)**2)*.35
            C[b] = (np.clip(c*sh[..., None]+hl[..., None], 0, 1))[b]; Z = np.maximum(Z, H)
        if blatt:
            for i in range(blatt): px, py, a = *rg.uniform(0, h, 2), rg.uniform(0, 6.28); u = (xx-px)*np.cos(a)+(yy-py)*np.sin(a); v = -(xx-px)*np.sin(a)+(yy-py)*np.cos(a); b = (u/11)**2+(v/4.5)**2 < 1; C[b] = col('4f7a34')*(.9+.2*(v[b] > 0))[:, None]
        return C, Z*r*.6, .5
    for i, (n, *a) in enumerate((('ORANGE', ('e8862a', 'f09a34', 'dd7420'), 6, 1, 5), ('ZITRONE', ('ecc83a', 'f4d850', 'd8b82c'), 6, 2, 5), ('APFEL', ('b82a26', 'd0443a', '9e2020'), 6, 3, 2), ('GRUEN', ('8aa840', 'a2ba54', '6e9034'), 6, 4, 2), ('TRAUBE', ('4a2a4e', '6a3c62', '3c2444'), 10, 5, 4), ('TOMATE', ('d03a24', 'e2502e', 'c02c1c'), 7, 6, 3))): A.put(n, i*128, 256, 128, 128, obst(*a), nst=.8)
    y1 = _n(128, 128, 9, 31); lc = ramp(.45+.6*y1, '2e5226', '4c7a34', '78a04c'); A.put('BLATT', 768, 256, 128, 128, (lc, y1*4, .8)); A.put('METALL', 896, 256, 128, 128, lack(128, 128, '8e9a9a', 'b4bebc', None, 32, .45))
    for i, cs in enumerate((('d84a5e', 'f08a96'), ('f2c23a', 'f8de7a'), ('f4f0e6', 'e8dcc8'), ('9a68b8', 'c49ad8'))):  # Blumenbueschel als Karten
        rg = np.random.default_rng(40+i); h = 256; yy, xx = np.mgrid[0:h, 0:h]; C = np.ones((h, h, 3))*col('4a7234'); a = np.zeros((h, h)); Z = np.zeros((h, h))
        for j in range(46): tx, ty = rg.uniform(20, 236), rg.uniform(70, 190); f = np.clip((yy-ty)/(h-ty), 0, 1); px = lerp(tx, 128+(tx-128)*.25, f); b = (np.abs(xx-px) < 2.2) & (yy > ty); a[b] = 1; C[b] = col('4a6e30')*rg.uniform(.75, 1.15)
        for j in range(60): px, py, q = rg.uniform(28, 228), rg.uniform(90, 236), rg.uniform(-1.2, 1.2); u = (xx-px)*np.sin(q)-(yy-py)*np.cos(q); v = (xx-px)*np.cos(q)+(yy-py)*np.sin(q); b = (u/20)**2+(v/7)**2 < 1; a[b] = 1; C[b] = ramp(np.full(1, rg.random()), '345a28', '56823a', '7aa24e')[0]*(1-.2*(np.abs(v[b]) < 1))[:, None]
        for j in range(34):
            px, py, r = rg.uniform(24, 232), rg.uniform(22, 150), rg.uniform(13, 21); an = np.arctan2(yy-py, xx-px); rr = np.hypot(xx-px, yy-py)/r/(.82+.18*np.cos(an*6+j)); b = rr < 1; a[b] = 1; c = lerp(col(cs[0]), col(cs[1]), rg.random()); C[b] = np.clip(c*(.72+.36*rr[b])[:, None], 0, 1); b = rr < .26; C[b] = col('d8a030' if i != 1 else '7a4a20'); Z = np.where(rr < 1, 3*(1-rr), Z)
        A.put('BLUME%d' % i, 256*i, 384, 256, 256, (bleed(np.dstack([C, a]))[..., :3], Z, .8), a=a, pad=2)
    A.put('KORB', 0, 640, 128, 128, (lambda u, v: (ramp(.2+.7*np.abs(np.sin(u*25)*np.sin(v*50)), '6a4526', 'a87844', 'd0a468'), 3*np.abs(np.sin(u*25)*np.sin(v*50)), .85))(*np.meshgrid(np.linspace(0, 1, 128), np.linspace(0, 1, 128)))); A.put('TERRA', 128, 640, 128, 128, lack(128, 128, 'a8563a', 'c67650', 'dcc4a8', 33, .85, .7)); A.put('TAFEL', 256, 640, 128, 128, einfach(128, 128, '2e3a36', .8, 34, .15)); A.save()
    U = felder(B); M = {0: mat('ha053_stall', B), 1: mat('ha053_cutout', B, alpha=.5, double=True)}
    def f(d, k):
        m = Mesh(); T, Vo = (U['TUCHR'], U['VOLR']) if k == 0 else (U['TUCHG'], U['VOLG']); H, BK = U['HOLZ'], U['BALKEN']; W, D = 2.5, 1.8
        P = [(s*(W/2-.08), z) for s in (-1, 1) for z in (.62, -.82)]
        for x, z in P: m.box((x, 1.1 if z > 0 else 1.25, z), (.08, 2.2 if z > 0 else 2.5, .08), BK, 2.5, skip='yY') if d < 2 else 0
        n = (5, 2, 1)[d]; zz = np.linspace(-.95, .95, n+1); yy = 2.52-.36*(zz+.95)/1.9-.05*np.sin(np.linspace(0, np.pi, n+1)); X = np.linspace(-W/2-.1, W/2+.1, 2 if d else 5); q = np.array([[(x, y-(.0 if d else .03*np.cos(x/W*2*np.pi*2)*0), z) for x in X] for y, z in zip(yy, zz)]); uv = np.array([[(lerp(T[0], T[2], i/(len(X)-1)), lerp(T[1], T[3], j/n)) for i in range(len(X))] for j in range(n+1)])
        m.grid(q, uv, flip=True); m.grid(q-V(0, .012, 0), uv, flip=False, C=(.72, .70, .68)) if d < 2 else 0
        if d < 2:
            z, y = zz[-1], yy[-1]; m.quad((-W/2-.1, y-.26, z+.02), (W/2+.1, y-.26, z+.02), (W/2+.1, y, z), (-W/2-.1, y, z), Vo, mat=1)
            if d == 0: m.quad((W/2+.1, yy[0]-.26, zz[0]-.02), (-W/2-.1, yy[0]-.26, zz[0]-.02), (-W/2-.1, yy[0], zz[0]), (W/2+.1, yy[0], zz[0]), Vo, mat=1); [m.add([(s*(W/2+.1), yy[0]-.26, zz[0]), (s*(W/2+.1), yy[-1]-.26, zz[-1]), (s*(W/2+.1), yy[-1], zz[-1]), (s*(W/2+.1), yy[0], zz[0])], [[0, 1, 2], [0, 2, 3]] if s < 0 else [[0, 2, 1], [0, 3, 2]], [(Vo[0], Vo[3]), (Vo[0]+(Vo[2]-Vo[0])*.75, Vo[3]), (Vo[0]+(Vo[2]-Vo[0])*.75, Vo[1]), (Vo[0], Vo[1])], mat=1) for s in (-1, 1)]; [m.box((0, a, b), (W, .06, .05), BK, 2.5) for a, b in ((2.16, .62), (2.46, -.82))]
        # Tresen: hinten hoch, vorne niedrig
        if d == 0:
            [m.box((0, .15+i*.19, .74), (W-.1, .17, .03), H, 1.25*2, .0) for i in range(3)]; [m.box((s*(W/2-.05), .15+i*.19, .1), (.03, .17, 1.3), H, 2.5, skip='') for i in range(3) for s in (-1, 1)]; m.box((0, .70, .15), (W, .05, 1.3), H, 2.5); m.box((0, .92, -.42), (W-.1, .04, .5), H, 2.5); m.box((0, .81, -.18), (W-.1, .2, .02), H, 2.5, skip='z')
        else: m.box((0, .36, .1), (W-.05, .72, 1.3), H, 2.5, skip='y' if d == 1 else 'yzxX')
        def kiste(x, y, z, tx, w=.54, l=.40, t=20, h=.14):
            K = Mesh(); r = U['KISTE']
            if d == 0: [K.box((0, h/2, s*l/2), (w, h, .015), r, .6, skip='y') for s in (-1, 1)]; [K.box((s*w/2, h/2, 0), (.015, h, l), r, .6, skip='y') for s in (-1, 1)]
            else: K.box((0, h/2, 0), (w, h, l), r, .6, skip='yYz' if d == 1 else 'yYzxX')
            g = 3 if d == 0 else 1; a = np.linspace(-1, 1, g+1); P = np.array([[(x_*w*.485, h-.02+.05*(1-x_**2)*(1-z_**2) if d == 0 else h, z_*l*.48) for x_ in a] for z_ in a]); q = U[tx]; K.grid(P, [[(lerp(q[0], q[2], i/g), lerp(q[1], q[3], j/g*.8)) for i in range(g+1)] for j in range(g+1)], flip=True)
            m.join(K, RX(t), (x, y, z))
        def eimer(x, y, z, c, s=1., topf='METALL'):
            m.lathe([(.10*s, y), (.14*s, y+.26*s)] if d else [(.095*s, y), (.135*s, y+.24*s), (.15*s, y+.25*s), (.145*s, y+.27*s)], (8, 4, 3)[d], U[topf], (x, 0, z))
            for q in range((3, 2, 1)[d]):
                R = RY(q*60+x*70); w = .25*s; r = U['BLUME%d' % c]; K = Mesh(); K.quad((-w, .2*s, 0), (w, .2*s, 0), (w*1.05, .66*s, .0), (-w*1.05, .66*s, .0), r, mat=1, N=np.tile([0, .8, .6], (4, 1))); m.join(K, R, (x, y, z))
        if k == 0:
            F = ['ORANGE', 'ZITRONE', 'APFEL', 'TOMATE', 'GRUEN', 'TRAUBE', 'ORANGE', 'ZITRONE']
            if d < 2:
                for i in range(4): kiste(-.9+.6*i, .76, .50, F[i]); kiste(-.9+.6*i, .95, -.02 if False else .04, F[(i+4) % 8]) if d == 0 or i % 2 == 0 else 0; 
                [kiste(-.9+.6*i, .97, -.42, F[(i*3+1) % 8], t=14) for i in range(4 if d == 0 else 2)]
            else: q = U['ORANGE']; [m.quad((x, .73, .7), (x+.6, .73, .7), (x+.6, 1.05, -.5), (x, 1.05, -.5), U[F[i]]) for i, x in enumerate((-1.2, -.6, 0, .6))]
            if d == 0:
                kiste(-.95, .02, 1.0, 'TOMATE', t=0, h=.24); kiste(.80, .02, 1.02, 'GRUEN', t=0, h=.24); r = np.random.default_rng(3)
                for i in range(16): c = ('ORANGE', 'ZITRONE', 'APFEL', 'TOMATE')[i % 4]; q = U[c]; q = (q[0]+.045, q[1]+.045, q[0]+.075, q[1]+.075); m.lathe([(0, -.04), (.036, -.012), (.034, .022), (0, .04)], 5, q, (-.9+.6*(i % 4)+r.uniform(-.18, .18), .925+r.uniform(-.01, .02), .5+r.uniform(-.12, .10)))
                m.lathe([(.14, .72), (.2, .9)], 8, U['KORB'], (0, 1.0-.93, .0)) if False else 0
        else:
            if d < 2:
                for i in range(6): eimer(-1.0+.4*i, .725, .5, i % 4, .8, ('METALL', 'TERRA')[i % 2]) if d == 0 or i % 2 == 0 else 0
                for i in range(5): eimer(-.92+.46*i, .94, -.40, (i*3+1) % 4, .95, 'TERRA' if i % 2 else 'METALL') if d == 0 or i % 2 == 0 else 0
                for i, x in enumerate((-1.0, -.55, .62, 1.05)): eimer(x, 0, 1.02+.05*(i % 2), (i+2) % 4, 1.25, 'METALL' if i % 2 else 'TERRA') if d == 0 or i % 3 == 0 else 0
            else: [eimer(-.9+.6*i, .72, .3, i, 1.2) for i in range(4)]
        if d == 0: m.box((W/2-.02, 1.35, .67), (.02, .4, .3), U['TAFEL'], .4); m.box((W/2-.03, 1.35, .67), (.02, .46, .36), BK, 1)
        return m
    for k, nm in enumerate(('fruit', 'flowers')): emit('HA-053', nm, 1, lambda d: f(d, k), M, (1500, 400, 60))
# ---------------------------------------------------------------- Brunnen
def ha054():
    B = 'hafenstadt/HA-054/ha-054_fountain_v1'; A = Atlas(B, 1024); cs = ('b09c78', 'ccb994', 'e2d3b4')
    C, H, R = stein(256, 1024, cs, 1); y, x = np.mgrid[0:256, 0:1024]; fu = np.minimum((x/128) % 1, 1-(x/128) % 1)*128; r = ss(0, 5, fu); C = C*(.55+.45*r)[..., None]*(1-.25*ss(.6, 1, y/256+.1*_n(256, 1024, 3, 2, 12)))[..., None]; A.put('WAND', 0, 0, 1024, 256, (C, H+4*r, R), pad=0)
    C, H, R = stein(128, 1024, ('c0ad88', 'd8c8a6', 'eadfc6'), 3); x = np.arange(1024); r = ss(0, 4, np.minimum((x/64) % 1, 1-(x/64) % 1)*64)[None]; A.put('RAND', 0, 256, 1024, 128, (C*(.6+.4*r)[..., None], H+3*r, .8), pad=0)
    f = _n(256, 512, 6, 5); C, H, R = stein(256, 512, ('6f7a6c', '8e9a88', 'aeb29c'), 6, flecken='5f7a52'); A.put('INNEN', 0, 384, 512, 256, (C, H, .55)); A.put('SAEULE', 512, 384, 512, 256, stein(256, 512, cs, 7, .85, 'a89a72')); y, x = np.mgrid[0:512, 0:512]/256-1; r = np.hypot(x, y); a = np.arctan2(y, x)/np.pi*12; ri = np.floor(r*4); q = np.minimum(np.abs((r*4) % 1-.5), np.abs((a*(1 if True else 1)+.5*ri) % 1-.5)*r*np.pi/6*2); C, H, R = stein(512, 512, cs, 8); e = np.minimum(np.minimum((r*4) % 1, 1-(r*4) % 1)/4, np.minimum((a+.5*ri) % 1, 1-(a+.5*ri) % 1)*np.pi*r/12); k = ss(.004, .02, e); A.put('BODEN', 0, 512+128, 384, 384, tuple(z[64:448, 64:448] if np.ndim(z) else z for z in (C*(.55+.45*k)[..., None]*(.85+.2*hashn(3, ri, np.floor(a+.5*ri)))[..., None], H+3*k, .85))); A.put('BRONZE', 384, 640, 128, 128, lack(128, 128, '6a5a38', '8c7a4c', '5a8a78', 9, .5)); A.save()
    U = felder(B); M = {0: mat('ha054_fountain', B)}
    def ring(m, prof, n, r, k=1, **q): [m.lathe(prof, n//k, r, a0=360*i/k, a1=360*(i+1)/k, **q) for i in range(k)]
    def f(d):
        m = Mesh(); n = (32, 20, 8)[d]; W_, R_, I_ = U['WAND'], U['RAND'], U['INNEN']
        if d == 0:
            ring(m, [(2.0, 0), (2.0, .16), (1.72, .17)], n, R_); ring(m, [(1.72, .17), (1.70, .24), (1.62, .30), (1.60, .62)], n, W_); ring(m, [(1.60, .62), (1.70, .66), (1.74, .72), (1.72, .80), (1.66, .82), (1.44, .82), (1.40, .78)], n, R_); ring(m, [(1.40, .78), (1.38, .22)], n, I_, 2); ring(m, [(1.38, .22), (.0, .20)], n//2, I_)
        elif d == 1: ring(m, [(2, 0), (2, .16), (1.68, .17)], n, R_); ring(m, [(1.68, .17), (1.62, .66)], n, W_); ring(m, [(1.62, .66), (1.73, .76), (1.42, .82)], n, R_); ring(m, [(1.42, .82), (1.38, .22), (0, .2)], n, I_)
        else: ring(m, [(2, 0), (1.7, .17)], n, R_); ring(m, [(1.7, .17), (1.68, .8)], n, W_); ring(m, [(1.68, .8), (0, .35)], n, I_)
        S = U['SAEULE']; c = (16, 8, 4)[d]
        if d == 0:
            ring(m, [(.42, .2), (.42, .46), (.36, .50), (.27, .56), (.22, .72), (.20, 1.0), (.25, 1.14), (.30, 1.20), (.26, 1.24)], c, S); ring(m, [(.2, 1.2), (.52, 1.34), (.80, 1.52), (.86, 1.60)], 22, S); ring(m, [(.86, 1.60), (.87, 1.66), (.80, 1.67)], 22, R_); ring(m, [(.80, 1.67), (.55, 1.52), (.16, 1.48)], 22, I_)
            ring(m, [(.16, 1.48), (.14, 1.62), (.10, 1.80), (.12, 1.94), (.17, 1.98), (.17, 2.02), (.10, 2.06), (.09, 2.12), (.16, 2.22), (.17, 2.32), (.10, 2.42), (.03, 2.48), (0, 2.5)], 11, S)
            for i in range(8):  # Rippen unter der Schale, Speier
                a = np.radians(i*45); s, k_ = np.sin(a), np.cos(a)
                if i % 2 == 0: m.tube([(.22*s, 1.05, .22*k_), (.34*s, 1.08, .34*k_), (.42*s, 1.04, .42*k_)], [.045, .035, .03], 6, U['BRONZE'], vm=None, caps=(0, 1)); m.tube([(.84*s, 1.64, .84*k_), (.93*s, 1.64, .93*k_), (.96*s, 1.60, .96*k_)], [.035, .03, .028], 5, U['BRONZE'], vm=None, caps=(0, 1))
            for i in range(8): a = np.radians(i*45+22.5); m.box((1.655*np.sin(a), .43, 1.655*np.cos(a)), (.20, .40, .12), S, .6, .02, RY(i*45+22.5), skip='yz')
        elif d == 1: ring(m, [(.42, .2), (.36, .5), (.21, .8), (.3, 1.2)], c, S); ring(m, [(.25, 1.22), (.86, 1.62), (.8, 1.67)], 10, S); ring(m, [(.8, 1.67), (.14, 1.5)], 10, I_); ring(m, [(.14, 1.5), (.1, 1.9), (.17, 2.0), (.09, 2.1), (.17, 2.3), (0, 2.5)], 6, S)
        else: ring(m, [(.36, .2), (.25, 1.2)], 4, S); ring(m, [(.3, 1.2), (.85, 1.65), (.14, 1.6)], 5, S)
        if d == 2: ring(m, [(.13, 1.6), (0, 2.5)], 3, S)
        return m
    emit('HA-054', 'fountain', 1, f, M, (2000, 500, 80))
# ---------------------------------------------------------------- Fassadendetails, Gaube, Dachterrasse
def ha051():
    M = {0: FAC, 1: FACA}
    def rohr(d):
        m = W(); r = IRON; n = 6 if d == 0 else 3
        if d == 0: m.tube([(0, 3.2, .16), (0, 3.08, .10), (0, 2.95, .07), (0, .22, .07), (0, .10, .11), (0, .05, .17)], .045, n, r, vm=1.2, caps=(1, 1)); [m.box((0, y, .06), (.13, .035, .12), r, 1, skip='z') for y in (.5, 1.6, 2.7)]; m.box((0, 3.2, .16), (.2, .1, .16), r, 1)
        else: m.tube([(0, 3.2, .1), (0, .05, .1)], .05, 3, r, vm=1.2)
        return m
    def sims(d):
        m = W(); P = [(0, 0), (.05, 0), (.05, .06), (.09, .10), (.14, .13), (.14, .20), (.10, .20), (0, .23)] if d == 0 else [(0, 0), (.14, .14), (.14, .2), (0, .23)]; n = 1; x = 1.0; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L /= L[-1]
        g = np.array([[(X, y, z) for X in np.linspace(-x, x, 3 if d == 0 else 2)] for z, y in P]); m.grid(g, [[(lerp(STONE[0], STONE[2], i), lerp(STONE[3], STONE[1], l)) for i in np.linspace(0, 1, g.shape[1])] for l in L], crease=20)
        if d == 0: [m.box((-.9+i*.3, .075, .085), (.10, .09, .07), STONE, 1.2, skip='zY') for i in range(7)]
        return m
    def ecke(d):
        m = W(); n = 8 if d == 0 else 1; h = 3.2/n
        for i in range(n): a, b = ((.42, .28) if i % 2 else (.28, .42)) if d == 0 else (.35, .35); y = (i+.5)*h; m.box((-a/2+.04, y, .02), (a, h-.03 if d == 0 else h, .04), STONE, 1.2, skip='zx'); m.box((.02, y, -b/2), (.04, h-.03 if d == 0 else h, b), STONE, 1.2, skip='xzZ')
        return m
    def gitter(d):
        m = W(); m.b(-.15, 0, 0, .15, .3, .02, IRON, 1, skip='z'); 
        if d == 0: m.fr(-.125, .025, .125, .275, .0205, tuple(GLASS[i]+(0, .19, 0, 0)[i] for i in range(4)), C=(.4, .4, .4)); [m.box((0, .05+i*.04, .03), (.25, .028, .006), IRON, 1, R=RX(35)) for i in range(6)]
        return m
    def schild(d):
        m = W(); m.b(-.15, 0, 0, .15, .2, .015, BLUES if False else IVORY, 1, skip='z') if d else m.box((0, .1, .009), (.3, .2, .018), SHB, .4, .006, skip='z')
        if d == 0: m.box((0, .1, .012), (.26, .16, .02), IVORY, 1, .004, skip='z'); [m.box((s*.115, .1, .025), (.012, .012, .008), BRASS, 1, skip='z') for s in (-1, 1)]
        return m
    def leine(d):
        m = W(); w = 1.6; cl = [(CREAM, .42, .55, (1, 1, 1)), (BLUES, .34, .42, (1, 1, 1)), (IVORY, .5, .62, (.95, .97, 1)), (REDS, .30, .40, (1, 1, 1)), (SHB, .36, .5, (1.0, 1.0, 1.0))]
        for s in (-1, 1): m.box((s*w/2, 0+.8, .22), (.03, .03, .44), IRON, 1, skip='z' if d == 0 else 'zyxX'[0:2]+('x' if s < 0 else 'X')); m.b(s*w/2-.03, .72, 0, s*w/2+.03, .88, .02, IRON, 1, skip='z') if d == 0 else 0
        for z in ((.18, .40) if d == 0 else (.4,)): m.tube([(-w/2, .81, z), (0, .775, z), (w/2, .81, z)] if d == 0 else [(-w/2, .8, z), (w/2, .8, z)], .005, 3, IVORY, vm=1)
        x = -.72
        for i, (r, a, h, c) in enumerate(cl):
            z = .40 if i % 2 == 0 or d else .18; a = a*.62; yt = .785; t = .012; 
            if d == 0: P = np.array([[(x+u*a, yt-v*h, z+.02*np.sin(v*3+i)*v+.012*np.sin(u*9)*v) for u in (0, .5, 1)] for v in (0, .5, 1)]); uv = np.array([[(lerp(r[0], r[2], u*.8), lerp(r[1], r[3], v*.8)) for u in (0, .5, 1)] for v in (0, .5, 1)]); m.grid(P, uv, C=c, mat=1, flip=True) 
            else: m.quad((x, yt-h, z), (x+a, yt-h, z), (x+a, yt, z), (x, yt, z), r, C=c, mat=1)
            x += a+.045
        return m
    for n, f in (('downpipe', rohr), ('cornice', sims), ('quoins', ecke), ('vent', gitter), ('housenumber', schild), ('clothesline', leine)): emit('HA-051', n, 1, f, M, (150, 30))
def ha052():
    T = 'hafenstadt/HA-013/terracotta_'; M = {0: FAC, 1: FACA, 2: material('ha013_terracotta', T+'basecolor.png', T+'normal_gl.png', T+'roughness.png')}; tan = np.tan(np.radians(22)); K = 2.0
    def ziegel(m, P, U_, flip=False, **k): m.add(P, [[0, 1, 2], [0, 2, 3]] if not flip else [[0, 2, 1], [0, 3, 2]], np.asarray(U_)/K, mat=2, **k)
    def gaube(d):  # Front bei z=0, Dach steigt nach -Z mit 22 Grad
        m = Mesh(); w, h, yf = 1.5, 1.15, 1.62; tief = yf/tan; tr = h/tan
        m.add([(-w/2, -.35, 0), (w/2, -.35, 0), (w/2, h, 0), (0, yf-.04, 0), (-w/2, h, 0)], [[0, 1, 2], [0, 2, 4], [4, 2, 3]], [(lerp(STUCCO[0], STUCCO[2], (x+.75)/2), lerp(STUCCO[3], STUCCO[1], (y+.35)/2)) for x, y in ((-w/2, -.35), (w/2, -.35), (w/2, h), (0, yf), (-w/2, h))])
        for s in (-1, 1): P = [(s*w/2, -.35, 0), (s*w/2, h, 0), (s*w/2, h, -tr)]; m.add(P, [[0, 2, 1]] if s > 0 else [[0, 1, 2]], [(lerp(STUCCO[0], STUCCO[2], -z/3), lerp(STUCCO[3], STUCCO[1], (y+.35)/2)) for _, y, z in P])
        ue = .16; st = (yf-h)/(w/2); X = w/2+ue; yk = h-st*ue
        for s in (-1, 1):
            zt = -(yk)/tan; zf = -yf/tan; n = np.hypot(X, yf-yk); P = [(s*X, yk+.07, .2), (s*X, yk+.07, zt), (0, yf+.07, zf), (0, yf+.07, .2)]; ziegel(m, P, [(0, 0), (.2-zt, 0), (.2-zf, -n), (0, -n)], s < 0)
            if d < 2: m.quad(*([(0, yf, .2), (s*X, yk, .2), (s*X, yk+.075, .2), (0, yf+.075, .2)] if s < 0 else [(s*X, yk, .2), (0, yf, .2), (0, yf+.075, .2), (s*X, yk+.075, .2)])[::1] if False else ([(s*X, yk, .2), (0, yf, .2), (0, yf+.075, .2), (s*X, yk+.075, .2)] if s < 0 else [(0, yf, .2), (s*X, yk, .2), (s*X, yk+.075, .2), (0, yf+.075, .2)]), TIMBER); P = [(s*X, yk, .2), (s*X, yk, zt), (0, yf, zf), (0, yf, .2)]; m.add(P, [[0, 2, 1], [0, 3, 2]] if s > 0 else [[0, 1, 2], [0, 2, 3]], [(TIMBER[0], TIMBER[1]), (TIMBER[2], TIMBER[1]), (TIMBER[2], TIMBER[3]), (TIMBER[0], TIMBER[3])]); m.quad(*([(s*X, yk, .2), (s*X, yk, zt), (s*X, yk+.07, zt), (s*X, yk+.07, .2)] if s > 0 else [(s*X, yk, zt), (s*X, yk, .2), (s*X, yk+.07, .2), (s*X, yk+.07, zt)]), TIMBER)
        if d == 0: m.tube([(0, yf+.06, .24), (0, yf+.06, -yf/tan)], .07, 6, CLAY, vm=None, caps=(1, 1))
        f = fenster(.72, .82, d, GLASS, IVORY, None, STONE); m.join(f, None, (0, .16, 0))
        if d < 2: [m.join(Mesh().box((s*.56, .57, .035), (.34, .9, .045), SHG, .9, skip='z', off=(.5, .5)) if d == 0 else Mesh().quad((s*.56-.17, .12, .04), (s*.56+.17, .12, .04), (s*.56+.17, 1.0, .04), (s*.56-.17, 1.0, .04), SHG)) for s in (-1, 1)]
        if d == 0: m.box((0, -.02, .1), (.9, .16, .2), CLAY, .9, .02, skip='z'); m.join(Mesh().box((0, 1.12, .03), (1.0, .08, .08), STONE, 1.2, skip='z'))
        return m
    def terrasse(d):  # 4 x 3 m, Boden y=0, Unterbau reicht bis zum Dach hinab
        m = Mesh(); W_, L = 4., 3.; hv = L*tan
        m.quad((-W_/2, .0, L/2), (W_/2, 0, L/2), (W_/2, 0, -L/2), (-W_/2, 0, -L/2), STONE, C=(.86, .72, .6)) if d else [m.quad((-W_/2+i, 0, L/2-j*1.5), (-W_/2+i+1, 0, L/2-j*1.5), (-W_/2+i+1, 0, L/2-j*1.5-1.5), (-W_/2+i, 0, L/2-j*1.5-1.5), CLAY, C=(1, .9, .8) if (i+j) % 2 else (.88, .8, .74)) for i in range(4) for j in range(2)]
        for a, b, y0, y1 in (((-W_/2, L/2), (W_/2, L/2), -hv, -hv), ((W_/2, L/2), (W_/2, -L/2), -hv, 0), ((-W_/2, -L/2), (-W_/2, L/2), 0, -hv)): m.add([(a[0], y0-.1, a[1]), (b[0], y1-.1, b[1]), (b[0], .0, b[1]), (a[0], .0, a[1])], [[0, 1, 2], [0, 2, 3]], [(STUCCO[0], STUCCO[3]), (STUCCO[2], STUCCO[3]), (STUCCO[2], STUCCO[1]), (STUCCO[0], STUCCO[1])])
        # Gelaender: Karten aus HA-012 mit Handlauf
        def gel(a, b, n):
            a, b = V(*a), V(*b)
            for i in range(n if d < 2 else 1):
                n_ = n if d < 2 else 1; p, q = lerp(a, b, i/n_), lerp(a, b, (i+1)/n_); m.quad((p[0], .06, p[1]), (q[0], .06, q[1]), (q[0], .95, q[1]), (p[0], .95, p[1]), DIA, mat=1)
                if d == 0: m.box((p[0], .5, p[1]), (.05, 1.0, .05), IRON, 1, skip='yY')
            if d < 2: c = (a+b)/2; L_ = np.abs(b-a); m.box((c[0], .98, c[1]), (max(L_[0], .06), .05, max(L_[1], .06)), IRON, 1)
        e = .06; gel((-W_/2+e, L/2-e), (W_/2-e, L/2-e), 4); gel((W_/2-e, L/2-e), (W_/2-e, -L/2+e), 3); gel((-W_/2+e, -L/2+e), (-W_/2+e, L/2-e), 3)
        if d < 2:
            m.box((0, .04 if False else -.03, L/2+.03), (W_+.12, .1, .1), STONE, 1.2, skip='z')
            for x in (-1.75, .55): [m.box((x, 1.15, z), (.1, 2.3, .1), TIMBER, 2.3, skip='yY') for z in (.85, -1.3)]; m.box((x, 2.36, -.22), (.1, .14, 2.8), TIMBER, 2.8)
            n = (8, 4)[d]; [m.box((-.6, 2.48, -1.45+2.5*i/(n-1)), (2.85, .1, .06), TIMBER, 2.85, skip='y' if d else '') for i in range(n)]
        else: m.quad((-1.9, 2.4, 1.1), (.75, 2.4, 1.1), (.75, 2.4, -1.5), (-1.9, 2.4, -1.5), TIMBER, mat=1)
        if d == 0:  # Tisch, Hocker, Toepfe
            m.lathe([(.05, 0), (.05, .7)], 5, IRON, (-.6, 0, -.2)); m.lathe([(.4, .7), (.4, .73), (0, .73)], 10, IVORY, (-.6, 0, -.2)); [m.box((x, .42, z), (.36, .05, .36), TIMBER, .8) or [m.box((x+a*.14, .2, z+b*.14), (.04, .4, .04), IRON, 1, skip='yY') for a in (-1, 1) for b in (-1, 1)] for x, z in ((-1.3, -.1), (.05, -.35))]
            [m.lathe([(.13, 0), (.19, .32), (.21, .33), (.18, .36), (0, .31)], 8, CLAY, (x, 0, z)) for x, z in ((1.65, 1.1), (1.65, -1.1), (-1.6, 1.15))]; m.lathe([(0, .3), (.2, .42), (.24, .6), (.14, .8), (0, .86)], 7, PINE, (1.65, 0, 1.1)); m.lathe([(0, .3), (.2, .42), (.22, .56), (0, .74)], 7, PINE, (1.65, 0, -1.1)); m.lathe([(0, .3), (.2, .42), (.22, .56), (0, .72)], 7, PINE, (-1.6, 0, 1.15))
        return m
    for n, f in (('dormer', gaube), ('terrace', terrasse)): emit('HA-052', n, 1, f, M, (700, 180, 40))
JOBS = [st043, st050, ha062, ha053, ha054, ha051, ha052]
if __name__ == '__main__':
    for j in JOBS:
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
