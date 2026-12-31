"""ST-020, HA-033, HE-020, HE-021, GE-023, HA-037, HE-027: Pflanzen aus vorhandenen Kartenatlanten."""
from p1_baeume import *
def stiele(m, pts, r0, r1, sides, mat=0, c='5a4634'): m.tube(pts, np.linspace(r0, r1, len(pts)), sides, C=col(c), mat=mat)
STIEL = material('stem', color=(1, 1, 1), rough=.9)
def einseitig(m):
    """Nur die nach +Z zeigende Seite behalten (Wandpflanzen)."""
    for p in m.parts:
        if p['mat'] == 1:
            n = np.cross(p['P'][p['F'][0, 1]]-p['P'][p['F'][0, 0]], p['P'][p['F'][0, 2]]-p['P'][p['F'][0, 0]])
            if n[2] < 0: p['F'] = p['F'][:0]
    m.parts = [p for p in m.parts if len(p['F'])]; return m
def st020():
    Z = cards('gemeinsam/GE-001/atlas.json', ('mugo',)); M = {0: STIEL, 1: cut_mat('ge001_leaves', GE1)}
    for i, (W, H, s) in enumerate(((1.6, .85, 1), (2.7, 1.2, 2), (4.0, 1.6, 3))):
        rng = np.random.default_rng(200+s); hl = [(rng.uniform(-.28, .28)*W, rng.uniform(-.22, .22)*W, rng.uniform(.34, .46)*W/2*1.2, rng.uniform(.75, 1)) for _ in range(3+i)]; hl[0] = (0, 0, W*.33, 1)
        def f(d):
            m = Mesh(); n = (250, 72, 12)[d]; r = np.random.default_rng(5); A = []
            for k in range(n):
                cx, cz, R, hh = hl[k % len(hl)]; a = k*2.399963; q = ((k+.5)/n)**.42; u = V(np.cos(a), 0, np.sin(a)); y = H*hh*(.56*np.sqrt(max(0, 1-q**2))+.03)
                if k % 4 == 3: A.append((V(cx, H*.05, cz)+u*R*(.35+.5*r.random()), u*1.2+V(0, .30, 0), r.uniform(.9, 1.2))); continue
                A.append((V(cx, y, cz)+u*R*q, u*(.20+1.0*q)+V(0, 1.05-.62*q, 0), r.uniform(.85, 1.2)))
            l = leafcards(A, Z, (0, H*.05, 0), (.50, .72, 1.15)[d]*(H/1.1)**.65, 1, wide=(1.25, 1.5, 1.7)[d], bot=.42, seed=s, hl=1.4)
            if d < 2:
                for k in range((12, 5)[d]): a = k*2.4; e = V(np.cos(a)*W*.36, H*.34, np.sin(a)*W*.36); stiele(m, [(np.cos(a)*.06, 0, np.sin(a)*.06), e*[.5, .35, .5], e], .035*H, .010, 4 if d == 0 else 3)
            m.parts += l.parts; return m
        emit('ST-020', f'mugo_{"abc"[i]}', 2, f, M, (1200, 350, 60))
