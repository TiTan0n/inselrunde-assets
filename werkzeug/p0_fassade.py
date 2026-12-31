from fassade_uv import *
import sys
MG = {0: FAC, 1: FACA}
G = lambda v: (v, v, v)
def frame(m, w, h, d, sill=True, step=False, dep=.17, t=.12):
    """Steinrahmen um lichte Oeffnung w x h, unten y=0."""
    y0 = .1 if sill else (.14 if step else 0)
    if d == 0:
        for s in (-1, 1):
            m.b(min(s*w/2, s*(w/2+t)), y0, 0, max(s*w/2, s*(w/2+t)), h, dep, STONE, 1.6)
            m.b(min(s*(w/2-.0), s*(w/2+t+.02)), y0, dep-.02, max(s*(w/2), s*(w/2+t+.02)), y0+.22, dep+.015, STONE, .8, C=G(.96))
        m.b(-w/2-t, h, 0, w/2+t, h+.15, dep, STONE, 1.6); m.b(-w/2-t-.05, h+.15, 0, w/2+t+.05, h+.21, dep+.05, IVORY, 1.6, bev=.012)
        m.prism([(-.07, h-.015), (.07, h-.015), (.095, h+.15), (-.095, h+.15)], dep, dep+.025, STONE, .6, caps='Z', C=G(1))
        if sill: m.b(-w/2-t-.07, 0, 0, w/2+t+.07, .1, dep+.07, IVORY, 1.6, bev=.018)
        if step: m.b(-w/2-t-.1, 0, 0, w/2+t+.1, .14, dep+.22, IVORY, 1.6, bev=.018)
    elif d == 1:
        for s in (-1, 1): m.b(min(s*w/2, s*(w/2+t)), y0, 0, max(s*w/2, s*(w/2+t)), h, dep, STONE, 1.6, skip='zyY')
        m.b(-w/2-t-.03, h, 0, w/2+t+.03, h+.21, dep+.02, STONE, 1.6, skip='z')
        if sill or step: m.b(-w/2-t-.07, 0, 0, w/2+t+.07, y0, dep+(.07 if sill else .22), IVORY, 1.6, skip='zy')
    else: m.fr(-w/2-t, 0, w/2+t, h+.2, dep, STONE)
def sash(m, x0, y0, x1, y1, z, d, r=IVORY, nx=2, ny=3, glass=GLASS, low=0):
    """Fluegel mit Sprossen."""
    if d == 2: m.fr(x0, y0, x1, y1, z+.17, glass); return
    m.fr(x0, y0, x1, y1, z, glass, C=[G(.9), G(.9), G(.72), G(.72)])
    f = .055
    if d == 0:
        for a, b in ((x0, x0+f), (x1-f, x1)): m.b(a, y0, z-.005, b, y1, z+.05, r, 1.6, skip='zyY')
        for a, b in ((y0, y0+f+.03), (y1-f, y1)): m.b(x0+f, a, z-.005, x1-f, b, z+.05, r, 1.6, skip='zxX')
        for i in range(1, nx): x = lerp(x0, x1, i/nx); w = .03 if i*2 == nx else .014; m.b(x-w, y0+f, z, x+w, y1-f, z+(.055 if i*2 == nx else .035), r, 1.6, skip='zyY')
        for j in range(1, ny): y = lerp(y0+low, y1, j/ny); m.b(x0+f, y-.013, z, x1-f, y+.013, z+.032, r, 1.6, skip='zxX')
    else:
        x = (x0+x1)/2; m.fr(x-.03, y0, x+.03, y1, z+.03, r)
        for j in range(1, ny): y = lerp(y0+low, y1, j/ny); m.fr(x0, y-.02, x1, y+.02, z+.02, r)
def shutter(m, x0, x1, y0, y1, z, d, col_, wear=1., seed=0, hinge=0):
    r, pl = (SHG, PINE) if col_ == 'green' else (SHB, SLATE); th = .045
    if d == 2: m.fr(x0, y0, x1, y1, z, r); return
    c = G(wear)
    if d == 1: m.b(x0, y0, z, x1, y1, z+th, pl, 1.8, C=c, skip='zyYZ'); m.fr(x0, y0, x1, y1, z+th, r, C=c); return
    f = .06; ym = lerp(y0, y1, .5); rng = np.random.default_rng(seed)
    for a, b in ((x0, x0+f), (x1-f, x1)): m.b(a, y0, z, b, y1, z+th, pl, 1.8, C=c, skip='z')
    for a, b in ((y0, y0+.09), (ym-.035, ym+.035), (y1-.07, y1)): m.b(x0+f, a, z, x1-f, b, z+th-.004, pl, 1.8, C=c, skip='zxX')
    for a, b, n in ((y0+.09, ym-.035, 6), (ym+.035, y1-.07, 6)):
        for i in range(n):
            u, v = lerp(a, b, i/n), lerp(a, b, (i+1)/n); k = wear*(1 if rng.random() > .2 else .9); q = (pl[0], pl[1]+.02*i, pl[2], pl[1]+.02*i+.03)
            m.quad((x0+f, u-.004, z+th-.006), (x1-f, u-.004, z+th-.006), (x1-f, v, z+.008), (x0+f, v, z+.008), q, C=[G(k), G(k), G(k*.55), G(k*.55)])
    if hinge:
        for y in (y0+.16, y1-.15): m.b(*sorted((x0, x0+.13) if hinge < 0 else (x1-.13, x1))[:1], y-.013, z+th, *sorted((x0, x0+.13) if hinge < 0 else (x1-.13, x1))[1:], y+.013, z+th+.008, IRON, .5, skip='z')
def window(d, c, closed):
    m = W(); frame(m, 1., 1.7, d, True) if d < 2 else frame(m, 1., 1.6, d)
    if not closed:
        sash(m, -.5, .1, .5, 1.7, .01, d)
        for s in (-1, 1): shutter(m, *sorted((s*.545, s*1.0)), .13, 1.68, .175, d, c, 1, 3+s, -s)
    else:
        for s in (-1, 1): shutter(m, *sorted((s*.004, s*.5)), .1, 1.7, .05 if d < 2 else .171, d, c, .88, 9+s, s if d == 0 else 0)
    if d == 0 and closed: m.b(-.09, .86, .095, .09, .885, .11, IRON, .5)
    return m
def shrink(m, h):  # auf Nennhoehe bringen
    lo, hi = m.bounds(); k = h/hi[1]; return m.map(lambda P: P*[1, k, 1])
