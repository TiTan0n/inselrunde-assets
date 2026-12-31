"""Baeume: HA-030, HA-031, HA-034, ST-041, HE-014 (Geruest + Astpunkte) sowie HA-035 und HA-032 mit Laub. Fernbilder GE-011 nutzen dieselben Aeste."""
from laub import *
def bark(aid, name, ver, kind):
    """512 x 1024, in beide Richtungen nahtlos."""
    tb = lambda *a, **k: (tfbm(*a, **k)-.5)*2.6
    h, w = 1024, 512; y, x = np.mgrid[0:h, 0:w]; f1 = tb(h, w, 4, 2, seed=5, octv=5); f2 = tb(h, w, 32, 16, seed=8, octv=4)
    def warp(A, ax, ay): i = (y+ay).astype(int) % h; j = (x+ax).astype(int) % w; return A[i, j]
    if kind == 'olive':  # tiefe, gewundene Furchen, silbergrau
        g = tb(h, w, 5, 18, seed=3, octv=4); g = warp(g, 34*tb(h, w, 5, 3, seed=6), 0); r = 1-np.abs(g)*2.1; H = 9*np.clip(r, 0, 1)**1.5*.0+7*ss(-.35, .3, g)+1.6*f2; k = ss(-.5, .45, g); C = ramp(.15+.65*k+.22*f1+.18*f2, '2e2923', '5c5347', '857b6b', 'a79d8b'); m = ss(.28, .5, f1+.25*f2); C = lerp(C, col('8d9468')*np.ones(3), (.35*m)[..., None]); R = .9
    elif kind in ('pine', 'larch'):  # Schuppenborke
        rg = np.random.default_rng(4); n = 260 if kind == 'pine' else 420; d, i = voronoi(h, w, rg.random((n, 2)), metric=(2.1 if kind == 'pine' else 2.6, 1.)); e = d[..., 1]-d[..., 0]; e = warp(e, 9*f2, 9*tb(h, w, 32, 16, seed=9, octv=3)); i0 = warp(i[..., 0], 9*f2, 9*tb(h, w, 32, 16, seed=9, octv=3)); t = ss(.0, .045, e+.008*f2); q = rg.random(n)[i0]; lay = np.floor((e*22+q*3+.7*f2)*1.6)/1.6; H = 9*t+1.6*(lay % 1.3)+1.4*f2; cs = ('4a2f22', '7a4e36', '9c6c4c', 'b98d6c') if kind == 'pine' else ('3f322a', '6f5645', '937460', 'b09680'); C = ramp(.08+.55*t+.32*(q-.5)+.12*(lay % 1.3)+.16*f2, *cs); R = .92
    else:  # Platane: Flecken in Oliv, Ocker, Creme
        a = warp(tb(h, w, 6, 5, seed=11, octv=4), 14*f2, 14*f1); b = warp(tb(h, w, 7, 6, seed=12, octv=4), 14*f2, 10*f1); l1 = ss(.10, .13, a); l2 = ss(.06, .09, b); H = 3*l1+3*l2*(1-l1)+.5*f2; C = ramp(.5+.5*f1+.15*f2, '8a8a68', 'a5a282'); C = lerp(C, ramp(.5+.5*f2, 'c9bd92', 'ddd4b0'), (1-np.maximum(l1, l2))[..., None]); C = lerp(C, ramp(.5+.5*f2, '7c7458', '978c6c'), l1[..., None]); C *= (1-.18*(ss(.02, .10, a)*(1-l1)+ss(0, .06, b)*(1-l2)*(1-l1)))[..., None]; R = .8
    C = np.clip(C*(1+.16*cavity(H, 7))[..., None], 0, 1); b = f'{folder(aid)}/{slug(aid)}_{name}_v{ver}'; save(b+'_f.png', C); save(b+'_n.png', normal_from_height(ndi.gaussian_filter(H, .8, mode='wrap'), .9)); save(b+'_r.png', np.clip(R-.1*cavity(H, 5), 0, 1)); return b
def limb(rng, p, d, L, n, wild=.15, up=.0, flat=0., gerade=0.):
    """Gewundener Ast: n Abschnitte ab p in Richtung d."""
    P = [np.array(p, float)]; d = unit(np.array(d, float)); s = L/n; q = rng.normal(0, wild, 3)
    for i in range(n): q = q*.45+rng.normal(0, wild, 3); d = unit(d+q+(0, up, 0)-V(0, d[1], 0)*flat); P.append(P[-1]+d*s)
    P = np.array(P)
    if gerade: P[1:, [0, 2]] -= np.linspace(0, 1, n)[:, None]*(P[-1]-P[0])[None, [0, 2]]*gerade  # Stamm bleibt im Lot
    return P