def ha033():
    Z = cards('gemeinsam/GE-001/atlas.json', ('bougainvillea',)); M = {0: STIEL, 1: cut_mat('ge001_leaves', GE1)}
    def punkte(k, n, r):
        A = []
        for i in range(n):
            if k == 0:  # an der Wand hoch, oben breit und ueberhaengend
                t = r.random()**.75; y = .35+4.1*t; w = .42+.85*ss(.25, .85, t)+.12*np.sin(y*3); x = r.uniform(-w, w)+.18*np.sin(y*1.7); z = .10+.34*ss(.3, .9, t)*r.random()**.6+.10*(1-abs(x)/1.6); dr = r.uniform(-.9, .55) if t > .55 else r.uniform(-.2, 1); A.append((V(x, y, z), V(r.normal(0, .55)+x*.4, dr, r.uniform(.25, .7)), r.uniform(.8, 1.15)))
            elif k == 1:  # links hoch, ueber den Bogen, rechts herabhaengend
                t = r.random(); 
                if t < .30: p = V(-1.75+r.normal(0, .16), .2+2.4*t/.30, .10); D = V(r.normal(0, .5), .8, .5)
                else: q = (t-.30)/.70; a = np.pi*(1-q); p = V(1.75*np.cos(a), 2.35+1.15*np.sin(a)+r.normal(0, .17), .14); D = V(r.normal(0, .5), r.uniform(-1.1, .5), .55)
                hang = r.random()**2.2*(.95 if t > .30 else 0); p = p+V(r.normal(0, .10), -hang, .20*r.random()); A.append((p, D, r.uniform(.8, 1.1)))
            else: d = unit(V(r.normal(), abs(r.normal())*.9+.05, r.normal())); A.append((V(0, .75, 0)+d*[.62, .60, .62]*r.uniform(.6, 1), d+V(0, -.25*(d[1] < .4), 0)+r.normal(0, .35, 3), r.uniform(.85, 1.15)))
        return A
    for k, nm in enumerate(('wall', 'arch', 'bush')):
        def f(d):
            n = ((640, 170, 25), (640, 170, 25), (330, 92, 13))[k][d]; r = np.random.default_rng(33+k); A = punkte(k, n, r); m = Mesh(); 
            l = leafcards(A, Z, [(0, 2.2, -1.2), (0, 2.2, -1.2), (0, .55, 0)][k], (.62, .95, 1.9)[d] if k < 2 else (.70, .98, 1.7)[d], 1, wide=(1.2, 1.35, 1.5)[d], bot=.62, seed=k, hl=.9)
            for p in l.parts: p['P'][:, 2] = np.maximum(p['P'][:, 2], .015) if k < 2 else p['P'][:, 2]; p['P'][:, 1] = np.maximum(p['P'][:, 1], .02)
            if k < 2: einseitig(l)
            if d < 2:
                q = [[(0, 0, .08), (.08, .8, .07), (-.12, 1.7, .08), (.1, 2.8, .10), (-.05, 3.9, .14)], [(-1.8, 0, .08), (-1.72, .9, .07), (-1.82, 1.7, .08), (-1.6, 2.6, .1), (-.9, 3.3, .1), (.2, 3.5, .1)], [(0, 0, 0), (.05, .3, 0), (0, .6, .05)]][k]
                for j in range(3 if d == 0 else 1): stiele(m, [V(*p)+(.05*np.sin(j*2+i), 0, .025*np.cos(j*2.2+i)) for i, p in enumerate(q)], .032-.006*j, .010, 5 if d == 0 else 3, c='6e5640')
            m.parts += l.parts; return m
        emit('HA-033', nm, 2, f, M, (1500, 400, 60))
def wedel(m, b, a, L, up, cell, seg, wd=1., bow=1.):
    """Gebogener Wedel, beidseitig; steigt an und haengt dann ueber."""
    (u0, v0, u1, v1), (w, h), pv = cell; t = np.linspace(0, 1, seg+1); th = np.radians(up)-bow*t*1.35; dy = np.sin(th); dr = np.cos(th); s = L/seg; y = np.r_[0, np.cumsum((dy[1:]+dy[:-1])/2*s)]; r = np.r_[0, np.cumsum((dr[1:]+dr[:-1])/2*s)]; e = V(np.cos(a), 0, np.sin(a)); x = V(-np.sin(a), 0, np.cos(a)); W = L*w/h*wd; P = []; U = []; N = []
    vt = lerp(v0+(v1-v0)*pv, v0, t)
    for i in range(seg+1): p = V(*b)+e*r[i]+V(0, y[i], 0); n = unit(-e*np.sin(th[i])+V(0, max(np.cos(th[i]), .15)+.45, 0)); P += [p-x*W/2, p+x*W/2]; U += [(u0, vt[i]), (u1, vt[i])]; N += [n, n]
    F = np.array([[2*i, 2*i+1, 2*i+3] for i in range(seg)]+[[2*i, 2*i+3, 2*i+2] for i in range(seg)]); c = np.repeat(lerp(.55, 1, ss(0, .45, t)), 2)[:, None]*np.ones(3); m.add(P, F, U, C=c, mat=1, N=N); m.add(P, F[:, ::-1], U, C=c, mat=1, N=N)
