"""Tiere: glatte Koerper aus weich verschmolzenen Kapseln, Farbe seitlich projiziert (u laengs Z, v = Hoehe)."""
from stoffe import *
from skimage import measure
def torus(*a, **k): import p1_moebel as F; F.torus(*a, **k)
class Tier:
    """T: (a, b, ra, rb, Farbe[, Streckung (sx,sy,sz)]); a.x != 0 wird gespiegelt, 'e' als letztes Element = einseitig."""
    def __init__(s, T, F, k, res=150, rauh=0, rfreq=20, stand=True, boden=None):
        s.F = F; P = []
        for t in T:
            one = t[-1] == 'e'; t = t[:-1] if one else t; sc = t[5] if len(t) > 5 else (1, 1, 1); P.append((*t[:5], sc))
            if not one and (abs(t[0][0]) > 1e-6 or abs(t[1][0]) > 1e-6): P.append(((-t[0][0], *t[0][1:]), (-t[1][0], *t[1][1:]), *t[2:5], sc))
        s.P = P; A = np.array([p[0] for p in P]+[p[1] for p in P], float); r = np.array([p[2] for p in P]+[p[3] for p in P])[:, None]; lo, hi = (A-r).min(0)-2*k-.02*np.ptp(A), (A+r).max(0)+2*k+.02*np.ptp(A)
        h = (hi-lo).max()/res; n = np.ceil((hi-lo)/h).astype(int)+1; s.lo, s.h = lo, h; X = lo+h*np.stack(np.meshgrid(*[np.arange(q) for q in n], indexing='ij'), -1).astype(np.float32); s.k = k
        D = s.sdf(X); 
        if rauh: D = D+rauh*fbm3(X.reshape(-1, 3)*rfreq, 3, 2).reshape(D.shape)
        if stand: D = np.maximum(D, .001-X[..., 1])
        s.D = D; V_, F_, _, _ = measure.marching_cubes(D, 0); s.V = lo+V_*h; s.T = F_[:, ::-1]; g = np.stack(np.gradient(ndi.gaussian_filter(D, .8)), -1); s.g = g
        q = s.V[s.T[:200]]; nn = np.cross(q[:, 1]-q[:, 0], q[:, 2]-q[:, 0]); gg = s.grad(q.mean(1)); 
        if (nn*gg).sum(1).mean() < 0: s.T = s.T[:, ::-1]
    def grad(s, p): i = ((p-s.lo)/s.h).T; return unit(np.stack([ndi.map_coordinates(s.g[..., c], i, order=1, mode='nearest') for c in range(3)], -1))
    def dist(s, X, p):
        a, b, ra, rb, _, sc = p; sc = np.array(sc, np.float32); a, b = np.array(a, np.float32)*sc, np.array(b, np.float32)*sc; q = X*sc; ab = b-a; L = ab@ab; t = np.clip(((q-a)@ab)/L, 0, 1) if L > 1e-12 else np.zeros(X.shape[:-1]); d = q-a-t[..., None]*ab; return (np.sqrt((d*d).sum(-1))-(ra+(rb-ra)*t))/max(sc)
    def sdf(s, X):
        S = 0
        for p in s.P: S = S+np.exp(-np.clip(s.dist(X, p)/s.k, -40, 40))
        return -s.k*np.log(S)
    def xs(s, y, z):
        """Aeusserste Oberflaeche (x > 0) in der Seitenansicht."""
        j = np.clip(((y-s.lo[1])/s.h), 0, s.D.shape[1]-1); l = np.clip(((z-s.lo[2])/s.h), 0, s.D.shape[2]-1); M = s.D < 0; n = len(M); X = np.where(M.any(0), n-1-M[::-1].argmax(0), 0); return s.lo[0]+s.h*X[np.round(j).astype(int), np.round(l).astype(int)], M.any(0)[np.round(j).astype(int), np.round(l).astype(int)]
    def bild(s, w, h, extra=None, seed=1, fell=(40, 6), fk=.07):
        """Textur w x h; Rahmen = Seitenansicht."""
        lo, hi = s.V.min(0), s.V.max(0); m = .03; s.fr = (lo[2]-m*np.ptp([lo[2], hi[2]]), hi[2]+m*np.ptp([lo[2], hi[2]]), lo[1]-m*np.ptp([lo[1], hi[1]]), hi[1]+m*np.ptp([lo[1], hi[1]]))
        z, y = np.meshgrid(np.linspace(s.fr[0], s.fr[1], w), np.linspace(s.fr[3], s.fr[2], h)); x, ok = s.xs(y, z); X = np.stack([x, y, z], -1); W, C = 1e-9, 0
        for p in s.P: q = np.exp(-np.clip(s.dist(X, p)/(s.k*.55), -30, 60))[..., None]; W = W+q; C = C+q*col(s.F[p[4]])
        C = C/W; f1 = (tfbm(h, w, 5, 5, seed=seed)-.5)*2.2; f2 = (tfbm(h, w, *fell, seed=seed+1, octv=3)-.5)*2.2
        if extra: C = extra(C, X, f1, f2)
        C = np.clip(C*(1+fk*f1+1.3*fk*f2)[..., None], 0, 1); i = ndi.distance_transform_edt(~ok, return_distances=False, return_indices=True); return C[i[0], i[1]], f2*1.3, .9
    def uv(s, P, r): return np.c_[lerp(r[0], r[2], (P[:, 2]-s.fr[0])/(s.fr[1]-s.fr[0])), lerp(r[1], r[3], (s.fr[3]-P[:, 1])/(s.fr[3]-s.fr[2]))]
    def netz(s, m, n, r, ao=.62, t=(0, 0, 0)):
        P, F = decimate(s.V, s.T, n); N = s.grad(P); C = lerp(ao, 1, ss(-1, .35, N[:, 1])); q = P[F]; fn = unit(np.cross(q[:, 1]-q[:, 0], q[:, 2]-q[:, 0])); f = F.ravel(); fnn = np.repeat(fn, 3, 0); nn = N[f]; bad = (nn*fnn).sum(1) < .35; nn[bad] = unit(nn[bad]*.5+fnn[bad]); m.add(P[f]+V(*t), np.arange(len(f)).reshape(-1, 3), s.uv(P, r)[f], C[f][:, None]*np.ones(3), N=nn); return m
    def auge(s, m, y, z, r, reg, d, ein=.35, nur=None):
        if d: return
        x, _ = s.xs(np.array(y), np.array(z))
        for q in (-1, 1):
            if nur and q != nur: continue
            e = Mesh(); e.lathe([(r, 0), (r*.75, r*.55), (0, r*.8)], 6, reg); m.join(e, align(unit(V(q*1, .12, .35))), (q*(float(x)-ein*r), y, z))
