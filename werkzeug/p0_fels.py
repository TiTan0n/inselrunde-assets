"""Felsen: fein geformt, dann auf das Budget reduziert. Wuerfelprojektion auf ST-002 v2 (4 m je Kachel)."""
from laub import *
B2 = 'stelvio/ST-002/st-002_limestone_v2_'
ROCK = {0: material('st002_limestone', B2+'f.png', B2+'n.png', B2+'r.png')}
GRUEN = np.array([.50, .62, .28])
def sculpt(P, F, budget, d, cfn=None, m=4., crease=48):
    p, f = decimate(P, F, budget[d]); M = Mesh(); N = np.zeros_like(p); fn = np.cross(p[f[:, 1]]-p[f[:, 0]], p[f[:, 2]]-p[f[:, 0]])
    for i in range(3): np.add.at(N, f[:, i], fn)
    C = cfn(p, unit(N)) if cfn else None; q, g, U = boxuv(p, f, m); M.add(q, g, U, C=None if C is None else C[f.ravel()], crease=crease); return M
def cut(P, rng, n, lo=.55, hi=.85, up=0., steps=None):
    r = np.ones(len(P))
    for i in range(n):
        d = unit(rng.normal(size=3)+(0, up, 0)) if steps is None else steps[i % len(steps)]@unit(rng.normal(size=3)*.18+(1, 0, 0)); h = rng.uniform(lo, hi); r = np.minimum(r, np.where(P@d > .02, h/np.maximum(P@d, .02), 9))
    return r
def boulder(seed, size, n=16):
    """Kantiger Kalkbrocken: rechtwinklige Hauptkluefte, schraeg gestellt, dazu freie Bruchflaechen."""
    rng = np.random.default_rng(seed); P, F = icosphere(5); R = RX(rng.uniform(-22, 22))@RZ(rng.uniform(-22, 22)); ax = [R, R@RZ(90), R@RZ(-90), R@RY(90), R@RY(-90), R@RZ(180)]
    r = np.minimum(cut(P, rng, 6, .60, .74, steps=ax), cut(P, rng, n, .70, .92)); Q = P*r[:, None]*size; k = np.min(size); Q += P*(.035*k*fbm3(Q/k*1.9+seed, seed, 4)+.012*k*fbm3(Q/k*6+seed, seed+4, 3))[:, None]
    st = np.sin((Q@R)[:, 1]/k*17+3*noise3(Q/k*1.1, seed+8)); Q += P*(.016*k*np.sign(st)*np.abs(st)**.5*(1-np.abs(P@R)[:, 1]))[:, None]; return Q, F
def rockcol(seed, y0, y1, veg=0., dark=.55):
    def f(p, n):
        c = lerp(dark, 1, ss(y0, y1, p[:, 1]))[:, None]*(1+.13*noise3(p*1.3, seed)[:, None])*lerp(.84, 1, ss(-.6, .3, n[:, 1]))[:, None]*np.ones(3)
        if veg: g = ss(.62, .86, n[:, 1])*ss(-.25, .25, fbm3(p*.8, seed+2)+veg); c = c*(1-g[:, None])+c*GRUEN*g[:, None]
        return np.clip(c/1.1, 0, 1)
    return f
def st004():
    for k, (s, sz) in enumerate([(11, (.68, .55, .6)), (12, (1.15, .8, .95)), (14, (1.75, 1.15, 1.4))]):
        P, F = boulder(s, np.array(sz)); P[:, 1] -= P[:, 1].min(); b = (800, 250, 60); H = P[:, 1].max(); emit('ST-004', f'boulder_{"abc"[k]}', 2, lambda d: sculpt(P, F, b, d, rockcol(s, -.1*H, .4*H, 0, .7)), ROCK, b)