def win_closed_budget(d, c):
    """200/40/8: einfacherer Rahmen, gleiche Aussenmasse."""
    m = W(); dep = .17
    if d == 0:
        for s in (-1, 1): m.b(*((-.62, .1, 0, -.5) if s < 0 else (.5, .1, 0, .62)), 1.7, dep, STONE, 1.6, skip='zyY')
        m.b(-.62, 1.7, 0, .62, 1.85, dep, STONE, 1.6, skip='zY'); m.b(-.67, 1.85, 0, .67, 1.91, dep+.05, IVORY, 1.6); m.b(-.69, 0, 0, .69, .1, dep+.07, IVORY, 1.6)
        r, pl = (SHG, PINE) if c == 'green' else (SHB, SLATE); rng = np.random.default_rng(5)
        for s in (-1, 1):
            x0, x1 = sorted((s*.006, s*.5)); z = .05; f = .06; w = .88
            for a, b in ((x0, x0+f), (x1-f, x1)): m.b(a, .1, z, b, 1.7, z+.045, pl, 1.8, C=G(w), skip='zyY')
            for a, b in ((.1, .19), (.865, .935), (1.63, 1.7)): m.fr(x0+f, a, x1-f, b, z+.041, (pl[0], pl[1], pl[2], pl[1]+.03), C=G(w))
            for a, b in ((.19, .865), (.935, 1.63)):
                for i in range(7):
                    u, v = lerp(a, b, i/7), lerp(a, b, (i+1)/7); k = w*(1 if rng.random() > .25 else .86); q = (pl[0], pl[1]+.02*i, pl[2], pl[1]+.02*i+.03)
                    m.quad((x0+f, u-.004, z+.04), (x1-f, u-.004, z+.04), (x1-f, v, z+.01), (x0+f, v, z+.01), q, C=[G(k), G(k), G(k*.5), G(k*.5)])
            m.fr(*sorted((x1 if s > 0 else x0, (x1 if s > 0 else x0)-s*.14))[:1], 1.5, *sorted((x1 if s > 0 else x0, (x1 if s > 0 else x0)-s*.14))[1:], 1.53, z+.047, IRON); m.fr(*sorted((x1 if s > 0 else x0, (x1 if s > 0 else x0)-s*.14))[:1], .27, *sorted((x1 if s > 0 else x0, (x1 if s > 0 else x0)-s*.14))[1:], .3, z+.047, IRON)
        return m
    if d == 1:
        frame(m, 1., 1.7, 1)
        for s in (-1, 1): m.fr(*sorted((s*.004, s*.5))[:1], .1, *sorted((s*.004, s*.5))[1:], 1.7, .06, SHG if c == 'green' else SHB, C=G(.88))
        return m
    frame(m, 1., 1.7, 2)
    for s in (-1, 1): m.fr(*sorted((s*.004, s*.5))[:1], .1, *sorted((s*.004, s*.5))[1:], 1.7, .172, SHG if c == 'green' else SHB, C=G(.88))
    return m
def balcony(d, kind):
    m = W(); w, D = 1.2, .9; y = 0; H = 1.0
    if d == 2:
        m.b(-w, 0, 0, w, .16, D, STONE, 2.4, skip='zy'); m.quad((-w, .16, D-.02), (w, .16, D-.02), (w, 1.16, D-.02), (-w, 1.16, D-.02), DIA if kind else (DIA[0], DIA[1], DIA[2], DIA[3]), mat=1)
        for s in (-1, 1): m.quad((s*(w-.02), .16, 0), (s*(w-.02), .16, D), (s*(w-.02), 1.16, D), (s*(w-.02), 1.16, 0), (DIA[0], DIA[1], DIA[0]+(DIA[2]-DIA[0])*.4, DIA[3]), mat=1)
        return m
    m.b(-w, .06, 0, w, .16, D, STONE, 1.8, bev=.02 if d == 0 else 0); 
    if d == 0: m.b(-w+.05, 0, 0, w-.05, .06, D-.06, STONE, 1.8, C=G(.85), skip='zY')
    for s in (-1, 1):  # Konsolen
        k = [(0, 0), (0, -.42), (.12, -.4), (.2, -.27), (.42, -.2), (.6, -.1), (.62, 0)] if d == 0 else [(0, 0), (0, -.42), (.62, 0)]
        t = W(); t.prism([(a, b) for a, b in k], -.08, .08, STONE, 1.); R = RY(-90); m.join(t, R, (s*.82, 0, 0))
    if d == 1:
        for (a, b, c_, e), f in (((-w+.03, D-.03, w-.03, D-.03), 1), ((-w+.03, 0, -w+.03, D-.03), .4), ((w-.03, D-.03, w-.03, 0), .4)):
            r = LOOP if kind else DIA; m.quad((a, .18, b), (c_, .18, e), (c_, 1.1, e), (a, 1.1, b), (r[0], r[1], r[0]+(r[2]-r[0])*f, r[3]), mat=1)
        m.b(-w, 1.1, D-.06, w, 1.15, D, IRON, 1.5, skip='x')
        for s in (-1, 1): m.b(*sorted((s*w, s*(w-.05)))[:1], 1.1, 0, *sorted((s*w, s*(w-.05)))[1:], 1.15, D-.06, IRON, 1.5)
        return m
    I = dict(sides=4, r=IRON, flat=True, vm=None)
    zf = D-.035; xs = w-.035
    for yy, t in ((.24, .012), (1.0, .012)):
        m.tube([(-xs, yy, 0), (-xs, yy, zf)], t, **I); m.tube([(-xs, yy, zf), (xs, yy, zf)], t, **I); m.tube([(xs, yy, zf), (xs, yy, 0)], t, **I)
    m.b(-w+.01, 1.12, zf-.03, w-.01, 1.15, zf+.03, IRON, 1.5, skip='')
    for s in (-1, 1): m.b(*sorted((s*(xs-.03), s*(xs+.03)))[:1], 1.12, 0, *sorted((s*(xs-.03), s*(xs+.03)))[1:], 1.15, zf-.03, IRON, 1.5)
    n = 20 if not kind else 12; bars = [(lerp(-xs, xs, i/n), zf) for i in range(n+1)]+[(s*xs, lerp(.03, zf, j/(6 if not kind else 4))) for s in (-1, 1) for j in range(6 if not kind else 4)]
    for x, z in bars:
        post = abs(abs(x)-xs) < 1e-6 and abs(z-zf) < 1e-6
        m.tube([(x, .16, z), (x, 1.12, z)], .02 if post else .0095, **I)
        if post: m.box((x, 1.185, z), (.055, .055, .055), IRON, .5, R=RY(45))
    if kind:
        for i in range(n):
            x = lerp(-xs, xs, (i+.5)/n); q = [(x+.07*np.sin(t), .62+.2*np.cos(t)*1., zf) for t in np.linspace(0, 2*np.pi, 8)]; m.tube(q, .007, sides=3, r=IRON, flat=True, vm=None)
    return m