def horn(m, pts, rad, n, reg, sp=True, **k):
    for s in ((-1, 1) if sp else (1,)): m.tube(np.array(pts)*[s, 1, 1], rad, n, reg, vm=None, **k)
def fertig(B, w, h=None): return Atlas(B, w, h or w)
FL = lambda A, y, w: (A.put('DUNKEL', 0, y, w, w, einfach(w, w, '17120f', .4)), A.put('HORN', w, y, w, w, lack(w, w, '6a5c48', 'b8a88a', None, 3)), A.put('HUF', 2*w, y, w, w, lack(w, w, '2a231e', '40362e', None, 4)))
def geweih(m, d, s=1., o=(0, 0, 0), reg=None):
    if d == 2: 
        for q in (-1, 1): m.tube(np.array([(q*.04, 0, 0), (q*.26, .42, -.10), (q*.16, .70, .02)])*s+V(*o), .02*s, 3, reg, vm=None)
        return
    n = 5 if d == 0 else 3; H = [(.04, 0, 0), (.13, .14, -.07), (.25, .32, -.12), (.27, .52, -.08), (.20, .70, .0)]; Z = [([(.07, .05, -.02), (.12, .10, .12), (.13, .20, .19)], .014), ([(.24, .30, -.12), (.31, .34, .03), (.30, .43, .10)], .013), ([(.27, .50, -.08), (.35, .60, -.02), (.34, .70, .02)], .012), ([(.26, .54, -.08), (.27, .68, -.14), (.24, .78, -.16)], .012)]
    for q in (-1, 1): 
        m.tube(np.array(H)*[q*s, s, s]+V(*o), np.array([.026, .021, .019, .015, .005])*s, n, reg, vm=None)
        for p, r in Z[:4 if d == 0 else 2]: m.tube(np.array(p)*[q*s, s, s]+V(*o), np.array([r, r*.75, .003])*s, 4 if d == 0 else 3, reg, vm=None)
# ---------------------------------------------------------------- Reh, Hirsch
def hirschart(sc, neck, F, k=.018, dick=1., maehne=False):
    """Schulterhoehe 1 vor Skalierung sc."""
    n0, n1, h0, h1 = neck; e = np.array(h1)-h0; q = lambda *p: tuple(np.array(p)*sc); hz = unit(e); up = unit(np.cross(np.cross(hz, (0, 1, 0)), hz)); h0 = np.array(h0)
    T = [((0, .80, -.36), (0, .805, .22), .160*dick, .170*dick, 'K'), ((0, .85, -.42), (0, .87, -.20), .135*dick, .13*dick, 'K'), ((0, .90, .16), (0, .86, .26), .11, .12, 'K'), ((0, .70, .05), (0, .73, .22), .13, .13, 'B'), ((0, .72, -.12), (0, .72, .0), .115, .12, 'B'), ((0, .75, .28), (0, .78, .34), .125*dick, .11*dick, 'K'), ((0, .83, -.535), (0, .76, -.55), .055, .045, 'S')]
    T += [(n0, n1, .115*dick, .066*dick, 'K'), (tuple(h0), tuple(h0+e*.45), .072, .058, 'G'), (tuple(h0+e*.45), h1, .046, .036, 'G'), (h1, tuple(np.array(h1)+hz*.012), .033, .028, 'N')]
    eb = h0-hz*.03+up*.045; T += [((.05, *eb[1:]), tuple(np.array((.135, *eb[1:]))+up*.085-hz*.035), .030, .018, 'O', (1, 1, 1)), ((.095, *(eb+up*.045-hz*.02)[1:]), (.105, *(eb+up*.05-hz*.02)[1:]), .030, .028, 'O')]
    if maehne: T += [((0, .80, .36), tuple(lerp(np.array(n0), np.array(n1), .75)-up*.02), .15, .105, 'M')]
    L = [((.085, .72, .25), (.085, .42, .27), .078, .036, 'L'), ((.085, .42, .27), (.085, .09, .25), .029, .022, 'L'), ((.085, .055, .255), (.085, .015, .27), .024, .029, 'H'), ((.09, .80, -.37), (.095, .56, -.31), .125*dick, .062, 'K'), ((.095, .55, -.33), (.095, .42, -.465), .048, .031, 'L'), ((.095, .42, -.465), (.095, .09, -.42), .029, .022, 'L'), ((.095, .055, -.415), (.095, .015, -.40), .024, .029, 'H')]
    return Tier([(q(*a), q(*b), ra*sc, rb*sc, *r) for a, b, ra, rb, *r in T+L], F, k*sc, res=165), h0*sc, hz, up
