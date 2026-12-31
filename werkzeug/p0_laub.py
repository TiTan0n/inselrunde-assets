"""Karten von vorn: HE-001 v3, GE-012 v2, ST-021, HE-025, HE-020, HE-021, HA-036, GE-030, GE-031, HA-035, ST-041-Zweig; Pflanzenfelder des Moebelatlas."""
from laub import *
import blend, sys
def face(yaw=0, pitch=0, roll=0): return RZ(roll)@RY(yaw)@RX(pitch)
def leafcluster(rng, pts, dirs, kinds, cols, size, per=1, spread=55, zt=35, wob=.12):
    """Blaetter an Punkten: Richtung dirs in der Bildebene, Oberseite ungefaehr nach vorn."""
    L_ = []; n = len(pts); K = rng.integers(0, 10, n)
    for k in range(10):
        i = np.flatnonzero(K == k)
        if not len(i): continue
        T = leaf(kinds[rng.integers(len(kinds))], col(cols[rng.integers(len(cols))]), rng, rng.uniform(-.35, .1)); m = len(i)
        a = np.degrees(np.arctan2(dirs[i, 0], dirs[i, 1])); R = np.array([RZ(-x+y)@RY(b)@RX(c) for x, y, b, c in zip(a, rng.normal(0, spread*.5, m), rng.normal(0, zt, m), rng.normal(-12, zt*.6, m))]); L_.append(inst(T, R, pts[i]+rng.normal(0, wob*size, (m, 3)), size*rng.uniform(.7, 1.15, m), hue(None, rng, m, .12, .05)))
    return cat(L_)
def twig(m, a, b, r0, r1, c, sag=.0, sides=5, n=5):
    t = np.linspace(0, 1, n); a, b = np.array(a, float), np.array(b, float); p = a+(b-a)*t[:, None]; p[:, 1] -= sag*np.sin(np.pi*t*.9); m.tube(p, lerp(r0, r1, t), sides, C=np.array(c)); return p
def branch(rng, H=1., W=.42, kinds=('oak',), cols=('c8742a',), size=.13, n=170, round_=1., bark='5a4030', nb=9, y0=.16, fill=1.):
    """Belaubter Zweig: Hauptast mit Seitenaesten, Laub in rundem Umriss."""
    m = Mesh(); bc = col(bark); main = twig(m, (0, 0, 0), (rng.uniform(-.04, .04), H*.86, 0), .013, .004, bc, 0, 5, 8); P, D = [], []
    for i in range(nb):
        t = lerp(y0, .84, i/(nb-1)); s = 1 if i % 2 else -1; o = np.array([np.interp(t, np.linspace(0, .86, 8), main[:, k]) for k in range(3)]); L = W*(np.sin(np.pi*np.clip((t-.02)/.98, 0, 1)**(1/(1+.3*round_)))**.6)*rng.uniform(.82, 1.05); a = np.radians(rng.uniform(38, 66)*(1-.35*t)); e = o+np.array([s*np.sin(a)*L, np.cos(a)*L, rng.uniform(-.1, .1)]); q = twig(m, o, e, .006, .002, bc, -.02, 4)
        for u in np.linspace(.25, 1, 7): p = o+(e-o)*u; P.append(p); D.append((e-o)+(s*.1, 0, 0))
    for u in np.linspace(.3, 1, 8): P.append(main[0]+(main[-1]-main[0])*u); D.append((rng.uniform(-.8, .8), 1, 0))
    P, D = np.array(P), np.array(D); i = rng.integers(0, len(P), n); LV = leafcluster(rng, P[i]+rng.normal(0, .028, (n, 3)), unit(D[i]), kinds, cols, size, zt=32); q = LV[0]
    b = [(p['P'], p['F'], p['C']) for p in m.parts]; return cat(b+[LV])
def fit(T, cell, pad, wpx, hpx, base=.02, top=.985, keep_scale=None):
    """Pflanze ins Feld setzen: Ansatz unten Mitte. Rueckgabe Ansicht (x0,x1,y0,y1) und Feldhoehe in Metern."""
    P = T[0]; h = P[:, 1].max(); w = 2*np.abs(P[:, 0]).max(); asp = wpx/hpx; Hm = max(h/(top-base-2*pad/hpx+.0), w/(1-2*pad/wpx)/asp) if keep_scale is None else keep_scale; y0 = -Hm*(base); return (-Hm*asp/2, Hm*asp/2, y0, y0+Hm), Hm