class Tree:
    def __init__(s): s.B = []; s.A = []
    def add(s, P, r, lv, stem=None): s.B.append(dict(P=np.asarray(P), r=np.asarray(r, float), lv=lv, stem=stem)); return s.B[-1]
    def leaf(s, p, d, size): s.A.append((np.array(p), unit(np.array(d, float)), size))
    def along(s, b, t):
        P = b['P']; x = t*(len(P)-1); i = min(int(x), len(P)-2); u = x-i; return lerp(P[i], P[i+1], u), unit(P[i+1]-P[i]), lerp(b['r'][i], b['r'][i+1], u)
def sweep(m, P, r, sides, stem=None, vm=2., C=None, tip=True):
    """Ast als Schlauch; UV laeuft um ganze Kacheln, laengs in Metern. stem: (Rillenzahl, Tiefe, Drehung, Wurzelanlauf)."""
    n = len(P); t = unit(np.gradient(P, axis=0)); t[0] = (0, 1, 0) if stem and stem[3] else t[0]; u = unit(np.cross(t[0], (0, 0, 1)) if abs(t[0][2]) < .9 else np.cross(t[0], (1, 0, 0))); a = np.linspace(0, 2*np.pi, sides+1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Q, U = [], []; k = max(1, round(2*np.pi*r.max()/1.0))
    for i in range(n):
        u = unit(u-t[i]*(u@t[i])); v = np.cross(t[i], u); rr = np.full(sides+1, r[i])
        if stem: nl, dp, tw, fl = stem; h = L[i]/L[-1]; rr = rr*(1+dp*np.cos(nl*a+tw*h*6.28)*(1-.5*h)+dp*.45*np.cos((nl+2)*a-tw*h*4+1.3)+fl*np.exp(-L[i]/.35)*(.55+.45*np.cos((nl+1)*a+.7)))
        rr[-1] = rr[0]; Q.append(P[i]+rr[:, None]*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*v)); U.append(np.c_[np.linspace(0, k, sides+1), np.full(sides+1, 1-L[i]/vm)])
    m.grid(np.array(Q), np.array(U), crease=80, C=C if C is None or np.ndim(C) == 1 else np.repeat(np.asarray(C), sides+1, 0))
def skeleton(T, d, budget, sides, seg=(1, 2, 99)):
    """Stamm zuerst, dann Aeste nach Dicke, bis das Budget erreicht ist."""
    m = Mesh(); B = sorted(T.B, key=lambda b: (b['lv'], -b['r'][0]*len(b['P']))); left = budget
    for b in B:
        lv = b['lv']; s = sides[d][min(lv, len(sides[d])-1)]
        if not s: continue
        P, r = b['P'], b['r']; st = seg[d] if lv else (1, 1 if len(P) < 9 else 2, 2 if len(P) < 9 else 4)[d]; i = np.unique(np.r_[np.arange(0, len(P)-1, min(st, len(P)-1)), len(P)-1]); c = 2*s*(len(i)-1)
        if c > left: i = np.array([0, len(P)-1]); c = 2*s
        if c > left: continue
        left -= c; h = P[i, 1]; sweep(m, P[i], np.r_[r[i][:-1], max(r[i][-1], .004)], s, b['stem'], C=lerp(.72, 1, ss(-.2, 1.2, h))[:, None]*np.ones(3))
    return m
def emit_tree(aid, name, ver, T, mats, bud, sides, extra=None):
    emit(aid, name, ver, lambda d: skeleton(T, d, bud[d], sides), mats, bud); anchors_json(f'{folder(aid)}/{slug(aid)}_{name}_v{ver}.json', T.A, extra)
