"""Gemalte Materialfelder fuer Atlanten: jede Funktion liefert (Farbe, Hoehe, Rauheit) fuer h x w Bildpunkte."""
from kit import *
def _t(h, w, a, b=None, s=0, o=4): return (tfbm(h, w, a, b, seed=s, octv=o)-.5)*2.3
def holz(h, w, cs=('8a5a30', 'b07a44', 'cc9a60'), n=1, laengs='v', s=1, rau=.72, fuge=.10):
    """n Bretter nebeneinander, Maserung laengs."""
    if laengs == 'h': C, H, R = holz(w, h, cs, n, 'v', s, rau, fuge); return C.transpose(1, 0, 2), H.T, R
    g = _t(h, w, 3, max(8, w//4), s, 3); f = _t(h, w, 4, 3, s+1); x = (np.arange(w)+.5)/w*n; k = np.floor(x).astype(int); q = np.random.default_rng(s).random(n)[np.clip(k, 0, n-1)]; e = np.minimum(x % 1, 1-x % 1); ed = ss(0, fuge, e) if n > 1 else np.ones(w); kn = np.zeros((h, w)); y, xx = np.mgrid[0:h, 0:w]; rg = np.random.default_rng(s+3)
    for _ in range(max(1, n)): cx, cy, r = rg.uniform(0, w), rg.uniform(0, h), rg.uniform(.012, .024)*max(h, w); d = np.hypot((xx-cx)*1.6, (y-cy))/r; kn += np.exp(-d**2)
    C = ramp(.5+.42*g+.22*f+.45*(q-.5)[None]-.6*kn, *cs)*(.32+.68*ed)[None, :, None]; return C, g*.8+3*ed[None]-kn, rau
def lack(h, w, a, b, wear=None, s=1, rau=.5, menge=.55):
    f1, f2 = _t(h, w, 4, 4, s), _t(h, w, 14, 14, s+1); C = ramp(.5+.5*f1+.15*f2, a, b); k = 0*f1
    if wear: k = ss(menge, menge+.18, f2*.8+.45*f1); C = lerp(C, col(wear)*np.ones(3), (k*.85)[..., None])
    return C, .3*f2-1.2*k, rau+.25*k
def stein(h, w, cs=('8d877c', 'aba497', 'c9c2b4'), s=1, rau=.88, flecken=None):
    f1, f2, f3 = _t(h, w, 4, 4, s), _t(h, w, 12, 12, s+1), _t(h, w, 40, 40, s+2, 3); C = ramp(.5+.42*f1+.28*f2+.16*f3, *cs)
    if flecken: C = lerp(C, col(flecken)*np.ones(3), (.45*ss(.25, .55, f1+.4*f2))[..., None])
    return C, 1.6*f2+f3, rau
def mauer(h, w, reihen=5, cs=('857a69', 'a39783', 'bdb19b', 'd2c7b1'), s=1, fug='8a8274', brk=.42, moos=0.):
    """Natursteine in Reihen, waagerecht nahtlos."""
    rg = np.random.default_rng(s); y = np.r_[0, np.cumsum(rg.uniform(.75, 1.3, reihen))]; y /= y[-1]; X, Y = np.meshgrid((np.arange(w)+.5)/w, (np.arange(h)+.5)/h); wx, wy = _t(h, w, 6, 6, s+1)*.008, _t(h, w, 6, 6, s+2)*.008; C = np.zeros((h, w, 3)); H = np.zeros((h, w)); f1, f2 = _t(h, w, 6, 6, s+4), _t(h, w, 24, 24, s+5); C[:] = ramp(.5+.4*f2, fug, fug)*(1+.1*f2)[..., None]; asp = w/h
    for r in range(reihen):
        bh = (y[r+1]-y[r]); n = max(2, int(round(asp/(bh*2*(1+brk*.0))*1.0))); e = np.r_[0, np.cumsum(rg.uniform(1-brk, 1+brk, n))]; e /= e[-1]; off = rg.random()
        for i in range(n):
            u = (X+wx-e[i]-off) % 1; bw = e[i+1]-e[i]; v = Y+wy-y[r]; d = np.minimum(np.minimum(u, bw-u)*asp, np.minimum(v, bh-v))/bh; m = (u < bw) & (v > 0) & (v < bh) & (d > 0); t = ss(.03, .13, d+.02*f2); c = ramp(np.clip(rg.random()+.22*f1+.18*f2, 0, 1), *cs); k = np.where(m, t, 0)[..., None]; C = C*(1-k)+c*(.86+.14*ss(.05, .3, d))[..., None]*k; H = np.where(m, np.maximum(H, t*4+.8*f2*t), H)
    if moos: k = ss(.35, .75, f1+.5*f2+(Y-.5)*moos*1.2)*.7*moos; C = lerp(C, ramp(.5+.5*f2, '6c7a3e', '8f9a56'), k[..., None])
    return C, H, .9
def schindeln(h, w, reihen=6, n=8, cs=('4a4038', '6a5c50', '8b7b6c'), s=1, rund=0.):
    rg = np.random.default_rng(s); X, Y = np.meshgrid((np.arange(w)+.5)/w, (np.arange(h)+.5)/h); r = np.floor(Y*reihen).astype(int); v = Y*reihen-r; q = rg.random((reihen, n)); u0 = X*n+.5*(r % 2)+rg.random(reihen)[r]*.2; i = np.floor(u0).astype(int) % n; u = u0-np.floor(u0); cut_ = .92-.12*q[r, i]-rund*(2*np.abs(u-.5))**2; g = _t(h, w, 4, max(12, w//5), s+1, 3); ed = ss(0, .07, np.minimum(u, 1-u)); on = ss(.03, -.01, v-cut_); C = ramp(.15+.65*q[r, i]+.25*g, *cs)*(.35+.65*ed*on)[..., None]*(.72+.28*ss(0, .35, v))[..., None]; return C, (3*v+3*ed)*on+.6*g, .85
def putz(h, w, a='e6e0d0', b='f4efe2', schmutz='b8a888', s=1, unten=.5):
    f1, f2 = _t(h, w, 4, 4, s), _t(h, w, 26, 26, s+1); C = ramp(.5+.45*f1+.12*f2, a, b); y = np.linspace(0, 1, h)[:, None]; k = ss(.72, 1.02, y+.10*f1)*unten+.25*ss(.4, .8, f1+.3*f2); return lerp(C, col(schmutz)*np.ones(3), (k*.7)[..., None]), .9*f2, .9
def stoff(h, w, a, b, streif=0, s=1):
    f = _t(h, w, 4, 4, s); y, x = np.mgrid[0:h, 0:w]; C = ramp(.5+.35*f, a, a) if streif else ramp(.5+.45*f, a, b)
    if streif: k = ((x/w*streif) % 1 > .5)*1.; C = lerp(col(a), col(b), k[..., None])*(1+.07*f)[..., None]
    return C, .3*np.sin(x*np.pi/2)+.3*np.sin(y*np.pi/2)+f, .92
def seil(h, w, n=8, cs=('7a6242', 'b0946a', 'd4bc92')): y, x = np.mgrid[0:h, 0:w]; q = np.abs(np.sin((x/w*2+y/h*n)*np.pi)); return ramp(.15+.8*q, *cs), q*3, .92
def einfach(h, w, c, rau=.5, s=1, v=.06): f = _t(h, w, 5, 5, s); return np.clip(col(c)*(1+v*f)[..., None], 0, 1), .2*f, rau
class Atlas:
    """Felder in Bildpunkten setzen; .r(name) liefert das UV-Rechteck mit Rand."""
    def __init__(s, base, w, h=None, emis=False, alpha=False):
        h = h or w; s.b, s.w, s.h = base, w, h; s.F = np.ones((h, w, 4)); s.F[..., :3] = .5; s.N = np.tile([.5, .5, 1.], (h, w, 1)); s.R = np.full((h, w), .85); s.E = np.zeros((h, w, 3)) if emis else None; s.reg = {}; s.al = alpha; s.M = None
    def put(s, name, x, y, w, h, stoff_, emis=None, nst=.9, pad=4, a=None):
        s.reg[name] = ((x+pad)/s.w, (y+pad)/s.h, (x+w-pad)/s.w, (y+h-pad)/s.h)
        if stoff_ is None: return
        C, H, R = stoff_; s.F[y:y+h, x:x+w, :3] = np.clip(C[..., :3], 0, 1); s.N[y:y+h, x:x+w] = normal_from_height(ndi.gaussian_filter(H, .6), nst) if np.ptp(H) > 0 else [.5, .5, 1]; s.R[y:y+h, x:x+w] = np.clip(R, .05, 1)
        if a is not None: s.F[y:y+h, x:x+w, 3] = a
        if emis is not None and s.E is not None: s.E[y:y+h, x:x+w] = emis
    def save(s, extra=None, r=True, n=True):
        save(s.b+'_f.png', s.F if s.al else s.F[..., :3]); n and save(s.b+'_n.png', s.N); r and save(s.b+'_r.png', s.R)
        if s.E is not None: save(s.b+'_e.png', s.E)
        q = os.path.basename(s.b); json.dump({'texture': q+'_f.png', **({'normal': q+'_n.png'} if n else {}), **({'roughness': q+'_r.png'} if r else {}), **({'emissive': q+'_e.png'} if s.E is not None else {}), 'uv': '[left,top,right,bottom], V down', 'regions': {k: [round(v, 5) for v in x] for k, x in s.reg.items()}, **(extra or {})}, open(path(s.b+'.json'), 'w'), indent=1)
def felder(base): return {k: tuple(v) for k, v in json.load(open(path(base+'.json')))['regions'].items()}
def mat(name, base, e=False, **k): return material(name, base+'_f.png', base+'_n.png' if os.path.exists(path(base+'_n.png')) else None, base+'_r.png' if os.path.exists(path(base+'_r.png')) else None, base+'_e.png' if e else None, ecolor=(1, 1, 1) if e else (0, 0, 0), **k)