def fellmuster(C, X, f1, f2): return C
def he032():
    B = 'herbstwald/HE-032/he-032_deer_v1'; A = fertig(B, 512); FL(A, 448, 64); W = 512
    R1 = dict(K='9c6840', B='c0996e', S='efe4d0', G='96684a', N='1f1916', O='7c5238', L='9a6238', H='241e1a', M='8a5a38'); S1 = dict(R1, K='85583a', B='a8845c', G='6e4e38', L='6c4a34', M='4e3828', O='6e4c36')
    std = ((0, .86, .33), (0, 1.24, .52), (0, 1.33, .54), (0, 1.235, .74)); gr = ((0, .80, .33), (0, .42, .66), (0, .33, .70), (0, .12, .82)); hi = ((0, .87, .33), (0, 1.20, .50), (0, 1.29, .52), (0, 1.195, .75))
    Z = [('roe_standing', hirschart(1.1, std, R1), (0, 0, 256, 224), 1.1), ('roe_grazing', hirschart(1.1, gr, R1), (256, 0, 256, 224), 1.1), ('stag', hirschart(1.5, hi, S1, dick=1.10, maehne=True), (0, 224, 256, 224), 1.5)]
    def ex(sc):
        def f(C, X, f1, f2): y, z = X[..., 1]/sc, X[..., 2]/sc; k = ss(-.47, -.55, z+.02*f1)*ss(.62, .72, y); C = lerp(C, col('f0e6d2')*np.ones(3), k[..., None]); k = ss(.93, 1.0, y+.02*f1)*(z < .25); return C*(1-.18*k)[..., None]
        return f
    for n, (T, *_), r, sc in Z: A.put(n, *r, T.bild(r[2], r[3], ex(sc), 3), nst=.5, pad=0)
    A.save(r=False); U = felder(B); M = {0: material('he032_deer', B+'_f.png', B+'_n.png', rough=.92)}
    for n, (T, h0, hz, up), r, sc in Z:
        def f(d):
            m = Mesh(); st = n == 'stag'; T.netz(m, ((1380, 330, 80) if not st else (1000, 270, 56))[d], U[n]); e = h0+hz*.045*sc+up*.022*sc; T.auge(m, e[1], e[2], .0135*sc, U['DUNKEL'], d)
            if st: geweih(m, d, .92, tuple(h0+up*.055*sc-hz*.01), U['HORN'])
            return m
        emit('HE-032', n, 1, f, M, (1500, 400, 80))
