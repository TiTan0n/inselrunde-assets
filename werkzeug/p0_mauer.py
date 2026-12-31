from fassade_uv import *
R15 = [f'hafenstadt/HA-015/limestone_{k}.png' for k in ('basecolor', 'normal_gl', 'roughness')]
KERB = {0: material('ha015_paving', *R15)}
R22 = 'hafenstadt/HA-022/ha-022_rubble_v1_'
WALL = {0: material('ha022_rubble', R22+'f.png', R22+'n.png', R22+'r.png'), 1: material('ha012_facade', F12+'f.png', F12+'n.png', F12+'r.png')}
G = lambda v: (v, v, v)
def profile_run(m, prof, x0, x1, uvbox, mat=0, C=None, f=None, ends=True, crease=35, seg=1):
    """Querschnitt (z,y) laengs x ziehen. f(x) -> (dz, dy)."""
    prof = np.asarray(prof, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]; X = np.linspace(x0, x1, seg+1); P = []; U = []
    for x in X:
        dz, dy = f(x) if f else (0, 0); P.append(np.stack([np.full(len(prof), x), prof[:, 1]+dy*np.clip(prof[:, 1]/max(prof[:, 1].max(), 1e-6), 0, 1), prof[:, 0]+dz], 1)); U.append(np.stack([np.full(len(prof), lerp(uvbox[0], uvbox[2], (x-x0)/(x1-x0))), lerp(uvbox[3], uvbox[1], L/L[-1])], 1))
    m.grid(np.array(P), np.array(U), flip=True, mat=mat, C=C, crease=crease)
    if ends:
        for s, i in ((0, 0), (1, -1)): q = prof; T = earclip(q[:, :1] if False else q[::1]); o = P[i]; F = T if s == 0 else T[:, ::-1]; m.add(o, F, np.stack([lerp(uvbox[0], uvbox[0]+.08, (q[:, 0]-q[:, 0].min())/.3), uvbox[3]-(q[:, 1]/3)], 1), mat=mat, C=C)
def fixw(m):  # Flaechen nach aussen drehen ist hier nicht noetig, nur Hoehenkorrektur
    return m
def kerb(d, kind):
    """Bordstein 1,5 m laengs X, Strassenseite +Z, Oberkante 0,14; Fuss 6 cm versenkt."""
    m = Mesh(); L = .75
    P = lambda h: [(.125, -.06), (.122, h-.035), (.105, h-.008), (.075, h), (-.125, h), (-.125, -.06)] if d == 0 else [(.125, -.06), (.12, h-.02), (.09, h), (-.125, h), (-.125, -.06)]
    st = [(-L, 0), (0, L)] if d == 0 else [(-L, L)]
    vs = [(.02, .06, .19, .2), (.25, .4, .42, .55)]
    if kind == 'straight' or kind == 'lowered':
        for i, (a, b) in enumerate(st):
            g = .004 if d == 0 else 0; f = None if kind == 'straight' else (lambda x: (0, 0)); p = P(.14 if kind == 'straight' else .04); profile_run(m, p, a+g, b-g, vs[i], C=G(1 if i == 0 else .95), ends=d == 0 or True)
        if d == 0: m.quad((-L, -.02, .118), (L, -.02, .118), (L, .1 if kind == 'straight' else .02, .11), (-L, .1 if kind == 'straight' else .02, .11), (.02, .06, .05, .07), C=G(.35))
    else:  # Ecke: Viertelbogen Radius 0,75 (Vorderkante), Mitte bei (-0.75,-0.75)
        n = 4 if d == 0 else 2; p = np.array(P(.14)); p = p if d == 0 else p[[0, 2, 3, 4]]; a = np.radians(np.linspace(0, 90, n+1)); Q = []; U = []
        for k, t in enumerate(a): r = .75+p[:, 0]; Q.append(np.stack([-.75+r*np.sin(t), p[:, 1], -.75+r*np.cos(t)], 1)); U.append(np.stack([np.full(len(p), .02+.17*2*k/n % .35), np.linspace(.2, .06, len(p))], 1))
        m.grid(np.array(Q), np.array(U), crease=35, flip=True)
        for q, fl in ((Q[0], 0), (Q[-1], 1)): T = earclip(p); m.add(q, T if not fl else T[:, ::-1], np.c_[p[:, 0]*.3+.1, .2-p[:, 1]*.3])
    return m