def atlas(items, w, h, cols, rows, pad=16, spp=40, sky=1.02, sun=.55, scale=None, base=.024):
    """items: Liste (Name, (P,F,C)). Rueckgabe F, N, Felder."""
    F = np.zeros((h, w, 4)); N = np.tile([.5, .5, 1.], (h, w, 1)); cw, ch = w//cols, h//rows; cards = []
    for k, (nm, T) in enumerate(items):
        P_ = T[0]; sy = 1.
        if scale is None and base > 0:  # niedrige Pflanzen hoeher ins Feld strecken; cardSizeMeters gleicht es aus
            aus = lambda q: (q*P_[:, 1].max()/(.985-base-2*pad/ch))/(2*np.abs(P_[:, 0]).max()/(1-2*pad/cw)*ch/cw)
            sy = float(np.clip(1/aus(1.), 1, 1.9)); T = (P_*[1, sy, 1], *T[1:])
        v, Hm = fit(T, None, pad, cw, ch, base, keep_scale=scale); o = blend.ortho(*T, *v, cw, ch, 'front', spp, ('color', 'normal'), sun=sun, sky=sky); c = bleed(o['color']); y, x = (k//cols)*ch, (k % cols)*cw; a = ss(.25, .75, c[..., 3]); ed = np.ones((ch, cw), bool); e = max(2, pad//2); ed[e:-e, e:-e] = False; a = np.where(ed, 0, a); F[y:y+ch, x:x+cw] = np.dstack([c[..., :3], a]); nn = o['normal'][..., :3]; i = ndi.distance_transform_edt(a < .4, return_distances=False, return_indices=True); N[y:y+ch, x:x+cw] = nn[i[0], i[1]]
        cards.append(dict(name=nm, uv=[x/w, y/h, (x+cw)/w, (y+ch)/h], pivotLocal=[.5, round(1-base, 5)], coverage=round(float((a > .5).mean()), 4), cardSizeMeters=[round(Hm*cw/ch, 4), round(Hm/sy, 4)]))
    return F, N, cards
def atlas_json(rel, tex, cards, normal=None, rough=.8, cutoff=.5, extra=None):
    d = {'texture': tex, 'colorSpace': 'sRGB'}
    if normal: d.update(normal=normal, normalSpace='tangent, linear OpenGL +Y')
    d.update(alphaMode='MASK', alphaCutoff=cutoff, doubleSided=True, roughness=rough, metallic=0, origin='top-left; U right, V down; Three.js flipY=false; uv=[left,top,right,bottom]', pivotLocal='normalized within card, at stem', paddingPixelsMin=16, cards=cards, **(extra or {})); json.dump(d, open(path(rel), 'w'), indent=1, ensure_ascii=False)
def put(aid, name, ver, F, N=None, cards=None, rough=None, cutoff=.5, extra=None):
    b = f'{folder(aid)}/{slug(aid)}_{name}_v{ver}'; save(b+'_f.png', F)
    if N is not None: save(b+'_n.png', N)
    if rough: g = F[..., :3].mean(-1); save(b+'_r.png', np.clip(rough+.10*(.45-g), 0, 1))
    if cards: atlas_json(f'{folder(aid)}/{slug(aid)}_{name}_v{ver}.json' if ver else f'{folder(aid)}/atlas.json', os.path.basename(b)+'_f.png', cards, os.path.basename(b)+'_n.png' if N is not None else None, rough or .8, cutoff, extra)
def he001():
    rng = np.random.default_rng(7); G_ = ['c98a2a', 'd9a43a', 'b5702a', '9a5a28', 'c27a2c']; R_ = ['c4552a', 'd06a2c', 'b0431f', 'd88a34', 'a8502a']; Y = ['e0b838', 'd6a52c', 'e8c850', 'c9982c']; K = ['a85a2c', 'b86a34', '94502a', 'c47c3c']; V_ = ['a8a83c', 'bcae40', '8f9a38', 'c9a63a']
    I = [('oak-gold', branch(rng, 1, .40, ['oak'], G_, .15, 210)), ('maple-orange', branch(rng, 1, .41, ['maple'], R_, .16, 170)), ('oak-brown-green', branch(rng, 1, .40, ['oak'], ['a8702c', '8f7a30', 'b88a34', 'a39a3c', '9a5f2a'], .15, 210)), ('birch', branch(rng, 1, .36, ['birch'], Y, .095, 260, bark='6a5a48', nb=11)),
         ('birch', branch(rng, 1, .38, ['birch'], Y+['c9a63a', 'b8b044'], .095, 250, bark='6a5a48', nb=10)), ('beech', branch(rng, 1, .40, ['beech'], K, .115, 240, nb=11)), ('beech', branch(rng, 1, .38, ['beech'], K+['d09040'], .115, 230, nb=10)), ('green-yellow', branch(rng, 1, .40, ['oak', 'beech'], V_, .135, 220))]
    F, N, c = atlas(I, 2048, 2048, 4, 2); put('HE-001', 'branches', 3, F, N, c, .8)
def tuft(rng, n, h, w, cols, spread=.5, bend=1.0, bw=.012, seeds=0, seedc='c9b070', flowers=None, tipc=None):
    L_ = []; 
    for k in range(n):
        c = col(cols[rng.integers(len(cols))])*rng.uniform(.85, 1.12); hh = h*rng.uniform(.5, 1)*(1-.25*abs(rng.normal())); T = blade(c*.5, c*1.12 if tipc is None else lerp(c, col(tipc), .5), bw/hh*rng.uniform(.7, 1.2), abs(rng.normal(bend*.7, .35))+.1, 6); x = rng.normal(0, w*.26); ln = x/w*spread*70+rng.normal(0, 13); L_.append(inst(T, np.array([RZ(-ln)@RY(rng.choice([-75, 75])+rng.normal(0, 25))]), np.array([[x, 0, rng.normal(0, .02)]]), np.array([hh]), np.ones((1, 3))))
    for k in range(seeds):
        hh = h*rng.uniform(.85, 1.15); x = rng.normal(0, w*.2); ln = x/w*spread*60+rng.normal(0, 7); m = Mesh(); d = np.array([np.sin(np.radians(ln)), np.cos(np.radians(ln)), 0]); o = np.array([x, 0, .02]); p = [o+d*hh*t+np.array([np.sign(x+1e-6)*.06*hh*t*t, 0, 0]) for t in np.linspace(0, 1, 6)]; m.tube(p, .0022*h/.4, 4, C=col(seedc)*.75)
        for t in np.linspace(.78, 1, 8): q = p[-1]+(p[-1]-p[-2])*(t-1)*5*.9; g = Mesh().tube([q, q+d*.022*h/.4+np.array([rng.choice([-1, 1])*.008, 0, .003])*h/.4, q+d*.034*h/.4+np.array([rng.choice([-1, 1])*.01, 0, 0])*h/.4], [.001, .0045*h/.4, .0008], 4, C=col(seedc)*rng.uniform(.85, 1.15)); m.join(g)
        L_ += [(p_['P'], p_['F'], p_['C']) for p_ in m.parts]
    if flowers:
        for k in range(flowers[0]): x = rng.uniform(-.42, .42)*w; y = h*rng.uniform(.45, .95); L_ += bloom(rng, V(x, y, .05), flowers[1]*h*.10, flowers[2][rng.integers(len(flowers[2]))], 6); m = Mesh().tube([(x*.6, 0, .03), (x*.85, y*.6, .04), (x, y, .045)], .0016*h/.2, 4, C=col('5f7a34')); L_ += [(p_['P'], p_['F'], p_['C']) for p_ in m.parts]
    return cat(L_)
def bloom(rng, c, r, colr, n=6, tilt=None, center='e0b030', petal=.55, cup=.25):
    """Einzelbluete aus n Blaettern, zum Betrachter gedreht."""
    t = np.linspace(0, 1, 5); T = strip(t, petal*np.sin(np.pi*np.clip(t*.85+.08, 0, 1))**.8*.62, col(colr), curl=cup, fold=.12); R0 = RY(rng.uniform(-40, 40))@RX(rng.uniform(-45, 15)) if tilt is None else tilt; R = np.array([R0@RZ(360*k/n+rng.uniform(-6, 6)) for k in range(n)]); o = [inst(T, R, np.tile(c, (n, 1)), np.full(n, r), hue(None, rng, n, .06, .02))]
    if center: P, F = icosphere(1); o.append((P*r*.2+c+R0@V(0, 0, r*.12), F, np.tile(col(center), (len(P), 1))))
    return o
def ge012():
    rng = np.random.default_rng(12); Gn = ['6f8f34', '7f9c3c', '5f8030', '8aa648']; Al = ['7c9440', '6c8638', '8f9f4c', '5f7a34']; Dr = ['b8a868', 'a89a5c', 'c9ba7c', '9a9054']; I = []
    for k, h in enumerate((.36, .41, .32, .49)): I.append((f'lush-{k+1}', tuft(rng, 150, h, h*1.05, Gn, .5, .9, .0085)))
    for k, h in enumerate((.16, .18, .17, .2)): I.append((f'alpine-{k+1}', tuft(rng, 330, h, h*2.0, Al, .55, 1.0, .0050, flowers=[None, (6, 1.1, ['f2efe2', 'f4e7a0']), (6, 1.0, ['e8c23a', 'eacb50']), (5, 1.0, ['c77fb8', '8f7fc8'])][k])))
    for k, h in enumerate((.38, .44, .32, .42)): I.append((f'dry-{k+1}', tuft(rng, 150, h, h*1.05, Dr+['8f9450'], .5, 1.0, .0075)))
    for k, h in enumerate((.49, .57, .54, .58)): I.append((f'seed-{k+1}', tuft(rng, 105, h*.75, h*.85, Gn[:2]+Dr[:3], .45, .9, .0075, 11, ['c9b070', 'bfa468', 'd2bd84', 'c4a878'][k])))
    F, N, c = atlas(I, 2048, 2048, 4, 4, 14); put('GE-012', 'grass', 2, F, None, c, None, .45)
def stalk(m, pts, r=.004, c='5f7a34'): m.tube(pts, np.linspace(r, r*.6, len(pts)), 5, C=col(c))
def ml(m): return [(p['P'], p['F'], p['C']) for p in m.parts]
def rosette(rng, n, L, cols, kind='lance', up=35): return leafcluster(rng, np.c_[rng.normal(0, L*.12, n), rng.uniform(0, L*.12, n), rng.uniform(-.02, .04, n)], np.c_[rng.uniform(-1, 1, n), rng.uniform(.25, 1, n)*up/35], [kind], cols, L, zt=30, spread=20)
def flower(rng, k):
    m = Mesh(); L = []; g = ['5f8038', '6f8f44', '4f6f34']
    if k == 'lupine':
        for x, h in ((-.10, .46), (.04, .66), (.14, .52)):
            stalk(m, [(x*.4, 0, 0), (x*.8, h*.5, 0), (x, h, 0)], .005)
            for y in np.linspace(h*.48, h, 17):
                r = .035*(1.15-(y/h-.48)*1.5)
                for a in rng.uniform(0, 360, 6): d = RY(a)@V(r, 0, 0); L += bloom(rng, V(x*lerp(.8, 1, y/h), y, 0)+d, r*.62, rng.choice(['6f55b8', '8468c8', '5a48a4', '9a7fd4']), 4, RY(a+90), None)
        for _ in range(9): c = V(rng.uniform(-.17, .17), rng.uniform(.07, .27), .04); L.append(leafcluster(rng, np.tile(c, (8, 1)), np.c_[np.sin(np.arange(8)*.78), np.cos(np.arange(8)*.78)], ['lance'], g, .10, zt=18, spread=8, wob=.02)); stalk(m, [(0, 0, 0), c], .003)
    elif k in ('clover', 'umbel', 'arnica', 'gentian', 'daisy', 'bell'):
        cfg = {'clover': (6, .26), 'umbel': (4, .6), 'arnica': (5, .42), 'gentian': (7, .16), 'daisy': (7, .38), 'bell': (5, .34)}[k]
        for i in range(cfg[0]):
            x = lerp(-.36, .36, (i+.5)/cfg[0])*cfg[1]*(1.5 if k == 'gentian' else 1.1); h = cfg[1]*rng.uniform(.68, 1); e = V(x, h, rng.uniform(-.02, .04)); stalk(m, [(x*.25, 0, 0), (x*.7, h*.55, 0), e], .0028)
            if k == 'clover': P, F = icosphere(1); L += [q for d in unit(rng.normal(size=(60, 3))+(0, .5, .3)) for q in [inst(strip(np.linspace(0, 1, 3), np.array([.1, .22, .05]), col(rng.choice(['d8789c', 'c8608c', 'e8a0b8']))), align(d)[None], (e+d*.012)[None], np.array([.02]))]]
            elif k == 'umbel':
                for a in range(17): r = .085*np.sqrt((a+.5)/17); q = e+V(r*np.cos(a*2.4), .02-r*.28, r*np.sin(a*2.4)); stalk(m, [e-V(0, .05, 0), q], .0012); [L.extend(bloom(rng, q+rng.normal(0, .008, 3), .011, 'f2f0e6', 5, RX(-50), 'd8dcb0')) for _ in range(5)]
            elif k == 'arnica': L += bloom(rng, e, .058, 'e8b020', 13, None, 'b87818', .3); 
            elif k == 'gentian': L += bloom(rng, e, .042, '2f4fb8', 5, None, 'c8d0f0', .62, .3)
            elif k == 'daisy': L += bloom(rng, e, .05, 'f4f2ea', 14, None, 'e0a828', .26, .1)
            elif k == 'bell':
                for j in range(3): q = e-V(.02*(j-1), .05*j, 0); b = Mesh().lathe([(.002, .03), (.012, .026), (.016, .01), (.024, 0)], 8, C=col(rng.choice(['7a78c8', '8f8ad4', '6a68b8']))); m.join(b, RZ(rng.uniform(-35, 35)), q)
        L.append(rosette(rng, 26, cfg[1]*(.24 if k == 'clover' else .34), g, 'round' if k == 'clover' else ('laurel' if k in ('gentian', 'arnica') else 'lance')))
        if k in ('umbel', 'arnica', 'daisy', 'bell'): n = 26; L.append(leafcluster(rng, np.c_[rng.uniform(-.12, .12, n), rng.uniform(.05, cfg[1]*.6, n), 0*np.zeros(n)], np.c_[rng.uniform(-1, 1, n), np.full(n, .6)], ['lance'], g, .1*cfg[1]/.4, zt=20))
    elif k == 'rose':  # Alpenrose
        T = shrub(rng, .42, .36, ['laurel'], ['3f6a34', '4f7a3c', '365a2e'], .055, 330); L.append(T); [L.extend(bloom(rng, V(x, y, .16)+rng.normal(0, .016, 3), .022, rng.choice(['d84a74', 'e0648a', 'c43a64']), 5, None, 'f0c8d0')) for x, y in zip(rng.uniform(-.16, .16, 15), rng.uniform(.17, .39, 15)) for _ in range(5)]
    return cat(ml(m)+L)
def shrub(rng, h, w, kinds, cols, size, n, bark='5a4634', stems=9, base=.12):
    """Kleiner Strauch, Umriss unregelmaessig."""
    m = Mesh(); P, D = [], []
    for i in range(stems):
        a = np.radians(lerp(-62, 62, (i+.5)/stems)+rng.normal(0, 6)); L = h*rng.uniform(.72, 1)*(1-.12*abs(np.sin(a))); e = V(np.sin(a)*L*w/h*1.05, np.cos(a)*L*.95+.02*h, rng.uniform(-.3, .3)*w); o = V(rng.normal(0, .03)*w, 0, 0); mid = lerp(o, e, .5)+V(0, .06*h, 0); q = [o, mid, e]; m.tube(q, [.010*h/.5, .006*h/.5, .002], 4, C=col(bark))
        for u in np.linspace(base+.15, 1, 12): p = lerp(lerp(o, mid, u), lerp(mid, e, u), u); P.append(p); D.append(unit(e-o)+rng.normal(0, .5, 3))
    P, D = np.array(P), np.array(D); i = rng.integers(0, len(P), n); return cat(ml(m)+[leafcluster(rng, P[i]+rng.normal(0, .07*h, (n, 3)), D[i], kinds, cols, size, zt=35)])
def st021():
    rng = np.random.default_rng(23); F, N, c = atlas([(k, flower(rng, k)) for k in ('lupine', 'clover', 'umbel', 'arnica', 'gentian', 'rose', 'bell', 'daisy')], 1024, 1024, 4, 2, 10); put('ST-021', 'flowers', 2, F, N, c)
def heath(rng, cols, h=.32, n=70, base=('5f7038', '6a6a3a')):
    L = []; m = Mesh()
    for k in range(n):
        a = rng.normal(0, 24); L_ = h*rng.uniform(.55, 1); o = V(rng.normal(0, .10), 0, rng.uniform(-.05, .05)); d = V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0); m.tube([o, o+d*L_*.6, o+d*L_], .0022, 3, C=col('5a4a34')); s = np.linspace(.2, 1, 24); q = o+d*L_*s[:, None]; i = rng.integers(0, 24, 46); u = s[i]; cl = np.where((u > .5)[:, None], np.array([col(x) for x in cols])[rng.integers(0, len(cols), 46)], np.array([col(x) for x in base])[rng.integers(0, len(base), 46)]); T = strip(np.linspace(0, 1, 3), np.array([.1, .3, .05]), V(1, 1, 1)); L.append(inst(T, np.array([RZ(rng.uniform(-80, 80)-a)@RY(rng.uniform(-60, 60)) for _ in range(46)]), q[i]+rng.normal(0, .003, (46, 3)), np.full(46, .016), cl*rng.uniform(.8, 1.15, (46, 1))))
    return cat(ml(m)+L)