def st045():
    B = 'stelvio/ST-045/st-045_livestock_v1'; A = fertig(B, 512); FL(A, 448, 64); D = dict(K='8a6446', B='a98a68', S='c8ae8c', G='77563c', N='2a2320', W='e6dccb', O='6e4e36', L='6a4c36', H='241e1a', E='d8a894'); SH = dict(K='e2d8c2', B='d2c6ae', G='4a4038', N='241e1a', O='4a4038', L='4a4038', H='221c18')
    kopf = lambda x0, y0, z0, dy, dz: [((0, y0, z0), (0, y0+dy*.55, z0+dz*.55), .125, .10, 'G'), ((0, y0+dy*.5, z0+dz*.5), (0, y0+dy*.93, z0+dz*.93), .09, .082, 'W'), ((0, y0+dy, z0+dz), (0, y0+dy*1.04, z0+dz*1.06), .066, .06, 'N'), ((.10, y0+.05, z0-.03), (.27, y0+.03, z0-.06), .042, .030, 'O'), ((.17, y0+.03, z0-.045), (.20, y0+.02, z0-.045), .045, .04, 'O'), ((0, y0+.09, z0-.01), (0, y0+.06, z0+.05), .075, .07, 'W')]
    T1 = [((0, 1.00, -.55), (0, .99, .42), .315, .31, 'K'), ((0, .83, -.32), (0, .82, .25), .29, .27, 'B'), ((0, 1.12, -.68), (0, 1.13, -.3), .20, .2, 'K'), ((.13, 1.12, -.72), (.13, 1.05, -.68), .13, .14, 'K'), ((0, 1.14, .30), (0, 1.12, .48), .20, .2, 'K'), ((0, .85, .50), (0, .92, .62), .24, .2, 'K'), ((0, 1.10, .52), (0, 1.30, .90), .22, .145, 'K'), ((0, .92, .66), (0, 1.10, .84), .10, .08, 'K'), *kopf(0, 1.36, .95, -.24, .30), ((.20, .85, .42), (.19, .48, .46), .13, .07, 'K'), ((.19, .48, .46), (.19, .13, .44), .058, .045, 'L'), ((.19, .08, .45), (.19, .025, .47), .052, .06, 'H'), ((.20, .92, -.60), (.21, .60, -.58), .19, .09, 'K'), ((.21, .60, -.58), (.20, .48, -.70), .078, .058, 'L'), ((.20, .48, -.70), (.20, .13, -.67), .055, .045, 'L'), ((.20, .08, -.66), (.20, .025, -.64), .052, .06, 'H'), ((0, .60, -.36), (0, .57, -.30), .12, .10, 'E')]
    T2 = [((0, .42, -.50), (0, .45, .42), .33, .30, 'K'), ((0, .30, -.35), (0, .30, .3), .32, .29, 'B'), ((0, .56, -.62), (0, .60, -.2), .19, .2, 'K'), ((0, .62, .25), (0, .62, .42), .19, .2, 'K'), ((0, .42, .50), (0, .50, .60), .23, .19, 'K'), ((0, .64, .48), (0, .92, .80), .20, .14, 'K'), ((0, .52, .62), (0, .74, .78), .10, .08, 'K'), *kopf(0, .99, .84, -.22, .31), ((.22, .34, .45), (.25, .13, .74), .12, .075, 'K'), ((.25, .11, .76), (.21, .06, .46), .058, .045, 'L'), ((.21, .055, .43), (.21, .045, .38), .05, .05, 'H'), ((.27, .36, -.45), (.38, .15, -.05), .21, .09, 'K'), ((.39, .12, -.03), (.42, .065, -.38), .062, .045, 'L'), ((.42, .055, -.42), (.42, .05, -.47), .05, .055, 'H')]
    T3 = [((0, .56, -.28), (0, .58, .22), .225, .225, 'K'), ((0, .50, -.18), (0, .50, .14), .20, .20, 'B'), ((0, .64, -.34), (0, .66, .2), .15, .15, 'K'), ((0, .64, .26), (0, .78, .40), .155, .12, 'K'), ((0, .84, .44), (0, .72, .60), .075, .050, 'G'), ((0, .705, .615), (0, .70, .625), .042, .040, 'N'), ((0, .89, .40), (0, .88, .44), .075, .07, 'K'), ((.06, .86, .41), (.17, .82, .39), .026, .018, 'O'), ((.11, .38, .18), (.11, .07, .18), .045, .028, 'L'), ((.11, .04, .185), (.11, .015, .195), .03, .034, 'H'), ((.12, .40, -.28), (.12, .27, -.30), .07, .042, 'L'), ((.12, .27, -.30), (.12, .07, -.28), .034, .027, 'L'), ((.12, .04, -.275), (.12, .015, -.265), .03, .034, 'H'), ((0, .56, -.50), (0, .42, -.53), .045, .035, 'K')]
    def kuh(C, X, f1, f2): y, z = X[..., 1], X[..., 2]; k = ss(.05, .5, z)*.16; return C*(1-k*0)[..., None]*(1+.05*f1)[..., None]
    Z = [('cow_standing', Tier(T1, D, .034), (0, 0, 256, 192), kuh), ('cow_lying', Tier(T2, D, .034), (256, 0, 256, 192), kuh), ('sheep', Tier(T3, SH, .020, rauh=.020, rfreq=17), (0, 192, 256, 256), None)]
    for n, T, r, e in Z: A.put(n, *r, T.bild(r[2], r[3], e, 5, fell=(30, 8) if n != 'sheep' else (28, 28), fk=.06 if n != 'sheep' else .09), nst=.45 if n != 'sheep' else 1., pad=0)
    A.put('HELL', 192, 448, 64, 64, lack(64, 64, 'd8ccb0', 'ece2ca', None, 8)); A.save(r=False); U = felder(B); M = {0: material('st045_livestock', B+'_f.png', B+'_n.png', rough=.92)}
    for n, T, r, e in Z:
        def f(d):
            m = Mesh(); cow = n != 'sheep'; T.netz(m, (1340 if cow else 1460, 360 if cow else 398, 68 if cow else 80)[d], U[n]); y0, z0 = (1.36, .95) if n == 'cow_standing' else (.99, .84)
            if cow:
                T.auge(m, y0-.035, z0+.085, .021, U['DUNKEL'], d); q = [(.07, y0+.10, z0-.03), (.17, y0+.15, z0-.03), (.22, y0+.25, z0+.01)]
                horn(m, q if d == 0 else q[::2], [.026, .019, .004] if d == 0 else [.025, .006], 5 if d == 0 else 3, U['HELL'])
                if d < 2: p = [(0, 1.17, -.90), (0, 1.02, -.97), (.02, .66, -.95), (.01, .52, -.94)] if n == 'cow_standing' else [(0, .60, -.80), (.05, .36, -.90), (.14, .08, -.88), (.30, .04, -.80)]; m.tube(p if d == 0 else p[::3], [.032, .022, .018, .04] if d == 0 else .025, 5 if d == 0 else 3, U['HUF'] if False else U['HORN'], vm=None, C=(.62, .5, .42)); d == 0 and m.tube([p[3], tuple(np.array(p[3])+((0, -.14, 0) if n == 'cow_standing' else (.12, -.005, .04)))], [.04, .01], 5, U['HUF'], vm=None)
            else: T.auge(m, .815, .505, .012, U['DUNKEL'], d)
            return m
        emit('ST-045', n, 1, f, M, (1500, 400, 80))