S3 = ((14, 7, 4, 3), (8, 4, 3, 0), (5, 3, 0, 0))
def branchout(T, rng, b, n, t0, L, r, ang, up, lv, wild=.18, seg=4, a0=None, taper=.35, flat=0.):
    """n Seitenaeste an b; liefert die neuen Aeste."""
    o = []; a = rng.uniform(0, 360) if a0 is None else a0
    for i in range(n):
        t = t0+(1-t0)*(i+rng.uniform(.2, .8))/n; p, d, rr = T.along(b, t); a += 137.5+rng.normal(0, 14); e = unit(np.cross(d, (0.3, .1, 1))); e = rot(d, a)@e; an = np.radians(ang+rng.normal(0, 7)); dd = d*np.cos(an)+e*np.sin(an); l = L*(1.15-.55*t)*rng.uniform(.8, 1.15); r0 = min(rr*.72, r*(1.1-.4*t)); P = limb(rng, p-dd*rr*.4, dd, l, seg, wild, up, flat); o.append(T.add(P, np.linspace(r0, r0*taper, seg+1), lv))
    return o
def tips(T, rng, b, n, size, t0=.3, spread=.6, up=.25):
    for t in np.linspace(t0, 1, n): p, d, _ = T.along(b, min(t, .999)); T.leaf(p, d+rng.normal(0, spread, 3)+(0, up, 0), size*rng.uniform(.85, 1.15))
def olive(seed, H=5., W=5.):
    rng = np.random.default_rng(seed); T = Tree(); h0 = 1.35 if seed % 2 else 1.7; P = limb(rng, (0, -.1, 0), (rng.uniform(-.25, .25), 1, rng.uniform(-.2, .2)), h0+.1, 7, .10, .1); T.add(P, np.array([.42, .34, .31, .30, .29, .29, .30, .26]), 0, (4, .20, 1.1, .50)); b0 = T.B[0]; a = rng.uniform(0, 360)
    for i in range(3):
        aa = np.radians(a+i*120+rng.normal(0, 14)); d = V(np.cos(aa)*.62, .85, np.sin(aa)*.62); q = P[-1]-V(0, .16, 0)+V(np.cos(aa), 0, np.sin(aa))*.08; l = T.add(limb(rng, q, d, 1.9*rng.uniform(.9, 1.1), 6, .20, .06), np.array([.19, .16, .14, .12, .095, .065, .02]), 1, (2, .16, .8, 0)); 
        for s in branchout(T, rng, l, 5, .35, 1.25, .065, 52, .12, 2, .2, 4): tips(T, rng, s, 4, .62, .35); [tips(T, rng, u, 2, .58, .55) for u in branchout(T, rng, s, 2, .4, .6, .028, 45, .15, 3, .2, 2)]
        tips(T, rng, l, 3, .65, .7)
    return T
def pine(seed, H=10., W=8.):
    rng = np.random.default_rng(seed); T = Tree(); ht = H*.72; P = limb(rng, (0, -.1, 0), (rng.uniform(-.12, .12), 1, rng.uniform(-.1, .1)), ht, 11, .035, .05, gerade=.6); T.add(P, .34*(1-.42*np.linspace(0, 1, 12))*(H/10)**.5, 0, (5, .05, .2, .30)); a = rng.uniform(0, 360); top = P[-1]
    for i in range(8):
        t = .76+.24*(i+1)/8; p, _, r = T.along(T.B[0], min(t, .995)); aa = np.radians(a+i*137.5); k = 1-.10*i/8; e = V(np.cos(aa), 0, np.sin(aa)); L = W*.5*k*rng.uniform(.82, 1.0); q = np.array([p, p+e*L*.32+V(0, (H*.90-p[1])*.42, 0), p+e*L*.66+V(0, (H*.90-p[1])*.78, 0), np.array([p[0], 0, p[2]])+e*L+V(0, H*.845+rng.normal(0, .10), 0)])+np.r_[[[0]*3], rng.normal(0, .12, (3, 3))]; l = T.add(np.array([lerp(lerp(q[0], q[1], u), lerp(q[1], q[2], u), u)*(1-u)+lerp(lerp(q[1], q[2], u), lerp(q[2], q[3], u), u)*u for u in np.linspace(0, 1, 6)]), np.linspace(.13, .04, 6)*(H/10)**.5, 1)
        for s in branchout(T, rng, l, 5, .42, L*.42, .04, 48, .30, 2, .16, 3, flat=.4): tips(T, rng, s, 4, .80, .3, .35, .95); [tips(T, rng, u, 1, .8, 1, .3, 1.) for u in branchout(T, rng, s, 2, .45, .6, .018, 40, .5, 3, .15, 1)]
        tips(T, rng, l, 3, .85, .7, .3, 1.)
    for _ in range(22): aa = rng.uniform(0, 6.28); r = W*.26*np.sqrt(rng.random()); T.leaf(V(top[0]+np.cos(aa)*r, H*.915, top[2]+np.sin(aa)*r), (np.cos(aa)*.3, 1, np.sin(aa)*.3), .85)
    return T