def he020():
    B = 'herbstwald/HE-020/he-020_fronds_v1'; C = json.load(open(path(B+'.json')))['cards']; Z = [(tuple(c['uv']), tuple(c['cardSizeMeters']), c['pivotLocal'][1]) for c in C]
    for i, (nm, L) in enumerate((('green', 1.0), ('yellowgreen', .85), ('autumn', .75))):
        def f(d):
            m = Mesh(); r = np.random.default_rng(20+i); n = (18, 10, 3)[d]
            for k in range(n):
                q = k/n; ring = 0 if k < n*.38 else 1; a = k*2.399963+r.normal(0, .15); up = (84 if ring == 0 else 66)+r.normal(0, 5); l = L*(.80 if ring == 0 else 1.05)*r.uniform(.85, 1.1); cc = Z[i] if not (i == 0 and k % 6 == 5) else Z[3]; wedel(m, (np.cos(a)*.03, 0, np.sin(a)*.03), a, l*1.25, up if d < 2 else 58, cc, (4, 2, 1)[d], 1.25 if d < 2 else 1.7, .62+.42*ring)
            return m
        emit('HE-020', f'fern_{nm}', 1, f, {1: cut_mat('he020_fronds', B)}, (300, 80, 12))
def strauch(aid, nm, ver, Z, tex, tn, H, W, n, size, seed, bud, stem, frei=0., wide=1.25):
    def f(d):
        r = np.random.default_rng(seed); m = Mesh(); S = []; ns = max(4, int(5+W*2))
        for k in range(ns): a = k*2.399963+r.normal(0, .3); q = np.sqrt((k+.3)/ns); u = V(np.cos(a), 0, np.sin(a)); h = H*r.uniform(.62, .95)*(1-.25*q); e = u*W*.46*q*r.uniform(.8, 1.15)+V(0, h, 0); S.append(([u*.04, lerp(u*.04, e, .5)+u*W*.05+V(0, .04*H, 0), e], u))
        A = []; nn = n[d]
        for k in range(nn): s, u = S[k % ns]; t = (.28+.72*r.random()**.7); p = lerp(lerp(V(*s[0]), s[1], t), lerp(s[1], s[2], t), t); A.append((p+r.normal(0, .05*W, 3), unit(u*.7+V(0, .75, 0)+r.normal(0, .5, 3)), r.uniform(.8, 1.2)))
        l = leafcards(A, Z, (0, H*.30, 0), size*(1, 1.45, 2.5)[d], 1, wide=wide, bot=.55, seed=seed, hl=1.0)
        if d < 2: [stiele(m, s, .014*H+.004, .004, 4 if d == 0 else 3, c=stem) for s, _ in S[:ns if d == 0 else 3]]
        for p in l.parts: p['P'][:, 1] = np.maximum(p['P'][:, 1], .0)
        m.parts += l.parts; return m
    emit(aid, nm, ver, f, {0: STIEL, 1: cut_mat(tn, tex)}, bud)
def he021():
    b = 'herbstwald/HE-021/he-021_shrubs_v1'; J = b+'.json'
    for i, (nm, k, H, W, sz) in enumerate((('dogwood', 'dogwood-red', 1.6, 1.5, .72), ('bilberry', 'bilberry', .55, .9, .34), ('maple_young', 'maple-young', 1.8, 1.2, .74), ('hazel', 'hazel-orange', 1.2, 1.4, .60))): strauch('HE-021', nm, 1, cards(J, (k,)), b, 'he021_leaves', H, W, (135, 40, 8), sz, 40+i, (700, 200, 40), ('7a2c24', '5a4030', '6a5040', '6a4a34')[i])