def balcony_door(d, c):
    m = W(); frame(m, 1.2, 2.2, d, False) if d < 2 else frame(m, 1.2, 2.2, 2)
    if d < 2: sash(m, -.6, 0, .6, 2.2, .01, d, IVORY, 2, 4)
    else: m.fr(-.6, 0, .6, 2.2, .172, GLASS)
    for s in (-1, 1): shutter(m, *sorted((s*.645, s*1.2)), .02, 2.18, .175, d, c, 1, 13+s, -s)
    if d == 0:
        for s in (-1, 1): m.fr(*sorted((s*.06, s*.545))[:1], .06, *sorted((s*.06, s*.545))[1:], .5, .03, (IVORY[0], IVORY[1], IVORY[2], IVORY[1]+.15), C=G(.93))
        m.b(-.045, 1.05, .06, -.02, 1.17, .085, BRASS, .5)
    return m
def door(d, c):
    m = W(); r, tint = {'natur': (OAK, 1), 'gruen': (PINE, 1), 'blau': (SLATE, 1)}[c]; dep = .26
    frame(m, 1.2, 2.2, d, False, True, dep) if d < 2 else frame(m, 1.2, 2.2, 2, dep=dep)
    pl = TIMBER if c == 'natur' else r; z = .01
    if d == 2: m.fr(-.6, .1, .6, 2.2, dep+.002, r); return m
    m.fr(-.6, .14, .6, 1.82, z, pl, C=G(.8)); m.fr(-.6, 1.86, .6, 2.2, z, (GLASS[0], GLASS[1], GLASS[2], GLASS[1]+.1), C=G(.85))
    if d == 1:
        for s in (-1, 1): m.fr(*sorted((s*.03, s*.57))[:1], .2, *sorted((s*.03, s*.57))[1:], 1.8, .05, r)
        m.fr(-.6, 1.8, .6, 1.88, .06, pl); return m
    m.b(-.6, 1.8, z, .6, 1.87, .07, pl, 1.4, skip='zxX')
    for x in (-.3, 0, .3): m.b(x-.012, 1.87, z, x+.012, 2.2, .04, pl, 1.4, skip='zyY')
    for s in (-1, 1):
        x0, x1 = sorted((s*.008, s*.6))
        for a, b in ((x0, x0+.09), (x1-.09, x1)): m.b(a, .14, z, b, 1.8, .055, pl, 1.4, skip='zyY')
        for a, b in ((.14, .32), (.72, .84), (1.66, 1.8)): m.b(x0+.09, a, z, x1-.09, b, .053, pl, 1.4, skip='zxX')
        for a, b in ((.32, .72), (.84, 1.66)):  # Kassette mit Fase
            p, q = x0+.09, x1-.09; e = .055; k = G(.72); o = G(1); u = (r[0]+.02, r[1]+.02, r[2]-.02, r[3]-.02) if r is not OAK else r
            P = [(p, a, .02), (q, a, .02), (q, b, .02), (p, b, .02), (p+e, a+e, .042), (q-e, a+e, .042), (q-e, b-e, .042), (p+e, b-e, .042)]
            U = [((x-p)/(q-p)*(u[2]-u[0])*.45+u[0], u[3]-(y-a)/(b-a)*(u[3]-u[1])*.6) for x, y, _ in P]
            m.add(P, [[4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], U, C=[k]*4+[o]*4, crease=20)
    m.b(-.055, 1.0, .055, -.03, 1.14, .09, BRASS, .5); m.b(.03, 1.0, .055, .055, 1.14, .09, BRASS, .5); m.b(-.6, .14, .055, .6, .19, .075, pl, 1.4, skip='zxX')
    return m
INT = 'hafenstadt/HA-007/ha-007_interior_v2_'
GLS = material('ha007_interior', INT+'f.png', e=INT+'e.png', rough=.25)
def cell(i): x, y = (i % 2)*.5, (i//2)*.5; return (x+.008, y+.008, x+.492, y+.492)
def sub(r, a, b, c, d_): return (lerp(r[0], r[2], a), lerp(r[1], r[3], 1-d_), lerp(r[0], r[2], c), lerp(r[1], r[3], 1-b))
def arch(d, glass):
    m = W(); w, H, D = 1.5, 3.2, .6; ri, ro, cy = 1.1, 1.42, 1.62; n = {0: 13, 1: 6, 2: 2}[d]
    t = np.linspace(0, np.pi, n+1); ar = lambda r: np.stack([r*np.cos(t), cy+r*np.sin(t)], 1)
    A = ar(ri); u = lambda p, z=None: np.stack([STUCCO[0]+(p[:, 0]+w)/3*(STUCCO[2]-STUCCO[0]), STUCCO[3]-p[:, 1]/3.2*(STUCCO[3]-STUCCO[1])], 1)
    # Wandscheibe um den Bogen
    top = np.stack([lerp(w, -w, np.linspace(0, 1, n+1)), np.full(n+1, H)], 1); B = A
    for z, fl in ((D-.03, False), (0, True)):
        if fl and (glass or d): continue
        P = np.stack([np.c_[B, np.full(n+1, z)], np.c_[top, np.full(n+1, z)]]); m.grid(P, np.stack([u(B), u(top)]), flip=not fl, crease=1)
        for s in (-1, 1): m.quad(*[(x, y, z) for x, y in ([(ri, 0), (w, 0), (w, H), (ri, cy)] if s > 0 else [(-w, 0), (-ri, 0), (-ri, cy), (-w, H)])][:: (1 if not fl else -1)], STUCCO)
    m.quad((w, 0, D-.03), (w, 0, 0), (w, H, 0), (w, H, D-.03), STUCCO); m.quad((-w, 0, 0), (-w, 0, D-.03), (-w, H, D-.03), (-w, H, 0), STUCCO)
    m.quad((-w, H, D-.03), (w, H, D-.03), (w, H, 0), (-w, H, 0), STUCCO)
    # Laibung
    dk = [G(1), G(.62)]
    m.grid(np.stack([np.c_[A, np.full(n+1, D)], np.c_[A, np.zeros(n+1)]]), np.stack([np.stack([np.linspace(STONE[0], STONE[2], n+1), np.full(n+1, STONE[3])], 1), np.stack([np.linspace(STONE[0], STONE[2], n+1), np.full(n+1, STONE[1]+.1)], 1)]), C=np.repeat([[1.]*3, [.62]*3], n+1, 0))
    for s in (-1, 1):
        q = [(s*ri, 0, D), (s*ri, 0, 0), (s*ri, cy, 0), (s*ri, cy, D)]; q = q if s < 0 else [q[1], q[0], q[3], q[2]]; m.quad(*q, STONE, C=[G(1), G(.62), G(.62), G(1)] if s < 0 else [G(.62), G(1), G(1), G(.62)])
    if d < 2:
        nq = n; g_ = .012 if d == 0 else 0
        for i in range(nq):  # Keilsteine
            a, b = t[i]+g_, t[i+1]-g_; key = i == nq//2 and d == 0; o = ro+(.12 if key else 0); f = D+(.05 if key else .012)
            q = [(ri*np.cos(a), cy+ri*np.sin(a)), (o*np.cos(a), cy+o*np.sin(a)), (o*np.cos(b), cy+o*np.sin(b)), (ri*np.cos(b), cy+ri*np.sin(b))]; k = .92+.08*((i*7) % 5)/4
            m.prism(q, D-.03, f, STONE, 1.2, caps='Z', sides=d == 0, C=G(k))
        for s in (-1, 1):
            x0, x1 = sorted((s*ri, s*ro)); N = 5 if d == 0 else 1
            for j in range(N):
                e = .0 if j % 2 else -.0; y0, y1 = .28+j*(cy-.4)/N, .28+(j+1)*(cy-.4)/N-(.01 if d == 0 else 0); xo = (.07 if j % 2 else 0) if d == 0 else 0
                m.b(x0-(xo if s < 0 else 0), y0, D-.03, x1+(xo if s > 0 else 0), y1, D+.012, STONE, 1.2, C=G(.93+.07*((j*3) % 4)/3), skip='z' if d == 0 else 'zyY')
            m.b(*sorted((s*(ri-.0), s*1.5))[:1], 0, D-.03, *sorted((s*(ri-.0), s*1.5))[1:], .28, D+.04, STONE, 1.6, C=G(.93), skip='zy')
            m.b(*sorted((s*(ri-.03), s*(ro+.05)))[:1], cy-.12, D-.03, *sorted((s*(ri-.03), s*(ro+.05)))[1:], cy, D+.045, IVORY, 1.6)
    if glass:
        z = .12; c = cell(3); P = np.r_[[[ri, 0]], A, [[-ri, 0]]]; U = np.stack([lerp(c[0], c[2], (P[:, 0]+ri)/(2*ri)), lerp(c[3], c[1], P[:, 1]/(cy+ri))], 1)
        m.add(np.c_[P, np.full(len(P), z)], earclip(P), U, mat=1)
        if d < 2:
            fr = TIMBER
            for x, t_ in ((0, .035), (-ri*.62, .03), (ri*.62, .03)) if d == 0 else ((0, .05),): m.b(x-t_, 0, z, x+t_, cy, z+.06, fr, 1.6, skip='zyY')
            m.b(-ri, cy-.05, z, ri, cy+.05, z+.07, fr, 1.6, skip='zxX'); m.b(-ri, 0, z, ri, .16, z+.05, fr, 1.6, skip='zxXy' if d == 0 else 'zxXyY')
            if d == 0:
                for a in (45, 90, 135): q = V(np.cos(np.radians(a)), np.sin(np.radians(a)), 0); s_ = V(-q[1], q[0], 0)*.022; b_ = V(0, cy+.05, z+.03); m.quad(b_+s_*-1, b_-s_*-1, b_+q*(ri-.02)-s_*-1, b_+q*(ri-.02)+s_*-1, fr) if False else m.quad(b_-s_, b_+q*(ri-.05)-s_, b_+q*(ri-.05)+s_, b_+s_, fr)
                m.b(.05, .95, z+.06, .075, 1.25, z+.1, BRASS, .5)
    return m
def shop(d, kind):
    m = W(); w = 1.5; r, idx, dx = {'cafe': (TIMBER, 0, 0), 'bakery': (SLATE, 1, -.95), 'boutique': (PINE, 2, .95)}[kind]; c = cell(idx)
    gx = lambda x: (x+w)/(2*w); gl = lambda x0, y0, x1, y1, z, **k: m.fr(x0, y0, x1, y1, z, sub(c, gx(x0), y0/3, gx(x1), y1/3), mat=1, **k)
    if d == 2: m.fr(-w, 0, w, 3, .2, r); gl(-1.35, .5, 1.35, 2.3, .202); m.fr(-1.35, 2.5, 1.35, 2.85, .203, SIGN); return m
    gl(-1.4, .1, 1.4, 2.42, .03)
    m.b(-w, 2.42, 0, w, 2.52, .24, r, 1.6, skip='z' if d == 0 else 'zxX'); m.fr(-w, 2.52, w, 2.9, .17, r); m.fr(-1.25, 2.56, 1.25, 2.86, .185, SIGN)
    m.b(-w-.0, 2.9, 0, w, 3.0, .3, r, 1.6, bev=.015 if d == 0 else 0)
    if d == 0: m.b(-w, 2.84, 0, w, 2.9, .24, r, 1.6, C=G(.88), skip='zY')
    dw = .5; seg = sorted([(-w+.13, dx-dw), (dx+dw, w-.13)]) if kind == 'cafe' else ([(dx+dw, w-.13)] if dx < 0 else [(-w+.13, dx-dw)])
    for s in (-1, 1):
        x0, x1 = sorted((s*w, s*(w-.14))); m.b(x0, 0, 0, x1, 2.42, .2, r, 1.6, skip='zyY')
        if d == 0: m.b(x0-.0, 0, .2, x1, .3, .225, r, 1.6, skip='z'); m.b(x0, 2.2, .2, x1, 2.42, .235, r, 1.6, skip='zY'); m.b(x0+.035, .4, .2, x1-.035, 2.1, .212, r, 1.6, C=G(1), skip='z')
    for x0, x1 in seg:
        m.b(x0, 0, 0, x1, .5, .14, r, 1.6, skip='zyxX'); 
        if d == 0:
            m.b(x0, .5, 0, x1, .56, .2, r, 1.6, skip='zxX'); n = max(1, round((x1-x0)/.75))
            for i in range(n): a, b = lerp(x0, x1, i/n)+.06, lerp(x0, x1, (i+1)/n)-.06; m.b(a, .1, .14, b, .42, .155, r, 1.6, C=G(1.), skip='z'); 
            for i in range(1, n): x = lerp(x0, x1, i/n); m.b(x-.022, .56, .03, x+.022, 2.42, .1, r, 1.6, skip='zyY')
        m.b(x0, 1.95, .03, x1, 2.0, .1, r, 1.6, skip='zxX' if d == 0 else 'zxXyY')
    # Tuer
    for s in (-1, 1): m.b(dx+s*dw-.045, .0, 0, dx+s*dw+.045, 2.42, .15, r, 1.6, skip='zyY')
    m.b(dx-dw, 2.02, .03, dx+dw, 2.1, .12, r, 1.6, skip='zxX' if d == 0 else 'zxXyY'); m.b(dx-dw+.045, .0, .02, dx+dw-.045, .55 if kind != 'boutique' else .25, .07, r, 1.6, C=G(.95), skip='zxXy')
    if d == 0:
        for s in (-1, 1): m.b(dx+s*(dw-.09)-.045, .1, .02, dx+s*(dw-.09)+.045, 2.02, .075, r, 1.6, skip='zyY')
        m.b(dx+.35, .95, .075, dx+.375, 1.3, .11, BRASS, .5); m.b(dx-dw-.05, 0, 0, dx+dw+.05, .05, .3, IVORY, 1.6)
        if kind == 'cafe': m.b(-.02, .1, .03, .02, 2.02, .08, r, 1.6, skip='zyY')
    return m
def awning(d, c):
    m = W(); r = {'creme': CREAM, 'blau': BLUES, 'rot': REDS, 'gruen': CREAM}[c]; tint = np.array([.13, .30, .16]) if c == 'gruen' else np.ones(3)
    w, D, y0, y1 = 1.5, 1.5, .72, .2; nx = {0: 12, 1: 3, 2: 1}[d]; nz = {0: 4, 1: 2, 2: 1}[d]
    X, T = np.meshgrid(np.linspace(-w, w, nx+1), np.linspace(0, 1, nz+1)); sag = -.05*np.sin(np.pi*T)*(1 if d < 2 else 0)-(.012*np.cos(X*2*np.pi/.5)*np.sin(np.pi*T) if d == 0 else 0)
    P = np.stack([X, lerp(y0, y1, T)+sag, lerp(.04, D, T)], -1); U = np.stack([lerp(r[0], r[2], (X+w)/3), lerp(r[1], r[3]-.03, T)], -1)
    m.grid(P, U, flip=True, mat=0, C=tint)
    if d < 2:  # gewellter Volant
        n = 24 if d == 0 else 6; x = np.linspace(-w, w, n+1); dr = (.16+.05*np.abs(np.sin(np.linspace(0, 12*np.pi, n+1)))) if d == 0 else np.full(n+1, .2)
        P = np.stack([np.c_[x, np.full(n+1, y1), np.full(n+1, D)], np.c_[x, y1-dr, D+.012*np.cos(x*2*np.pi/.5)]]); m.grid(P, np.stack([np.c_[lerp(r[0], r[2], (x+w)/3), np.full(n+1, r[3]-.03)], np.c_[lerp(r[0], r[2], (x+w)/3), np.full(n+1, r[3])]]), flip=True, C=tint)
        for s in (-1, 1): m.add([(s*w, y0, .04), (s*w, y1, D), (s*w, y1-.17, D), (s*w, y0-.2, .04)], [[0, 1, 2], [0, 2, 3]] if s > 0 else [[0, 2, 1], [0, 3, 2]], [[r[0], r[1]], [r[0]+.03, r[1]], [r[0]+.03, r[1]+.03], [r[0], r[1]+.03]], C=tint*.95) if False else None
    if d == 0:
        m.b(-w, y0-.03, 0, w, y0+.06, .1, IVORY, 2, mat=1); m.tube([(-w, y1, D-.01), (w, y1, D-.01)], .018, 4, IRON, vm=None, flat=True, mat=1)
        for s in (-1, 1): m.tube([(s*(w-.08), y0-.42, .02), (s*(w-.08), y1-.02, D-.03)], .016, 4, IRON, vm=None, flat=True, mat=1); m.b(s*(w-.08)-.03, y0-.5, 0, s*(w-.08)+.03, y0-.34, .03, IRON, .5, mat=1)
    elif d == 1: m.b(-w, y0-.03, 0, w, y0+.05, .08, IVORY, 2, mat=1, skip='zyxX')
    return m
AW = {0: material('ha012_canvas', F12+'f.png', F12+'n.png', F12+'r.png', double=True), 1: FAC}
R13 = [f'hafenstadt/HA-013/terracotta_{k}.png' for k in ('basecolor', 'normal_gl', 'roughness')]
TIL = material('ha013_roof', *R13, double=True)
def tileuv(i, a=.0): u = (i*.37) % .8; return (u+.02, .03, u+.12, .22)
def barrel(m, x, y0, z0, y1, z1, r0, r1, d, k, seg=5, thick=True, conv=True):
    """Moenchziegel von hinten oben nach vorn unten."""
    a = np.linspace(-np.pi/2, np.pi/2, seg+1) if conv else np.linspace(np.pi*1.5, np.pi*.5, seg+1); t = tileuv(k)
    P = np.stack([np.stack([x+r*np.sin(a), y+(1 if True else 0)*r*np.cos(a)*.9, np.full(seg+1, z)], 1) for r, y, z in ((r1, y1, z1), (r0, y0, z0))])
    U = np.stack([np.stack([np.linspace(t[0], t[2], seg+1), np.full(seg+1, v)], 1) for v in (t[1], t[3])]); c = np.repeat([[.86]*3, [1.]*3], seg+1, 0)
    m.grid(P, U, flip=not conv, C=c*(.9+.1*((k*5) % 7)/6), mat=1, crease=70)
    if thick:  # Stirnkante
        q = P[1]; i = np.stack([x+(r0-.016)*np.sin(a), y0+(r0-.016)*np.cos(a)*.9, np.full(seg+1, z0)], 1); m.grid(np.stack([q, i]), np.stack([U[1], U[1]+[0, .02]]), flip=not conv, C=np.array(G(.8)), mat=1)
MR = {0: FAC, 1: TIL}
def eave(d):
    """Traufe, Dachneigung 22 Grad, Oberkante der Wand bei y=0.2, Ausladung 0.45"""
    m = W(); w = .75; s = np.tan(np.radians(22)); D = .46
    if d == 2: m.quad((-w, .16, D), (w, .16, D), (w, .16+D*s, 0), (-w, .16+D*s, 0), (.02, .02, .77, .25), mat=1); m.quad((-w, 0, .02), (w, 0, .02), (w, .16, D), (-w, .16, D), STONE, C=G(.7)); return m
    n = 6
    if d == 1:
        x = np.linspace(-w, w, n*2+1); h = np.where(np.arange(n*2+1) % 2, .1, .03); P = np.stack([np.c_[x, .16+D*s+h, np.zeros(len(x))], np.c_[x, .13+h, np.full(len(x), D)]]); U = np.stack([np.c_[np.linspace(.02, .77, len(x)), np.full(len(x), v)] for v in (.02, .25)]); m.grid(P, U, flip=True, mat=1, crease=70)
        m.b(-w, 0, 0, w, .13, .2, IVORY, 1.6, skip='zxX'); m.quad((-w, .13, .2), (w, .13, .2), (w, .14, D), (-w, .14, D), STONE, C=G(.6)); m.b(-w, .06, D-.0, w, .175, D+.08, IRON, 1.5, skip='zxX'); return m
    for i in range(n):
        x = -w+(i+.5)*2*w/n; barrel(m, x, .13, D, .13+D*s, 0, .092, .075, d, i); 
        xc = -w+i*2*w/n
        barrel(m, xc+.0, .145, D-.03, .145+(D-.03)*s, 0, .07, .062, d, i+9, 3, False, False) if False else m.quad((x-.125, .125, D-.02), (x+.125, .125, D-.02), (x+.125, .125+(D-.02)*s, 0), (x-.125, .125+(D-.02)*s, 0), tileuv(i+3), C=G(.55), mat=1)
    m.b(-w, 0, 0, w, .07, .16, IVORY, 1.6, skip='z'); m.b(-w, .07, 0, w, .13, .24, IVORY, 1.6, skip='z'); m.quad((-w, .118, .24), (w, .118, .24), (w, .118, D-.02), (-w, .118, D-.02), TIMBER, C=G(.7))
    a = np.linspace(np.pi*.5, np.pi*1.5, 6); g0 = lambda x, r: np.stack([np.full(6, x), .115+r*np.cos(a)*1., D+.05+r*np.sin(a)], 1)
    m.grid(np.stack([g0(-w, .06), g0(w, .06)]), np.stack([np.stack([np.full(6, u), np.linspace(IRON[1], IRON[3], 6)], 1) for u in (IRON[0], IRON[2])]), crease=70, mat=0); m.grid(np.stack([g0(-w, .053), g0(w, .053)]), np.stack([np.stack([np.full(6, u), np.linspace(IRON[1], IRON[3], 6)], 1) for u in (IRON[0], IRON[2])]), flip=True, crease=70, mat=0, C=G(.6))
    for z0, z1 in ((D+.103, D+.11), (D-.03, D-.003)): m.quad((-w, .115, z1), (w, .115, z1), (w, .115, z0), (-w, .115, z0), IRON)  # Rinnenrand
    for sx in (-1, 1):  # Endkappen der Rinne und der Gesimse
        T = np.array([(sx*w, .118, D-.02), (sx*w, .118, 0), (sx*w, .125+(D-.02)*s, 0)]); m.add(T, [[0, 1, 2] if sx > 0 else [0, 2, 1]], [[TIMBER[0], TIMBER[1]], [TIMBER[2], TIMBER[1]], [TIMBER[2], TIMBER[3]]], mat=0)
        q = g0(sx*w, .06); F = [[0, k, k+1] for k in range(1, 5)]; uv = np.stack([lerp(IRON[0], IRON[2], (q[:, 2]-q[:, 2].min())/.13), lerp(IRON[1], IRON[3], (q[:, 1]-q[:, 1].min())/.13)], 1); F += [f[::-1] for f in F]; m.add(np.r_[q], F[:4], uv, mat=0); m.add(np.r_[q], F[4:], uv, mat=0)
    for x in (-.375, .375): m.b(x-.012, .04, D-.02, x+.012, .13, D+.125, IRON, .6, C=G(.8)) if False else None
    return m
def verge(d):
    """Ortgang: 1,5 m Schraege entlang +Z, First hinten, Aussenseite +X. Ursprung an der Wandecke unten."""
    m = W(); s = np.tan(np.radians(22)); L = 1.5; H = L*s; n = 5
    if d == 2: m.quad((.14, .12, L), (.14, .12+H, 0), (-.1, .16+H, 0), (-.1, .16, L), (.02, .02, .77, .12), mat=1); m.quad((.1, 0, L), (.1, H, 0), (.1, H+.12, 0), (.1, .12, L), STONE); return m
    m.quad((.1, 0, L), (.1, H, 0), (.1, H+.12, 0), (.1, .12, L), IVORY); m.quad((0, 0, L), (0, H, 0), (.1, H, 0), (.1, 0, L), IVORY, C=G(.6)); m.quad((0, 0, L), (.1, 0, L), (.1, .12, L), (0, .12, L), IVORY)
    if d == 0: m.quad((.13, .05, L), (.13, H+.05, 0), (.13, H+.12, 0), (.13, .12, L), IVORY); m.quad((.1, .05, L), (.1, H+.05, 0), (.13, H+.05, 0), (.13, .05, L), IVORY, C=G(.6)); m.quad((.1, .05, L), (.13, .05, L), (.13, .12, L), (.1, .12, L), IVORY)
    for x in ((.08, -.14) if d == 0 else (.08,)):
        for i in range(n if d == 0 else 1):
            a, b = i/(n if d == 0 else 1), (i+1)/(n if d == 0 else 1); z1, z0 = a*L-(.06 if i else 0), b*L; barrel(m, x, .115+(1-b)*H+.012, z0, .115+(1-z1/L)*H-.004, z1, .1, .08, d, i+int(x*50), 4 if d == 0 else 3, d == 0)
    if d == 0: m.quad((-.25, .11, L-.02), (.1, .11, L-.02), (.1, .11+H, 0), (-.25, .11+H, 0), (.02, .02, .2, .77), C=G(.55), mat=1)
    else: m.quad((-.25, .13, L), (.0, .13, L), (.0, .13+H, 0), (-.25, .13+H, 0), (.02, .02, .15, .77), mat=1)
    return m
RID = {1: TIL}
def ridge(d, end):
    m = Mesh(); L = 1.5; n = {0: 5, 1: 1, 2: 1}[d]; seg = {0: 6, 1: 4, 2: 2}[d]; a = np.linspace(-1.75, 1.75, seg+1)
    rng = np.random.default_rng(4)
    for i in range(n):
        x0, x1 = -L/2+i*L/n, -L/2+(i+1)*L/n+(.035 if d == 0 and i < n-1 else 0); r0, r1 = (.135, .118) if d == 0 else (.13, .13); j = rng.uniform(-.006, .006) if d == 0 and 0 < i < n-1 else 0; t = ((i*.19) % .7+.02, .05, (i*.19) % .7+.2, .3)
        P = np.stack([np.stack([np.full(seg+1, x), j+.015+r*np.cos(a), r*np.sin(a)*1.05], 1) for x, r in ((x0, r0), (x1, r1))]); U = np.stack([np.stack([np.full(seg+1, u), np.linspace(t[1], t[3], seg+1)], 1) for u in (t[0], t[2])]); m.grid(P, U, flip=True, mat=1, crease=70, C=G(.9+.1*((i*3) % 5)/4))
        if d == 0: q = P[0]; c_ = np.array([x0, .015+j, 0]); m.grid(np.stack([q, c_+(q-c_)*.88]), np.stack([U[0], U[0]+[.02, 0]]), flip=False, mat=1, C=G(.75))
    if end:
        P = np.stack([np.full(seg+1, L/2), .015+.118*np.cos(a), .118*np.sin(a)*1.05], 1) if d == 0 else np.stack([np.full(seg+1, L/2), .015+.13*np.cos(a), .13*np.sin(a)*1.05], 1)
        c_ = [L/2+(.05 if d == 0 else .0), .0, 0]; F = [[seg+1, i+1, i] for i in range(seg)]; m.add(np.r_[P, [c_]], F, np.r_[np.c_[.3+P[:, 2], .3-P[:, 1]], [[.3, .3]]], mat=1, C=G(.9))
    return m
def chimney(d, k):
    m = W(); a = [.3, .3, .26][k]; H = [1.2, 1.05, 1.3][k]
    if d == 2: m.b(-a, -.5, -a, a, H, a, STUCCO, 1.8, skip='y'); return m
    m.b(-a, -.5, -a, a, H-.32, a, STUCCO, 1.8, bev=0, skip='yY')
    if d == 1:
        m.b(-a-.04, H-.32, -a-.04, a+.04, H-.22, a+.04, STONE, 1.2, skip=''); 
        m.b(-a+.05, H-.22, -a+.05, a-.05, H-.1, a-.05, IRON, 1.2, C=G(.5), skip='yY'); m.b(-a-.05, H-.1, -a-.05, a+.05, H, a+.05, CLAY, 1.2, skip=''); return m
    m.b(-a-.045, H-.32, -a-.045, a+.045, H-.23, a+.045, STONE, 1.2, bev=0, skip='')
    if k == 0:  # Satteldach aus Ziegeln
        m.b(-a+.07, H-.23, -a+.07, a-.07, H-.12, a-.07, IRON, 1.2, C=G(.4), skip='yY')
        for sx in (-1, 1):
            for sz in (-1, 1): m.b(sx*(a-.05)-.05, H-.23, sz*(a-.05)-.05, sx*(a-.05)+.05, H-.12, sz*(a-.05)+.05, STUCCO, 1.2, skip='yY')
        for s in (-1, 1): m.quad(*[(-s*(a+.08), H-.13, s*(a+.08)), (s*(a+.08), H-.13, s*(a+.08)), (s*(a+.08), H, 0), (-s*(a+.08), H, 0)], CLAY); m.quad(*[(s*(a+.08), H-.13, s*(a+.08)), (-s*(a+.08), H-.13, s*(a+.08)), (-s*(a+.08), H-.13, 0), (s*(a+.08), H-.13, 0)], CLAY, C=G(.6))
        for s in (-1, 1): t = [(s*(a+.08), H-.13, s*(a+.08)), (s*(a+.08), H-.13, -s*(a+.08)), (s*(a+.08), H, 0)]; m.add(t, [[0, 1, 2]], [[CLAY[0], CLAY[3]], [CLAY[2], CLAY[3]], [CLAY[0]+.1, CLAY[1]+.1]])
    elif k == 1:  # zwei Tonrohre
        for x in (-.13, .13): m.lathe([(.085, H-.24), (.1, H-.04), (.1, H), (.06, H), (.06, H-.1)], 7, CLAY, (x, 0, 0), .5)
    else:  # gemauerte Haube mit Schlitzen
        m.b(-a+.06, H-.23, -a+.06, a-.06, H-.1, a-.06, IRON, 1.2, C=G(.4), skip='yY')
        for q in range(4): m.join(W().b(-a, H-.23, a-.1, -a+.1, H-.1, a, CLAY, 1, skip='yY').b(-.05, H-.23, a-.07, .05, H-.1, a, CLAY, 1, skip='zyY'), RY(90*q))
        m.b(-a-.05, H-.1, -a-.05, a+.05, H-.04, a+.05, STONE, 1.2, skip=''); m.b(-a+.02, H-.04, -a+.02, a-.02, H, a-.02, CLAY, 1.2, skip='y')
    return m
def interior():
    """Vier Innenansichten mit Blender: Cafe, Baeckerei, Boutique, dunkler Durchgang."""
    import blend
    rng = np.random.default_rng(8); F_ = np.zeros((1024, 1024, 3)); E_ = np.zeros((1024, 1024, 3))
    for k in range(4):
        P, F, C = [], [], []
        def bx(c, s, c3, R=None):
            m = Mesh().box(c, s, (0, 0, 1, 1), R=R); q = m.parts[0]; F.append(q['F']+sum(map(len, P))); P.append(q['P']); C.append(np.tile(col(c3)*rng.uniform(.92, 1.05), (len(q['P']), 1)))
        def ln(prof, c, c3): q = Mesh().lathe(prof, 14, c=c).parts[0]; F.append(q['F']+sum(map(len, P))); P.append(q['P']); C.append(np.tile(col(c3)*rng.uniform(.92, 1.05), (len(q['P']), 1)))
        wall, fl = [('b98a5a', '8a5f3c'), ('d8b98a', 'a57d52'), ('d9cdb8', '9a7a58'), ('a37a50', '7a5a3e')][k]
        bx((0, 1.5, -3.3), (3.4, 3.4, .1), wall); bx((0, -.05, -1.6), (3.4, .1, 3.4), fl); bx((0, 3.05, -1.6), (3.4, .1, 3.4), 'c9b28c'); [bx((s*1.65, 1.5, -1.6), (.1, 3.2, 3.4), wall) for s in (-1, 1)]
        if k in (0, 3):
            for y in (1.35, 1.75, 2.15): bx((0, y, -3.1), (2.4, .04, .28), '5a3a22'); [ln([(0, 0), (.04, 0), (.045, .16), (.015, .2), (.015, .27)], (x, y+.02, -3.08), rng.choice(['3f6b4a', '8c4a2a', 'c9a24a', '6a3030', 'd8d0bc'])) for x in np.arange(-1.1, 1.15, .13) if rng.random() > .2]
            bx((0, .5, -2.4), (2.5, 1., .5), '6b4428'); bx((0, 1.03, -2.4), (2.6, .06, .6), 'd8c8a8'); bx((.7, 1.25, -2.4), (.5, .4, .35), '9aa0a0')
            for x, z in ((-.95, -1.0), (.95, -.9), (0, -1.5)): ln([(0, .72), (.36, .72), (.36, .76), (0, .76)], (x, 0, z), 'c89a62'); ln([(.03, 0), (.03, .72)], (x, 0, z), '2a2a2a'); [bx((x+s*.48, .45, z), (.36, .05, .36), '7a4a28') or bx((x+s*.64, .72, z), (.04, .5, .34), '7a4a28') for s in (-1, 1)]
        if k == 1:
            for y in (1.2, 1.6, 2.0): 
                bx((0, y, -3.05), (2.8, .05, .4), '8a5a34')
                for x in np.arange(-1.25, 1.3, .24): ln([(0, 0), (.1, .02), (.115, .08), (.07, .14), (0, .16)], (x, y+.03, -2.98), rng.choice(['b8702e', 'c98a40', '9a5a26', 'd8a860']))
            bx((0, .45, -1.7), (2.7, .9, .6), 'e6d8bc'); bx((0, .93, -1.7), (2.8, .06, .7), '8a5a34'); [ln([(0, 0), (.12, .01), (.13, .06), (0, .11)], (x, .97, -1.55+.2*(i % 2)), rng.choice(['c98a40', 'e0b870', 'b8602e', 'd87a80'])) for i, x in enumerate(np.arange(-1.2, 1.25, .2))]
            [bx((x, .3, -.55), (.5, .5, .4), 'a87a48') for x in (-.9, .9)]; [ln([(0, 0), (.05, 0), (.04, .5), (0, .55)], (x+.1*j, .5, -.5), 'c08038') for x in (-1, .8) for j in range(3)]
        if k == 2:
            for s in (-1, 1): bx((s*.95, 1.75, -2.3), (1.1, .03, .03), '3a3a3a'); [bx((s*.95+x, 1.3, -2.3), (.07, .85, .4), rng.choice(['b8523a', '3f5f7f', 'e0d8c4', '6f8a5a', 'c99a4a', '7a4a5a'])) for x in np.arange(-.5, .5, .1)]
            bx((0, .4, -1.8), (.9, .8, .6), 'e8dfcc'); [bx((x, .85, -1.8), (.25, .1, .3), c_) for x, c_ in ((-.3, '3f5f7f'), (0, 'c99a4a'), (.3, 'b8523a'))]
            for x in (-.9, .9): ln([(.14, 0), (.03, .03), (.02, .75), (.12, .85), (.17, 1.1), (.13, 1.25), (.19, 1.45), (.05, 1.58), (.04, 1.65), (.1, 1.75), (.08, 1.88), (0, 1.9)], (x, 0, -.8), 'e8dcc6' if x < 0 else 'a84a3a')
        lamps = [(-.8, 2.25, -1.2), (.8, 2.25, -1.2), (0, 2.3, -2.2)]
        for l in lamps: ln([(.17, 0), (.05, .16), (.01, .18), (.01, .8)], l, '3a4a42')
        P_, F__, C_ = np.concatenate(P), np.concatenate(F), np.concatenate(C); s = blend.reset(); bpy = blend.bpy
        blend.add_mesh(blend.z_up(P_), F__, blend.s2l(C_), blend.vcol_mat())
        cam = bpy.data.cameras.new('c'); cam.lens = 36*3.2/3.0; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); s.camera = co; co.location = (0, -3.2, 1.5); co.rotation_euler = (np.pi/2, 0, 0)
        for l in lamps:
            q = bpy.data.lights.new('l', 'POINT'); q.energy = 42; q.color = (1, .74, .45); q.shadow_soft_size = .1; lo = bpy.data.objects.new('l', q); bpy.context.collection.objects.link(lo); lo.location = (l[0], -l[2], l[1]-.08)
        wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .6, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .35
        s.render.resolution_x = s.render.resolution_y = 512; s.cycles.samples = 200; s.cycles.use_denoising = True; s.render.filepath = '/tmp/w/int.png'; bpy.ops.render.render(write_still=True); A = blend.read_img('/tmp/w/int.png')[..., :3].astype(float)
        A = np.clip(A, 0, 1)*(.8 if k < 3 else .6); yy, xx = np.mgrid[0:512, 0:512]/512; refl = (.16*ss(.55, 0, yy))[..., None]*col('9fc0d0')+(.07*(ss(.03, .0, np.abs((xx+yy*.35) % .5-.2)-.05)))[..., None]*col('d8e8f0')
        y, x = (k//2)*512, (k % 2)*512; F_[y:y+512, x:x+512] = np.clip(A*.9+refl, 0, 1); E_[y:y+512, x:x+512] = np.clip(A*1.15, 0, 1)
    save(INT+'f.png', F_); save(INT+'e.png', E_)
def main():
    if not os.path.exists(os.path.join(ROOT, INT+'f.png')) or 'int' in sys.argv: interior()
    for n, c in (('green', 'green'), ('blue', 'blue')):
        emit('HA-001', f'window_open_{n}', 2, lambda d: shrink(window(d, c, False), 1.8), MG, (400, 80, 12)); emit('HA-002', f'window_closed_{n}', 2, lambda d: shrink(win_closed_budget(d, c), 1.8), MG, (200, 40, 8)); emit('HA-004', f'balcony_door_{n}', 1, lambda d: balcony_door(d, c), MG, (400, 80, 12))
    for n, k in (('straight', 0), ('ornate', 1)): emit('HA-003', f'balcony_{n}', 2, lambda d: balcony(d, k), MG, (900, 150, 30))
    for c in ('natur', 'gruen', 'blau'): emit('HA-005', f'door_{c}', 2, lambda d: door(d, c), MG, (400, 80, 12))
    for n, k in (('open', 0), ('glass', 1)): emit('HA-006', f'arch_{n}', 2, lambda d: arch(d, k), {0: FAC, 1: GLS}, (500, 120, 30))
    for k in ('cafe', 'bakery', 'boutique'): emit('HA-007', f'shop_{k}', 2, lambda d: shop(d, k), {0: FAC, 1: GLS}, (600, 120, 24))
    for c in ('creme', 'blau', 'rot', 'gruen'): emit('HA-008', f'awning_{c}', 2, lambda d: awning(d, c), AW, (200, 40, 8))
    emit('HA-009', 'eave', 2, eave, MR, (300, 40, 8)); emit('HA-009', 'verge', 2, verge, MR, (300, 40, 8))
    emit('HA-010', 'ridge', 1, lambda d: ridge(d, 0), RID, (200, 30, 6)); emit('HA-010', 'ridge_end', 1, lambda d: ridge(d, 1), RID, (200, 30, 6))
    for k, n in enumerate(('gable', 'pots', 'slots')): emit('HA-011', f'chimney_{n}', 2, lambda d: chimney(d, k), MG, (150, 40, 10))
if __name__ == '__main__': main()