# ---------------------------------------------------------------- Murmeltier, Gaemse
def st052():
    B = 'stelvio/ST-052/st-052_wildlife_v1'; A = fertig(B, 512); FL(A, 448, 64); G = dict(K='5e4430', B='80603f', S='d8c8a8', G='d6c4a0', N='1c1614', O='6a5040', L='3a2a20', H='1c1614', M='34261c'); Mu = dict(K='8c6c48', B='c49e68', G='6e5640', N='1e1814', S='b8a488', O='7a5c40', L='a8804f', H='3a2c22', T='2e241c')
    g, h0, hz, up = hirschart(.80, ((0, .86, .32), (0, 1.15, .48), (0, 1.24, .50), (0, 1.13, .69)), G, dick=1.12); y0 = .36
    T = [((0, .13, -.02), (0, .22, .0), .108, .10, 'K'), ((0, .16, .035), (0, .28, .045), .085, .07, 'B'), ((0, .22, .0), (0, .36, .025), .095, .066, 'K'), ((0, .43, .035), (0, .425, .07), .060, .050, 'K'), ((0, .412, .085), (0, .405, .115), .036, .030, 'S'), ((0, .42, .138), (0, .42, .142), .012, .012, 'N'), ((.045, .475, .02), (.052, .487, .016), .017, .013, 'O'), ((.075, .32, .03), (.072, .245, .085), .032, .022, 'K'), ((.072, .245, .085), (.040, .235, .125), .020, .016, 'L'), ((.07, .07, .0), (.075, .05, .05), .062, .04, 'K'), ((.065, .02, .06), (.068, .016, .135), .025, .018, 'H'), ((0, .07, -.10), (0, .035, -.18), .042, .032, 'K'), ((0, .032, -.20), (0, .028, -.29), .034, .022, 'T')]
    mt = Tier(T, Mu, .012)
    def ex(C, X, f1, f2):  # dunkle Gesichtsstreifen, Aalstrich
        y, z = X[..., 1]/.8, X[..., 2]/.8; s = np.abs((y-1.215)+(z-.56)*.55); k = ss(.030, .016, s)*ss(.45, .50, z)*(y > 1.05); C = lerp(C, col('241a14')*np.ones(3), .9*k[..., None]); k = ss(.93, .98, y)*(z < .3); C = C*(1-.35*k)[..., None]; k = ss(-.50, -.55, z)*(y > .62); return lerp(C, col('cfbc98')*np.ones(3), k[..., None])
    A.put('chamois', 0, 0, 288, 224, g.bild(288, 224, ex, 3), nst=.5, pad=0); A.put('marmot', 288, 0, 224, 224, mt.bild(224, 224, None, 7, fell=(18, 30), fk=.10), nst=.7, pad=0); A.put('FELS', 0, 224, 512, 224, stein(224, 512, ('77736a', '99948a', 'bab5a9'), 8, flecken='858a62')); A.save(r=False); U = felder(B); M = {0: material('st052_wildlife', B+'_f.png', B+'_n.png', rough=.92)}
    def fels(m, n):
        P, F = icosphere(4); q = P*(1+.16*fbm3(P*1.6, 5, 3)+.05*fbm3(P*5, 9, 2))[:, None]*[.55, .40, .78]; q[:, 1] = np.minimum(q[:, 1], y0-.18+.015*fbm3(P*4, 3, 2)); q[:, 1] += .18; q = q[:]; k = ~(q[F][:, :, 1] < -.02).all(1); P, F = decimate(q, F[k], n); a, f, u = boxuv(P, F, 1.7, U['FELS']); r = U['FELS']; u = np.c_[lerp(r[0], r[2], np.clip((a[:, 2]+a[:, 0]*.3+1.1)/2.2, 0, 1)), lerp(r[3], r[1], np.clip((a[:, 1]+.45*np.abs(a[:, 0])+.3)/1.0, 0, 1))]; m.add(a, f, u, crease=35, C=lerp(.6, 1, ss(-.1, .25, a[:, 1]))[:, None]*np.ones(3))
    def f1(d):
        m = Mesh(); g.netz(m, (740, 205, 42)[d], U['chamois'], t=(0, y0-.01, 0)); fels(m, (160, 62, 16)[d]); e = h0+hz*.036+up*.018; k = Mesh(); g.auge(k, e[1], e[2], .0105, U['DUNKEL'], d); m.join(k, None, (0, y0-.01, 0)) if k.parts else 0
        o = h0+up*.05+V(0, y0-.01, 0)
        if d < 2: horn(m, np.array([(.022, 0, -.005), (.030, .10, -.01), (.036, .165, -.03), (.038, .165, -.065), (.038, .13, -.075)][:: 1 if d == 0 else 2])+o, [.012, .010, .008, .006, .002][:: 1 if d == 0 else 2], 4 if d == 0 else 3, U['DUNKEL'])
        return m
    def f2(d): m = Mesh(); mt.netz(m, (960, 300, 60)[d], U['marmot']); mt.auge(m, .445, .075, .0075, U['DUNKEL'], d); return m
    emit('ST-052', 'chamois', 1, f1, M, (1000, 300, 60)); emit('ST-052', 'marmot', 1, f2, M, (1000, 300, 60))