def he025():
    rng = np.random.default_rng(25); I = [('heather-violet', heath(rng, ['a064a8', 'b87ab8', '8a5094'])), ('heather-pink', heath(rng, ['c47a9c', 'd494b0', 'a86488'], .28)), ('bilberry-red', shrub(rng, .36, .4, ['round', 'laurel'], ['b03a24', 'c4522a', '963020', 'cc7030'], .05, 420)), ('bilberry-mixed', shrub(rng, .30, .4, ['round', 'laurel'], ['8f8a34', 'b85a2a', '6f7a30', 'a83c24'], .046, 420))]
    F, N, c = atlas(I, 1024, 512, 4, 1, 10); put('HE-025', 'heath', 1, F, None, c)
def frond(rng, cols, L=1., n=26, w=.135, droop=0):
    """Farnwedel laengs +Y, doppelt gefiedert."""
    m = Mesh(); t = np.linspace(0, 1, 9); m.tube(np.c_[.04*np.sin(t*3), t*L, 0*t], np.linspace(.008, .002, 9), 5, C=col(cols[0])*.75); o = []
    for i in range(n):
        u = lerp(.10, .985, i/(n-1)); wl = w*np.sin(np.pi*np.clip(u*.88+.10, 0, 1))**.75*(1.12-.62*u)*1.55; 
        for s in (-1, 1):
            b = V(.04*np.sin(u*3), u*L, 0); a = np.radians(68-20*u+rng.normal(0, 2)); d = V(s*np.sin(a), np.cos(a), 0); k = max(4, int(11*wl/w)); c = col(cols[rng.integers(len(cols))])*rng.uniform(.9, 1.1)
            for j in range(k):
                v = (j+.6)/k; ql = wl*.28*(1-v*.75)
                for s2 in (-1, 1): pd = unit(d*.55+s2*V(-d[1], d[0], 0)); T = strip(np.linspace(0, 1, 5), np.array([.16, .24, .2, .13, .02]), c, curl=-.12); o.append(inst(T, align(pd, (0, 0, 1))[None]*np.array([1, 1, 1]), (b+d*wl*v)[None], np.array([ql])))
            o.append(inst(strip(np.linspace(0, 1, 4), np.array([.02, .025, .018, .005]), c*.8), align(d)[None], b[None], np.array([wl])))
    return cat(ml(m)+o)
