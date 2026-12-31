"""Waldatlas (HE-030) und HE-030, HE-031, HE-015, HE-028, HE-033; HE-029 mit eigener Textur."""
from stoffe import *
from p1_baeume import limb, Tree, S3
WA = 'herbstwald/HE-030/he-030_forest_v1'
def atlas():
    A = Atlas(WA, 1024); y, x = np.mgrid[0:512, 0:512]/512; t = lambda h, w, a, b, s, o=5: (tfbm(h, w, a, b, seed=s, octv=o)-.5)*2.4
    f1, f2, f3 = t(512, 512, 4, 4, 1), t(512, 512, 14, 14, 2), t(512, 512, 60, 60, 3, 3); moos = lambda f1, f2, f3: ramp(.45+.30*f1+.25*f2+.30*f3, '3a4824', '5c6c36', '84914e', 'a2ab68'); st = ramp(.5+.35*f1+.3*f2+.15*f3, '66645e', '8b8880', 'aaa69c', 'c2beb2'); li = ss(.45, .6, f2+.4*f3); st = lerp(st, col('b8bc9a')*np.ones(3), (.5*li)[..., None]); k = ss(.50, .36, y+.13*f1+.07*f2+.03*f3); C = lerp(st*lerp(1, .62, ss(.72, 1, y))[..., None], moos(f1, f2, f3), k[..., None]); C *= (1-.35*ss(.0, .06, .43-y-.13*f1-.07*f2)*ss(.10, .04, .43-y-.13*f1-.07*f2)*0-.25*ss(.03, .0, np.abs(y-.44+.13*f1+.07*f2)))[..., None]
    A.put('STONEMOSS', 0, 0, 512, 512, (C, lerp(1.4*f2+.8*f3, 5+2.2*f3+2*f2, k), lerp(.85, .97, k)))
    y, x = np.mgrid[0:256, 0:512]/[[[256]], [[512]]]; f1, f2, f3 = t(256, 512, 3, 5, 4), t(256, 512, 8, 16, 5), t(256, 512, 40, 80, 6, 3); fu = t(256, 512, 22, 5, 7, 4); br = ramp(.42+.42*fu+.2*f2, '2e241c', '5a4838', '84705a', 'a08c74'); k = ss(.42, .24, y+.15*f1+.10*f2+.04*f3); C = lerp(br*lerp(1, .7, ss(.7, 1, y))[..., None], moos(f1, f2, f3), k[..., None])
    A.put('LOGMOSS', 512, 0, 512, 256, (C, lerp(3*fu, 4+2.4*f3+2*f2, k), .92))
    f1, f2 = t(512, 256, 5, 3, 8), t(512, 256, 32, 16, 9); g = t(512, 256, 4, 34, 10, 4); g = np.take_along_axis(g, ((np.arange(256)[None]+14*f1).astype(int) % 256), 1); A.put('DEAD', 512, 256, 256, 512, (ramp(.52+.42*g+.22*f1, '54493e', '8a7f72', 'b3a99a', 'd0c7b8'), 3.4*g, .9))
    fu = t(512, 256, 6, 22, 11, 4); fu = np.take_along_axis(fu, ((np.arange(256)[None]+12*f1).astype(int) % 256), 1); C = ramp(.45+.45*fu+.2*f2, '2c221a', '5a4736', '836d56', 'a28c72'); k = ss(.35, .6, f1+.4*f2); C = lerp(C, moos(f1[:, :], f2, f2), (.75*k)[..., None]); A.put('BARK', 768, 256, 256, 512, (C, 3.6*fu+2*k, .93))
    y, x = np.mgrid[0:256, 0:256]/128-1; r = np.hypot(x, y); an = np.arctan2(y, x); f = t(256, 256, 4, 4, 12); rr = r+.035*f+.02*np.sin(an*3); q = np.sin(rr*62+2*f); C = ramp(.55+.18*q-.35*ss(.0, .16, .16-rr)+.14*f, '8a5f38', 'bb8e58', 'd8b27c', 'e8cc9c'); cr = ss(.035, .0, np.abs(np.sin(an*2.5+.6))*rr)*ss(.1, .3, rr)*ss(.95, .7, rr); C = C*(1-.5*cr)[..., None]; C = lerp(C, ramp(.5+.4*f, '3c2e22', '6a543e'), ss(.88, .92, r)[..., None]); A.put('RING', 0, 512, 256, 256, (C, .5*q-2*cr, .85), pad=2)
    f1, f2, f3 = t(256, 256, 3, 3, 13), t(256, 256, 10, 10, 14), t(256, 256, 40, 40, 15, 3); A.put('MOSS', 256, 512, 256, 256, (moos(f1, f2, f3), 2.6*f3+2*f2, .97)); A.put('PLANKS', 0, 768, 512, 256, holz(256, 512, ('5c5044', '8a7a68', 'ada08c'), 5, 'h', 16, .88))
    A.put('ROOT', 512, 768, 512, 256, (lerp(ramp(.45+.45*t(256, 512, 20, 5, 17, 4), '30261d', '5e4b3a', '8a755e'), moos(f1.repeat(2, 1), f2.repeat(2, 1), f3.repeat(2, 1)), (ss(.55, .25, np.mgrid[0:256, 0:512][0]/256+.18*f1.repeat(2, 1)+.1*f2.repeat(2, 1))*.9)[..., None]), 3*t(256, 512, 20, 5, 17, 4), .92)); A.save()