def rub(w, h, seed=0): o = np.random.default_rng(seed).random(2)*.4; return (o[0], o[1], o[0]+w/2, o[1]+h/2)
def wallbox(m, x0, x1, y0, y1, z0, z1, d, seed=0, skip='y', bulge=True, U0=0.):
    """Bruchsteinmauer mit leicht unruhiger Flaeche, UV in Weltmassen (2 m Kachel), laengs fortlaufend."""
    nx = max(1, int(round((x1-x0)/(.5 if d == 0 else 9)))); ny = 2 if d == 0 else 1; b = .02 if d == 0 and bulge else 0
    def face(o, u, v, lu, lv, nrm, n, k, uo):
        X, Y = np.meshgrid(np.linspace(0, 1, n+1), np.linspace(0, 1, k+1)); P = np.array(o)+X[..., None]*np.array(u)*lu+Y[..., None]*np.array(v)*lv; q = noise3(P.reshape(-1, 3)*[2.1, 2.7, 2.1]+seed, 3).reshape(X.shape)*b*((X > 0) & (X < 1) & (Y > 0) & (Y < 1)); m.grid(P+q[..., None]*np.array(nrm), np.stack([uo+X*lu/2, 1-(Y*lv+max(o[1], 0) if v[1] else Y*lv)/2], -1), crease=50)
    W, H, D = x1-x0, y1-y0, z1-z0
    if 'Z' not in skip: face((x0, y0, z1), (1, 0, 0), (0, 1, 0), W, H, (0, 0, 1), nx, ny, U0+x0/2)
    if 'z' not in skip: face((x1, y0, z0), (-1, 0, 0), (0, 1, 0), W, H, (0, 0, -1), nx, ny, U0-x1/2+.31)
    if 'X' not in skip: face((x1, y0, z1), (0, 0, -1), (0, 1, 0), D, H, (1, 0, 0), 1, ny, .1)
    if 'x' not in skip: face((x0, y0, z0), (0, 0, 1), (0, 1, 0), D, H, (-1, 0, 0), 1, ny, .6)
def caps_(m, x0, x1, y, z0, z1, d, n=None, th=.12, ov=.05, axis='x', skip=''):
    n = n or max(1, int(round((x1-x0)/1.0))); n = n if d == 0 else 1
    for i in range(n):
        a, b = lerp(x0, x1, i/n)+(.004 if d == 0 else 0), lerp(x0, x1, (i+1)/n)-(.004 if d == 0 else 0); c = ((a+b)/2, y+th/2, (z0+z1)/2); s = (b-a, th, z1-z0+2*ov)
        if axis == 'z': c = (c[2], c[1], c[0]); s = (s[2], s[1], s[0])
        m.box(c, s, STONE, 1.4, .014 if d == 0 else 0, mat=1, C=G([1, .94, .98, .9][i % 4]), skip=skip)