def he020():
    rng = np.random.default_rng(20); I = [('green', frond(rng, ['5f8a34', '6f9a3c', '527a2e'])), ('yellow-green', frond(rng, ['a3a83c', 'b8b048', '8f9a38'])), ('autumn-brown', frond(rng, ['b0702c', '9a5a28', 'c48a3c'])), ('young', frond(rng, ['7fa844', '8fb450', '6a9438'], 1, 22, .115))]
    F, N, c = atlas(I, 1024, 1024, 4, 1, 10, base=.012); g_ = F[..., :3].mean(-1, keepdims=True); F[..., :3] = np.clip(g_+(F[..., :3]-g_)*.70, 0, 1)*.90; put('HE-020', 'fronds', 1, F, N, c)
def he021():
    rng = np.random.default_rng(22); R_ = ['c43a22', 'd8552a', 'a82c1c', 'e07832']
    I = [('dogwood-red', branch(rng, 1, .42, ['laurel', 'round'], R_, .12, 190, bark='7a2c24')), ('bilberry', branch(rng, 1, .40, ['round'], ['b8341f', 'cc5a2c', '92301e', 'b86a2c'], .075, 330, bark='5a4030', nb=12)), ('maple-young', branch(rng, 1, .42, ['maple'], ['d8602a', 'e08a34', 'c4441f', 'd8a03c'], .17, 120)), ('hazel-orange', branch(rng, 1, .42, ['beech', 'round'], ['d08a34', 'c4702c', 'b88a3c', 'a8602a'], .12, 200))]
    F, N, c = atlas(I, 1024, 1024, 4, 1, 10); put('HE-021', 'shrubs', 1, F, N, c)
