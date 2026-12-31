"""Kacheln: aus echter Geometrie von oben gezeichnet oder berechnet."""
from laub import *
import blend, sys
from multiprocessing import Pool
def top(T, L, w=1024, Lz=None, h=None, sky=1.05, spp=28, passes=('color', 'normal')):
    Lz = Lz or L; T = wrap(T, L, Lz); return blend.ortho(T[0], T[1], T[2], -L/2, L/2, -Lz/2, Lz/2, w, h or w, 'top', spp, passes, sun=0, sky=sky)
def ground(L, seed, cs, h=.03, n=160, Lz=None, f=5):
    Lz = Lz or L; nz = int(n*Lz/L); H = tfbm(nz, n, max(1, int(f*Lz/L)), f, seed, 5); K = tfbm(nz, n, max(1, int(9*Lz/L)), 9, seed+3, 5); X, Z = np.meshgrid(np.linspace(-L/2, L/2, n+1), np.linspace(-Lz/2, Lz/2, nz+1)); H = np.pad(H, ((0, 1), (0, 1)), 'wrap'); K = np.pad(K, ((0, 1), (0, 1)), 'wrap')
    m = Mesh().grid(np.stack([X, (H-.5)*h, Z], -1), np.zeros((nz+1, n+1, 2))).parts[0]; F = m['F'][:, ::-1]; return m['P'], F, ramp(ss(.3, .7, K), *cs).reshape(-1, 3), lambda x, z: ndi.map_coordinates((H-.5)*h, [(np.asarray(z)+Lz/2)/Lz*nz, (np.asarray(x)+L/2)/L*n], order=1, mode='wrap')
def out(aid, name, o, ver=1, r0=.85, r1=.08, alpha=None, match=None, nk=.75, sat=1., con=1.):
    F = o['color'][..., :3]
    if match is not None:  # mittlere Farbe auf Zielton ziehen
        t = col(match); m = F.reshape(-1, 3).mean(0); g = F.mean(-1, keepdims=True); F = g+(F-g)*sat; F = F*(t/F.reshape(-1, 3).mean(0)); F = t+(F-t)*con; F = np.where(F > .72, .72+(F-.72)*.35, F).clip(0, 1)
    N = o['normal'][..., :3]*2-1; N[..., :2] *= nk; N = unit(N)*.5+.5; H = o.get('height'); R = np.clip(r0-r1*cavity(F.mean(-1), 6), 0, 1); b = f'{folder(aid)}/{slug(aid)}_{name}_v{ver}_'
    save(b+'f.png', F if alpha is None else np.dstack([F, alpha])); save(b+'n.png', N); save(b+'r.png', R)
def grass_field(rng, L, n, h, cols, hf=lambda x, z: 0*x, lean=55, w=.018, Lz=None, dens=None):
    Lz = Lz or L; L_ = []
    for k in range(6):
        m = n//6; x = rng.uniform(-L/2, L/2, m); z = rng.uniform(-Lz/2, Lz/2, m)
        if dens is not None: q = rng.random(m) < dens(x, z); x, z = x[q], z[q]; m = len(x)
        c = cols[rng.integers(len(cols))]; T = blade(col(c)*.55, col(c)*1.12, w, rng.uniform(.6, 1.7), 5); yaw = rng.uniform(0, 360, m); R = euler(yaw, 0*yaw, 0*yaw)
        tl = np.radians(np.clip(rng.normal(lean, 18, m), 5, 85)); a = np.radians(yaw); d = np.stack([np.sin(tl)*np.cos(a), np.cos(tl), np.sin(tl)*np.sin(a)], 1); X = unit(np.cross(d, (0, 1, 0))); R = np.stack([X, d, np.cross(X, d)], 2)
        s = h*rng.lognormal(0, .3, m); L_.append(inst(T, R, np.c_[x, hf(x, z)-.005, z], s, hue(None, rng, m, .16, .07)))
    return cat(L_)
