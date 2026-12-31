"""ST-006, GE-022, ST-046, HA-024, ST-040, ST-051: Steine, Schutt, Schnee."""
from p0_fels import *
from stoffe import *
S7 = 'stelvio/ST-007/st-007_'; GR = lambda k: material('st007_'+k, S7+k+'_v1_f.png', S7+k+'_v1_n.png', S7+k+'_v1_r.png')
def stein_(rng, s, d, flat=.7, m=4., rund=0., tn=1., budget=None):
    """Einzelner Stein als Mesh; d Stufe: 0 grob facettiert, 1 noch einfacher."""
    n = 1 if s > .17 and d == 0 else 0; P, F = icosphere(n); r = np.ones(len(P))
    for _ in range(7): q = unit(rng.normal(size=3)); h = rng.uniform(.62+.2*rund, .88+.1*rund); r = np.minimum(r, np.where(P@q > .05, h/np.maximum(P@q, .05), 9))
    Q = P*r[:, None]*np.array([1, flat, rng.uniform(.7, 1)])*s; R = RY(rng.uniform(0, 360))@RX(rng.uniform(-14, 14)); Q = Q@R.T; c = tn*rng.uniform(.80, 1.05); q, g, U = boxuv(Q, F, m); U = U+rng.random(2); y = q[:, 1]/(s*flat); k = lerp(.62, 1, ss(-.9, .3, y))*c; hu = rng.normal(0, .035); return q, g, U, np.clip(np.stack([k*(1+hu), k, k*(1-hu)], 1), 0, 1)
def budgetsteine(M_, L, bud, d, **k):
    """Steine nach Groesse geordnet, bis das Budget voll ist."""
    for p, s, rng in sorted(L, key=lambda x: -x[1]):
        q, g, U, C = stein_(rng, s, d, **k)
        # Flaechen unter dem Boden weglassen
        n = np.cross(q[g[:, 1]]-q[g[:, 0]], q[g[:, 2]]-q[g[:, 0]]); q = q+p; ko = ~((q[g][:, :, 1] < .015).all(1) | (unit(n)[:, 1] < -.75))
        if ko.sum() > bud-M_.tris(): break
        M_.add(q, g[ko], U, C=C, crease=42)
def st006():
    M = {0: ROCK[0], 1: GR('coarse')}; b = (1500, 400, 80)
    for v in range(3):
        rng0 = np.random.default_rng(600+v)
        def grund(u, w): return .30*(1-(u**2)**1.2)*(1-(w**2)**1.2)*(1+.35*noise3(np.array([[u*2, w*2, v*3.1]]), 7)[0])
        L = []
        for i in range(330): 
            w = rng0.uniform(-1, 1)*.97; u = rng0.uniform(-1, 1)*np.sqrt(max(.05, 1-w*w*.75)); f = (w+1)/2; s = .08+.15*f*rng0.random()**1.5+.05*rng0.random(); L.append((V(u*2.75, max(0, grund(u, w))+s*.38, w*1.85), s, np.random.default_rng(int(1e6*rng0.random()))))
        L += [(V(rng0.uniform(-2, 2), .12, rng0.uniform(.4, 1.5)), rng0.uniform(.30, .40), np.random.default_rng(j+v*9)) for j in range(4)]
        def f(d):
            m = Mesh(); nr, ns = ((4, 20), (2, 11), (1, 8))[d]; a = np.linspace(0, 2*np.pi, ns+1); t = np.linspace(1, 0, nr+1); w = 1+.10*np.sin(a*3+v)+.08*np.sin(a*5+v*2)+.05*np.sin(a*8); P = np.array([[(np.cos(q)*3*u*k*.92, max(0, grund(np.cos(q)*u*k*.9, -np.sin(q)*u*k*.9))*(u < 1)-.02*(u == 1), -np.sin(q)*2*u*k*.92) for q, k in zip(a, w)] for u in t]); m.grid(P, P[..., [0, 2]]/2, mat=1, crease=80, C=lerp(.75, 1, 1-t.repeat(ns+1))[:, None]*np.ones(3)); budgetsteine(m, L, b[d], d if d < 2 else 1, tn=.98); return m
        emit('ST-006', f'scree_{"abc"[v]}', 1, f, M, b)