def ivywall(rng, k):
    m = Mesh(); P, D = [], []; cols = (['3f6a30', '4f7a38', '345a2a', '5f8a40'], ['4f7a34', '6a8a3c', '7f9a44', '426a30'], ['3f6a30', '4a7234', '345a2a'], ['a8442a', 'c46a30', '8a7a34', 'b8552c'])[k]; n = (15, 11, 8, 12)[k]
    for i in range(n):
        p = V(rng.uniform(-.3, .3), 0, 0); a = rng.normal(0, 22); q = [p]; H = 3*rng.uniform((.55, .75, .3, .6)[k], .97)
        while p[1] < H: a = np.clip(a*.85+rng.normal(0, 17), -65, 65)-p[0]*7; p = p+V(np.sin(np.radians(a)), np.cos(np.radians(a)), 0)*.13; p[0] = np.clip(p[0], -.62, .62); q.append(p); P.append(p); D.append(V(rng.uniform(-1, 1), rng.uniform(-1, .3), 0))
        if len(q) > 2: m.tube(q, np.linspace(.012, .003, len(q)), 4, C=col('6a5440'))
    P, D = np.array(P), np.array(D); nl = int(len(P)*(8.5 if k != 2 else 7)); i = rng.integers(0, len(P), nl); return cat(ml(m)+[leafcluster(rng, P[i]+rng.normal(0, .065, (nl, 3))*[1, 1, .5], D[i], ['ivy'] if k in (0, 2) else ['maple', 'ivy'], cols, .105 if k in (0, 2) else .15, zt=22, spread=90)])