M = None
def grund():
    global M, U_
    M = {0: mat('he030_forest', WA), 1: mat('he030_forest_double', WA, double=True)}; U_ = felder(WA)
def kugelstein(seed, size, hoch=1.):
    rng = np.random.default_rng(seed); P, F = icosphere(5); r = np.ones(len(P))
    for _ in range(9): d = unit(rng.normal(size=3)+(0, .1, 0)); h = rng.uniform(.74, .93); r = np.minimum(r, np.where(P@d > .05, h/np.maximum(P@d, .05), 9))
    r = np.minimum(r, 1.); r = r+.16*noise3(P*1.5+seed, seed)+.07*fbm3(P*3+seed, seed+1, 4); return P*r[:, None]*np.array(size), F
def polarstein(P, F, H, reg, bud, d, base=.0, crease=70):
    """UV: Breite = Winkel um Y, Hoehe = Lage und Neigung (oben Moos). Naht wird geteilt."""
    p, f = decimate(P, F, bud[d]); N = np.zeros_like(p); fn = np.cross(p[f[:, 1]]-p[f[:, 0]], p[f[:, 2]]-p[f[:, 0]]); [np.add.at(N, f[:, i], fn) for i in range(3)]; N = unit(N); a = np.arctan2(p[:, 0], p[:, 2])/(2*np.pi)+.5; o_ = unit(p-(0, .42*H, 0)); v = np.clip(1-np.arccos(np.clip(o_[:, 1], -1, 1))/np.pi+.10*(N[:, 1]-o_[:, 1]), .01, .99); q = f.ravel(); u = a[q].reshape(-1, 3); sp = np.ptp(u, axis=1) > .5; u[sp] = np.where(u[sp] < .5, u[sp]+1, u[sp]); u = u.ravel(); k = 1.0; u = u/1.5  # etwas kleinere Kachel, bleibt im Feld
    U = np.c_[lerp(reg[0], reg[2], np.clip(u, 0, 1)), lerp(reg[3], reg[1], v[q])]; c = lerp(.55, 1, ss(-.1*H, .4*H, p[:, 1])); return Mesh().add(p[q], np.arange(len(q)).reshape(-1, 3), U, C=c[q][:, None]*np.ones(3), crease=crease)
def he030():
    for i, sz in enumerate(((.27, .20, .24), (.42, .33, .38), (.58, .36, .46), (.78, .55, .66))):
        P, F = kugelstein(300+i, sz); P[:, 1] -= P[:, 1].min()+.34*sz[1]; P[:, 1] = np.maximum(P[:, 1], 0); H = P[:, 1].max(); b = (600, 150, 30); emit('HE-030', f'stone_{"abcd"[i]}', 1, lambda d: polarstein(P, F, H, U_['STONEMOSS'], b, d), M, b)