def ge022():
    b = (200, 50)
    for v, (R, lo, hi, n) in enumerate(((.25, .02, .06, 13), (.35, .02, .075, 13), (.42, .015, .05, 13), (.5, .025, .075, 13))):
        r = np.random.default_rng(220+v); L = [(V(np.cos(i*2.4)*R*np.sqrt(r.random()), .0, np.sin(i*2.4)*R*np.sqrt(r.random())), lerp(lo, hi, (1-i/n)**1.4), np.random.default_rng(i+v*30)) for i in range(n)]; L = [(p+V(0, s*.32, 0), s, q) for p, s, q in L]
        emit('GE-022', f'pebbles_{"abcd"[v]}', 1, lambda d: (lambda m: (budgetsteine(m, L, b[d], d, m=1.2), m)[1])(Mesh()), ROCK, b)
def st046():
    M = {0: ROCK[0], 1: {**GR('fine'), 'double': True}}; b = (800, 200, 40)
    for v in range(2):
        r0 = np.random.default_rng(460+v); ty = lambda z: .22*np.sin(z*1.25663706)*(1 if True else 0); dr = lambda z: (-.42*ss(-.15, .15, z) if v else 0)
        hb = lambda x, z: np.maximum(-.34+.34*np.abs(x-ty(z))**1.9, -.33)*1.0+.0
        L = []
        for i in range(120): s = -1 if i % 4 < 2 else 1; z = r0.uniform(-2.35, 2.35); edge = i % 2 != 0; x = np.clip(ty(z)+(s*r0.uniform(.42, .92) if edge else r0.uniform(-.4, .4)), -.9, .9); q = (r0.uniform(.09, .24) if edge else r0.uniform(.04, .11)); L.append((V(x, float(hb(x, z))+dr(z)+q*.30, z), q, np.random.default_rng(i+v*200)))
        if v: L += [(V(x, -.36-.06*abs(x), r0.uniform(.02, .16)), r0.uniform(.20, .28), np.random.default_rng(900+j)) for j, x in enumerate(np.linspace(-.7, .7, 5))]
        def f(d):
            m = Mesh(); nx, nz = ((8, 8 if v == 0 else 9), (4, 4), (2, 2))[d]; X = np.linspace(-1, 1, nx+1); Z = np.linspace(-2.5, 2.5, nz+1); Z = np.r_[-2.5, -1.8, -1.1, -.5, -.15, .15, .6, 1.2, 1.8, 2.5] if v and d == 0 else (np.array([-2.5, -.3, .2, 1.2, 2.5]) if v and d == 1 else (np.array([-2.5, 0, 2.5]) if v else Z)); P = np.array([[(x, hb(x, z)*(1 if abs(x) < .99 else 1)+dr(z)+(.03*noise3(np.array([[x*3, z*2, 1.]]), 5)[0] if 0 < abs(z) < 2.4 and abs(x) < .95 else 0), -z) for x in X] for z in Z]); P[..., 2] *= -1; P = P[::-1]; w = np.array([[lerp(.45, 1, ss(-.20, .08, hb(x, z))) for x in X] for z in Z[::-1]]); m.grid(P, P[..., [0, 2]]/2, mat=1, C=(w.reshape(-1, 1)*np.array([1, .97, .92])), crease=80); budgetsteine(m, L, b[d], min(d, 1), rund=.8, flat=.62, tn=.92)
            for p in m.parts:
                if p['mat'] == 0: y = p['P'][:, 1]; p['C'] = p['C']*lerp(.55, 1, ss(-.24, -.05, y-np.where(p['P'][:, 2] > .1, -.42*v, 0)))[:, None]
            return m
        emit('ST-046', ('bed', 'step')[v], 1, f, M, b)