# ---------------------------------------------------------------- Katzen, Moewe
def ha063():
    B = 'hafenstadt/HA-063/ha-063_small_animals_v1'; A = fertig(B, 512); FL(A, 448, 64); Or = dict(K='c8803c', B='ecd2a4', S='f4e8d0', G='cc8844', N='b8685a', O='b87038', L='d49a58'); Gr = dict(K='7a7468', B='b0a898', S='ece6da', G='80796c', N='8a5a54', O='6a6458', L='8c8578'); Mo = dict(K='f4f2ec', W='a4acb0', T='26282a', S='e4a828', N='c86a28')
    a = np.radians(np.linspace(200, 470, 9)); R = .115; c = [(R*np.cos(q)*1.15, .062, R*np.sin(q)*1.0) for q in a]; r = [.072, .080, .082, .080, .076, .072, .064, .052, .05]
    S = [(c[i], c[i+1], r[i], r[i+1], 'K', 'e') for i in range(7)]; hx, hy, hz_ = -.030, .062, .125
    S += [((hx, hy, hz_), (hx-.028, hy-.012, hz_+.010), .048, .034, 'G', 'e'), ((hx-.050, hy-.018, hz_+.012), (hx-.060, hy-.020, hz_+.012), .020, .016, 'S', 'e'), ((hx+.012, hy+.035, hz_+.022), (hx+.020, hy+.066, hz_+.030), .017, .005, 'O', 'e'), ((hx+.012, hy+.035, hz_-.022), (hx+.020, hy+.066, hz_-.030), .017, .005, 'O', 'e'), ((.05, .03, .12), (-.03, .022, .165), .026, .018, 'L', 'e'), ((-.16, .03, -.02), (-.165, .024, .06), .024, .022, 'K', 'e'), ((-.165, .024, .06), (-.11, .022, .145), .022, .020, 'K', 'e'), ((-.11, .022, .145), (-.03, .020, .185), .020, .014, 'S', 'e'), ((-.075, .055, -.09), (-.10, .04, -.03), .06, .04, 'K', 'e')]
    I = [((0, .085, -.055), (0, .19, -.005), .088, .070, 'K'), ((0, .17, .0), (0, .27, .035), .070, .050, 'K'), ((0, .15, .045), (0, .25, .058), .048, .038, 'B'), ((0, .335, .055), (0, .330, .070), .050, .044, 'G'), ((0, .318, .098), (0, .316, .108), .022, .018, 'S'), ((0, .325, .124), (0, .325, .126), .007, .006, 'N'), ((.029, .368, .045), (.040, .412, .040), .021, .005, 'O'), ((.031, .19, .055), (.032, .04, .075), .027, .018, 'L'), ((.032, .018, .082), (.032, .015, .10), .019, .016, 'S'), ((.062, .075, -.045), (.068, .05, .01), .058, .035, 'K'), ((.066, .02, .02), (.062, .016, .062), .021, .017, 'S'), ((0, .03, -.13), (.09, .024, -.125), .024, .021, 'K', 'e'), ((.09, .024, -.125), (.145, .022, -.04), .021, .019, 'K', 'e'), ((.145, .022, -.04), (.12, .02, .06), .019, .014, 'O', 'e')]
    Vg = [((0, .235, -.10), (0, .262, .055), .050, .064, 'K'), ((0, .205, -.02), (0, .225, .05), .050, .055, 'K'), ((.038, .245, -.12), (.043, .270, .03), .022, .040, 'W'), ((.030, .245, -.13), (.016, .240, -.235), .018, .007, 'T'), ((0, .235, -.14), (0, .222, -.215), .024, .012, 'K'), ((0, .29, .075), (0, .355, .095), .046, .036, 'K'), ((0, .372, .098), (0, .370, .115), .037, .030, 'K'), ((0, .364, .145), (0, .360, .185), .0115, .008, 'S'), ((0, .356, .180), (0, .350, .190), .006, .005, 'N'), ((.024, .19, .0), (.026, .155, .005), .028, .014, 'K')]
    def tab(st):
        def f(C, X, f1, f2):
            y, z = X[..., 1], X[..., 2]; q = np.sin((z*1.0+y*.35+.012*f1)*st); k = ss(.25, .7, q)*ss(.05, .10, y)*(1-ss(.62, .8, C[..., 2]/C.max(-1).clip(.01))*0); return C*(1-.30*k)[..., None]
        return f
    s = Tier(S, Or, .010, res=130); i = Tier(I, Gr, .009, res=140); v = Tier(Vg, Mo, .006, res=140, stand=False); Z = [('cat_sleeping', s, (0, 0, 256, 128), tab(210)), ('cat_sitting', i, (0, 128, 224, 320), tab(190)), ('gull_standing', v, (256, 0, 256, 224), None)]
    for n, T, r, e in Z: A.put(n, *r, T.bild(r[2], r[3], e, 3, fell=(30, 12), fk=.05 if n[0] == 'c' else .02), pad=0)
    A.put('GELB', 192, 448, 64, 64, einfach(64, 64, 'dca03a', .6)); A.put('AUGE', 256, 448, 64, 64, (lambda q: (np.where((q < .45)[..., None], col('14100c'), col('b8b04a')), q*0, .3))(np.hypot(*np.mgrid[-1:1:64j, -1:1:64j]))); A.save(r=False, n=False); U = felder(B); M = {0: material('ha063_animals', B+'_f.png', rough=.9)}
    for n, T, r, e in Z:
        def f(d):
            m = Mesh(); vo = n[0] == 'g'; T.netz(m, ((690, 180, 30) if n == 'cat_sleeping' else ((560, 140, 18) if vo else (650, 180, 30)))[d], U[n])
            if n == 'cat_sitting' and d == 0:
                for q in (-1, 1): e = Mesh(); e.lathe([(.0095, 0), (.007, .004), (0, .0055)], 7, (U['AUGE'][0], U['AUGE'][1], U['AUGE'][2], U['AUGE'][3])); m.join(e, align(unit(V(q*.42, .05, 1))), (q*.0195, .342, .1035))
            if vo:
                T.auge(m, .379, .113, .0055, U['DUNKEL'], d)
                for q in (-1, 1): m.tube([(q*.026, .165, .003), (q*.026, .008, .008)], .0055, 4 if d == 0 else 3, U['GELB'], vm=None); y_ = .004; m.add([(q*.026, .010, -.004), (q*.026-.024, y_, .050), (q*.026, y_, .058), (q*.026+.024, y_, .050)], [[0, 1, 2], [0, 2, 3]], [(U['GELB'][0], U['GELB'][1])]*4) if d < 2 else 0
            return m
        emit('HA-063', n, 1, f, M, (700, 180, 30))