def plane(seed, H=6., W=3.8):
    rng = np.random.default_rng(seed); T = Tree(); P = limb(rng, (0, -.05, 0), (0, 1, 0), H*.80, 10, .025, .06, gerade=1); T.add(P, .11*(1-.72*np.linspace(0, 1, 11)**1.2), 0, (5, .04, .2, .25)); c = V(0, H*.68, 0)
    for l in branchout(T, rng, T.B[0], 13, .46, 1.75, .045, 58, .10, 1, .10, 4, taper=.4):
        for s in branchout(T, rng, l, 4, .3, .85, .018, 46, .06, 2, .14, 3): tips(T, rng, s, 3, .60, .4)
        tips(T, rng, l, 3, .62, .5)
    tips(T, rng, T.B[0], 6, .62, .78, .7); return T
def larch(seed, H=11.):
    rng = np.random.default_rng(seed); T = Tree(); P = limb(rng, (0, -.1, 0), (rng.uniform(-.05, .05), 1, 0), H, 13, .035, .06, gerade=.95); T.add(P, .24*(H/10)*(1-.93*np.linspace(0, 1, 14)**.9), 0, (5, .10, .3, .40)); n = 30; a = 0
    for i in range(n):
        t = .17+.80*(i/(n-1))**.95; p, d, r = T.along(T.B[0], t); a += 137.5+rng.normal(0, 18); aa = np.radians(a); L = (H*.235*(1-t)**.8+.28)*rng.uniform(.62, 1.12)*(1 if t > .24 else .7); e = V(np.cos(aa), .22*t+.02, np.sin(aa)); q = limb(rng, p-e*r*.4, e, L, 5, .08, 0); q[:, 1] += -.22*L*np.sin(np.linspace(0, np.pi*.8, 6))+.12*L*np.linspace(0, 1, 6)**3; l = T.add(q, np.linspace(max(.012, min(r*.55, .012+.016*L)), .006, 6), 1)
        if t < .23: continue
        for u in np.linspace(.32, 1, max(2, int(L*1.9))): pp, dd, _ = T.along(l, min(u, .999)); T.leaf(pp, dd+V(0, -.30, 0)+rng.normal(0, .22, 3), .62*rng.uniform(.8, 1.15)*(.75+.35*(1-t)))
        if L > 1.3: [tips(T, rng, s, 2, .55, .4, .2, -.3) for s in branchout(T, rng, l, 3, .3, L*.38, .010, 55, -.06, 2, .08, 2)]
    tips(T, rng, T.B[0], 4, .5, .90, .3); return T
def young(seed, H):
    rng = np.random.default_rng(seed); T = Tree(); P = limb(rng, (0, -.05, 0), (rng.uniform(-.1, .1), 1, 0), H*.93, 8, .05, .08, gerade=.8); T.add(P, (.018+.009*H)*(1-.82*np.linspace(0, 1, 9)), 0, (4, .05, .2, .25))
    for l in branchout(T, rng, T.B[0], int(6+H), .30, H*.27, .010+.003*H, 42, .16, 1, .10, 4): tips(T, rng, l, 2, .20*H*.42+.22, .55); [tips(T, rng, s, 1, .4, 1) for s in branchout(T, rng, l, 1, .4, H*.12, .008, 40, .1, 2, .1, 2)]
    tips(T, rng, T.B[0], 2, .5, .88); return T