def cliff(seed, W, H, wallfoot=False):
    """Wand als Hoehenfeld ueber (x,y): Pfeiler, Baender, tiefe Kluefte; Rand laeuft aus."""
    rng = np.random.default_rng(seed); nx, ny = int(W*16), int(H*16); X, Y = np.meshgrid(np.linspace(-W/2, W/2, nx+1), np.linspace(0, 1, ny+1)); q = np.stack([X, Y*H, 0*X], -1)
    crest = H*(.86+.16*noise3(np.stack([X*.35, 0*X, 0*X], -1)+seed, seed)+.08*noise3(np.stack([X*1.2, 0*X, 0*X], -1)+seed, seed+1)); e = np.abs(X)/(W/2); crest *= 1-.55*ss(.72, 1, e)**1.5; Y = Y*crest; q[..., 1] = Y
    slope = .55  # Wandneigung (tief nach hinten)
    z = -Y*slope*.55; xx = X+.5*noise3(q*[.5, .5, 1], seed+2)+.12*Y
    # Pfeiler
    px = np.sort(rng.uniform(-W/2, W/2, int(W/2.6))); d1 = np.abs(xx[..., None]-px); i = np.argsort(d1, -1)[..., :2]; a = np.take_along_axis(d1, i, -1); gap = a[..., 1]-a[..., 0]; pd = rng.uniform(-.75, .75, len(px)); tl = rng.uniform(-.28, .28, len(px)); I = i[..., 0]
    # Baender je Pfeiler leicht versetzt
    nb = 4; band = Y/H*nb+hashn(seed+3, I)*.35+.10*X+.25*noise3(q*.45, seed+4); bi = np.floor(band); bf = band-bi; bd = hashn(seed+5, bi, I)
    z = z+pd[I]+(xx-px[I])*tl[I]+(bd-.5)*.7-bi*.10*H/nb; z += .30*ss(.55, .95, bf)-.32*(1-ss(0, .10, bf)); z -= 1.1*(1-ss(0, .34, gap))*(.4+.6*(hashn(seed+7, I) > .35)); 
    # kleinere Bloecke
    pts = np.c_[rng.uniform(-W/2, W/2, int(W*H*.55)), rng.uniform(0, H*1.1, int(W*H*.55))]; from scipy.spatial import cKDTree; dd, ii = cKDTree(pts*[1.5, 1]).query(np.stack([xx, Y], -1).reshape(-1, 2)*[1.5, 1], k=2); dd = dd.reshape(*X.shape, 2); ii = ii[:, 0].reshape(X.shape); r2 = rng.normal(0, .10, (len(pts), 3)); z += r2[ii, 0]+(X-pts[ii, 0])*r2[ii, 1]*1.4+(Y-pts[ii, 1])*r2[ii, 2]*1.4-.09*(1-ss(0, .12, dd[..., 1]-dd[..., 0]))
    z += .10*fbm3(q*1.3, seed+9, 4)
    if wallfoot:  # Schutthalde
        yf = 2.6*(1-ss(.7, 1, e)); t = ss(yf, yf*.35, Y+.35*noise3(q*1.1, seed+12)); zt = 2.9-Y*1.35+.22*noise3(q*2.6, seed+13)+.13*np.abs(noise3(q*5, seed+14)); z = lerp(z, np.maximum(z, zt), t)
    z -= 2.2*ss(.80, 1, e)**1.4  # Rand nach hinten
    P = np.stack([X, Y, z], -1); g = Mesh().grid(P, np.zeros((*X.shape, 2))).parts[0]
    # flache Rueckseite: Krone und Flanken nach hinten ziehen
    P2 = g['P']; F = g['F']; b = np.stack([X[-1], Y[-1]*.93, z[-1]-1.6-.5*np.abs(noise3(q[-1]*.9, seed+15))], 1); t = len(P2); tp = np.arange(nx+1)+ny*(nx+1); j = np.arange(nx); F = np.r_[F, np.c_[tp[j], tp[j+1], t+j+1], np.c_[tp[j], t+j+1, t+j]]; P2 = np.r_[P2, b]; return P2, F
def fixout(P, F, ref):
    n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); return F if (n@np.asarray(ref, float)).sum() > 0 else F[:, ::-1]
def st003():
    b = (4000, 1200, 300)
    for n, s, W, H, w in (('wall_a', 3, 20, 10, 0), ('wall_b', 8, 20, 11, 0), ('wall_c', 21, 14, 8, 0), ('foot', 33, 18, 6.5, 1)):
        P, F = cliff(s, W, H, w); F = fixout(P, F, (0, 0, 1)); P[:, 2] -= np.percentile(P[:, 2], 2); emit('ST-003', n, 2, lambda d: sculpt(P, F, b, d, rockcol(s, -1.5, 2.5, .15, .75)), ROCK, b)
if __name__ == '__main__': st004(); st003()
