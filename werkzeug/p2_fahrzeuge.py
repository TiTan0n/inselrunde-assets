"""HA-060 Boote (Bug +Z, Wasserlinie y=0) und HA-055 abgestellte Fahrzeuge."""
from stoffe import *
def torus(*a, **k): import p1_moebel as F; F.torus(*a, **k)
def loft(m, S, r, n=16, e=3.2, caps=(1, 1), um=1, mat=0, C=None, vr=None):
    """Koerper aus gerundeten Rechtecken laengs Z. S: (z, x, y, halbe Breite, halbe Hoehe)."""
    a = np.linspace(0, 2*np.pi, n+1); c, s = np.cos(a), np.sin(a); ex = 2/e; q = np.c_[np.sign(c)*np.abs(c)**ex, np.sign(s)*np.abs(s)**ex]
    P = np.array([[(x+w*u, y+h*v, z) for u, v in q] for z, x, y, w, h in S]); L = np.array([v[0] for v in S]); L = (L-L[0])/(L[-1]-L[0]); per = np.linspace(0, 1, n+1)*um
    U = np.array([[(lerp(r[0], r[2], l), lerp(r[1], r[3], p)) for p in per] for l in L]); m.grid(P, U, crease=45, mat=mat, C=C)
    for i, on in ((0, caps[0]), (-1, caps[1])):
        if on: p = P[i][:-1]; F = [[0, j+1, j] if i == 0 else [0, j, j+1] for j in range(1, n-1)]; m.add(p, F, np.c_[lerp(r[0], r[2], .5+.4*q[:-1, 0]), lerp(r[1], r[3], .5-.4*q[:-1, 1])], mat=mat, C=C)
    return m
def rumpf(m, st, ns, U_, k=.9, innen=None, dicke=.06, rand=None, deck=None, boden=None, d=0):
    """st: (z, halbe Breite, Bordhoehe, Kieltiefe). U_ = Feld: v oben Bordkante, unten Kiel."""
    t = np.linspace(0, 1, ns+1); z0, z1 = st[0][0], st[-1][0]; f = lambda B, H, K: [(B*np.sin(q*np.pi/2)**k, K+(H-K)*(1-np.cos(q*np.pi/2))**.85) for q in t]
    prof = [f(b, h, kk) for _, b, h, kk in st]
    vv = lambda y: np.interp(y, [-.9, 0, .15, 1.6], [U_[3], lerp(U_[1], U_[3], .62), lerp(U_[1], U_[3], .5), U_[1]])
    for s in (-1, 1):
        P = np.array([[(s*x, y, S[0]) for x, y in p] for S, p in zip(st, prof)]); H = np.array([S[2] for S in st]); T = np.array([[(lerp(U_[0], U_[2], (S[0]-z0)/(z1-z0)), lerp(U_[1], U_[3], np.interp(y, [min(-.05, S[3]), 0, S[2]], [1, .62, .02]))) for x, y in p] for S, p in zip(st, prof)]); m.grid(P, T, flip=s < 0, crease=50)
    for i in (0,):  # Spiegel
        p = prof[i]; q = [(x, y) for x, y in p]+[(-x, y) for x, y in p[::-1][:-1]]; q = [v for j, v in enumerate(q) if j == 0 or np.hypot(v[0]-q[j-1][0], v[1]-q[j-1][1]) > 1e-4]; S = st[0]; m.add([(x, y, S[0]) for x, y in q], earclip(np.array(q))[:, ::-1], [(lerp(U_[0], U_[2], .02+.03*(x/S[1]+1)), lerp(U_[1], U_[3], np.interp(y, [min(-.05, S[3]), 0, S[2]], [1, .62, .02]))) for x, y in q])
    if innen:  # offene Schale mit Boden auf Hoehe boden
        J = [i for i in range(len(st)) if st[i][1] > .45]
        for s in (-1, 1):
            g = [];
            for i in J: S = st[i]; b = S[1]-dicke; bb = np.interp(boden, [y for _, y in prof[i]], [x for x, _ in prof[i]])*.70-dicke*.3; bb = max(min(bb, b), .02); g.append([(s*b, S[2]-.01, S[0]+(dicke if i == 0 else 0)), (s*bb, boden, S[0]+(dicke if i == 0 else 0)), (0, boden, S[0]+(dicke if i == 0 else 0))])
            g = np.array(g); m.grid(g, [[(lerp(innen[0], innen[2], (st[i][0]-z0)/(z1-z0)), lerp(innen[1], innen[3], v)) for v in (0, .5, 1)] for i in J], flip=s < 0, crease=30)
        S = st[0]; w = S[1]-dicke; m.quad((-w*.8, boden, S[0]+dicke), (w*.8, boden, S[0]+dicke), (w, S[2], S[0]+dicke), (-w, S[2], S[0]+dicke), innen)
    if rand is not None and d < 2:
        for s in (-1, 1):
            g = np.array([[(s*(S[1]+.03), S[2]-.05, S[0]), (s*(S[1]+.03), S[2]+.025, S[0]), (s*max(S[1]-dicke, 0), S[2]+.025, S[0]), (s*max(S[1]-dicke, 0), S[2]-.02, S[0])][:4 if d == 0 else 3] for S in st]); m.grid(g, [[(lerp(rand[0], rand[2], (S[0]-z0)/(z1-z0)), lerp(rand[1], rand[3], v)) for v in np.linspace(0, 1, g.shape[1])] for S in st], flip=s < 0, crease=25)
        S = st[0]; m.box((0, S[2], S[0]+.02), (2*S[1]+.06, .07, .1), rand, 2)
    if deck is not None:
        r, i0 = deck
        for s in (-1, 1): g = np.array([[(0, S[2]+.02+.05*S[1], S[0]), (s*S[1]*.97, S[2]-.005, S[0])] for S in st[i0:]]); m.grid(g, [[(lerp(r[0], r[2], (S[0]-z0)/(z1-z0)), lerp(r[1], r[3], v)) for v in (.0, S[1]/max(b for _, b, _, _ in st))] for S in st[i0:]], flip=s > 0)