def leafcards(A, cells, c=None, size=1.6, lod=1., hl=.55, seed=1, C1=1., mat=1, droop=0., asp=None, cross=False, bot=.62, wide=1., huelle=0.):
    """Zweigkarten an Astpunkten, beidseitig als zwei Dreieckspaare mit nach aussen gewoelbten Normalen."""
    m = Mesh(); rng = np.random.default_rng(seed); A = A if lod >= 1 else [A[i] for i in np.unique(np.linspace(0, len(A)-1, max(1, int(len(A)*lod))).astype(int))]; Pm = np.array([a[0] for a in A]); c = Pm.mean(0) if c is None else V(*c); lo, hi = Pm[:, 1].min(), Pm[:, 1].max()
    for p, d, s in A:
        q, (w, h), pv = cells[rng.integers(len(cells))]; d = unit(d+(0, -droop, 0)); s = s*size; o = unit(p-c+1e-6); x = np.cross(d, o+rng.normal(0, hl, 3)); x = unit(x); b = p-d*s*.12; W = s*w/h*wide; q = (q[2], q[1], q[0], q[3]) if rng.random() < .5 else q
        if huelle: g = rng.normal(size=3); g = unit(g-o*(g@o)); d = unit(o*(1-huelle)+g*huelle+V(0, .12, 0)); b = p-d*s*.42; x = unit(np.cross(d, o+rng.normal(0, .22, 3)))
        for k in range(2 if cross else 1):
            if k: x = unit(np.cross(d, x))
            P = [b-x*W/2, b+x*W/2, b+x*W/2+d*s, b-x*W/2+d*s]; N = np.array([unit(unit(y-c)*1.0+V(0, .35, 0)) for y in P]); t = lerp(bot, 1, ss(lo-.1, lerp(lo, hi, .6)+.1, np.array([y[1] for y in P])))*C1; m.quad(*P, q, mat=mat, N=N, C=t[:, None]*np.ones(3)); pp = m.parts[-1]; m.add(pp['P'], pp['F'][:, ::-1], pp['UV'], mat=mat, C=pp['C'], N=N)
    return m
def cards(rel, names):
    d = json.load(open(path(rel))); return [(tuple(c['uv']), tuple(c['cardSizeMeters']), c['pivotLocal'][1]) for c in d['cards'] if c['name'] in names]
def cut_mat(name, b, n=True, cut=.5): return material(name, b+'_f.png', b+'_n.png' if n else None, None, rough=.8, alpha=cut)
def bark_mat(name, b): return material(name, b+'_f.png', b+'_n.png', b+'_r.png')
GE1 = 'gemeinsam/GE-001/ge-001_branches_v2'
def zweige_platane():
    """Gruene Laubzweige: GE-001 enthaelt keine; hier zwei Felder fuer HA-034 und den gruenen Laubbaum in GE-011."""
    import p0_laub as L
    rng = np.random.default_rng(34); g = ['5f8f38', '6f9f44', '4f7f34', '7fa84c']; F, N, c = L.atlas([('plane-green', L.branch(rng, 1, .40, ['maple'], g, .15, 210, bark='7a6a50')), ('leaf-green', L.branch(rng, 1, .40, ['beech', 'birch'], g, .115, 250, bark='6a5844', nb=11))], 1024, 1024, 2, 1); g_ = F[..., :3].mean(-1, keepdims=True); F[..., :3] = np.clip(g_+(F[..., :3]-g_)*.74, 0, 1)*[1.0, .94, .9]; L.put('HA-034', 'branches', 1, F, N, c, .8)
def zypresse(H, seed):
    rng = np.random.default_rng(seed); A = []; R = H*.105
    n = 260
    for i in range(n): t = (i+.5)/n; y = H*t**.95*.93; r = R*(np.sin(np.pi*np.clip(t*.80+.17, 0, 1))**.75)*(1-.55*t**2)*1.05; a = i*2.399963; e = V(np.cos(a), 0, np.sin(a)); A.append((e*r*.55+V(0, y*.98+.05, 0), e*(.16+.10*rng.random())+V(0, 1, 0), 1.0*rng.uniform(.85, 1.2)*(1-.3*t)))
    return A