# ---------------------------------------------------------------- Eichhoernchen, Fuchs
def he034():
    B = 'herbstwald/HE-034/he-034_wildlife_v1'; A = fertig(B, 512); FL(A, 448, 64); E = dict(K='a84e24', B='f0e4d0', S='f0e4d0', G='a85228', N='2a1a14', O='8a3c1c', L='9a4824', T='9c4520', U='b85c2c', Q='6e4422'); Fu = dict(K='c0622a', B='e8d8c0', S='f4ecde', G='c46a30', N='1a1412', O='2e2420', L='2a201c', T='b45a28', H='1e1814')
    e = Tier([((0, .055, -.012), (0, .105, .0), .046, .040, 'K'), ((0, .07, .020), (0, .125, .026), .034, .026, 'B'), ((0, .10, .0), (0, .145, .015), .038, .028, 'K'), ((0, .178, .030), (0, .174, .046), .028, .021, 'G'), ((0, .166, .058), (0, .165, .064), .0125, .010, 'S'), ((0, .170, .074), (0, .170, .075), .004, .004, 'N'), ((.016, .200, .022), (.021, .224, .016), .0085, .003, 'O'), ((.028, .130, .020), (.027, .110, .046), .014, .010, 'K'), ((.027, .110, .046), (.012, .118, .066), .009, .007, 'L'), ((.034, .042, -.008), (.038, .030, .022), .032, .018, 'K'), ((.036, .010, .015), (.037, .008, .055), .011, .008, 'L'), ((0, .02, -.045), (0, .035, -.082), .018, .026, 'T'), ((0, .035, -.082), (0, .105, -.102), .030, .037, 'T'), ((0, .105, -.102), (0, .185, -.086), .038, .038, 'U'), ((0, .185, -.086), (0, .232, -.062), .036, .026, 'U'), ((0, .232, -.062), (0, .238, -.040), .024, .014, 'U'), ((0, .118, .074), (0, .120, .075), .012, .012, 'Q')], E, .0055, res=150, rauh=.0022, rfreq=130)
    x = Tier([((0, .345, -.18), (0, .345, .10), .072, .080, 'K'), ((0, .30, -.08), (0, .29, .10), .062, .068, 'B'), ((0, .355, .12), (0, .46, .215), .070, .054, 'K'), ((0, .31, .15), (0, .41, .215), .055, .042, 'S'), ((0, .495, .235), (0, .485, .265), .054, .044, 'G'), ((0, .470, .270), (0, .460, .305), .034, .024, 'S'), ((0, .476, .275), (0, .466, .330), .024, .014, 'G'), ((0, .465, .340), (0, .465, .343), .010, .009, 'N'), ((.032, .535, .220), (.046, .592, .212), .024, .005, 'O'), ((.045, .30, .12), (.046, .19, .125), .038, .021, 'K'), ((.046, .19, .125), (.046, .04, .125), .019, .015, 'L'), ((.046, .015, .130), (.046, .013, .148), .015, .013, 'H'), ((.048, .335, -.18), (.052, .22, -.165), .062, .032, 'K'), ((.052, .22, -.165), (.052, .15, -.225), .026, .018, 'L'), ((.052, .15, -.225), (.052, .04, -.205), .017, .014, 'L'), ((.052, .015, -.20), (.052, .013, -.182), .015, .013, 'H'), ((0, .35, -.25), (0, .27, -.35), .026, .042, 'T'), ((0, .27, -.35), (0, .20, -.47), .048, .054, 'T'), ((0, .20, -.47), (0, .165, -.575), .050, .026, 'S')], Fu, .0095, res=165, rauh=.003, rfreq=60)
    A.put('squirrel', 0, 0, 224, 256, e.bild(224, 256, None, 3, fell=(36, 12), fk=.09), nst=.6, pad=0); A.put('fox', 224, 0, 288, 256, x.bild(288, 256, None, 5, fell=(40, 10), fk=.07), nst=.6, pad=0); A.save(r=False); U = felder(B); M = {0: material('he034_wildlife', B+'_f.png', B+'_n.png', rough=.92)}
    emit('HE-034', 'squirrel', 1, lambda d: (lambda m: (e.netz(m, (860, 250, 50)[d], U['squirrel']), e.auge(m, .183, .044, .0052, U['DUNKEL'], d), m)[-1])(Mesh()), M, (900, 250, 50)); emit('HE-034', 'fox', 1, lambda d: (lambda m: (x.netz(m, (860, 250, 50)[d], U['fox']), x.auge(m, .500, .272, .0068, U['DUNKEL'], d), m)[-1])(Mesh()), M, (900, 250, 50))