def stamm(m, P, r, sides, reg, mode='rund', flare=None, C=None, caps=(0, 0), wob=.06, seed=1, laengs=1.0, dreh=0.):
    """Schlauch; mode 'moos': Umfang gespiegelt von oben (Moos) nach unten, Laenge ueber die Feldbreite."""
    P = np.asarray(P, float); n = len(P); t = unit(np.gradient(P, axis=0)) if n > 2 else np.repeat(unit(P[1:]-P[:1]), 2, 0); up = V(0, 1, 0) if abs(t[0][1]) < .8 else V(0, 0, 1); a = np.linspace(0, 2*np.pi, sides+1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Q, U = [], []; r = np.broadcast_to(np.asarray(r, float), (n,))
    for i in range(n):
        x = unit(np.cross(up, t[i])); z = np.cross(t[i], x); k = 1+wob*np.cos(a*3+i*1.7+seed)+wob*.6*np.cos(a*2-i*1.1+seed*2)
        if flare: k = k+flare[0]*np.exp(-L[i]/flare[1])*(.55+.45*np.cos(a*flare[2]+.6))
        Q.append(P[i]+(r[i]*k)[:, None]*(np.cos(a)[:, None]*z+np.sin(a)[:, None]*x)); s = L[i]/max(L[-1], laengs)
        if mode == 'moos': U.append(np.c_[np.full(sides+1, lerp(reg[0], reg[2], s)), lerp(reg[1], reg[3], .5-.5*np.cos(a+dreh))])
        else: U.append(np.c_[lerp(reg[0], reg[2], np.linspace(0, 1, sides+1)), np.full(sides+1, lerp(reg[3], reg[1], s))])
    m.grid(np.array(Q), np.array(U), crease=75, C=C, flip=True)
    for e, on in ((0, caps[0]), (n-1, caps[1])):
        if on: q = Q[e][:-1]; rg = U_['RING']; c = V((rg[0]+rg[2])/2, (rg[1]+rg[3])/2)[:2]; s = (rg[2]-rg[0])*.485; uv = c+s*np.c_[np.cos(a[:-1]), np.sin(a[:-1])]; F = [[sides, j, (j+1) % sides] if e == 0 else [sides, (j+1) % sides, j] for j in range(sides)]; m.add(np.r_[q, [P[e]]], F, np.r_[uv, [c]], crease=20)
    return Q
def aststummel(m, rng, P, r, n, sides, reg, L=(.25, .7), auf=.3):
    for k in range(n): i = rng.uniform(.2, .92); p = P[0]+(P[-1]-P[0])*i; d = unit(P[-1]-P[0]); e = unit(np.cross(d, unit(rng.normal(size=3)))); e = unit(e+V(0, .5, 0)) if abs(d[1]) < .5 and e[1] < -.1 else e; l = rng.uniform(*L); q = [p, p+e*l*.55+d*auf*l*.3, p+e*l+d*auf*l]; rr = np.interp(i, (0, 1), (r[0], r[-1]))*.30; stamm(m, q, [rr, rr*.7, rr*.25], sides, reg, C=G3(.9), wob=0)
G3 = lambda v: (v, v, v)
def he031():
    for i, (R, H) in enumerate(((.34, .55), (.27, .38))):
        def f(d):
            m = Mesh(); s = (16, 9, 5)[d]; P = [(0, y, 0) for y in ((-.05, .06, .16, .32, H) if d == 0 else ((-.05, .18, H) if d == 1 else (0, H)))]; r = R*np.interp([p[1] for p in P], (0, H), (1.10, .95)); stamm(m, P, r, s, U_['BARK'], flare=(.62, .12, 5), caps=(0, 1), wob=.05, seed=i+1, C=None)
            if d == 0:
                rng = np.random.default_rng(i)
                for k in range(5): a = k*1.2566+rng.normal(0, .15); e = V(np.cos(a), 0, np.sin(a)); stamm(m, [e*R*.75+V(0, .15, 0), e*R*1.4+V(0, .07, 0), e*R*2.0+V(0, -.03, 0)], [.09, .065, .02], 6, U_['ROOT'], 'moos', wob=.04)
                q = Mesh(); a = np.linspace(-.5, 2.6, 9); q.grid(np.array([[(np.cos(t)*R*1.03, H*.42+.05*np.sin(t*5), np.sin(t)*R*1.03) for t in a], [(np.cos(t)*R*1.0, H+.028, np.sin(t)*R*1.0) for t in a], [(np.cos(t)*R*(.55+.10*np.sin(t*7)), H+.012, np.sin(t)*R*(.55+.10*np.sin(t*7))) for t in a]]), np.array([[(lerp(U_['MOSS'][0], U_['MOSS'][2], j/8), lerp(U_['MOSS'][3], U_['MOSS'][1], v)) for j in range(9)] for v in (0, .6, 1)]), flip=True); [m.add(p['P'], p['F'], p['UV'], C=p['C']) for p in q.parts]
            return m
        emit('HE-031', f'stump_{i+1}', 1, f, M, (600, 150, 30))
    for i, (L, R) in enumerate(((4.0, .27), (3.6, .20))):
        def f(d):
            m = Mesh(); rng = np.random.default_rng(70+i); s = (12, 7, 5)[d]; n = (7, 3, 1)[d]; X = np.linspace(-L/2, L/2, n+1); P = np.array([(x, R*.86-.05*i+.04*np.sin(x*1.3+i), .06*np.sin(x*.9+i)) for x in X]); r = np.linspace(R*1.05, R*.78, n+1); stamm(m, P, r, s, U_['LOGMOSS'], 'moos', caps=(1, 1), wob=.05, seed=i+3)
            if d < 2:
                for k in range((7, 2)[d]): t = .18+.72*(k+.5)/(7, 2)[d]; p = P[0]+(P[-1]-P[0])*t; a = rng.uniform(-1.3, 1.3); e = V(.45, np.cos(a), np.sin(a)); l = rng.uniform(.35, .95)*(1.2 if i == 0 else .9); stamm(m, [p, p+e*l*.5, p+e*l+(.06*l, rng.uniform(-.08, .08), 0)] if d == 0 else [p, p+e*l], [.065, .045, .016] if d == 0 else [.06, .02], 5 if d == 0 else 3, U_['DEAD'], wob=0)
            return m
        emit('HE-031', f'log_{i+1}', 1, f, M, (600, 150, 30))
def he015():
    for i in range(2):
        def f(d):
            m = Mesh(); rng = np.random.default_rng(150+i); H = (8.2, 7.0)[i]; n = 9; T = limb(rng, (0, -.1, 0), (0, 1, 0), H, n, .035, .05, gerade=.8); r = np.interp(np.linspace(0, 1, n+1), (0, 1), (.30, .13)) if i == 0 else np.interp(np.linspace(0, 1, n+1), (0, 1), (.24, .08)); k = [list(range(n+1)), [0, 2, 5, n], [0, n]][d]; s = (11, 6, 4)[d]; Q = stamm(m, T[k], r[k], s, U_['DEAD'], flare=(.7, .35, 4), wob=.09, seed=i+2, laengs=H*.7)
            if d < 2:  # gebrochene Spitze: Splitter
                e = np.array(Q[-1][:-1]); c = T[-1]
                for j in range(len(e)): a, b = e[j], e[(j+1) % len(e)]; h = (.12+.5*rng.random()**1.5)*(1.3 if j < len(e)//2 else .5); t = lerp((a+b)/2, c, .25)+V(0, h, 0); rg = U_['DEAD']; m.add([a, b, t, c-(0, .1, 0)], [[1, 0, 2], [3, 1, 2], [0, 3, 2]], [(rg[0]+.02, rg[1]+.12), (rg[0]+.05, rg[1]+.12), (rg[0]+.035, rg[1]+.01), (rg[0]+.03, rg[1]+.14)], crease=20)
                na = (9, 5)[d]
                for j in range(na):
                    t = .30+.62*(j+rng.uniform(.2, .8))/na; x = t*n; a0 = int(x); p = lerp(T[a0], T[min(a0+1, n)], x-a0); rr = np.interp(t, (0, 1), (r[0], r[-1])); a = j*2.399+rng.normal(0, .3); l = rng.uniform(.5, 1.9)*(1.25-t*.6); q = limb(rng, p, V(np.cos(a), rng.uniform(.1, .6), np.sin(a)), l, 4 if d == 0 else 1, .16); stamm(m, q, np.linspace(rr*.36, rr*.10, len(q)), 5 if d == 0 else 3, U_['DEAD'], wob=0)
                    if d == 0 and l > 1: q2 = limb(rng, q[2], unit(q[3]-q[2]+rng.normal(0, .6, 3)), l*.42, 2, .15); stamm(m, q2, np.linspace(rr*.17, .006, 3), 3, U_['DEAD'], wob=0)
            else: [stamm(m, [T[n//2+j], T[n//2+j]+V(np.cos(j*2.), .4, np.sin(j*2.))*1.1], [.07, .02], 3, U_['DEAD'], wob=0) for j in (0, 2, 3)]
            if i: R = RZ(-34); m.map(lambda P: P@R.T+(-2.2, .05, 0))
            return m
        emit('HE-015', ('standing', 'leaning')[i], 1, f, M, (1200, 350, 60))
def he028():
    for i, (D, ri, nw) in enumerate(((1.5, .24, 6), (2.2, .36, 6), (3.0, .52, 7))):
        def f(d):
            m = Mesh(); rng = np.random.default_rng(280+i); R = D/2
            for k in range(nw if d < 2 else 4):
                a = 2*np.pi*(k+rng.uniform(-.2, .2))/(nw if d < 2 else 4); e = V(np.cos(a), 0, np.sin(a)); x = V(-np.sin(a), 0, np.cos(a)); w = rng.uniform(-.30, .30)*R; n = (5, 3 if nw < 7 else 2, 1)[d]; t = np.linspace(0, 1, n+1); l = rng.uniform(.8, 1.0); P = np.array([e*lerp(ri*.92, R*l, u)+x*w*np.sin(u*2.4)*u+V(0, .24*ri/.36*(1-u)**1.8-.07*u+.035*np.sin(u*9+k)*(1-u)*(d == 0), 0) for u in t]); r0 = .15*ri/.36*rng.uniform(.8, 1.15); r = r0*(1-.97*t**1.4); s = (6, 3 if nw < 7 else 4, 3)[d]; Q = stamm(m, P, r, s, U_['ROOT'], 'moos', wob=.05, seed=k); q = Q[0][:-1]; g = U_['ROOT']; h = (q[:, 1]-q[:, 1].min())/np.ptp(q[:, 1]); uv = np.c_[lerp(g[0], g[2], .05+.1*np.arange(s)/s), lerp(g[3], g[1], .1+.8*h)]
                if d == 0 or d == 1 and (nw < 7 or k < 4): m.add(q, [[0, j, j+1] for j in range(1, s-1)], uv)  # Schnittflaeche am Stamm schliessen
                if d == 0 and k % 2 == 0 and (nw < 7 or k): j = 3; q = P[j]; g = unit(P[j+1]-P[j]+x*rng.choice([-1, 1])*.35*R); stamm(m, [q, q+g*R*.22+(0, .0, 0), q+g*R*.40-(0, .04, 0)], [r[j]*.7, r[j]*.45, .012], 4, U_['ROOT'], 'moos', wob=0)
            return m
        emit('HE-028', f'roots_{"abc"[i]}', 1, f, M, (500, 120, 24))
def he033():
    def stapel(d):
        m = Mesh(); rng = np.random.default_rng(33); R = .17; rows = (7, 6, 5, 4, 2) if d == 0 else ((4, 3, 2) if d == 1 else ()); 
        if d == 2: m.prism([(-1.15, 0), (1.15, 0), (.45, 1.25), (-.45, 1.25)], -2, 2, U_['LOGMOSS'], 4., caps=''); m.prism([(-1.15, 0), (1.15, 0), (.45, 1.25), (-.45, 1.25)], -2, 2, U_['RING'], 2.3, sides=False); m.map(lambda P: P[:, [2, 1, 0]]*[-1, 1, 1]); return m
        R = R if d == 0 else .29; y = R
        for j, n in enumerate(rows):
            for k in range(n): rr = R*rng.uniform(.86, 1.05); z = (k-(n-1)/2)*R*2.04; o = rng.uniform(-.12, .12); stamm(m, [(-2+o, y, z), (2+o, y+rng.uniform(-.01, .01), z)], [rr, rr*.94], 8 if d == 0 else 6, U_['LOGMOSS' if j == len(rows)-1 else 'BARK'], 'moos' if j == len(rows)-1 else 'rund', caps=(1, 1), wob=.03, seed=j*7+k, C=G3(rng.uniform(.8, 1)))
            y += R*1.76
        if d == 0: [stamm(m, [(x, -.1, s*1.38), (x, 1.35, s*1.48)], [.05, .045], 5, U_['DEAD'], wob=0) for x in (-1.4, 1.4) for s in (-1, 1)]
        return m
    def sitz(d):
        m = Mesh(); s = (6, 4, 3)[d]; H = 2.7; b = lambda c, z, r, sk='', R=None, q=(0, 0, 0): m.box(c, z, U_['PLANKS'], 2., 0, R, skip=sk)
        if d == 2: [m.quad((x-.06, 0, z*.9), (x+.06, 0, z*.9), (x*.8+.06, H, z*.6), (x*.8-.06, H, z*.6), U_['DEAD'], mat=1) for x in (-.85, .85) for z in (-1, 1)]; m.box((0, H+.45, 0), (1.5, .9, 1.2), U_['PLANKS'], 2, skip=''); m.quad((-.85, 4.0, .8), (.85, 4.0, .8), (.85, 3.75, -.8), (-.85, 3.75, -.8), U_['PLANKS'], mat=1); return m
        ec = [(x, z) for x in (-1, 1) for z in (-1, 1)]
        for x, z in ec: stamm(m, [(x*.95, -.05, z*.95), (x*.68, H, z*.55), (x*.62, 3.95 if z > 0 else 3.75, z*.55)] if d == 0 else [(x*.95, 0, z*.95), (x*.66, 3.85, z*.5)], [.075, .06, .05] if d == 0 else [.075, .05], s, U_['DEAD'], wob=.03)
        for y in ((.75, 1.75) if d == 0 else (1.2,)):
            for x in (-1, 1): k = lerp(.95, .68, y/H); q = lerp(.95, .55, y/H); stamm(m, [(x*k, y, -q), (x*k, y, q)], [.04, .035], 4 if d == 0 else 3, U_['DEAD'], wob=0)
        if d == 0:
            for x in (-1, 1): stamm(m, [(x*.88, .75, -.84), (x*.76, 1.95, .66)], [.035, .03], 4, U_['DEAD'], wob=0)
            for z in (-1, 1): stamm(m, [(-.86, .8, z*.83), (.76, 1.95, z*.66)], [.035, .03], 4, U_['DEAD'], wob=0)
        n = (6, 1)[d]
        for i in range(n): b((0, H, -.5+1.05*(i+.5)/n), (1.42, .05, 1.05/n-.012*(d == 0)), 0, '' if d else 'xX'[:0])
        for i in range((4, 1)[d]):
            nb = (4, 1)[d]; h = .85/nb; y = H+.06+h*(i+.5); c = h-.014*(d == 0); b((0, y, .58), (1.36, c, .035), 0); b((-.70, y, 0), (.035, c, 1.1), 0); b((.70, y, 0), (.035, c, 1.1), 0)
        b((0, H+.45, -.25), (1.3, .05, .34), 0); n = (6, 1)[d]
        for i in range(n): b((0, 3.88, -.85+1.7*(i+.5)/n), (1.75, .035, 1.7/n+.0), 0, R=RX(-7) if d else None) if d else m.box((0, 3.73+.24*(i+.5)/n, -.85+1.7*(i+.5)/n), (1.75, .03, 1.7/n+.05), U_['PLANKS'], 2, 0, RX(-10))
        if d == 0:  # Leiter hinten
            for x in (-.24, .24): stamm(m, [(x, 0, -1.75), (x, H+.75, -.58)], [.04, .035], 5, U_['DEAD'], wob=0)
            for i in range(9): t = (i+.7)/10; stamm(m, [(-.27, t*(H+.75), -1.75+1.17*t), (.27, t*(H+.75), -1.75+1.17*t)], [.022, .022], 4, U_['DEAD'], wob=0)
        else: m.quad((.25, 0, -1.75), (-.25, 0, -1.75), (-.25, H, -.85), (.25, H, -.85), U_['PLANKS'], mat=1)
        return m
    emit('HE-033', 'logpile', 1, stapel, M, (1200, 300, 50)); emit('HE-033', 'highseat', 1, sitz, M, (1200, 300, 50))
def he029():
    B = 'herbstwald/HE-029/he-029_mushrooms_v1'; A = Atlas(B, 512); t = lambda a, b, s: (tfbm(256, 256, a, b, seed=s)-.5)*2.3; f1, f2 = t(4, 4, 1), t(18, 18, 2); y, x = np.mgrid[0:256, 0:256]/256
    A.put('CEP', 0, 0, 256, 256, (ramp(.40+.25*f1+.10*f2+.35*(1-y)*0+.3*ss(.75, 1, y), '5a3820', '86552e', 'b07a44', 'd8b27c'), .6*f2, .5)); rg = np.random.default_rng(3); d, i = voronoi(256, 256, rg.random((46, 2))); r_ = rg.uniform(.018, .042, 46)[i[..., 0]]; k = ss(r_, r_*.75, d[..., 0]+.006*f2); C = ramp(.5+.35*f1, 'a81c14', 'd03420'); A.put('FLY', 256, 0, 256, 256, (lerp(C, col('f4eee0')*np.ones(3), k[..., None]), 4*k, .4)); g = t(2, 60, 4); A.put('GILL', 0, 256, 128, 256, tuple(a[:, :128] if np.ndim(a) else a for a in (ramp(.5+.6*g, 'c9b894', 'e8dcc0', 'f4ecd8'), 2*g, .85))); g2 = t(4, 30, 5); A.put('STEM', 128, 256, 128, 256, tuple(a[:, :128] if np.ndim(a) else a for a in (ramp(.5+.3*g2+.3*f1, 'c8b490', 'e6d8ba', 'f4ead2'), g2, .8))); q = np.sin(y*np.pi*7+1.2*f1); A.put('BRACK', 256, 256, 256, 256, (ramp(.5+.4*q+.2*f2, '6a4a30', 'a87c4c', 'd8b888', 'efe2c6'), 1.6*q, .8)); A.save(); U = felder(B); MM = {0: mat('he029_mushrooms', B)}
    def pilz(m, c, s, art, d, r, kipp):
        q = Mesh(); n = (8, 4)[d]; W, H = (.052, .10) if art == 'CEP' else (.062, .14)
        q.lathe([(W*.46, -.01), (W*.36, H*.35), (W*.24, H*.80)] if d == 0 else [(W*.45, -.01), (W*.26, H*.8)], (6, 3)[d], U['STEM']); pr = [(W*.24, H*.76), (W, H*.76)] ; q.lathe(pr if d == 0 else [(W*.2, H*.76), (W, H*.74)], n, U['GILL']); q.lathe([(W, H*.76), (W*.93, H*.90), (W*.62, H*1.06), (0, H*1.12)] if d == 0 else [(W, H*.74), (0, H*1.05)], n, U[art], crease=80)
        if d == 0 and art == 'FLY': q.lathe([(W*.55, H*.55), (W*.25, H*.66)], 6, U['STEM'])
        m.join(q, RZ(kipp[0])@RX(kipp[1])@RY(r*90), c, s)
    def f(d, k):
        m = Mesh(); r = np.random.default_rng(290+k)
        if k < 2:
            for i in range(((3, 3)[k], 3)[d]): a = i*2.4+.4; q = .028+.055*np.sqrt(i); pilz(m, V(np.cos(a)*q*1.2, 0, np.sin(a)*q), (1.45, 1.05, .8)[i % 3]*(1.05 if k == 0 else 1), ('CEP', 'FLY')[k], d, r.random(), (r.uniform(-9, 9), r.uniform(-9, 9)))
        else:
            for i in range(5): W = (.12, .10, .085, .07, .055)[i]; y = .05+.048*i; x = (.0, .05, -.04, .03, -.01)[i]; n = (8, 3)[d]; a = np.radians(np.linspace(-90, 90, n+1)); P = np.array([[(x+np.sin(t)*W*u, y+h, np.cos(t)*W*u*.85) for t in a] for u, h in ((.02, -.022), (1, 0), (.75, .016), (.02, .026))][0 if d == 0 else 0:]); P = P if d == 0 else P[[0, 1, 3]]; m.grid(P, np.array([[(lerp(U['BRACK'][0], U['BRACK'][2], j/n), lerp(U['BRACK'][1], U['BRACK'][3], v)) for j in range(n+1)] for v in ((.98, .9, .4, .02) if d == 0 else (.98, .9, .02))]), crease=50)
        return m
    for k, nm in enumerate(('ceps', 'flyagaric', 'brackets')): emit('HE-029', nm, 1, lambda d: f(d, k), MM, (300, 60) if k < 2 else (300, 60))
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or 'atlas' in a: atlas()
    grund()
    for j in (he030, he031, he015, he028, he033, he029):
        if not a or j.__name__ in a or 'alle' in a: j()