def main(j):
    if j == 'rinden': [bark(*a) for a in (('HA-030', 'olive', 2, 'olive'), ('HA-031', 'pine', 2, 'pine'), ('HA-034', 'plane', 1, 'plane'), ('ST-041', 'larch', 1, 'larch'))]
    if j == 'platanenzweige': zweige_platane()
    if j == 'HA-030': [emit_tree('HA-030', f'olive_{i+1}', 2, olive(s), {0: bark_mat('ha030_olive_bark', 'hafenstadt/HA-030/ha-030_olive_v2')}, (2500, 700, 150), ((16, 8, 4, 3), (9, 5, 3, 0), (6, 4, 3, 0))) for i, s in enumerate((3, 8))]
    if j == 'HA-031': [emit_tree('HA-031', f'pine_{i+1}', 2, pine(s, H), {0: bark_mat('ha031_pine_bark', 'hafenstadt/HA-031/ha-031_pine_v2')}, (2500, 700, 150), S3) for i, (s, H) in enumerate(((5, 9.5), (6, 12)))]
    if j == 'ST-041': [emit_tree('ST-041', f'larch_{i+1}', 1, larch(s, H), {0: bark_mat('st041_larch_bark', 'stelvio/ST-041/st-041_larch_v1')}, (2000, 600, 150), ((10, 5, 3, 0), (6, 3, 0, 0), (4, 3, 0, 0))) for i, (s, H) in enumerate(((2, 8.5), (4, 12)))]
    if j == 'HE-014': [emit_tree('HE-014', f'young_{i+1}', 1, young(s, H), {0: bark_mat('he011_maple_bark', 'herbstwald/HE-011/he-011_maple_v2')}, (800, 250, 50), ((7, 4, 3), (5, 3, 0), (3, 3, 0))) for i, (s, H) in enumerate(((1, 2.6), (2, 3.7), (3, 5)))]
    if j == 'HA-034':
        b = 'hafenstadt/HA-034/ha-034_plane_v1'; M = {0: bark_mat('ha034_plane_bark', b), 1: cut_mat('ha034_leaves', 'hafenstadt/HA-034/ha-034_branches_v1')}; Z = cards('hafenstadt/HA-034/ha-034_branches_v1.json', ('plane-green',))
        for i, s in enumerate((4, 9)):
            T = plane(s, 6. if i == 0 else 6.4); bud = (2500, 700, 150)
            def f(d): t = skeleton(T, d, (1500, 380, 90)[d], ((10, 5, 3), (6, 3, 0), (4, 0, 0))); l = leafcards(T.A, Z, (0, 4.1, 0), (1.75, 2.5, 3.9)[d], min(1, (245, 78, 14)[d]/len(T.A)), wide=1.45, huelle=.62); return {'trunk': (t, (0, 0, 0)), 'leaves': (l, (0, 0, 0))}
            emit('HA-034', f'plane_{i+1}', 1, f, M, bud); anchors_json(f'hafenstadt/HA-034/ha-034_plane_{i+1}_v1.json', T.A)
        import p1_moebel as F
        def rost(d):
            m = Mesh(); n = 20 if d == 0 else 6; [m.lathe([(r1, .0), (r1, .022), (r0, .022), (r0, 0)][:3], n, F.GRATE if False else F.IRONB) for r0, r1 in ((.22, .27), (.42, .45), (.60, .66))]
            for k in range(14 if d == 0 else 5): q = Mesh().box((0, .010, .43), (.028 if d == 0 else .06, .018, .36), F.IRONB, .6, skip='yzZ'); m.join(q, RY(360*k/(14 if d == 0 else 5)))
            m.lathe([(.60, .002), (.2, .002)], n, F.SOIL, C=(.6, .6, .6)); return m
        emit('HA-034', 'grate', 1, rost, {**F.M_, 0: {**F.M_[0], 'double': True}}, (400, 120))
    if j == 'HA-035':
        M = {1: cut_mat('ha035_cypress', 'hafenstadt/HA-035/ha-035_cypress_v1')}; Z = cards('hafenstadt/HA-035/ha-035_cypress_v1.json', ('cypress',)); br = material('ha035_core', color=(.035, .06, .03), rough=1.)
        for i, (H, s) in enumerate(((6.5, 1), (10, 2))):
            A = zypresse(H, s)
            def f(d):
                l = leafcards(A, Z, (0, -H*.35, 0), (1.55, 2.2, 4.2)[d]*H/8, (250, 62, 7)[d]/len(A), wide=(1.2, 1.5, 1.8)[d], bot=.7); R = H*.085; core = Mesh().lathe([(R*.3, .0), (R*.62, H*.08), (R*.62, H*.3), (R*.30, H*.6), (0, H*.8)][::(1 if d < 2 else 2)], (7, 5, 3)[d], C=V(1, 1, 1)); l.parts += core.parts; return l
            emit('HA-035', f'cypress_{i+1}', 1, f, {0: br, **M}, (1200, 300, 40))
    if j == 'HA-032':
        import p1_moebel as F
        def f(d, k):
            m = Mesh(); F.pot(m, d, .33, .55); rng = np.random.default_rng(32+k); T = Tree(); P = limb(rng, (0, .45, 0), (.05, 1, 0), .85, 5, .10, gerade=1); T.add(P, np.linspace(.050, .036, 6), 0, (3, .15, .6, .2)); [T.add(limb(rng, P[-1]-(0, .05, 0), V(np.cos(a), 1.1, np.sin(a)), .5, 3, .12), np.linspace(.026, .010, 4), 1) for a in (0, 2.1, 4.2)]; t = skeleton(T, min(d, 1), 999 if d == 0 else 60, ((8, 4), (4, 3)))
            if d == 2: t = Mesh().tube([(0, .5, 0), (0, 1.4, 0)], .04, 3)
            for p in t.parts: p['UV'] = np.c_[lerp(F.WOODD[0], F.WOODD[2], p['UV'][:, 0] % 1.0001), lerp(F.WOODD[1], F.WOODD[3], np.clip(1-p['UV'][:, 1], 0, 1))]; p['C'] = p['C']*(1.0, 1.05, 1.05)
            m.parts += t.parts; A = []; c = V(0, 1.60, 0)
            for i, q in enumerate(F.fib((48, 14, 4)[d])): A.append((c+q*(.30, .27, .30), q+rng.normal(0, .25, 3), rng.uniform(.9, 1.1)))
            l = leafcards(A, Z, c-(0, .15, 0), (.60, .74, .95)[d], 1, wide=(1.2, 1.5, 1.5)[d], bot=.55, seed=k, huelle=.6)
            if d < 2:
                I, J = icosphere(0)
                for q in F.fib((10, 2)[d]): q = unit(q+rng.normal(0, .2, 3)); m.add(I*([.040, .038, .040] if k == 0 else [.033, .045, .033])+c+q*(.46, .42, .46)-(0, .05, 0), J, np.tile([(F.BREAD[0]+F.BREAD[2])/2, (F.BREAD[1]+F.BREAD[3])/2], (12, 1))+I[:, :2]*.03, C=(1, .62, .22) if k == 0 else (1.0, 1.0, .35), crease=80)
            return {'pot_trunk': (m, (0, 0, 0)), 'crown': (l, (0, 0, 0))}
        Z = cards('gemeinsam/GE-001/atlas.json', ('citrus',))
        for k, n in enumerate(('orange', 'lemon')): emit('HA-032', n, 2, lambda d: f(d, k), {0: F.FUR, 1: cut_mat('ge001_leaves', GE1)}, (900, 250, 50))