def ha060():
    B = 'hafenstadt/HA-060/ha-060_boats_v2'; A = Atlas(B, 1024); y, x = np.mgrid[0:128, 0:512]; v = y/128
    def hull(ober, haupt, unter, streif, s):
        f1, f2 = [(tfbm(128, 512, 3, 9*(i+1), seed=s+i)-.5)*2.3 for i in (0, 2)]; pl = np.abs((v*9) % 1-.5) > .44; C = np.where((v < .13)[..., None], col(ober), np.where((v < .54)[..., None], col(haupt), np.where((v < .60)[..., None], col(streif), col(unter)))); C = C*(1+.05*f1)[..., None]*np.where(pl & (v < .54), .88, 1)[..., None]
        k = ss(.5, .85, f2+.4*f1+.5*(v-.4)); C = lerp(C, col('8a7a62')*np.ones(3), (.35*k)[..., None]); g = ss(.50, .58, v)*ss(.80, .55, v)*(.5+.5*f2); C = lerp(C, col('5a6a44')*np.ones(3), np.clip(g*.5, 0, .5)[..., None]); return C, -2.*pl*(v < .54)+.3*f2, .45+.2*k
    A.put('RA', 0, 0, 512, 128, hull('2f6690', 'eeeadd', '8a3a30', 'f4f0e4', 1)); A.put('RB', 512, 0, 512, 128, hull('eeeadd', '2c7f8a', '7a3228', 'e8c25a', 5)); A.put('RC', 0, 128, 512, 128, hull('20405e', 'f4f2ea', '24456a', '20405e', 9)); A.put('RD', 512, 128, 512, 128, hull('d8cdb0', '1f3f5c', '7a2f28', 'efe8d2', 13))
    A.put('PLANKE', 0, 256, 512, 128, holz(128, 512, ('8a6a48', 'b48e62', 'd0b084'), 8, 'h', 17, .75)); A.put('TEAK', 512, 256, 512, 128, holz(128, 512, ('7a4a28', '9e6838', 'bf8a54'), 1, 'h', 18, .55))
    A.put('INNEN', 0, 384, 256, 128, lack(128, 256, 'c9d6d6', 'e2e8e2', '9a8a6c', 19, .6)); A.put('WEISS', 256, 384, 128, 128, lack(128, 128, 'e6e2d6', 'f6f3ea', 'b0a288', 20, .5, .8)); A.put('BLAU', 384, 384, 128, 128, lack(128, 128, '2b5f88', '3c7aa4', '8a8a80', 21, .5, .75))
    s = np.linspace(0, 1, 128)[:, None]*np.ones((1, 128)); xx = np.ones((128, 1))*np.arange(128); g = ramp(s, '7fa2ac', '3e6472', '1e333e'); g = np.where((((xx+s*50) % 128 > 30) & ((xx+s*50) % 128 < 52))[..., None], g*1.25, g); A.put('GLAS', 512, 384, 128, 128, (g, s*0, .15)); A.put('METALL', 640, 384, 128, 128, lack(128, 128, 'a2a8a8', 'c8cccb', None, 22, .35)); A.put('GUMMI', 768, 384, 128, 128, lack(128, 128, '232527', '34373a', None, 23, .8)); A.put('SEIL', 896, 384, 128, 128, seil(128, 128))
    n = (np.arange(256)/256*8) % 1; C, H, R = stoff(256, 256, 'ece6d6', 'faf6ea', 0, 24); C = C*np.where(np.abs(n-.5) > .47, .84, 1)[:, None, None]; A.put('SEGEL', 0, 512, 256, 256, (C, H+2*(np.abs(n-.5) > .47)[:, None], .9)); C, H, R = stoff(128, 256, 'e8e2d2', 'f6f2e6', 0, 25); f = np.sin(np.linspace(0, 14*np.pi, 256)+np.sin(np.linspace(0, 9, 128))[:, None]*2); A.put('GEREFFT', 256, 512, 256, 128, (C*(.88+.12*f)[..., None], 2*f, .9)); A.put('PERSB', 256, 640, 128, 128, stoff(128, 128, '27507a', '35638e', 0, 26)); A.put('POLST', 384, 640, 128, 128, stoff(128, 128, 'c8a878', 'e0c69a', 0, 27)); A.put('ROT', 512, 512, 128, 128, lack(128, 128, 'b8402e', 'd05a40', 'c8b8a0', 28, .5, .8)); nn = (tfbm(128, 128, 9, 9, seed=29)-.5)*2; A.put('NETZ', 640, 512, 128, 128, (ramp(.5+.6*nn, '1f4a48', '3a6a5e', '6a9a84'), nn*4, .95)); A.put('MAST', 768, 512, 128, 256, holz(256, 128, ('9a6c3c', 'bc8c54', 'd4aa70'), 1, 'v', 30, .5)); A.put('ANTIF', 896, 512, 128, 128, lack(128, 128, '24456a', '30587e', '6a7a5a', 31, .7)); A.save()
    U = felder(B); M = {0: mat('ha060_boats', B), 1: mat('ha060_sail', B, double=True)}
    def fischer(d, v):
        m = Mesh(); N = (13, 7, 4)[d]; u = np.linspace(0, 1, N); L = 6.; z = -L/2+L*u; b = 1.05*np.clip(1-np.clip((u-.45)/.55, 0, 1)**2.3, 0, 1)*(1-.22*np.clip((.45-u)/.45, 0, 1)**1.6); b[-1] = .002; h = .62+.18*(1-u)**2+.62*u**2.6; k = -.38+.10*(1-u)+.36*np.clip((u-.72)/.28, 0, 1)**2; st = list(zip(z+.12*u**8, b, h, k))
        R = U['RA' if v == 0 else 'RB']; T, W, BL = U['TEAK'], U['WEISS'], U['BLAU'] if v == 0 else U['ROT']; rumpf(m, st, (6, 4, 2)[d], R, innen=U['INNEN'], rand=T, boden=.18, d=d)
        fl = Mesh(); 
        if d < 2:  # Vordeck und Boden
            i0 = int(N*.68); g = [S for S in st[i0:]]
            for s in (-1, 1): m.grid([[(0, S[2]+.03, S[0]), (s*(S[1]-.02), S[2], S[0])] for S in g], [[(lerp(U['PLANKE'][0], U['PLANKE'][2], j/(len(g)-1)*.4), lerp(U['PLANKE'][1], U['PLANKE'][3], w)) for w in (0, S[1])] for j, S in enumerate(g)], flip=s > 0); S = g[0]; m.quad(*[(S[1]*s_, y_, S[0]) for s_, y_ in ((.9, .2), (-.9, .2), (-.95, S[2]), (.95, S[2]))], U['PLANKE']) if s > 0 else 0
        # Steuerhaus
        zc = -.55; w, l, y0, y1 = 1.12, 1.35, .18, 2.05
        m.box((0, (y0+y1)/2, zc), (w, y1-y0, l), W, 2, .03 if d == 0 else 0, skip='yY'); m.box((0, y1+.04, zc+.08), (w+.28, .09, l+.42), BL, 2, .02 if d == 0 else 0)
        if d < 2:
            G = U['GLAS']
            for q, hw, dist, fs in ((0, w/2, l/2, (-.27, .27)), (90, l/2, w/2, (-.33, .33)), (270, l/2, w/2, (-.33, .33)), (180, w/2, l/2, (.27,))):
                for x in fs: g = Mesh(); a = .21 if q % 180 == 0 else .26; g.quad((x-a, 1.38, dist+.012), (x+a, 1.38, dist+.012), (x+a, 1.88, dist+.012), (x-a, 1.88, dist+.012), G); m.join(g, RY(q), (0, 0, zc)) if d == 0 or q % 180 == 0 or x > 0 else 0
            g = Mesh(); g.quad((-.48, .2, l/2+.012), (.0, .2, l/2+.012), (.0, 1.9, l/2+.012), (-.48, 1.9, l/2+.012), T); m.join(g, RY(180), (0, 0, zc))
            m.tube([(0, 2.1, zc-.35), (0, 3.5, zc-.40)], [.04, .025], (6, 3)[d], U['MAST'], vm=None); m.box((0, .75, zc+.70+.02), (w+.02, .06, .04), BL, 2) if d == 0 else 0
        if d == 0:
            m.tube([(0, 3.4, zc-.4), (0, 1.32, 2.95)], .008, 3, U['SEIL']); m.tube([(0, 3.4, zc-.4), (0, .8, -2.95)], .008, 3, U['SEIL']); m.lathe([(0, 2.62), (.06, 2.66), (.06, 2.76), (0, 2.80)], 6, U['ROT'], (0, 0, zc-.31)); m.tube([(0, 2.55, zc-.38), (0, 2.75, -2.4)], .025, 5, U['MAST'])
            m.box((0, .52, 1.0), (1.75, .05, .28), T, 2); m.box((0, .52, -1.75), (1.7, .05, .3), T, 2)
            a = np.linspace(0, 2*np.pi, 13); q = np.linspace(1, 0, 4); P = np.array([[(.42*r*np.cos(t)*(1+.12*np.sin(3*t)), .19+.32*(1-r**2)**.8*(1+.25*np.sin(2*t+1)), -2.35-.34*r*np.sin(t)) for t in a] for r in q]); m.grid(P, [[(lerp(U['NETZ'][0], U['NETZ'][2], .5+.48*r*np.cos(t)), lerp(U['NETZ'][1], U['NETZ'][3], .5+.48*r*np.sin(t))) for t in a] for r in q], crease=70)
            m.box((.35, .33, .62+.0), (.5, .28, .36), U['ROT'] if v == 0 else U['BLAU'], 1); [m.tube([(s*x, .50, zz), (s*x, .24, zz)], .085, 7, U['WEISS'], vm=None, caps=(1, 1)) for s in (-1, 1) for x, zz in ((1.10, -1.4), (1.11, .4))]; [m.tube([(s*1.05, .72, zz), (s*1.10, .48, zz)], .012, 3, U['SEIL']) for s in (-1, 1) for zz in (-1.4, .4)]
            torus(m, (w/2+.03, 1.0, zc-.0), .2, .045, 12, 5, U['ROT'], ax='x'); m.box((0, 1.05, 2.45), (.1, .3, .1), T, 1); m.tube([(0, .1, -3.02), (0, -.42, -3.05)], .03, 4, U['METALL']); m.box((0, -.10, -3.07), (.05, .75, .22), T, 1)
        return m
    def segler(d, v):
        m = Mesh(); N = (13, 7, 4)[d]; u = np.linspace(0, 1, N); L = 9.; z = -L/2+L*u; b = 1.42*np.clip(1-np.clip((u-.42)/.58, 0, 1)**1.9, 0, 1)*(1-.30*np.clip((.42-u)/.42, 0, 1)**1.7); b[-1] = .002; h = .82+.10*(1-u)+.32*u**2; k = -.45+.33*np.clip((.35-u)/.35, 0, 1)**1.5+.55*np.clip((u-.7)/.3, 0, 1)**1.8; st = list(zip(z, b, h, k))
        R = U['RC' if v == 0 else 'RD']; T, W = U['TEAK'], U['WEISS']; rumpf(m, st, (6, 4, 2)[d], R, rand=T, deck=(U['PLANKE'], 0), d=d, dicke=.07)
        m.box((0, -.75, -.2), (.12, 1.1, 1.7), U['ANTIF'], 2, skip='Y') if d < 2 else 0; m.box((0, -.3, -4.25), (.06, .95, .42), U['ANTIF'], 2) if d == 0 else 0
        # Kajuete
        S = [(-1.6, 0, 1.12, .80, .32), (-1.5, 0, 1.15, .84, .36), (.6, 0, 1.16, .76, .33), (1.75, 0, 1.12, .52, .22), (2.2, 0, 1.06, .34, .08)] if d == 0 else [(-1.6, 0, 1.13, .84, .36), (.6, 0, 1.13, .76, .33), (2.2, 0, 1.03, .4, .08)]; loft(m, S, W, (16, 8, 6)[d], 3.6)
        if d < 2:
            for s in (-1, 1): 
                for z0, l in ((-1.1, .6), (-.2, .6)) if d == 0 else ((-.6, 1.2),): x = lambda q: s*(np.interp(q, [-1.5, .6], [.84, .76])*.985+.012); P = [(x(z0+l/2)+s*.0, 1.08, z0+l/2), (x(z0-l/2), 1.08, z0-l/2), (x(z0-l/2), 1.30, z0-l/2), (x(z0+l/2), 1.30, z0+l/2)]; m.quad(*(P if s > 0 else [P[1], P[0], P[3], P[2]]), U['GLAS'])
            m.box((0, 1.0, -2.75), (1.55, .22, 2.0), T, 2, skip='y'); m.box((0, 1.115, -2.75), (1.1, .02, 1.6), U['INNEN'], 2, C=(.5, .5, .5), skip='y') if d == 0 else 0
        # Mast, Baum, Segel
        ym = 10.2; m.tube([(0, 1.3, .75), (0, ym, .62)], [.07, .045], (7, 4, 3)[d], U['MAST'], vm=None, caps=(0, 1)); m.tube([(0, 2.05, .72), (0, 2.12, -2.95)], .05, (6, 3, 3)[d], U['MAST'], vm=None, caps=(1, 1) if d == 0 else (0, 0))
        if v == 0:  # gewoelbtes Grosssegel und Fock
            g = (8, 4, 2)[d]; bu = lambda s, t: .55*np.sin(np.pi*np.clip(s, 0, 1)**.8)*np.sin(np.pi*(t*.85+.08))
            P = np.array([[(bu(s, t), lerp(2.22, ym-.35, t), lerp(.62, .56, t)-s*(3.45*(1-t)**.85+.12)) for s in np.linspace(0, 1, g//2+1)] for t in np.linspace(0, 1, g+1)]); q = U['SEGEL']; uv = np.array([[(lerp(q[0], q[2], s), lerp(q[3], q[1], t)) for s in np.linspace(0, 1, g//2+1)] for t in np.linspace(0, 1, g+1)]); m.grid(P, uv, mat=1, crease=80)
            P = np.array([[(.42*np.sin(np.pi*s**.9)*np.sin(np.pi*(t*.85+.08)), lerp(1.35, 8.4, t)+.10*s, lerp(4.35, .95, t)-s*(3.3*(1-t)**1.0+.05)) for s in np.linspace(0, 1, g//2+1)] for t in np.linspace(0, 1, g+1)]); m.grid(P, uv, mat=1, crease=80)
        else:  # gerafft auf dem Baum, Fock aufgerollt
            q = U['GEREFFT'] if d == 0 else U['GEREFFT']; zz = np.linspace(.55, -2.85, (9, 4, 2)[d]); m.tube([(0, 2.24+.03*np.sin(i*2.1), z_) for i, z_ in enumerate(zz)], .17*(1-.35*np.linspace(0, 1, len(zz)))*(1+.10*np.cos(np.arange(len(zz))*np.pi)), (8, 5, 3)[d], (q[0], q[1], q[2], q[3]), vm=None, caps=(1, 1) if d < 2 else (0, 0))
            m.tube([(0, 1.4, 4.33), (0, 5, 2.55), (0, 8.4, .92)], [.06, .085, .03], (6, 4, 3)[d], U['PERSB'], vm=None)
            if d == 0: [torus(m, (0, 2.22, z_), .165*(1-.10*i), .014, 8, 3, U['SEIL'], ax='z') for i, z_ in enumerate((.1, -.8, -1.7, -2.5))]
        if d < 2:
            K = [((0, ym-.1, .62), (0, 1.2, 4.42)), ((0, ym, .62), (0, .95, -4.45))]+[((0, 7.2, .66), (s*1.36, .95, .45)) for s in (-1, 1)]
            [m.tube([a_, b_], .010 if d == 0 else .018, 3, U['METALL']) for a_, b_ in K[:4 if d == 0 else 2]]
        if d == 0:
            m.box((0, 6.3, .66), (1.5, .04, .06), U['MAST'], 1); P = lambda i: st[i]
            idx = range(1, 12, 2)
            for s in (-1, 1): pts = [(s*(P(i)[1]-.08), P(i)[2]+.60, P(i)[0]) for i in idx]; [m.tube([(x_, y_-.6, z_), (x_, y_, z_)], .014, 3, U['METALL']) for x_, y_, z_ in pts]; m.tube(pts, .010, 3, U['METALL'])
            i, j = 11, 12; m.tube([(-(P(i)[1]-.08), P(i)[2]+.6, P(i)[0]), (0, 1.78, 4.4), (P(i)[1]-.08, P(i)[2]+.6, P(i)[0])], .018, 4, U['METALL']); m.tube([(0, 1.12, -3.4), (0, 1.75, -3.2)], .03, 4, T); torus(m, (0, 1.72, -3.1), .3, .018, 12, 4, U['METALL'], ax='z'); [m.box((s*.62, 1.16, -2.75), (.34, .06, 1.7), U['PERSB'], 2) for s in (-1, 1)]; [m.tube([(s*1.44, .78, zz), (s*1.44, .3, zz)], .09, 6, W, vm=None, caps=(1, 1)) for s in (-1, 1) for zz in (-1.5, .6)]
        return m
    def motor(d, v):
        m = Mesh(); N = (12, 7, 4)[d]; u = np.linspace(0, 1, N); L = 5.; z = -L/2+L*u; b = .98*np.clip(1-np.clip((u-.4)/.6, 0, 1)**2.2, 0, 1)*(1-.06*np.clip((.4-u)/.4, 0, 1)); b[-1] = .002; h = .56+.26*u**1.5; k = -.22+.42*np.clip((u-.62)/.38, 0, 1)**1.8; st = list(zip(z, b, h, k)); T, W = U['TEAK'], U['WEISS']; R = U['RD' if v == 0 else 'RA'] if False else U['RC' if v == 0 else 'RB']
        rumpf(m, st, (6, 4, 2)[d], R, k=.7, innen=U['INNEN'], rand=W if v == 0 else T, boden=.12, d=d); i0 = int(N*.55); g = st[i0:]; q = U['TEAK']
        for s in (-1, 1): m.grid([[(0, S[2]+.03+.06*S[1], S[0]), (s*(S[1]-.02), S[2]+.01, S[0])] for S in g], [[(lerp(q[0], q[2], j/(len(g)-1)*.6), lerp(q[1], q[3], w)) for w in (0, min(1, S[1]))] for j, S in enumerate(g)], flip=s > 0)
        S = g[0]; d < 2 and m.quad((S[1]*.92, .12, S[0]), (-S[1]*.92, .12, S[0]), (-S[1]*.95, S[2]+.05, S[0]), (S[1]*.95, S[2]+.05, S[0]), W)
        zs = S[0]+.10; G = U['GLAS']; n = (6, 3, 1)[d]; a = np.linspace(-1, 1, n+1); wi = S[1]*.86; P = np.array([[(wi*t*(1-.10*r), S[2]+.04+.40*r, zs+.42*(1-t*t)-.30*r) for t in a] for r in (0, 1)]); m.grid(P, [[(lerp(G[0], G[2], .5+.5*t), lerp(G[3], G[1], r)) for t in a] for r in (0, 1)], mat=1, crease=60)
        if d == 0: m.tube(P[1]+V(0, .01, 0), .016, 4, U['METALL'])
        PO = U['POLST'] if v == 0 else U['PERSB']
        def sitz(x, z_, w):
            if d == 0: m.box((x, .27, z_), (w-.06, .30, .42), W, 1, skip='y'); m.box((x, .47, z_), (w, .11, .48), PO, 1, .03); m.box((x, .72, z_-.24), (w, .46, .10), PO, 1, .03, RX(-8))
            else: m.box((x, .32, z_), (w, .4, .46), PO, 1, skip='y'); m.box((x, .7, z_-.24), (w, .45, .1), PO, 1, skip='y')
        if d < 2: sitz(-.42, -.45, .5); sitz(.42, -.45, .5); sitz(0, -1.65, 1.45)
        # Aussenborder
        loft(m, [(-2.98, 0, .92, .13, .16), (-2.90, 0, .94, .17, .22), (-2.62, 0, .92, .17, .20), (-2.52, 0, .88, .12, .13)] if d == 0 else [(-2.95, 0, .93, .17, .22), (-2.55, 0, .9, .15, .17)], U['GUMMI'], (12, 6, 4)[d], 3); m.box((0, .28, -2.76), (.13, 1.0, .20), U['GUMMI'], 1) if d < 2 else 0
        if d == 0:
            m.box((0, -.16, -2.80), (.30, .025, .42), U['GUMMI'], 1); loft(m, [(-3.0, 0, -.32, .03, .03), (-2.9, 0, -.32, .06, .06), (-2.65, 0, -.32, .05, .05)], U['GUMMI'], 8, 2); [m.box((.09*np.sin(t), -.32+.09*np.cos(t), -3.0), (.07, .16, .015), U['METALL'], 1, 0, RZ(-np.degrees(t))@RY(25)) for t in (0, 2.09, 4.19)]; m.box((0, .62, -2.58), (.3, .22, .14), U['METALL'], 1); loft(m, [(-2.93, 0, 1.0, .172, .03), (-2.6, 0, .98, .172, .03)], U['ROT'] if v else U['BLAU'], 8, 4)
            torus(m, (.42, .74, S[0]-.10), .15, .014, 12, 4, U['GUMMI'], ax='z'); m.tube([(.42, .74, S[0]-.1), (.42, .62, S[0])], .02, 4, U['METALL']); [m.tube([(s*.96, .46, zz), (s*1.02, .1, zz)], .075, 6, W, vm=None, caps=(1, 1)) for s in (-1, 1) for zz in (-1.4, .2)]
            idx = range(i0+1, N-1); [m.tube([(s*(st[i][1]-.10), st[i][2]+.22, st[i][0]) for i in idx], .014, 4, U['METALL']) for s in (-1, 1)]; [m.tube([(s*(st[i][1]-.10), st[i][2], st[i][0]), (s*(st[i][1]-.10), st[i][2]+.22, st[i][0])], .012, 3, U['METALL']) for s in (-1, 1) for i in idx]; m.box((0, .84+.04, 2.2), (.12, .05, .16), U['METALL'], 1)
        return m
    for n, f, cs in (('fishing', fischer, ('blue', 'teal')), ('sailing', segler, ('white', 'navy')), ('motor', motor, ('white', 'teal'))):
        for v, c in enumerate(cs): emit('HA-060', n+'_'+c, 2, lambda d: f(d, v), M, (2500, 700, 150))
# ---------------------------------------------------------------- Roller, Dreirad, Fahrrad
def ha055():
    B = 'hafenstadt/HA-055/ha-055_vehicles_v1'; A = Atlas(B, 1024)
    A.put('MINT', 0, 0, 256, 256, lack(256, 256, '7fb09e', '98c4b2', '8a6a50', 1, .32, 1.0)); A.put('CREME', 256, 0, 256, 256, lack(256, 256, 'e2d6b8', 'f0e6cc', '9a7a58', 2, .35, 1.0)); A.put('ROT', 512, 0, 256, 256, lack(256, 256, 'a83a2c', 'c24e3a', None, 3, .32))
    y, x = np.mgrid[0:128, 0:256]; H = np.where(((x/256*24) % 1 > .5) & (y % 64 > 10), 1, 0)*3.; A.put('REIFEN', 768, 0, 256, 128, (ramp(.3+.12*H/1.5, '1c1d1f', '3a3c3f'), H, .9)); r = np.hypot(*np.mgrid[-1:1:128j, -1:1:128j]); a = np.arctan2(*np.mgrid[-1:1:128j, -1:1:128j]); c = np.where((r > .93)[..., None], col('2a2b2d'), np.where((r > .82)[..., None], col('c2c6c6'), np.where((r < .28)[..., None], col('d0d2d0'), col('a8adad')*(.82+.18*np.cos(a*8))[..., None]))); lo = (np.abs(r-.58) < .10) & (np.cos(a*8) > .35); c = np.where(lo[..., None], col('2a2c2e'), c); A.put('FELGE', 768, 128, 128, 128, (c, np.where(lo, 0, 3)*(r < .82)+2*(r < .28), .4))
    A.put('SCHWARZ', 896, 128, 128, 128, lack(128, 128, '232426', '35373a', None, 5, .75)); A.put('CHROM', 0, 256, 128, 128, lack(128, 128, 'a8aeb0', 'd0d4d4', None, 6, .25)); s = np.linspace(0, 1, 128)[:, None]*np.ones((1, 128)); xx = np.ones((128, 1))*np.arange(128); g = ramp(s, '8fb0b8', '4a6e7a', '22363f'); g = np.where((((xx+s*50) % 128 > 30) & ((xx+s*50) % 128 < 50))[..., None], np.minimum(g*1.25, 1), g); A.put('GLAS', 128, 256, 128, 128, (g, s*0, .12))
    L = np.clip(1-r, 0, 1); A.put('LICHT', 256, 256, 128, 128, (ramp(np.clip(L*1.6, 0, 1), 'b8b8a8', 'f4f0da', 'fffdf0'), 3*np.cos(xx/6), .2)); A.put('RUECK', 384, 256, 128, 128, (ramp(np.clip(L*1.6, 0, 1), '8a1c18', 'd83a2a'), 2*np.cos(xx/5), .25)); A.put('LEDER', 512, 256, 128, 128, lack(128, 128, '6a3f26', '8c5836', '4a2c1a', 8, .6, .7)); A.put('KORB', 640, 256, 128, 128, (lambda q: (ramp(.15+.75*q, '6a4526', 'a87844', 'd0a468'), 3*q, .85))(np.abs(np.sin(np.linspace(0, 25, 128))[None]*np.sin(np.linspace(0, 40, 128))[:, None])**.6)); A.put('HOLZ', 768, 256, 256, 128, holz(128, 256, ('8a6840', 'b08a5a', 'cca878'), 4, 'h', 9, .8)); A.put('ORANGE', 0, 384, 128, 128, einfach(128, 128, 'e08a2c', .3, 10)); A.put('PLANE', 128, 384, 128, 128, stoff(128, 128, 'cfc4a2', 'e4dabc', 0, 11)); A.put('BLAU', 256, 384, 128, 128, lack(128, 128, '2f5f80', '427a9c', None, 12, .3)); A.save()
    U = felder(B); M = {0: mat('ha055_vehicles', B), 1: mat('ha055_double', B, double=True)}; T = lambda m, p, r, reg, n=6, **k: m.tube(p, r, n, U[reg], **{'vm': None, **k})
    def rad(m, c, R, b, d, speichen=False, duenn=False, vor=None):
        """Rad mit Achse X."""
        q = Mesh(); n = ((22 if speichen else 14), 10, 5)[d]; r = b/2; F, RF = U['FELGE'], U['REIFEN']
        if speichen:
            torus(q, (0, 0, 0), R-r, r, n, (5, 3, 2)[d], RF, ax='x', vm=.5, **({'mat': 1} if d == 2 else {})); d < 2 and torus(q, (0, 0, 0), R-2.3*r, r*.55, n, 3, U['CHROM'], ax='x')
            if d == 0: q.tube([(-.045, 0, 0), (.045, 0, 0)], .022, 6, U['CHROM'], vm=None, caps=(1, 1)); [q.add([(s*.03, -.0025*np.sin(t), .0025*np.cos(t)), (s*.03, .0025*np.sin(t), -.0025*np.cos(t)), (0, (R-2.3*r)*np.cos(t)+.0025*np.sin(t), (R-2.3*r)*np.sin(t)-.0025*np.cos(t)), (0, (R-2.3*r)*np.cos(t)-.0025*np.sin(t), (R-2.3*r)*np.sin(t)+.0025*np.cos(t))], [[0, 1, 2], [0, 2, 3]], [(U['CHROM'][0], U['CHROM'][1])]*4, mat=1) for i, t in enumerate(np.linspace(0, 2*np.pi, 21)[:-1]) for s in ((-1, 1)[i % 2],)]
        else:
            p = [(R*.62, -b/2), (R*.90, -b/2), (R, -b*.28), (R, b*.28), (R*.90, b/2), (R*.62, b/2)] if d == 0 else [(R*.62, -b/2), (R, -b/2), (R, b/2), (R*.62, b/2)]; w = Mesh(); d < 2 and w.lathe(p, n, RF); [w.lathe([(R*.64, s*b*.42), (R*.3, s*b*.36), (0, s*b*.40)][::1] if s > 0 else [(0, s*b*.40), (R*.3, s*b*.36), (R*.64, s*b*.42)], n, F) for s in ()]
            for s in (-1, 1): t = np.linspace(0, 2*np.pi, n+1)[:-1]; P = np.r_[np.c_[R*.72*np.sin(t), np.full(n, s*b*.44), R*.72*np.cos(t)], [(0, s*b*.40, 0)]]; uv = np.r_[np.c_[lerp(F[0], F[2], .5+.5*np.sin(t)), lerp(F[1], F[3], .5+.5*np.cos(t))], [((F[0]+F[2])/2, (F[1]+F[3])/2)]]; w.add(P, [[n, i, (i+1) % n] if s > 0 else [n, (i+1) % n, i] for i in range(n)], uv)
            q.join(w, RZ(-90))
        return m.join(q, vor, c)
    def roller(d):
        m = Mesh(); L, CR = 'MINT', 'CREME'; n = (14, 8, 4)[d]; zf, zr, R = .66, -.62, .23; LR = RX(0)
        rad(m, (0, R, zf), R, .095, d); rad(m, (0, R, zr), R, .10, d)
        # Heck: tropfenfoermige Karosserie, Trittbrett, Beinschild
        S = [(-.98, 0, .56, .05, .06), (-.93, 0, .56, .13, .14), (-.75, 0, .555, .20, .215), (-.5, 0, .55, .215, .235), (-.28, 0, .53, .18, .235), (-.14, 0, .50, .12, .22)]; S = S if d == 0 else (S[1::2] if d == 1 else [S[1], S[3], S[5]]); loft(m, S, U[L], n, 2.6)
        m.box((0, .265, .13), (.36, .05, .62), U[L], 1, .015 if d == 0 else 0, skip='' if d < 2 else 'yzZ'); d == 0 and [m.box((x, .295, .13), (.035, .012, .56), U['SCHWARZ'], 1, skip='y') for x in (-.12, -.04, .04, .12)]
        g = np.linspace(0, 1, (7, 4, 2)[d]); yy = .27+.70*g; zz = .42+.02*g+.10*np.sin(g*np.pi)*.4+.0; ww = .17+.10*np.sin(np.clip(g*1.05, 0, 1)*np.pi)**.7; ww[-1] = .13; a = np.linspace(-1, 1, (7, 4, 2)[d])
        P = np.array([[(w*t, y, z-.09*t*t) for t in a] for w, y, z in zip(ww, yy, zz)]); uv = np.array([[(lerp(U[L][0], U[L][2], .5+.45*t), lerp(U[L][3], U[L][1], q)) for t in a] for q in g]); m.grid(P, uv, crease=70, flip=False); m.grid(P-V(0, 0, .025), uv, flip=True, crease=70)
        d == 0 and m.tube(np.r_[P[1:, 0], P[-1, 1:-1], P[1:, -1][::-1]]+V(0, 0, -.012), .012, 4, U['CHROM'], vm=None)
        # Gabel, Kotfluegel, Lenkkopf
        T(m, [(0, .98, .40), (0, .60, .53), (0, .40, .62)][::1 if d < 2 else 2], .035, L, (8, 4, 3)[d]); d < 2 and T(m, [(.065, .46, .58), (.065, .23, zf)], .018, 'CHROM', (5, 3)[d])
        t = np.radians(np.linspace(-35, 125, (8, 4, 3)[d])); b = np.linspace(-1, 1, (5, 3, 2)[d]); P = np.array([[(.075*u, R+(.285-.05*u*u)*np.cos(q), zf-(.285-.05*u*u)*np.sin(q-.6)) for u in b] for q in t]); r = U[L]; d < 2 and m.grid(P, [[(lerp(r[0], r[2], .5+.4*u), lerp(r[1], r[3], i/len(t))) for u in b] for i in range(len(t))], mat=1, crease=70)
        d < 2 and loft(m, [(.30, 0, 1.04, .07, .06), (.36, 0, 1.05, .11, .09), (.47, 0, 1.04, .10, .085)] if d == 0 else [(.31, 0, 1.04, .09, .08), (.47, 0, 1.04, .10, .085)], U[L], (10, 6, 4)[d], 2.3); m.lathe([(.082, 0), (.078, .015), (0, .035)], (10, 6, 4)[d], U['LICHT'], (0, 0, 0)) if False else 0
        h = Mesh(); h.lathe([(.086, 0), (.080, .02), (.05, .035), (0, .04)] if d == 0 else [(.085, 0), (0, .04)], (12, 6, 3)[d], U['LICHT']); m.join(h, RX(90), (0, 1.04, .465))
        T(m, [(-.33, 1.09, .27), (-.18, 1.10, .33), (0, 1.09, .36), (.18, 1.10, .33), (.33, 1.09, .27)] if d == 0 else [(-.33, 1.09, .27), (.33, 1.09, .27)], .014 if d == 0 else .02, 'CHROM', (6, 3, 3)[d])
        if d < 2: [T(m, [(s*.22, 1.095, .315), (s*.345, 1.09, .262)], .021, 'SCHWARZ', (6, 3)[d], caps=(1, 1)) for s in (-1, 1)]
        loft(m, [(-.86, 0, .81, .10, .035), (-.80, 0, .82, .14, .055), (-.45, 0, .805, .15, .055), (-.16, 0, .79, .10, .045), (-.10, 0, .775, .06, .025)] if d == 0 else [(-.86, 0, .81, .13, .05), (-.12, 0, .79, .11, .045)], U['LEDER'], (12, 6, 4)[d], 2.8)
        if d == 0:
            for s in (-1, 1): T(m, [(s*.16, 1.10, .33), (s*.22, 1.24, .32), (s*.27, 1.30, .31)], .007, 'CHROM', 4); q = Mesh(); q.lathe([(.055, 0), (.05, .02), (0, .025)], 9, U['CHROM']); q.lathe([(0, -.002), (.052, -.001)], 9, U['GLAS']); m.join(q, RX(90), (s*.29, 1.33, .315)); loft(m, [(-.80, s*.20, .54, .02, .09), (-.62, s*.215, .55, .03, .135), (-.40, s*.215, .55, .03, .13), (-.24, s*.18, .53, .02, .08)], U[CR], 8, 2.4); m.box((s*.15, .87, .46), (.05, .035, .03), U['ORANGE'], 1)
            m.box((0, .60, -.985), (.11, .07, .03), U['RUECK'], .11, .008); m.box((0, .42, -.93), (.18, .12, .012), U['CREME'], 1); T(m, [(.13, .22, -.30), (.16, .20, -.55), (.16, .24, -.98)], [.022, .035, .032], 'CHROM', 7, caps=(1, 1)); T(m, [(-.10, .27, -.05), (-.17, .02, -.12)], .012, 'CHROM', 4); T(m, [(-.13, .84, -.84), (-.13, .93, -.95), (.13, .93, -.95), (.13, .84, -.84)], .010, 'CHROM', 5); m.box((0, .87, -.93), (.24, .015, .17), U['CHROM'], 1); m.box((.0, .30, zr+.03), (.26, .16, .22), U['SCHWARZ'], 1); loft(m, [(-1.06, 0, 1.0, .15, .11), (-.82, 0, 1.0, .15, .11)], U['LEDER'], 10, 5)
        return m
    def dreirad(d):
        m = Mesh(); C = 'CREME'; n = (16, 8, 6)[d]; R = .24; rad(m, (0, R, 1.12), R, .13, d); [rad(m, (s*.56, R, -.92), R, .14, d) for s in (-1, 1)]
        # Kabine
        S = [(.28, 0, .93, .60, .56), (.34, 0, .945, .63, .60), (.80, 0, .94, .63, .60), (.98, 0, .90, .62, .56), (1.16, 0, .78, .58, .44), (1.32, 0, .66, .48, .30), (1.42, 0, .60, .32, .18)]; S = S if d == 0 else (S[::2] if d == 1 else [S[0], S[3], S[6]]); 
        loft(m, S, U[C], n, 4.2, caps=(1, 1))
        G = U['GLAS']  # Scheiben knapp vor der Huelle
        if d < 2:
            vz = np.linspace(.8, 1.42, 300); SY, SW, SH = [np.interp(vz, [q[0] for q in S], [q[i] for q in S]) for i in (2, 3, 4)]
            def zf(x, y): return vz[np.flatnonzero((np.abs(x) < SW) & (SY+SH*np.maximum(1-np.abs(x/SW)**4.2, 0)**(1/4.2) >= y))[-1]]
            gn = (4, 2)[d]; PW = np.array([[(x_, y_, zf(x_, y_)+.014) for x_ in np.linspace(-1, 1, gn+1)*lerp(.47, .42, t)] for t, y_ in zip(np.linspace(0, 1, gn+1), np.linspace(.95, 1.35, gn+1))]); m.grid(PW, [[(lerp(G[0], G[2], i/gn), lerp(G[3], G[1], j/gn)) for i in range(gn+1)] for j in range(gn+1)], crease=80); rahm = np.r_[PW[0], PW[1:, -1], PW[-1, ::-1][1:], PW[::-1, 0][1:]]; m.quad((-.42, 1.02, .272), (-.42, 1.38, .272), (.42, 1.38, .272), (.42, 1.02, .272), G) if False else m.quad((.42, 1.02, .272), (-.42, 1.02, .272), (-.42, 1.38, .272), (.42, 1.38, .272), G)
            for s in (-1, 1): P = [(s*.642, .95, .92), (s*.642, .95, .42), (s*.622, 1.36, .44), (s*.622, 1.36, .84)]; m.quad(*(P if s > 0 else [P[1], P[0], P[3], P[2]]), G)
        if d == 0:
            for s in (-1, 1):
                m.box((s*.631, .70, .385), (.012, .48, .012), U['SCHWARZ'], 1); m.box((s*.627, .68, .95), (.012, .44, .012), U['SCHWARZ'], 1); m.box((s*.65, .86, .48), (.02, .025, .10), U['CHROM'], 1); q = Mesh(); q.lathe([(.095, 0), (.09, .025), (.055, .045), (0, .05)], 12, U['LICHT']); torus(q, (0, .005, 0), .097, .014, 12, 4, U['CHROM']); m.join(q, RX(82), (s*.36, .67, 1.375)) ; m.box((s*.50, .50, 1.30), (.09, .05, .04), U['ORANGE'], 1); T(m, [(s*.62, 1.05, .98), (s*.76, 1.12, 1.0)], .010, 'CHROM', 4); m.box((s*.80, 1.14, 1.0), (.11, .16, .03), U['SCHWARZ'], 1, .01); m.box((s*.80, 1.14, .984), (.09, .14, .004), G, .14, skip='Z')
            T(m, [(-.42, .40, 1.36), (0, .38, 1.47), (.42, .40, 1.36)], .028, 'CHROM', 6, caps=(1, 1)); T(m, PW[0:3, 2]+V(0, .01, .012), .007, 'SCHWARZ', 3); T(m, rahm[::2] if False else rahm, .013, 'SCHWARZ', 3); m.box((0, .56, 1.43), (.30, .08, .02), U['CREME'], 1)
        # Fahrgestell, Pritsche
        m.box((0, .36, -.45), (.7, .12, 1.95), U['SCHWARZ'], 1, skip='' if d == 0 else 'xXzZ') if d < 2 else 0; W, L = 1.30, 1.62; z0 = -.62
        m.box((0, .505, z0), (W, .05, L), U['HOLZ'], 1.7) if d < 2 else m.box((0, .68, z0), (W, .4, L), U[C], 2, skip='yZ')
        for s in (-1, 1) if d < 2 else (): m.box((s*W/2, .70, z0), (.035, .36, L), U[C], 2, skip='y')
        for e in (-1, 1) if d < 2 else (): m.box((0, .70, z0+e*L/2), (W+.035, .36, .035), U[C], 2, skip='y')
        if d == 0:
            for s in (-1, 1): m.box((s*(W/2+.012), .89, z0), (.05, .025, L+.05), U[C], 2); [m.box((s*(W/2+.024), .70, z0+q), (.02, .34, .05), U[C], 1) for q in (-.5, .5)]; m.box((s*.5, .47, z0-L/2-.03), (.13, .08, .03), U['RUECK'], .13)
            for s in (-1, 1):  # Kotfluegel
                t = np.radians(np.linspace(-80, 80, 7)); P = np.array([[(s*(.56+u), R+.30*np.cos(q), -.92+.30*np.sin(q)) for u in (-.09, .11)] for q in t]); r = U['SCHWARZ']; m.grid(P, [[(r[0], r[1]), (r[2], r[3])]]*len(t), mat=1)
        # Ladung: Kisten mit Obst und Plane
        rg = np.random.default_rng(2)
        if d == 0:
            for x, z, y in ((-.34, -.25, 0), (.32, -.25, 0), (-.34, -.75, 0), (.32, -.75, 0), (-.05, -.42, .26)):
                m.box((x, .66+y, z), (.56, .24, .40), U['HOLZ'], .8, .008, RY(rg.uniform(-5, 5)), skip='y'); m.box((x, .74+y, z), (.50, .10, .34), U['ORANGE'], .5, C=(.95, .9, .5) if x > 0 else (1, .75, .7), skip='y'); [m.lathe([(0, -.045), (.045, 0), (0, .045)], 5, U['ORANGE'], (x+a, .775+y, z+b), C=(.95, .9, .5) if x > 0 else (1, .75, .7)) for a in (-.17, 0, .17) for b in (-.09, .09)] if (y or z < -.5) and x > -.2 else 0
            loft(m, [(-1.32, 0, .66, .5, .14), (-1.02, .02, .68, .5, .17)], U['PLANE'], 10, 2.6)
        elif d == 1: m.box((0, .72, -.5), (1.2, .30, .95), U['HOLZ'], 1.2, skip='y')
        return m
    def rad_(d):
        m = Mesh(); R = .34; zf, zr = .54, -.52; [rad(m, (0, R, z), R, .042, d, True) for z in (zf, zr)]; L = 'BLAU'; n = (7, 4, 3)[d]; bb = (0, .30, -.09); so = (0, .80, -.26); hd = (0, .88, .30); hu = (0, .72, .35)
        T(m, [bb, so if d < 2 else (0, .95, -.31)], .017, L, n); T(m, [bb, (0, .42, .08), (0, .60, .24), hu] if d == 0 else [bb, hu], .019, L, n); T(m, [(0, .60, -.19), (0, .60, .02), (0, .70, .20), (0, .80, .325)] if d == 0 else [(0, .6, -.19), (0, .8, .32)], .015, L, n) if d < 2 else 0; d < 2 and T(m, [hu, hd], .021, L, n)
        for s in ((-1, 1) if d < 2 else (0,)): T(m, [bb, (s*.05, R, zr)], .010, L, n); d < 2 and T(m, [(0, .74, -.24), (s*.05, R, zr)], .008, L, n); T(m, [(s*.02, .72, .35), (s*.05, .56, .42), (s*.05, R, zf)] if d == 0 else [(0, .72 if d == 1 else 1.0, .35 if d == 1 else .27), (s*.05, R, zf)], .012, L, n)
        if d < 2: T(m, [so, (0, .93, -.305)], .013, 'CHROM', n); T(m, [hd, (0, .98, .28)], .013, 'CHROM', n)
        else: m.quad((-.09, .96, -.43), (.09, .96, -.43), (.03, .955, -.12), (-.03, .955, -.12), U['LEDER'], mat=1)
        d < 2 and loft(m, [(-.44, 0, .955, .09, .03), (-.36, 0, .96, .10, .038), (-.24, 0, .95, .045, .03), (-.13, 0, .945, .022, .022)] if d == 0 else [(-.43, 0, .955, .1, .035), (-.13, 0, .945, .03, .025)], U['LEDER'], (10, 5, 4)[d], 2.4)
        T(m, [(-.29, 1.03, .08), (-.27, 1.04, .18), (-.12, 1.0, .29), (0, .985, .285), (.12, 1.0, .29), (.27, 1.04, .18), (.29, 1.03, .08)] if d == 0 else [(-.29, 1.03, .1), (0, 1.0, .29), (.29, 1.03, .1)], .011 if d == 0 else .015, 'CHROM', n)
        if d == 0:
            [T(m, [(s*.275, 1.035, .16), (s*.292, 1.03, .06)], .017, 'LEDER', 6, caps=(1, 1)) for s in (-1, 1)]
            for z, a0, a1 in ((zr, -95, 40), (zf, -75, 30)): t = np.radians(np.linspace(a0, a1, 9)); P = np.array([[(u, R+(.372-abs(u)*.3)*np.cos(q), z+(.372-abs(u)*.3)*np.sin(q)) for u in (-.03, 0, .03)] for q in t]); r = U[L]; m.grid(P, [[(lerp(r[0], r[2], u), lerp(r[1], r[3], i/8)) for u in (0, .5, 1)] for i in range(9)], mat=1, crease=80)
            m.box((0, .735, -.56), (.14, .015, .34), U['CHROM'], 1); [T(m, [(s*.06, .73, -.68), (s*.055, .36, zr)], .006, 'CHROM', 4) for s in (-1, 1)]; torus(m, (.045, .30, -.09), .085, .008, 14, 4, U['CHROM'], ax='x'); [T(m, [(s*.05, .30, -.09), (s*.06, .30-s*.15, -.09+s*.06)], .009, 'CHROM', 4) or m.box((s*.105, .30-s*.15, -.09+s*.06), (.09, .02, .065), U['SCHWARZ'], 1) for s in (-1, 1)]; m.box((.055, .32, -.31), (.018, .10, .50), U[L], 1, .006)
            c = Mesh(); a = np.linspace(0, 2*np.pi, 13); P = np.array([[(w*np.sign(np.cos(t))*abs(np.cos(t))**.6, y, l*np.sign(np.sin(t))*abs(np.sin(t))**.6) for t in a] for w, l, y in ((.13, .10, 0), (.17, .13, .22))]); K = U['KORB']; c.grid(P, [[(lerp(K[0], K[2], (j*2/12) % 1.0001), lerp(K[3], K[1], v)) for j in range(13)] for v in (0, 1)], mat=1, flip=True); c.quad((-.12, .01, .09), (.12, .01, .09), (.12, .01, -.09), (-.12, .01, -.09), K); torus(c, (0, .22, 0), .15, .012, 12, 4, K); m.join(c, None, (0, .82, .47)); T(m, [(0, .82, .42), (0, .76, .36)], .010, 'CHROM', 4)
            q = Mesh(); q.lathe([(.04, 0), (.035, .02), (0, .03)], 9, U['LICHT']); q.lathe([(0, -.05), (.03, -.035), (.042, 0)], 9, U['CHROM']); m.join(q, RX(90), (0, .74, .44)); m.box((0, .66, -.885+.0), (.05, .06, .02), U['RUECK'], .06); T(m, [(-.04, .29, -.15), (-.16, .01, -.08)], .009, 'CHROM', 4)
        elif d == 1: m.box((0, .93, .47), (.32, .22, .24), U['KORB'], .3)
        return m
    for n, f in (('scooter', roller), ('threewheeler', dreirad), ('bicycle', rad_)): emit('HA-055', n, 1, f, M, (2000, 500, 80))
JOBS = [ha060, ha055]
if __name__ == '__main__':
    for j in JOBS:
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