def ha036():
    rng = np.random.default_rng(36); I = [(n, ivywall(rng, k)) for k, n in enumerate(('ivy-dense', 'vine-green', 'ivy-low', 'vine-autumn'))]; I = [(n, (np.clip(T[0], [-.72, 0, -9], [.72, 2.98, 9]), *T[1:])) for n, T in I]
    F, N, c = atlas(I, 1024, 1024, 4, 1, 8, base=.004, scale=3.02); put('HA-036', 'climbers', 1, F, N, c)
def ge030():
    rng = np.random.default_rng(30); g = [(k, leaf(k, col(c), rng, .1)) for k, c in (('oak', 'b5702a'), ('maple', 'd8602a'), ('birch', 'e0b838'), ('beech', 'b8642c'), ('maple', 'c23c20'), ('oak', 'c99a3c'))]; P, F = icosphere(3); g += [('pollen', (P*.42*(1+.10*(noise3(P*7, 2)[:, None] > .2))+(0, .5, 0), F, np.tile(col('ecd060'), (len(P), 1)))), ('petal', strip(np.linspace(0, 1, 8), np.array([.04, .2, .32, .38, .38, .32, .2, .04]), col('f0b8c4'), curl=.2))]
    size = [.09, .10, .05, .07, .08, .08, .0002, .02]; I = [(n, ((T[0]-[0, (T[0][:, 1].max()+T[0][:, 1].min())/2-.5, 0])*[1, 1, 1], *T[1:])) for n, T in g]; F_, N, c = atlas(I, 512, 256, 4, 2, 9, base=.0)
    for q, s, n in zip(c, size, range(8)): q.update(pivotLocal=[.5, .5], cardSizeMeters=[s, s])
    put('GE-030', 'particles', 1, F_, None, c)