# ---------------------------------------------------------------- Laub der Fernbilder
def anker(rel):
    d = json.load(open(path(rel))); return [(np.array(a['position']), np.array(a['direction']), a['size']) for a in d['anchors']]
def laub(art):
    """Geruest-GLB, Laubnetz und Materialien je Art fuer Vorschau und GE-011."""
    H1 = lambda *n: (cards('herbstwald/HE-001/he-001_branches_v3.json', n), 'herbstwald/HE-001/he-001_branches_v3'); G1 = lambda *n: (cards('gemeinsam/GE-001/atlas.json', n), GE1); PL = lambda *n: (cards('hafenstadt/HA-034/ha-034_branches_v1.json', n), 'hafenstadt/HA-034/ha-034_branches_v1')
    L = {'eiche': [('herbstwald/HE-010/he-010_oak_%d_v2', H1('oak-gold', 'oak-brown-green'), 2.5, 260, .6, 1.35)], 'ahorn': [('herbstwald/HE-011/he-011_maple_%d_v2', H1('maple-orange'), 2.2, 260, .6, 1.35)], 'birke': [('herbstwald/HE-012/he-012_birch_%d_v2', H1('birch'), 2.1, 340, .6, 1.35)], 'buche': [('herbstwald/HE-013/he-013_beech_%d_v2', H1('beech'), 2.3, 260, .6, 1.35)], 'fichte': [('gemeinsam/GE-010/ge-010_spruce_14m_v1' , G1('spruce'), 1.9, 420, 0, 1.3)], 'pinie': [('hafenstadt/HA-031/ha-031_pine_%d_v2', G1('stone-pine'), 2.0, 460, .55, 1.5)], 'olive': [('hafenstadt/HA-030/ha-030_olive_%d_v2', G1('olive'), 2.0, 260, .6, 1.5)], 'laub': [('herbstwald/HE-011/he-011_maple_%d_v2', PL('leaf-green'), 2.2, 260, .6, 1.35)], 'laerche': [('stelvio/ST-041/st-041_larch_%d_v1', (cards('stelvio/ST-041/st-041_branch_v1.json', ('larch',)), 'stelvio/ST-041/st-041_branch_v1'), 1.7, 400, 0, 1.)], 'jung': [('herbstwald/HE-014/he-014_young_%d_v1', H1('green-yellow', 'maple-orange'), 1.6, 90, .4, 1.3)]}
    return L[art][0]