def seawall(d, kind):
    """3,0 m laengs X, 0,5 m dick, 0,9 m hoch. Wasserseite +Z."""
    m = Mesh(); T = .21; H = .78
    if kind in ('straight', 'end'):
        if d == 2: m.box((0, .45, 0), (3, .9, .5), (0, .55, 1, 1), 3., skip='y'); return m
        wallbox(m, -1.5, 1.5 if kind == 'straight' else 1.3, 0, H, -T, T, d, 1, 'yY'); caps_(m, -1.5, 1.5 if kind == 'straight' else 1.3, H, -T, T, d, skip='' if d == 0 else 'y')
        if kind == 'end': 
            m.box((1.24, .47, 0), (.52, .94, .58), STONE, 1.4, .02 if d == 0 else 0, mat=1, skip='y'); m.box((1.24, .99, 0), (.62, .1, .68), STONE, 1.4, .02 if d == 0 else 0, mat=1, C=G(.95))
    elif kind == 'steps':  # Oeffnung 1,6 m, Stufen fuehren zum Wasser hinunter
        if d == 2:
            for s in (-1, 1): m.box((s*1.15, .45, 0), (.7, .9, .5), (0, .55, .3, 1), 1.2, skip='y')
            m.quad((-.8, -.9, 1.5), (.8, -.9, 1.5), (.8, 0, 0), (-.8, 0, 0), STONE, mat=1); return m
        for s in (-1, 1):
            a, b = sorted((s*.8, s*1.5)); wallbox(m, a, b, 0, H, -T, T, d, 2+s, 'yY'); caps_(m, a, b, H, -T, T, d, 1)
        n = 5 if d == 0 else 2
        for i in range(n): dz = 1.5/n; dy = .9/n; m.box((0, -(i+1)*dy+dy/2-.0, i*dz+dz/2), (1.6, dy, dz+.0), STONE, 1.6, .012 if d == 0 and i < 0 else 0, mat=1, C=G(1-.05*(i % 2)), skip='yz')
        for s in (-1, 1): 
            q = [(0, 0), (0, -.9), (1.5, -.9)]; t = Mesh().prism([(a, b) for a, b in q], -.0, .001, (0, 0, .7, .45), 1.5, caps='Z' if s < 0 else 'z', sides=False); m.join(t, RY(-90), (s*.8, 0, 0))
    else:  # Ecke: Schenkel -X und -Z, Aussenseite +X/+Z
        if d == 2: m.box((-.625, .45, 0), (1.75, .9, .5), (0, .55, .8, 1), 1.75, skip='y'); m.box((0, .45, -.875), (.5, .9, 1.25), (0, .55, .6, 1), 1.25, skip='yZ'); return m
        wallbox(m, -1.5, T, 0, H, -T, T, d, 5, 'yY'); wallbox(m, -T, T, 0, H, -1.5, -T, d, 6, 'yZY'); caps_(m, -1.5, -T-.05, H, -T, T, d, 1); caps_(m, -1.5, -T-.05, H, -T, T, d, 1, axis='z'); m.box((0, H+.07, 0), (.56, .14, .56), STONE, 1.4, .02 if d == 0 else 0, mat=1)
    return m