def ge031():
    rng = np.random.default_rng(31); I = []
    for n, a, b, sp in (('brimstone', 'e8d850', 'd8b838', None), ('blue', '6f8fd8', '4a68b8', 'e8ecf4'), ('fritillary', 'd8803a', 'b85a24', '3a2a20'), ('white', 'f0eee4', 'd8d4c0', '4a4640')):
        L = []
        for s in (-1, 1):
            for ang, r, w, dy, cc in ((52, .5, .62, .02, a), (122, .40, .66, -.02, b)):
                t = np.linspace(0, 1, 21); ww = w*np.sin(np.pi*np.clip(t*.80+.05, 0, 1))**.75*.62; T = strip(t, ww, col(cc), fold=0, mid=col(cc)); C = T[2].copy(); q = T[0][:, 1]
                if sp: C[(q > .86)] = col(sp)
                L.append(inst((T[0], T[1], C), RZ(-s*ang)[None], V(s*.02, .5+dy, .06 if ang < 90 else -.12)[None], np.array([r])))
        m = Mesh().tube([(0, .30, .03), (0, .42, .035), (0, .55, .04), (0, .64, .03)], [.008, .022, .03, .016], 7, C=col('3a3026')); [m.tube([(0, .64, .03), (s*.06, .74, .03), (s*.10, .80, .03)], .004, 3, C=col('3a3026')) for s in (-1, 1)]; T = cat(ml(m)+L); I.append((n, T))
    F_, N, c = atlas(I, 256, 256, 2, 2, 5, base=.0, scale=1.); 
    for q, s in zip(c, (.06, .05, .08, .065)): q.update(pivotLocal=[.5, .5], cardSizeMeters=[s, s])
    put('GE-031', 'butterflies', 1, F_, None, c)
def needles(rng, H, W, cols, bark, ln, n, larch=False, droop=.1, nb=15):
    m = Mesh(); P, D = [], []; b = col(bark); main = [V(0, 0, 0), V(.01, H*.5, 0), V(0, H*.97, 0)]; m.tube(main, [.011, .007, .002], 5, C=b)
    for i in range(nb):
        t = lerp(.08, .93, i/(nb-1)); s = 1 if i % 2 else -1; L = W*(1-t*.75)*rng.uniform(.62, 1.15); t = np.clip(t+rng.normal(0, .02), .05, .95); o = V(0, t*H, 0); e = o+V(s*L*.86, L*.5-droop*L, rng.uniform(-.06, .06)); mid = lerp(o, e, .5)+V(0, .03, 0); m.tube([o, mid, e], [.005, .0035, .0015], 4, C=b)
        for u in np.linspace(.08, 1, 16): P.append(lerp(lerp(o, mid, u), lerp(mid, e, u), u)); D.append(unit(e-o))
    for u in np.linspace(.05, 1, 30): P.append(V(0, u*H*.97, 0)); D.append(V(0, 1, 0))
    P, D = np.array(P), np.array(D); L_ = []
    for c in cols:
        T = strip(np.array([0, .5, 1]), np.array([.05, .055, .01])*(.8 if larch else 1), col(c), fold=.02, mid=col(c)*1.15); k = n//len(cols); i = rng.integers(0, len(P), k); d = D[i]
        if larch: a = rng.uniform(0, 360, k); q = np.round(rng.random(k)*0)+0; dd = np.c_[np.sin(np.radians(a)), np.cos(np.radians(a)), rng.uniform(-.5, .8, k)]
        else: s = rng.choice([-1, 1], k)*np.radians(rng.uniform(28, 62, k)); dd = np.c_[d[:, 0]*np.cos(s)-d[:, 1]*np.sin(s), d[:, 0]*np.sin(s)+d[:, 1]*np.cos(s), rng.uniform(-.3, .7, k)]
        dd = unit(dd); X = unit(np.cross(dd, (0, .01, 1))); L_.append(inst(T, np.stack([X, dd, np.cross(X, dd)], 2), P[i]+(0 if larch else rng.normal(0, .003, (k, 3))), ln*rng.uniform(.75, 1.15, k), hue(None, rng, k, .12, .05)))
    return cat(ml(m)+L_)
def st041z():
    rng = np.random.default_rng(41); T = needles(rng, 1, .46, ['8fae48', 'a3bc58', '7a9a3c'], '7a5f44', .042, 5200, True, .45, 19); F, N, c = atlas([('larch', T)], 512, 512, 1, 1, 10); put('ST-041', 'branch', 1, F, N, c, .8)
def ha035():
    """Zypresse: vier Karten 0,25 x 1 je 1,2 m hoch, schuppige aufrechte Triebe."""
    rng = np.random.default_rng(35); I = []
    for k in range(2):
        L = []; m = Mesh(); 
        for i in range(1500): x = rng.normal(0, .07); y = rng.uniform(0, .80)**1.0; a = np.degrees(np.arctan2(x, .45))+rng.normal(0, 8); h = rng.uniform(.05, .12)*(1.15-.4*y); c = col(rng.choice(['2f4a28', '3a5a30', '28402a', '4a6a38'])); T = strip(np.linspace(0, 1, 6), np.array([.05, .13, .15, .12, .07, .01])*(1+.5*np.tile([0, 1], 3)), c, fold=.1); L.append(inst(T, (RZ(-a)@RY(rng.uniform(-50, 50)))[None], V(x*(1-.75*y), y, rng.uniform(-.05, .08))[None], np.array([h])))
        I.append(('cypress', cat(L)))
    F, N, c = atlas(I, 512, 1024, 2, 1, 10, base=.01); put('HA-035', 'cypress', 1, F, N, c, .85)