def ge023():
    b = 'hafenstadt/HA-034/ha-034_branches_v1'
    for i, (H, W) in enumerate(((.8, 1.0), (1.3, 1.5), (2.0, 2.0))): strauch('GE-023', f'bush_{"abc"[i]}', 1, cards(b+'.json', ('leaf-green',)), b, 'ha034_leaves', H, W, (136, 40, 8), .50*H**.6, 60+i, (700, 200, 40), '5f4a38')
def ha037():
    b = 'hafenstadt/HA-037/ha-037_agave_v1'; n = 512; y, x = np.mgrid[0:n, 0:n]/n; F = np.zeros((n, n, 3)); H = np.zeros((n, n)); g1 = (tfbm(n, n, 4, 8, 3)-.5)*2.3; g2 = (tfbm(n, n, 6, 60, 4)-.5)*2
    for k, (c, ed, tip) in enumerate(((('4f7470', '7a9e94', 'a4bfb0'), 'd8cf9a', '6a4a30'), (('5a7a4c', '7f9d62', 'a8bd80'), 'b8604a', '9a5a40'))):
        m = (x*2).astype(int) == k; u = np.abs((x*2 % 1)-.5)*2; C = ramp(.55-.35*u+.18*g1+.10*g2+.18*np.sin(y*40+3*g1)*.35, *c); C = lerp(C, col(ed)*np.ones(3), (ss(.84, .93, u)*.9)[..., None]); C = lerp(C, col(tip)*np.ones(3), ss(.07, .03, y)[..., None]); sp = (np.sin(y*np.pi*2*22) > .55)*ss(.86, .95, u); C = lerp(C, col(tip)*np.ones(3), (sp*.8)[..., None]); C = C*lerp(1, .72, ss(.75, 1, y))[..., None]; F = np.where(m[..., None], C, F); H = np.where(m, g2*.8+2*ss(.95, .8, u), H)
    save(b+'_f.png', np.clip(F, 0, 1)); save(b+'_n.png', normal_from_height(ndi.gaussian_filter(H, 1), .7)); save(b+'_r.png', .55+.12*g1)
    def blatt(m, a, up, L, W, T, k, seg, bow, rings=3):
        t = np.linspace(0, 1, seg+1); th = np.radians(up)+bow*t; s = L/seg; r = np.r_[0, np.cumsum(np.cos(th[:-1])*s)]+.02; yy = np.r_[0, np.cumsum(np.sin(th[:-1])*s)]; e = V(np.cos(a), 0, np.sin(a)); X = V(-np.sin(a), 0, np.cos(a)); sc_ = np.r_[.30, np.ones(seg)] if seg > 1 else np.ones(2); r = r-.05; wt = W*sc_*np.where(t < .35, lerp(.62, 1, t/.35), (1-np.clip((t-.35)/.65, 0, 1)**1.7))+.002; P = []; U = []
        for i in range(seg+1): p = e*r[i]+V(0, yy[i]+.01, 0); n = V(0, np.cos(th[i]), 0)-e*np.sin(th[i]); q = [p-X*wt[i]/2+n*T*sc_[i]*.55*(1-t[i]), p-n*T*.10*(1-t[i]), p+X*wt[i]/2+n*T*sc_[i]*.55*(1-t[i]), p-n*T*sc_[i]*(1-t[i]), p-X*wt[i]/2+n*T*sc_[i]*.55*(1-t[i])]; P.append(q); U.append([((k+q_)/2, 1-t[i]*.98-.01) for q_ in (.02, .5, .98, .5, .02)])
        m.grid(np.array(P)[:, ::(1 if seg > 0 else 2)], np.array(U), crease=65, C=np.repeat(lerp(.5, 1, ss(0, .4, t)), 5)[:, None]*np.ones(3), flip=False)
    def f(d, k):
        m = Mesh(); r = np.random.default_rng(37+k); n = ((25, 12, 2), (25, 12, 2))[k][d]
        for i in range(n): q = (i+.5)/n; up = lerp(80, 14, q**.9)+r.normal(0, 4); blatt(m, i*2.399963, up, (.95 if k == 0 else .52)*lerp(.72, 1.0, q)*r.uniform(.92, 1.06), (.20 if k == 0 else .085), (.07 if k == 0 else .035), k, (2, 1, 1)[d], (-.25 if k == 0 else .55)*(1 if q > .3 else .3))
        return m
    M = {0: material('ha037_agave', b+'_f.png', b+'_n.png', b+'_r.png', double=True)}
    for k, nm in enumerate(('agave', 'aloe')): emit('HA-037', nm, 1, lambda d: f(d, k), M, (400, 100, 20))