# ---------------------------------------------------------------- Vogelflug
def ge024():
    Z = dict(gull=dict(sp=1.3, F=dict(K='f4f2ec', S='e6a82c', N='c86a28'), oben=('8f999f', 'b4bcc0'), unten=('e8e6e0', 'faf8f2'), spitze='1e2022', br=1.0, fing=0), chough=dict(sp=.8, F=dict(K='1c1c20', S='ecc030', N='ecc030'), oben=('121216', '2a2a32'), unten=('16161a', '34343c'), spitze='0c0c0e', br=1.25, fing=4), buzzard=dict(sp=1.3, F=dict(K='6a4a30', S='d8b050', N='2a2a2c'), oben=('4a3222', '785638'), unten=('b89a74', 'e2d0b0'), spitze='2a1e18', br=1.30, fing=5))
    for n, q in Z.items():
        B = f'gemeinsam/GE-024/ge-024_{n}_v1'; A = Atlas(B, 256); L = q['sp']; b = .10*L*q['br']; g = L/1.3
        T = Tier([((0, 0, -.10*g), (0, .005, .06*g), .040*g, .058*g, 'K'), ((0, .015, .08*g), (0, .035*g, .17*g), .046*g, .036*g, 'K'), ((0, .036*g, .19*g), (0, .034*g, .20*g), .034*g, .028*g, 'K'), ((0, .028*g, .235*g), (0, .020*g, (.275 if n != 'buzzard' else .245)*g), .011*g, .006*g, 'S'), ((0, 0, -.10*g), (0, .0, -.20*g), .032*g, .012*g, 'K')], q['F'], .010*g, res=90, stand=False)
        A.put('KOERPER', 0, 0, 256, 96, T.bild(256, 96, (lambda C, X, f1, f2: C*(1+.35*np.clip(f2, -1, 1))[..., None]) if n == 'buzzard' else None, 2, fk=.05), pad=0)
        for k, nm in enumerate(('OBEN', 'UNTEN')):  # u: Schulter -> Spitze, v: Vorderkante -> Hinterkante
            h, w = 64, 256; y, x = np.mgrid[0:h, 0:w]; u, v = x/w, y/h; f = (tfbm(h, w, 6, 12, seed=k+3)-.5)*2; C = ramp(.45+.35*f+.3*(.5-v), *q['oben' if k == 0 else 'unten']); fe = np.abs(((u*22+v*3*u) % 1)-.5); C = C*(1-.28*ss(.40, .5, fe)*ss(.30, .45, v))[..., None]; rh = np.abs((v*5+.25*np.sin(u*90)) % 1-.5); C = C*(1-.12*ss(.4, .5, rh)*(v < .42))[..., None]; sp = ss(.72, .82, u+.10*(v-.5)) if n != 'buzzard' else np.maximum(ss(.80, .9, u), ss(.86, .95, v)*.8); C = lerp(C, col(q['spitze'])*np.ones(3), (sp*(1 if k == 0 else .85))[..., None])
            if n == 'gull': C = lerp(C, col('f4f2ec')*np.ones(3), (ss(.90, .95, v)*(u < .75))[..., None]*.9); C = np.where((np.hypot((u-.93)*4, v-.45) < .10)[..., None], col('f0eee8'), C)
            if n == 'buzzard' and k: C = C*(1-.25*(np.sin(u*8+v*60) > .4)*(v > .4))[..., None]
            A.put(nm, 0, 96+64*k, 256, 64, (C, 0*u, .9), pad=2)
        x, y = np.meshgrid(np.linspace(-1, 1, 128), np.linspace(0, 1, 32)); C = ramp(.5+.4*np.cos(x*40), *(q['oben'] if n != 'gull' else ('e8e6e0', 'faf8f2'))); C = np.where(((y > .78) & (y < .92))[..., None] if n == 'buzzard' else np.zeros((32, 128, 1), bool), C*.5, C); A.put('SCHWANZ', 0, 224, 128, 32, (C, x*0, .9), pad=1); A.put('AUGE', 128, 224, 32, 32, einfach(32, 32, '120e0c'), pad=2); A.save(r=False, n=False); U = felder(B); M = {0: material('ge024_'+n, B+'_f.png', rough=.9)}
        S = L/2-.045*g; sh = V(.040*g, .025*g, .05*g)
        sx = np.array([0, .22, .46, .70, 1.]); vk = np.array([.42, .62, .60, .40, -.05])*b; hk = np.array([-1.05, -.98, -.90, -.72, -.22])*b; hy = np.array([0, .05, .065, .05, .015])*L
        if q['fing']: vk = np.array([.5, .62, .62, .52, .30])*b; hk = np.array([-1.0, -1.05, -1.0, -.85, -.45])*b
        def flug(d, s):
            m = Mesh(); fi = q['fing']; ii = range(5) if d == 0 else (0, 2, 4); I = [i for i in ii if not (fi and i == 4)] if d == 0 else list(ii); cols_ = (0, .35, 1) if d == 0 else (0, 1)
            P = np.array([[(s*sx[i]*S, hy[i]+(.10*b*np.sin(np.pi*t)*(1-sx[i])), lerp(vk[i], hk[i], t)) for t in cols_] for i in I])
            for reg, ob in (('OBEN', 1), ('UNTEN', 0)): r = U[reg]; m.grid(P-V(0, 0 if ob else .0004, 0), [[(lerp(r[0], r[2], sx[i]), lerp(r[1], r[3], t)) for t in cols_] for i in I], flip=(s > 0) != bool(ob) if False else ((s > 0) == bool(ob)), crease=80)
            if fi and d == 0:  # gefingerte Handschwingen
                a = V(s*sx[3]*S, hy[3], vk[3]); c = V(s*sx[3]*S, hy[3], hk[3])
                for j in range(fi):
                    p0, p1 = lerp(a, c, j/fi), lerp(a, c, (j+1)/fi); w = np.radians(lerp(8, -52, j/(fi-1))); l = S*.32*(1-.10*j); tip = lerp(p0, p1, .5)+V(s*np.cos(w)*l, .012*L-.004*j, np.sin(w)*l)
                    for reg, ob in (('OBEN', 1), ('UNTEN', 0)): r = U[reg]; e = V(0, 0 if ob else .0004, 0); m.add([p0-e, p1-e, tip-e], [[0, 1, 2]] if (s > 0) != bool(ob) else [[0, 2, 1]], [(lerp(r[0], r[2], .78), lerp(r[1], r[3], .3)), (lerp(r[0], r[2], .78), lerp(r[1], r[3], .6)), (r[2]-.02, lerp(r[1], r[3], .5))])
            return m
        for d in range(2):
            k = Mesh(); T.netz(k, (80, 18)[d], U['KOERPER'], ao=.8); w = (.055, .11)[1]*g; r = U['SCHWANZ']; z0, z1 = -.13*g, -.30*g; nn = 4 if d == 0 else 1; X = np.linspace(-1, 1, nn+1)
            G = np.array([[(x*.022*g, .008*g, z0) for x in X], [(x*w*(.8 if n == 'gull' else 1), .004*g, z1+.02*g*x*x) for x in X]]); [k.grid(G-V(0, 0 if o else .0004, 0), [[(lerp(r[0], r[2], .5+.45*x), (r[1], r[3])[j]) for x in X] for j in (0, 1)], flip=not o) for o in (0, 1)]
            if d == 0: T.auge(k, .044*g, .195*g, .007*g, U['AUGE'], 0)
            # Ursprung unten Mitte
            lo = k.bounds()[0][1]; off = V(0, -lo, 0); k.map(lambda P: P+off); G_ = {'body': (k, (0, 0, 0)), 'wing_left': (flug(d, 1), tuple(sh+off)), 'wing_right': (flug(d, -1), tuple(sh*[-1, 1, 1]+off))}
            t = write_glb(f'{B}_lod{d}.glb', G_, M); print('GE-024', n, d, t, '!!' if t > (200, 40)[d] else '')
JOBS = [he032, st045, st052, ha063, he034, ge024]
if __name__ == '__main__':
    for j in JOBS:
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