def ha024():
    B = 'hafenstadt/HA-024/ha-024_shore_v1'; y, x = np.mgrid[0:512, 0:512]/512; t = lambda a, b, s, o=5: (tfbm(512, 512, a, b, seed=s, octv=o)-.5)*2.4; f1, f2, f3 = t(4, 4, 1), t(14, 14, 2), t(60, 60, 3, 3); st = ramp(.55+.3*f1+.25*f2+.15*f3, '9a8c74', 'c4b596', 'dccfb2', 'ece2ca'); pit = ss(.45, .7, f2*.6+f3*.7); st *= (1-.35*pit)[..., None]; e = y+.07*f1+.04*f2; nass = ss(.56, .66, e); alg = ss(.70, .80, e+.05*f3); C = lerp(st, st*np.array([.46, .42, .36]), nass[..., None]); C = lerp(C, ramp(.5+.5*f2+.3*f3, '23291c', '3c4a2a', '56683a'), (alg*.85)[..., None]); sal = ss(.035, .0, np.abs(e-.55))*.35; C = lerp(C, col('efe8d6')*np.ones(3), sal[..., None]); save(B+'_f.png', np.clip(C, 0, 1)); save(B+'_n.png', normal_from_height(1.6*f2+f3-2*pit, .8)); save(B+'_r.png', lerp(.9, .38, nass)); M = {0: mat('ha024_shore', B)}; import p1_wald as Wd
    for i, sz in enumerate(((.42, .30, .36), (.75, .5, .62), (1.05, .62, .85), (1.55, .95, 1.25))):
        P, F = Wd.kugelstein(240+i, sz); H = np.ptp(P[:, 1]); P[:, 1] -= P[:, 1].min()+.22*H; P[:, 1] = np.maximum(P[:, 1], 0); H = P[:, 1].max(); b = (600, 150, 30); emit('HA-024', f'rock_{"abcd"[i]}', 1, lambda d: Wd.polarstein(P, F, H, (0, 0, 1, 1), b, d), M, b)
def st040():
    B = 'stelvio/ST-040/st-040_snow_v1'; y, x = np.mgrid[0:512, 0:512]/256-1; t = lambda a, b, s, o=5: (tfbm(512, 512, a, b, seed=s, octv=o)-.5)*2.4; f1, f2, f3 = t(4, 4, 1), t(16, 16, 2), t(70, 70, 3, 3); r = np.hypot(x, y); e = .93-r+.09*f1+.05*f2+.03*f3; a = ss(.0, .035, e); w = np.abs(np.sin((x*3+y*9+1.4*f1)*np.pi)); H = 3.*w**.6+1.1*f2+.5*f3; C = ramp(.55+.25*w+.18*f1, 'c4d2e2', 'e2eaf2', 'f8fafc'); sch = ss(.30, .0, e+.05*f2)*.75+.18*ss(.35, .7, f2+.4*f3); C = lerp(C, ramp(.5+.5*f3, '8f8270', 'b8ac98'), np.clip(sch, 0, .85)[..., None]); C = lerp(C, col('6e6456')*np.ones(3), (.5*(f3 > .82)*ss(.4, .1, e))[..., None]); save(B+'_f.png', bleed(np.dstack([np.clip(C*.90, 0, 1), a]))); save(B+'_n.png', normal_from_height(ndi.gaussian_filter(H, 1), .75)); save(B+'_r.png', .72+.12*f2); M = {0: mat('st040_snow', B, alpha=.4)}
    for i, (W, D, H) in enumerate(((4, 2.6, .22), (8, 4.5, .4), (15, 6.5, .65))):
        def f(d):
            m = Mesh(); nr, ns = ((6, 22), (3, 13), (1, 10))[d]; a = np.linspace(0, 2*np.pi, ns+1); T = np.linspace(1, 0, nr+1); hoe = lambda u, q: H*(1-u**2.4)*(1+.35*np.sin(q*2+i)*u+.2*np.sin(q*3+i*2)*u); P = np.array([[(np.cos(q)*W/2*u, hoe(u, q)-.03*(u == 1), -np.sin(q)*D/2*u) for q in a] for u in T]); U = np.array([[(.5+.5*np.cos(q)*u, .5-.5*np.sin(q)*u) for q in a] for u in T]); m.grid(P, U, crease=80); return m
        emit('ST-040', f'snow_{"abc"[i]}', 1, f, M, (300, 80, 20))
if __name__ == '__main__':
    for j in (st006, ge022, st046, ha024, st040):
        if len(sys.argv) < 2 or j.__name__ in sys.argv: j()