def he027():
    b = 'herbstwald/HE-022/he-022_dense_v1'; M = {0: material('he022_leaves', b+'_f.png', b+'_n.png', b+'_r.png'), 1: material('he024_loose', 'herbstwald/HE-024/he-024_strips_v1_f.png', rough=.85, alpha=.5)}
    for i, (R, H) in enumerate(((.55, .16), (.9, .20), (1.25, .22))):
        def f(d):
            m = Mesh(); nr, ns = ((4, 18), (2, 9), (1, 6))[d]; a = np.linspace(0, 2*np.pi, ns+1); t = np.linspace(1, 0, nr+1); w = 1+.16*np.sin(a*3+i)+.10*np.sin(a*5+2*i); P = np.array([[(np.cos(q)*R*u*k*1.0, H*(1-u**2)**1.3*(1+.18*np.sin(q*2+i)*u)-.012*(u == 1), -np.sin(q)*R*u*k*.8) for q, k in zip(a, w)] for u in t]); m.grid(P, P[..., [0, 2]]/2+.5, C=np.repeat(lerp(1, .85, t), ns+1)[:, None]*np.ones(3), crease=80); r = np.random.default_rng(27+i)
            for k in range((26, 9, 2)[d]):
                q = k*2*np.pi/(26, 9, 2)[d]+r.normal(0, .06); kk = R*np.interp(q % 6.283, a, w); o = V(np.cos(q)*kk*.72, H*.52, -np.sin(q)*kk*.72*.8); e = V(np.cos(q)*kk*1.28, .012, -np.sin(q)*kk*1.28*.8); s = unit(np.cross(V(0, 1, 0), e-o)); W = (.42, .8, 1.5)[d]*R*.6; u0 = r.uniform(0, .7); v = (2+k % 2)*.25; m.quad(e-s*W/2, e+s*W/2, o+s*W/2+(0, .012, 0), o-s*W/2+(0, .012, 0), (u0, v+.01, u0+.14*R*1.6, v+.24), mat=1, N=np.tile([0, 1., 0], (4, 1)))
                if d == 0 and k % 2 == 0: a0 = r.uniform(0, 6.28); c = V(np.cos(a0)*kk*.4*r.random(), H*.93, np.sin(a0)*kk*.3*r.random()); x = V(np.cos(q), .18, np.sin(q))*.24*R; z = V(np.sin(q), .10, -np.cos(q))*.18*R; m.quad(c-x-z, c+x-z, c+x+z, c-x+z, (u0, .76, u0+.16, .99), mat=1, N=np.tile([0, 1., 0], (4, 1)))
            for p in m.parts:
                n = np.cross(p['P'][p['F'][0, 1]]-p['P'][p['F'][0, 0]], p['P'][p['F'][0, 2]]-p['P'][p['F'][0, 0]])
                if n[1] < 0 and p['mat'] == 1: p['F'] = p['F'][:, ::-1]
            return m
        emit('HE-027', f'pile_{"abc"[i]}', 1, f, M, (300, 80, 16))
if __name__ == '__main__':
    J = [st020, ha033, he020, he021, ge023, ha037, he027]
    for j in J:
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