def leaves(rng, L, n, size, kinds, cols, hf, y=(0, .03), tilt=16, Lz=None, dens=None):
    Lz = Lz or L; L_ = []
    for k in range(10):
        m = max(1, n//10); x = rng.uniform(-L/2, L/2, m); z = rng.uniform(-Lz/2, Lz/2, m)
        if dens is not None: q = rng.random(m) < dens(x, z); x, z = x[q], z[q]; m = len(x)
        if not m: continue
        T = leaf(kinds[rng.integers(len(kinds))], col(cols[rng.integers(len(cols))]), rng, rng.uniform(-.35, .3)); s = size*rng.uniform(.65, 1.2, m); L_.append(inst(T, euler(rng.uniform(0, 360, m), rng.normal(0, tilt, m), rng.uniform(0, 360, m)), np.c_[x, hf(x, z)+rng.uniform(*y, m), z], s, hue(None, rng, m, .15, .07)))
    return cat(L_)
def stones(rng, L, sizes, cols, hf, flat=(1, .7, 1), sink=.25, Lz=None, n=2, dens=None, xz=None):
    Lz = Lz or L; L_ = []; sizes = np.asarray(sizes)
    for k in range(8):
        s = sizes[k::8]; m = len(s)
        x, z = (rng.uniform(-L/2, L/2, m), rng.uniform(-Lz/2, Lz/2, m)) if xz is None else (xz[k::8, 0], xz[k::8, 1])
        if dens is not None: q = rng.random(m) < dens(x, z); x, z, s = x[q], z[q], s[q]; m = len(s)
        if not m: continue
        T = rock(rng, n, rng.integers(6, 12), (1, 1, 1), .05, col(cols[rng.integers(len(cols))])); R = np.array([RY(a)@RX(b)@RZ(c) for a, b, c in rng.uniform(0, 360, (m, 3))]); R = np.diag(flat)[None]@R
        L_.append(inst(T, R, np.c_[x, hf(x, z)+s*(.5-sink)*flat[1], z], s, hue(None, rng, m, .09, .03)))
    return cat(L_)
def facets(h, w, n, seed, metric, warp, tilt):
    """Schief stehende Bruchflaechen: jede Zelle eine geneigte Ebene, kachelbar."""
    rng = np.random.default_rng(seed); pts = rng.random((n, 2)); d, i = voronoi(h, w, pts, 2, True, metric); y, x = np.mgrid[0:h, 0:w]
    X = ((x+.5)/w+(tfbm(h, w, 5, 5, seed+1, 4)-.5)*warp) % 1; Y = ((y+.5)/h+(tfbm(h, w, 5, 5, seed+2, 4)-.5)*warp) % 1; ix, iy = (X*w).astype(int) % w, (Y*h).astype(int) % h
    e = (d[..., 1]-d[..., 0])[iy, ix]; c = i[..., 0][iy, ix]; g = rng.normal(0, tilt, (n, 2)); dx = (X-pts[c, 0]+.5) % 1-.5; dy = (Y-pts[c, 1]+.5) % 1-.5
    return rng.random(n)[c]+dx*g[c, 0]+dy*g[c, 1], e, c
def st002():
    """Kalkfels v2: mehr Kontrast, schraege Schichten, senkrechte Kluefte, gebrochene Flaechen."""
    n = 1024; y, x = np.mgrid[0:n, 0:n]/n; w1 = tfbm(n, n, 3, 3, 1, 5)-.5; fine = tfbm(n, n, 28, 28, 5, 6); mid = tfbm(n, n, 7, 9, 6, 6)
    h1, e1, c1 = facets(n, n, 26, 201, (2.4, 1), .10, 2.2); h2, e2, c2 = facets(n, n, 150, 202, (1.7, 1), .05, 5.); h3, e3, _ = facets(n, n, 800, 203, (1.2, 1), .03, 9.)
    lay = y*7+x+w1*1.3; li = np.floor(lay); lf = lay-li; k = hashn(3, np.mod(li, 7)); step = lf*(.35+.5*k)-ss(.9, 1, lf)*(.35+.5*k)
    m1 = ss(.35, .65, tfbm(n, n, 4, 4, 31, 4)); m2 = ss(.4, .7, tfbm(n, n, 6, 6, 32, 4)); kl = (1-ss(0, .022, e1))*m1; kf = (1-ss(0, .010, e2))*m2; bd = np.exp(-((lf-.96)/.035)**2)*(.35+.65*m2)
    H = h1*16+h2*10+h3*3.2+step*16-kl*5-kf*2.5-bd*3+mid*9+fine*5
    cav = sum(cavity(H, q) for q in (3, 9, 26))/3; t = .42+.16*(h1-.5)+.10*(h2-.5)+.42*(mid-.5)+.30*(fine-.5)+.14*(k-.5)
    F = ramp(t*1.0, '6b655b', '8f887c', 'aea696', 'c8c0b0', 'dcd5c6'); warm = ss(.45, .7, tfbm(n, n, 3, 3, 15, 5)); F = lerp(F, F*[1.03, .985, .91], warm[..., None]*.9)
    F *= (1+.34*cav-.07*kl-.05*kf-.08*bd)[..., None].clip(.4, 1.3); st = ss(.52, .75, tfbm(n, n, 4, 60, 18, 4)); F *= (1-.13*st)[..., None]; li2 = ss(.60, .72, tfbm(n, n, 12, 12, 17, 5)); F = lerp(F, col('8f8f68')*(.7+.6*fine[..., None]), li2[..., None]*.28)
    b = 'stelvio/ST-002/st-002_limestone_v2_'; F = F*1.04; save(b+'f.png', F); save(b+'n.png', normal_from_height(ndi.gaussian_filter(H, .9, mode='wrap'), .5)); save(b+'r.png', .88-.08*cav+.05*kl)
CAL = ['a9a193', 'bdb5a6', '938c80', 'cbc3b4', 'b0a48f', '9b968c']
def st007(kind):
    rng = np.random.default_rng(31+kind); L = 3; g = ground(L, 5+kind, ('7d7466', 'a39a89', 'b9b09f'), .04)
    if kind == 0: s = np.r_[rng.uniform(.018, .04, 9000), rng.uniform(.04, .09, 900)]
    else: s = np.r_[rng.uniform(.03, .06, 4200), rng.uniform(.07, .14, 1100), rng.uniform(.14, .24, 120)]
    out('ST-007', ('fine', 'coarse')[kind], top(cat([g[:3], stones(rng, L, s/1.6, CAL, g[3], (1, .75, 1), .15, n=1 if kind == 0 else 2)]), L), match='a59d90', nk=.8)
GR = ['5f7a2c', '6f8a34', '839a40', '55702a', '7b8c3a', '94a04a']
def st008(kind):
    rng = np.random.default_rng(41+kind); L = 4; g = ground(L, 9+kind, ('3f3a20', '4c4a26', '565c2a') if kind == 0 else ('6a5a40', '8a7a5a', '7d7a48'), .06); D = tfbm(256, 256, 4, 4, 50+kind, 4)
    den = lambda lo, hi: (lambda x, z: ss(lo, hi, D[((z/L+.5)*255).astype(int) % 256, ((x/L+.5)*255).astype(int) % 256])*(.55 if kind == 0 else .8)+(.45 if kind == 0 else .2))
    c = GR if kind == 0 else ['8f8a48', 'a39a58', '7c8040', 'b3a566', '6f7a38', '98864a']; A = [g[:3], grass_field(rng, L, 120000 if kind == 0 else 80000, .11, c, g[3], 52, .05, dens=den(.25, .45) if kind == 0 else den(.38, .55)), leaves(rng, L, 1500, .05, ['round', 'laurel'], ['5c7430', '4a6428', '6f8440'], g[3], (.005, .03), 25)]
    A.append(stones(rng, L, rng.uniform(.02, .05, 60) if kind == 0 else np.r_[rng.uniform(.015, .05, 900), rng.uniform(.05, .13, 90)], CAL, g[3], (1, .7, 1), .3))
    out('ST-008', ('lush', 'dry_stony')[kind], top(cat(A), L, sky=1.15), match=('77853d', '938a57')[kind], r0=.9, nk=.6, sat=.8, con=.72)
LB = ['b5551e', 'c8742a', '8a4a24', 'a8622c', 'd29a3c', '6f3f22', '9c3c1c', 'c08a3a', '7a5230']
def he022(kind):
    rng = np.random.default_rng(51+kind); L = 3; g = ground(L, 13+kind, ('33261a', '4a3724', '4d4226'), .05); D = tfbm(256, 256, 3, 3, 60, 4); f = lambda x, z: D[((z/L+.5)*255).astype(int) % 256, ((x/L+.5)*255).astype(int) % 256]
    A = [g[:3]]
    if kind == 1: A += [grass_field(rng, L, 90000, .04, ['5a7a24', '6f8f2c', '48681e'], g[3], 45, .13, dens=lambda x, z: ss(.40, .52, f(x, z)))]
    dn = None if kind == 0 else (lambda x, z: 1-.85*ss(.45, .6, f(x, z)))
    A += [leaves(rng, L, 3800 if kind == 0 else 1900, .115, ['oak', 'oak', 'maple', 'beech', 'beech', 'birch'], LB, g[3], (.004, .045), 17, dens=dn)]
    for _ in range(40): a = rng.uniform(0, 6.28); p = rng.uniform(-L/2, L/2, 2); q = Mesh().tube([(p[0], .05, p[1]), (p[0]+.11*np.cos(a), .055, p[1]+.11*np.sin(a)), (p[0]+.2*np.cos(a+.3), .05, p[1]+.2*np.sin(a+.3))], [.006, .005, .002], 5).parts[0]; A.append((q['P'], q['F'], np.tile(col('5a4430'), (len(q['P']), 1))))
    out('HE-022', ('dense', 'moss')[kind], top(cat(A), L, sky=1.1), match=('8a5a30', '7a6434')[kind], r0=.82, nk=.7, sat=.78, con=.82)
def he023():
    rng = np.random.default_rng(61); L = 4; g = ground(L, 17, ('4a3c24', '66542f', '6a6a34'), .05)
    A = [g[:3], grass_field(rng, L, 70000, .1, ['8a8038', 'a08c40', '6f7a30', 'b39a50', '7d8636', '94803a'], g[3], 55, .045), leaves(rng, L, 260, .085, ['oak', 'maple', 'birch', 'beech'], LB, g[3], (.03, .06), 20)]
    out('HE-023', 'meadow', top(cat(A), L, sky=1.15), match='8a7a3c', r0=.9, nk=.6, sat=.85, con=.75)
def he026():
    rng = np.random.default_rng(71); L = 1; n = 200; g = ground(L, 19, ('2f3d12', '3d4f18', '4a5a20'), .1, n, f=6)
    st = [(blade(col(c)*.5, col(c)*1.15, .10, .9, 4), c) for c in ('5f7d1e', '7a9a28', '4d6a1a', '8fa838')]; A = [g[:3]]
    for T, c in st:
        m = 9500; x, z = rng.uniform(-.5, .5, (2, m)); a = rng.uniform(0, 2*np.pi, m); t = np.radians(rng.uniform(5, 60, m)); d = np.stack([np.sin(t)*np.cos(a), np.cos(t), np.sin(t)*np.sin(a)], 1); X = unit(np.cross(d, (0, 1, .01))); A.append(inst(T, np.stack([X, d, np.cross(X, d)], 2), np.c_[x, g[3](x, z)-.003, z], rng.uniform(.014, .03, m), hue(None, rng, m, .14, .05)))
    out('HE-026', 'moss', top(cat(A), L, 512), match='66772f', r0=.95, nk=.6, sat=.85, con=.6)
def ge021(kind):
    """Bankett 4 x 1,2 m; Bild oben = Fahrbahnkante, unten = Bewuchs. Nahtlos laengs."""
    rng = np.random.default_rng(81+kind); L, Lz = 4, 1.2; g = ground(L, 23+kind, [('7d7466', 'a39a89', '8a7a5c'), ('4a3826', '6a5236', '5a4a30'), ('9a8560', 'b5a078', 'a08a62')][kind], .03, 240, Lz)
    e = tfbm(64, 256, 1, 8, 90+kind, 4)[0]; wob = lambda x: (e[((x/L+.5)*255).astype(int) % 256]-.5)*.35; v = lambda x, z: z/Lz+.5+wob(x)
    sc = [CAL, ['8d8478', '6f675c', 'a39a8a'], ['c2b28e', 'a8987a', 'd0c4a4']][kind]
    A = [g[:3], stones(rng, L, np.r_[rng.uniform(.01, .028, 6500), rng.uniform(.03, .055, 260)]/1.5, sc, g[3], (1, .7, 1), .2, Lz, 1, lambda x, z: (1-ss(.42, .75, v(x, z)))*.95+.05)]
    gc = [GR, ['7d8636', '94803a', '8a8038', '6f7a30'], ['b3a566', 'a39a58', 'c0ae70', '8f8a48']][kind]; A.append(grass_field(rng, L, 34000, .085, gc, g[3], 50, .05, Lz, lambda x, z: ss(.5, .8, v(x, z))))
    if kind == 1: A.append(leaves(rng, L, 420, .09, ['oak', 'maple', 'beech', 'birch'], LB, g[3], (.02, .05), 18, Lz))
    o = top(cat(A), L, 1024, Lz, 512, 1.12); yy = (np.arange(512)+.5)/512; ed = tfbm(512, 1024, 6, 20, 95+kind, 5); al = ss(.0, .13, yy[:, None]+(ed-.5)*.16)*ss(0, .10, 1-yy[:, None]+(ed-.5)*.13)
    out('GE-021', ('alpine', 'forest', 'dry')[kind], o, alpha=al, nk=.7, sat=.85, con=.85, match=('8c8560', '7b6a42', 'a8976a')[kind])
def he024():
    """Vier Streifen 3 x 0,8 m, je 1024x256; unten im Streifen dichter."""
    rng = np.random.default_rng(91); L, Lz = 3, .8; F = np.zeros((1024, 1024, 4))
    for k in range(4):
        n = (150, 260, 420, 640)[k]; Q = leaves(rng, L, n, .095, ['maple', 'oak', 'maple', 'beech', 'birch'], LB+['d8501e', 'e0a030', 'c23c18'], lambda x, z: 0*x, (0, .02), 13, Lz-.12, lambda x, z: (z/Lz+.5)**1.6*.95+.05)
        P = Q[0]; P = wrap(Q, L, 99, .3); o = blend.ortho(*P, -L/2, L/2, -Lz/2, Lz/2, 1024, 273, 'top', 48, ('color',), sun=0, sky=1.1)['color'][8:264]; o = bleed(o); o[:8, :, 3] = 0; o[-8:, :, 3] = 0; F[k*256:(k+1)*256] = o
    F[..., 3] = ss(.3, .7, F[..., 3]); save('herbstwald/HE-024/he-024_strips_v1_f.png', F)
def bricks(w, h, rows, bw, seed, jit=.35, off=.5, rowj=.12):
    """Quaderverband, waagerecht kachelbar. Liste (x0,x1,y0,y1) 0..1 je Stein; y nach unten."""
    rng = np.random.default_rng(seed); ys = np.cumsum(np.r_[0, 1+rng.uniform(-rowj, rowj, rows)]); ys /= ys[-1]; out_ = []; prev = 0
    for r in range(rows):
        n = max(2, int(round(1/bw))); xs = np.cumsum(1+rng.uniform(-jit, jit, n)); xs /= xs[-1]; xs = xs-xs[-1]; s = (r % 2)*.5/n+rng.uniform(0, .25/n); xs = np.r_[0, xs[:-1]+1] if False else np.r_[0, np.cumsum(np.diff(np.r_[xs, xs[0]+1]))]+s
        out_ += [(a, b, ys[r], ys[r+1]) for a, b in zip(xs[:-1], xs[1:])]
    return out_
def ashlar(w, h, B, seed, cs, gap=.004, asp=1., rnd=.012, rough=8., bump=14, cr=.012):
    """Zeichnet Quader mit Verwitterung. asp = Breite/Hoehe in Metern. F,H,Maske,Nummer"""
    y, x = np.mgrid[0:h, 0:w]; x = (x+.5)/w; y = (y+.5)/h; wx = (tfbm(h, w, 12, 12, seed, 4)-.5)*.016; wy = (tfbm(h, w, 12, 12, seed+1, 4)-.5)*.016*asp; X, Y = (x+wx) % 1, y+wy; D = np.full((h, w), -1.); I = np.zeros((h, w), int)
    for k, (a, b, c, d) in enumerate(B):
        for s in (-1, 0, 1):
            if b+s < -.02 or a+s > 1.02: continue
            u = np.abs(X-s-(a+b)/2)-(b-a)/2+cr; v = np.abs(Y-(c+d)/2)/asp-(d-c)/2/asp+cr; q = cr-np.hypot(np.maximum(u, 0), np.maximum(v, 0))-np.minimum(np.maximum(u, v), 0); m = q > D; D = np.where(m, q, D); I = np.where(m, k, I)
    r = np.random.default_rng(seed+5); br = r.random(len(B)); e = ss(gap*.5, gap*.5+rnd, D); n1 = tfbm(h, w, 10, int(10*asp), seed+2, 6); n2 = tfbm(h, w, 40, int(40*asp), seed+3, 4)
    H = e*bump+br[I]*5+n1*rough*1.6+n2*rough*.7; F = ramp(.15+.55*br[I]+.4*(n1-.5)+.3*(n2-.5), *cs); wm = r.normal(0, .03, (len(B), 1))*[1, 0, -1]; F = F*(1+wm[I]); F *= (.52+.48*e)[..., None]; F *= (1+.16*cavity(H, 8))[..., None]; return F, H, e, I
def ha023():
    """Kaimauer 6 x 3 m. Wasserlinie bei v=0,4; darunter nass und Algen."""
    w = h = 1024; B = bricks(w, h, 6, .19, 101, .3); F, H, e, I = ashlar(w, h, B, 102, ('857a69', 'a39783', 'bdb19b', 'd2c7b1'), .0015, 2, .006, cr=.008); y = (np.mgrid[0:h, 0:w][0]+.5)/h; n = tfbm(h, w, 6, 12, 105, 5); f2 = tfbm(h, w, 30, 60, 106, 4); yy = y+(n-.5)*.10
    wet = ss(.33, .43, yy); alg = ss(.36, .47, yy)*(1-.6*ss(.62, .9, yy)); F = F*(1-.45*wet)[..., None]; F = lerp(F, col('3f4a22')*(.6+.9*f2[..., None]), (alg*ss(.35, .75, f2+.15*alg)*.8)[..., None]); F = lerp(F, col('2c3226')*(.7+.6*f2[..., None]), (ss(.6, .95, yy)*.6)[..., None])
    drip = ss(.62, .78, tfbm(h, w, 2, 60, 108, 3))*ss(.02, .1, y)*(1-ss(.25, .4, y)); F *= (1-.22*drip)[..., None]; bar = ss(.56, .68, tfbm(h, w, 60, 120, 109, 3))*np.exp(-((y-.40)/.035)**2); F = lerp(F, col('d8d4c4')*np.ones(3), (bar*.6)[..., None])
    b = 'hafenstadt/HA-023/ha-023_quay_v1_'; save(b+'f.png', F); save(b+'n.png', normal_from_height(ndi.gaussian_filter(H, .7, mode='wrap'), .5)); save(b+'r.png', .86-.42*wet+.12*alg); json.dump(B, open('/tmp/w/ha023.json', 'w'))
def st032():
    """Trockenmauer 4 x 4 m: grobe Quader, obere 12 % Decksteine."""
    w = h = 1024; B = [(a, b, .12+.88*c, .12+.88*d) for a, b, c, d in bricks(w, h, 8, .2, 111, .42, rowj=.3)]+[(i/4+.03, (i+1)/4+.03, 0, .115) for i in range(4)]; F, H, e, I = ashlar(w, h, B, 112, ('6e6a62', '8d877c', 'a69f92', 'c2baab'), .003, 1, .010, 11, 20, cr=.022)
    m = ss(.62, .78, tfbm(h, w, 8, 8, 115, 5)); f2 = tfbm(h, w, 40, 40, 116, 4); F = lerp(F, col('74783f')*(.6+.8*f2[..., None]), (m*.38)[..., None]); b = 'stelvio/ST-032/st-032_wall_v1_'; save(b+'f.png', F); save(b+'n.png', normal_from_height(ndi.gaussian_filter(H, .7, mode='wrap'), .5)); save(b+'r.png', .9-.05*cavity(H, 8))
JOBS = {'st002': st002, 'st007a': (st007, 0), 'st007b': (st007, 1), 'st008a': (st008, 0), 'st008b': (st008, 1), 'he022a': (he022, 0), 'he022b': (he022, 1), 'he023': he023, 'he026': he026, 'ge021a': (ge021, 0), 'ge021b': (ge021, 1), 'ge021c': (ge021, 2), 'he024': he024, 'ha023': ha023, 'st032': st032}
def go(k):
    blend.THREADS = 1; j = JOBS[k]
    try: j() if callable(j) else j[0](j[1])
    except Exception as ex: import traceback; traceback.print_exc()
if __name__ == '__main__':
    if sys.argv[1:2] == ['-1']: go(sys.argv[2])
    else:
        ks = [k for k in JOBS if len(sys.argv) < 2 or any(k.startswith(a) for a in sys.argv[1:])]; parallel(__file__, ks)