def moebelpflanzen():
    """Acht Felder 256x256 fuer den Moebelatlas."""
    rng = np.random.default_rng(140); O = []
    def bl(T, pts, cols, r, n=5, per=5, z=.12, center='f0d8a0', sp=.02): return cat([T]+[q for p in pts for _ in range(per) for q in bloom(rng, V(*p, z)+rng.normal(0, sp, 3), r, rng.choice(cols), n, None, center)])
    p2 = lambda n, x, y0, y1: np.c_[rng.uniform(-x, x, n), rng.uniform(y0, y1, n)]
    ol = ['4f7a3c', '5f8a44', '44703a']; O.append(('oleander', bl(shrub(rng, .8, .6, ['lance'], ol, .17, 420), p2(17, .27, .36, .78), ['e0709c', 'ec8fb4', 'd4588a'], .045, 5, 5, .22, 'f8e0c0', .03)))
    ge = ['4f8038', '5f9044', '447034']
    O.append(('geranium', bl(shrub(rng, .5, .5, ['round'], ge, .10, 260), p2(13, .24, .24, .5), ['d8345a', 'e85a78', 'c42848'], .024, 5, 9, .2, None, .024)))
    L = [shrub(rng, .34, .5, ['lance'], ['7f8f68', '8f9f78', '6f8058'], .10, 260)]; m = Mesh()
    for _ in range(42): a = rng.normal(0, 20); d = V(np.sin(np.radians(a)), np.cos(np.radians(a)), .1); h = rng.uniform(.38, .6); m.tube([d*.1, d*h], .003, 3, C=col('7f8f68')); [L.extend(bloom(rng, d*(h-.10+.013*j)+rng.normal(0, .005, 3), .014, rng.choice(['7a62b8', '9078cc', '684fa4']), 4, None, None)) for j in range(9)]
    O.append(('lavender', cat(ml(m)+L)))
    O.append(('rosemary', cat([needles(rng, .6*u, .22, ['5f7a50', '6f8a5c', '4f6a44'], '6a5a44', .035, 1100, nb=11) if False else (lambda T, a, x: (T[0]@RZ(a).T+(x, 0, 0), T[1], T[2]))(needles(rng, .6*u, .10, ['5f7a50', '6f8a5c', '4f6a44'], '6a5a44', .035, 700, nb=9), -a, a*.002) for a, u in zip(np.linspace(-42, 42, 9), (.75, .85, .95, .9, 1, .92, .97, .84, .72))])))
    for nm, cs in (('hanging-red', ['d02c3c', 'e04858', 'b82030']), ('hanging-pink', ['e07aa4', 'ec98bc', 'd05c8c']), ('hanging-white', ['f2eee6', 'f6f2ea', 'e4d8d0'])):
        T = shrub(rng, .34, .34, ['round'], ge, .085, 200); m = Mesh(); P = []
        for x in np.linspace(-.40, .40, 13): e = V(x*1.05+rng.normal(0, .02), -rng.uniform(.18, .42), .12); m.tube([V(x*.8, .08, 0), V(x, .1, .1), e], .004, 3, C=col('5f8a44')); P += [lerp(V(x, .1, .1), e, u) for u in np.linspace(0, 1, 6)]
        P = np.array(P); i = rng.integers(0, len(P), 300); hv = leafcluster(rng, P[i]+rng.normal(0, .02, (300, 3)), np.c_[rng.uniform(-1, 1, 300), rng.uniform(-1, .3, 300)], ['round', 'ivy'], ge, .08, spread=80); T = (T[0]*[1.35, .8, 1], *T[1:]); T = bl(cat([T]+ml(m)+[hv]), np.r_[p2(11, .38, .04, .26), p2(15, .42, -.34, .0)], cs, .022, 5, 8, .2, None, .02); O.append((nm, (T[0]+(0, .44, 0), *T[1:])))
    O.append(('bush-green', shrub(rng, .6, .55, ['laurel', 'round'], ['4f7a34', '5f8a3c', '6a9448', '426a30'], .10, 420)))
    F, N, c = atlas(O, 1024, 512, 4, 2, 7, 48); np.savez('/tmp/w/moebelpflanzen.npz', F=F, N=N); json.dump(c, open('/tmp/w/moebelpflanzen.json', 'w'))
JOBS = {f.__name__: f for f in (he001, ge012, st021, he025, he020, he021, ha036, ge030, ge031, st041z, ha035, moebelpflanzen)}
if __name__ == '__main__':
    if sys.argv[1:2] == ['-1']: blend.THREADS = 1; JOBS[sys.argv[2]]()
    else: parallel(__file__, sys.argv[1:] or list(JOBS))
