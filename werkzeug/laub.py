"""Blaetter, Halme, Bluten, Steine als kleine Netze. Rueckgabe jeweils (P,F,C); Ansatz im Ursprung, Laenge +Y, Oberseite +Z."""
from kit import *
def strip(ts, w, col_, z=None, fold=.25, mid=None, curl=0., rng=None):
    """Blatt aus Halbbreiten w an den Stellen ts (0..1)."""
    n = len(ts); y = np.asarray(ts); w = np.asarray(w); zc = curl*(y**2) if z is None else z; c = np.asarray(col_)
    P = np.concatenate([np.c_[-w, y, zc+fold*w], np.c_[0*y, y, zc], np.c_[w, y, zc+fold*w]]); i = np.arange(n-1); F = []
    for a, b in ((0, n), (n, 2*n)): F += [np.c_[a+i, b+i, b+i+1], np.c_[a+i, b+i+1, a+i+1]]
    m = c*1.18+.03 if mid is None else np.asarray(mid); C = np.concatenate([np.tile(c*.93, (n, 1)), np.tile(m, (n, 1)), np.tile(c, (n, 1))])
    return P, np.concatenate(F), C
def leaf(kind, c, rng=np.random.default_rng(0), curl=None):
    c = np.asarray(c, float); curl = rng.uniform(-.25, .1) if curl is None else curl
    if kind == 'oak':
        t = np.linspace(0, 1, 15); w = .27*np.sin(np.pi*np.clip(t*.92+.05, 0, 1))**.7*(.45+.62*t)*1.25; w = w*(1+.36*np.cos(t*2*np.pi*3.6+2.6)); w[0] = .015; w[-1] = .03; return strip(t, w, c, curl=curl)
    if kind == 'maple':
        A = [(-95, .28), (-80, .5), (-64, .42), (-56, .66), (-48, .66), (-40, .82), (-31, .62), (-24, .55), (-17, .72), (-11, .78), (-6, .84), (0, 1.0)]; A = A+[(-a, r) for a, r in A[-2::-1]]; a = np.radians([x for x, _ in A]); r = np.array([x for _, x in A]); q = V(0, .22)
        B = np.c_[np.sin(a)*r*.72, np.cos(a)*r*.78+.2]; P = np.r_[[[0, .2, 0]], [[0, 0, 0]], np.c_[B, curl*np.linalg.norm(B, axis=1)**2+.05*np.abs(np.sin(a*3))]]; n = len(B)
        F = [[0, i+2, i+1] for i in range(1, n)]+[[0, 2, 1], [0, 1, n+1]]; C = np.r_[[c*1.2+.04], [c*.8], np.tile(c, (n, 1))*(.88+.16*np.cos(a*5)**2)[:, None]]; return P, np.array(F)[:, ::-1], C
    sh = {'beech': (.3, .5, 1.), 'birch': (.36, .32, .7), 'lance': (.11, .45, 1.), 'olive': (.09, .5, 1.), 'round': (.42, .5, .8), 'laurel': (.2, .5, 1.), 'ivy': (.42, .25, .6)}[kind]
    t = np.linspace(0, 1, 8); p = sh[1]; w = sh[0]*np.where(t < p, np.sin(np.pi/2*t/p)**sh[2], np.cos(np.pi/2*np.clip((t-p)/(1-p), 0, 1))**1.1); w[0] = .01
    return strip(t, w, c, curl=curl)
def blade(c0, c1, w=.02, bend=.5, n=5, rng=None):
    t = np.linspace(0, 1, n); y = np.sin(t*bend)/max(bend, 1e-3)*1. if bend else t; z = (1-np.cos(t*bend))/max(bend, 1e-3); ww = w*(1-t**1.8)+.001; c = lerp(np.asarray(c0)[None], np.asarray(c1)[None], t[:, None])
    P = np.concatenate([np.c_[-ww, y, z], np.c_[ww, y, z]]); i = np.arange(n-1); return P, np.concatenate([np.c_[i, n+i, n+i+1], np.c_[i, n+i+1, i+1]]), np.r_[c*.94, c]
def rock(rng, n=2, cuts=9, flat=(1, 1, 1), rough=.06, c=(.6, .58, .54)):
    """Kantiger Stein: Kugel mit ebenen Schnitten."""
    P, F = icosphere(n); r = np.ones(len(P))
    for _ in range(cuts):
        d = unit(rng.normal(size=3)); h = rng.uniform(.55, .85); r = np.minimum(r, np.where(P@d > .05, h/np.maximum(P@d, .05), 9))
    Q = P*r[:, None]*np.asarray(flat); Q = Q*(1+rough*fbm3(P*2.3+rng.random(3)*50, 3)[:, None]); c = np.asarray(c)
    return Q, F, np.tile(c, (len(Q), 1))*(1+.10*noise3(P*2+rng.random(3)*9, 5)[:, None])
def inst(T, R, t, s, c=None):
    """Viele Kopien: T=(P,F,C), R (n,3,3), t (n,3), s (n) oder (n,3), c (n,3) Faktor."""
    P, F, C = T; n = len(t); s = np.asarray(s, float); s = s[:, None, None] if s.ndim == 1 else s[:, None, :]
    Q = np.einsum('nij,nkj->nki', R, P[None]*s)+np.asarray(t)[:, None]; G_ = F[None]+(np.arange(n)*len(P))[:, None, None]
    K = np.broadcast_to(C[None], (n, *C.shape)); K = K*np.asarray(c)[:, None] if c is not None else K
    return Q.reshape(-1, 3), G_.reshape(-1, 3), np.clip(K.reshape(-1, 3), 0, 1)
def cat(L):
    o = np.cumsum([0]+[len(p) for p, _, _ in L]); return np.concatenate([p for p, _, _ in L]), np.concatenate([f+k for (_, f, _), k in zip(L, o)]), np.concatenate([c for _, _, c in L])
def euler(yaw, tilt, tdir):
    """Blatt liegt flach (Oberseite nach +Y der Welt), gedreht um yaw, geneigt um tilt Richtung tdir. (n,3,3)"""
    out = []
    lay = RX(-90)
    for a, b, c in zip(np.atleast_1d(yaw), np.atleast_1d(tilt), np.atleast_1d(tdir)): ax = (np.cos(np.radians(c)), 0, np.sin(np.radians(c))); out.append(rot(ax, b)@RY(a)@lay)
    return np.array(out)
def wrap(T, L, Lz=None, m=.3):
    """Ueber die Kachelkante ragende Teile wiederholen. Zusammenhaengende Stuecke bleiben ganz."""
    P, F, C = T; Lz = Lz or L; L_ = [T]
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if i or j:
                Q = P+(i*L, 0, j*Lz); k = (np.abs(Q[F, 0]) < L/2+m).all(1) & (np.abs(Q[F, 2]) < Lz/2+m).all(1)
                if k.any(): u, inv = np.unique(F[k], return_inverse=True); L_.append((Q[u], inv.reshape(-1, 3), C[u]))
    return cat(L_)
def hue(c, rng, n, dv=.12, dh=.06):
    """n Farbfaktoren mit Streuung."""
    v = 1+rng.normal(0, dv, n); h = rng.normal(0, dh, n); return np.stack([v*(1+h), v, v*(1-h)], 1).clip(.45, 1.6)