Q23 = 'hafenstadt/HA-023/ha-023_quay_v1_'
QM = {0: material('ha023_quay', Q23+'f.png', Q23+'n.png', Q23+'r.png')}
def quay(d, kind):
    """6 m laengs X, 3 m hoch, Vorderseite +Z bei z=0, Oberkante y=3 (Kronenbreite 0,6 m), Wasserlinie y=1,8."""
    m = Mesh(); B = json.load(open('/tmp/w/ha023.json')) if os.path.exists("/tmp/w/ha023.json") else []
    UV = lambda x, y: (x/6+.5, 1-y/3)
    def panel(x0, x1, y0, y1, z=0.):
        rel = [b for b in B] if d == 0 else []
        if not rel: m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), (UV(x0, 0)[0], UV(0, y1)[1], UV(x1, 0)[0], UV(0, y0)[1])); return
        m.quad((x0, y0, z-.03), (x1, y0, z-.03), (x1, y1, z-.03), (x0, y1, z-.03), (UV(x0, 0)[0], UV(0, y1)[1], UV(x1, 0)[0], UV(0, y0)[1]), C=G(.5))
        for k, (a, b, c, e) in enumerate(rel):
            for s in (-1, 0, 1):
                a_, b_ = max((a+s-.5)*6+.012, x0), min((b+s-.5)*6-.012, x1); y1_, y0_ = min(3-c*3-.012, y1), max(3-e*3+.012, y0)
                if b_-a_ < .1 or y1_-y0_ < .1: continue
                f = .025; h = ((k*37) % 7)/7*.03-.012; o = [(a_, y0_, z-.03), (b_, y0_, z-.03), (b_, y1_, z-.03), (a_, y1_, z-.03), (a_+f, y0_+f, z+h), (b_-f, y0_+f, z+h), (b_-f, y1_-f, z+h), (a_+f, y1_-f, z+h)]
                m.add(o, [[4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], [UV(p[0], p[1]) for p in o], crease=50)
    top = (.02, .01, .98, .07)
    def crown(x0, x1, z=0.):
        n = max(1, int(round((x1-x0)/1.5))) if d == 0 else 1
        for i in range(n): a, b = lerp(x0, x1, i/n)+(.005 if d == 0 else 0), lerp(x0, x1, (i+1)/n)-(.005 if d == 0 else 0); m.box(((a+b)/2, 2.9, z-.27), (b-a, .2, .66), (.2*(i % 4)+.02, .02, .2*(i % 4)+.17, .13), 1.4, .025 if d == 0 else 0, C=G([1, .93, .97, .9][i % 4]), skip='yz' if d == 0 or (kind == 'stairs' and d == 1) else 'yzxX')
    if kind == 'stairs':  # Nische 1,2 m tief, Treppe laengs +X hinunter
        x0, x1, dp = -2.1, 2.1, 1.1; panel(-3, x0, 0, 2.8); panel(x1, 3, 0, 2.8); crown(-3, x0); crown(x1, 3); panel(x0, x1, 0, 3, -dp)
        n = {0: 14, 1: 6, 2: 1}[d]; y_top, y_bot = 3., .9
        for s, x in ((1, x0), (-1, x1)): q = [(x, 0, -.028), (x, 0, -dp), (x, 3, -dp), (x, 3, -.028)]; q = q if s > 0 else [q[1], q[0], q[3], q[2]]; m.quad(*q, (.1, 0, .28, 1), C=G(.8))
        for i in range(n):
            xa, xb = lerp(x0+.7, x1, i/n), lerp(x0+.7, x1, (i+1)/n); y = lerp(y_top, y_bot, (i+1)/n); yp = lerp(y_top, y_bot, i/n) if i else y_top; u = 1-y/3
            if d < 2: m.quad((xa, y, 0), (xb, y, 0), (xb, y, -dp), (xa, y, -dp), (.1, u-.02, .16, u+.03), C=G(1)); m.quad((xa, y, 0), (xa, y, -dp), (xa, yp, -dp), (xa, yp, 0), (.3, u-.03, .45, u), C=G(.72)); m.quad((xa, 0, 0), (xb, 0, 0), (xb, y, 0), (xa, y, 0), (UV(xa, 0)[0], u, UV(xb, 0)[0], 1))
            else: m.quad((xa, y_top, 0), (xb, y_bot, 0), (xb, y_bot, -dp), (xa, y_top, -dp), (.1, .05, .5, .6)); m.add([(xa, 0, 0), (xb, 0, 0), (xb, y_bot, 0), (xa, y_top, 0)], [[0, 1, 2], [0, 2, 3]], [UV(xa, 0), UV(xb, 0), UV(xb, y_bot), UV(xa, y_top)])
        m.quad((x0, 3, 0), (x0+.7, 3, 0), (x0+.7, 3, -dp), (x0, 3, -dp), (.1, .02, .25, .12)); panel(x0, x0+.7, 0, 3) if d else m.quad((x0, 0, 0), (x0+.7, 0, 0), (x0+.7, 3, 0), (x0, 3, 0), (UV(x0, 0)[0], 0, UV(x0+.7, 0)[0], 1))
        m.quad((-3, 3, -.6), (-3, 3, -.6), (-3, 3, -.6), (-3, 3, -.6)) if False else None
        return m
    panel(-3, 3, 0, 2.8 if d < 2 else 3)
    if d < 2: crown(-3, 3)
    else: m.quad((-3, 3, 0), (3, 3, 0), (3, 3, -.6), (-3, 3, -.6), top)
    if kind == 'ladder':
        ir = dict(r=(.4, .93, .5, .99), vm=None, C=np.array([.25, .16, .12])*1.2)
        if d == 2: return m
        for s in (-1, 1): m.tube([(s*.22, 3.02, -.25), (s*.22, 3.22, -.05), (s*.22, 3.02, .14), (s*.22, .5, .14)] if d == 0 else [(s*.22, 3.1, .14), (s*.22, .5, .14)], .022, 5 if d == 0 else 3, **ir)
        for i in range(9 if d == 0 else 4): y = lerp(.65, 2.85, i/(8 if d == 0 else 3)); m.tube([(-.22, y, .14), (.22, y, .14)], .015, 4 if d == 0 else 3, **ir)
    return m
P32 = 'stelvio/ST-032/st-032_wall_v1_'
SM = {0: material('st032_wall', P32+'f.png', P32+'n.png', P32+'r.png')}
def retaining(d, kind):
    """Trockenmauer 4 m, Sichtseite +Z mit Anlauf, Fuss 1 m unter y=0."""
    m = Mesh(); H = {'straight': 2.4, 'curve': 2.4, 'end': 2.4, 'low': 1.0}[kind]; D = .55; bt = .10; nx = {0: 10, 1: 4, 2: 2 if kind == 'curve' else 1}[d]; ny = {0: 8, 1: 3, 2: 1}[d]; R = 14.
    def pos(x, y, z):
        if kind != 'curve': return np.stack([x, y, z], -1)
        a = x/R; return np.stack([(R+z)*np.sin(a), y, (R+z)*np.cos(a)-R], -1)
    top = (lambda x: np.full_like(x, H)) if kind != 'end' else (lambda x: lerp(H, .45, ss(-.8, 2, x)))
    X, T = np.meshgrid(np.linspace(-2, 2, nx+1), np.linspace(0, 1, ny+1)); Yt = top(X); Y = lerp(-1, Yt-.16, T); Z = -(Y+1)*bt+.15; 
    if d == 0: q = noise3(np.stack([X*2.3, Y*2.9, 0*X], -1).reshape(-1, 3), 9).reshape(X.shape)*.05*((T > 0) & (T < 1) & (np.abs(X) < 1.99)); Z = Z+q
    V_ = 1-(Y+1)/4*.88/.88; V_ = np.clip(1-(Y+1)/4, .125, 1); m.grid(pos(X, Y, Z), np.stack([X/4+.5, V_], -1), crease=60)
    # Krone
    n = {0: 5, 1: 2, 2: 1}[d]
    if kind == 'curve' and d == 2: n = 2
    for i in range(n):
        a, b = lerp(-2, 2, i/n)+(.006 if d == 0 else 0), lerp(-2, 2, (i+1)/n)-(.006 if d == 0 else 0); y = [float(top(np.array(k))) for k in (a, b)]
        z1 = [-(v+1)*bt+.15+.05 for v in y]; j = ((i*5) % 3-1)*.012 if d == 0 else 0
        o = np.array([(a, y[0]-.17, z1[0]), (b, y[1]-.17, z1[1]), (b, y[1]+j, z1[1]), (a, y[0]+j, z1[0]), (a, y[0]-.17, z1[0]-D), (b, y[1]-.17, z1[1]-D), (b, y[1]+j, z1[1]-D), (a, y[0]+j, z1[0]-D)]); o = pos(o[:, 0], o[:, 1], o[:, 2]); u0, u1 = a/4+.5, b/4+.5; c = G([1, .9, .96, .86, .97][i % 5])
        for idx, r in (((0, 1, 2, 3), (u0, .015, u1, .10)), ((3, 2, 6, 7), (u0, .0, u1, .11)), ((1, 5, 6, 2), (.03, .01, .15, .1)), ((4, 0, 3, 7), (.03, .01, .15, .1)), ((5, 4, 7, 6), (u0, .015, u1, .1)))[:5 if d == 0 else 3 if False else (2 if d == 2 else 5)]: m.quad(*o[list(idx)], r, C=c)
    if kind == 'end' and d < 2: y = float(top(np.array(2.))); m.quad((2, -1, .15), (2, -1, -.6), (2, y-.1, -.6), (2, y-.1, -.0), (.2, .3, .4, .8), C=G(.9))
    return m
if __name__ == '__main__':
    for k in ('straight', 'lowered', 'corner'): emit('HA-016', f'kerb_{k}', 1, lambda d: kerb(d, k), KERB, (80, 20))
    for k in ('straight', 'end', 'steps', 'corner'): emit('HA-021', f'seawall_{k}', 1, lambda d: seawall(d, k), WALL, (400, 100, 24))
    for k in ('straight', 'stairs', 'ladder'): emit('HA-023', f'quay_{k}', 1, lambda d: quay(d, k), QM, (600, 150, 30))
    for k in ('straight', 'curve', 'end', 'low'): emit('ST-032', f'wall_{k}', 1, lambda d: retaining(d, k), SM, (600, 150, 30))