def belaubt(art, i, out):
    g, (Z, tex), sz, n, hu, wd = laub(art); g = g % i if '%' in g else g; A = anker(g+'.json'); k = max(1, int(np.ceil(n/len(A)))); rng = np.random.default_rng(i); A = [(p+rng.normal(0, .16*s, 3)*(j > 0), d+rng.normal(0, .25, 3)*(j > 0), s) for j in range(k) for p, d, s in A]
    P = np.array([a[0] for a in A]); c = (P.max(0)+P.min(0))/2-(0, .15*np.ptp(P[:, 1]), 0); m = leafcards(A, Z, c if hu else (0, P[:, 1].min(), 0), sz, 1, wide=wd, huelle=hu, droop=.25 if not hu else 0, bot=.6); write_glb(out, m, {1: cut_mat('leaf', tex)}); return g+'_lod0.glb'
def fernbilder():
    import blend
    F = np.zeros((2048, 2048, 4)); N = np.tile([.5, .5, 1.], (2048, 2048, 1)); cs = []; arten = ['eiche', 'ahorn', 'birke', 'buche', 'fichte', 'pinie', 'olive', 'laub']; eng = ['oak', 'maple', 'birch', 'beech', 'spruce', 'stone-pine', 'olive', 'green-deciduous']
    from concurrent.futures import ThreadPoolExecutor
    import subprocess
    def one(k): subprocess.run([sys.executable, __file__, f'bild{k}'], capture_output=True)
    with ThreadPoolExecutor(4) as p: list(p.map(one, range(16)))
    for k in range(16):
        z = np.load(f'/tmp/w/bild{k}.npz'); y, x = k//4*512, k % 4*512; F[y:y+512, x:x+512] = z['F']; N[y:y+512, x:x+512] = z['N']; a = z['F'][..., 3] > .5; r = np.flatnonzero(a.any(1)); cs.append(dict(name=eng[k//2], view=k % 2+1, uv=[x/2048, y/2048, (x+512)/2048, (y+512)/2048], pivotLocal=[.5, .98], cardSizeMeters=[20, 20], treeHeightMeters=round(float((r[-1]-r[0]+1)/512*20), 2), coverage=round(float(a.mean()), 4)))
    b = 'gemeinsam/GE-011/ge-011_impostors_v1'; save(b+'_f.png', F); save(b+'_n.png', N); json.dump({'texture': 'ge-011_impostors_v1_f.png', 'normal': 'ge-011_impostors_v1_n.png', 'colorSpace': 'sRGB', 'normalSpace': 'tangent, linear OpenGL +Y', 'alphaMode': 'MASK', 'alphaCutoff': .5, 'doubleSided': True, 'roughness': .85, 'metallic': 0, 'origin': 'top-left; U right, V down; uv=[left,top,right,bottom]', 'pivotLocal': 'Stammfuss unten Mitte, Feld 20 x 20 m', 'cards': cs}, open(path(b+'.json'), 'w'), indent=1)
def bild(k):
    import blend; blend.THREADS = 1; art = ['eiche', 'ahorn', 'birke', 'buche', 'fichte', 'pinie', 'olive', 'laub'][k//2]; o = f'../../../tmp/w/laub{k}.glb'; i = 1+k % 2 if art != 'laub' else 2-k % 2; g = belaubt(art, i, o); r = blend.billboard([g, o], 512, 20., .4, yaw=0 if art not in ('fichte', 'laub') else 100*(k % 2)+40)
    c = bleed(r['color']); a = ss(.3, .7, c[..., 3]); e = np.ones_like(a, bool); e[6:-3, 6:-6] = False; a = np.where(e, 0, a); nn = r['normal'][..., :3]; i = ndi.distance_transform_edt(a < .4, return_distances=False, return_indices=True); np.savez(f'/tmp/w/bild{k}.npz', F=np.dstack([c[..., :3], a]), N=nn[i[0], i[1]])
ALLE = ['rinden', 'platanenzweige', 'HA-030', 'HA-031', 'ST-041', 'HE-014', 'HA-034', 'HA-035', 'HA-032']
if __name__ == '__main__':
    for j in sys.argv[1:] or ALLE:
        if j == 'fernbilder': fernbilder()
        elif j[:4] == 'bild': bild(int(j[4:]))
        else: main(j)
