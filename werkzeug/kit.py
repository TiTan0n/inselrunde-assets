"""Inselrunde Asset-Werkzeug: Netze, Texturen, GLB-Ausgabe. Nur numpy, Pillow, scipy."""
import json, os, struct, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REG = {'GE': 'gemeinsam', 'ST': 'stelvio', 'HA': 'hafenstadt', 'HE': 'herbstwald'}
def folder(aid): return f"{REG[aid[:2]]}/{aid}"
def path(rel):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); return p

# ---------------------------------------------------------------- Mathe
def V(*a): return np.array(a, float)
def unit(v): v = np.asarray(v, float); return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
def rot(axis, deg):
    a = np.radians(deg); x, y, z = unit(np.array(axis, float)); c, s = np.cos(a), np.sin(a); C = 1 - c
    return np.array([[c+x*x*C, x*y*C-z*s, x*z*C+y*s], [y*x*C+z*s, c+y*y*C, y*z*C-x*s], [z*x*C-y*s, z*y*C+x*s, c+z*z*C]])
def RX(d): return rot((1, 0, 0), d)
def RY(d): return rot((0, 1, 0), d)
def RZ(d): return rot((0, 0, 1), d)
def align(d, up=(0, 0, 1)):
    """Matrix, deren Y-Achse auf d zeigt."""
    y = unit(d); x = np.cross(y, up)
    if np.linalg.norm(x) < 1e-4: x = np.cross(y, (1, 0, 0))
    x = unit(x); return np.stack([x, y, np.cross(x, y)], 1)

def hashn(seed, *ij):
    h = np.full(np.broadcast(*ij).shape, (seed * 374761393 + 12345) & 0xffffffff, np.uint64)
    for k, i in enumerate(ij):
        h = (h ^ (np.asarray(i).astype(np.int64).astype(np.uint64) * np.uint64(668265263 + 2 * k * 1013904223))) & np.uint64(0xffffffff)
        h = (h * np.uint64(2246822519)) & np.uint64(0xffffffff); h ^= h >> np.uint64(13)
    h = (h * np.uint64(3266489917)) & np.uint64(0xffffffff); h ^= h >> np.uint64(16)
    return h.astype(float) / 4294967295.0
def noise3(p, seed=0):
    """Wertrauschen -1..1 an Punkten (n,3)."""
    p = np.asarray(p, float); i = np.floor(p).astype(np.int64); f = p - i; f = f*f*f*(f*(f*6-15)+10); r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[..., 0] if dx else 1-f[..., 0]) * (f[..., 1] if dy else 1-f[..., 1]) * (f[..., 2] if dz else 1-f[..., 2])
                r = r + w * hashn(seed, i[..., 0]+dx, i[..., 1]+dy, i[..., 2]+dz)
    return r * 2 - 1
def fbm3(p, seed=0, octv=4, gain=.5, lac=2.03):
    r, a, t = 0, 1, 0
    for o in range(octv):
        r = r + a * noise3(p, seed + o * 17); t += a; a *= gain; p = np.asarray(p) * lac + 7.3
    return r / t

# ---------------------------------------------------------------- 2D-Rauschen, kachelbar
def tnoise(h, w, fy, fx=None, seed=0):
    """Kachelbares Wertrauschen, fy/fx Zellen je Bild, 0..1"""
    fx = fx or fy; fy, fx = max(1, int(fy)), max(1, int(fx))
    g = np.random.default_rng(seed).random((fy, fx))
    y = (np.arange(h)+.5)/h*fy; x = (np.arange(w)+.5)/w*fx
    yi, xi = np.floor(y).astype(int), np.floor(x).astype(int); a, b = y-yi, x-xi
    a = (a*a*(3-2*a))[:, None]; b = (b*b*(3-2*b))[None]
    G = lambda i, j: g[(i % fy)[:, None], (j % fx)[None]]
    return (G(yi, xi)*(1-a)+G(yi+1, xi)*a)*(1-b)+(G(yi, xi+1)*(1-a)+G(yi+1, xi+1)*a)*b
def tfbm(h, w, fy, fx=None, seed=0, octv=5, gain=.55):
    fx = fx or fy; r, a, t = 0, 1, 0
    for o in range(octv):
        if fy*2**o > h or fx*2**o > w: break
        r = r + a*tnoise(h, w, fy*2**o, fx*2**o, seed+o*31); t += a; a *= gain
    return r/t
def lerp(a, b, t): return a+(b-a)*t
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def col(h): h = h.lstrip('#'); return np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
def ramp(t, *cs):
    """Farbverlauf ueber gleich verteilte Stuetzfarben."""
    cs = np.array([col(c) if isinstance(c, str) else c for c in cs]); t = np.clip(t, 0, 1)*(len(cs)-1); i = np.minimum(t.astype(int), len(cs)-2)
    return cs[i]+(cs[i+1]-cs[i])*(t-i)[..., None]
def normal_from_height(H, strength=2., wrap=True):
    """OpenGL +Y, H in Bildpunkten Hoehe."""
    m = 'wrap' if wrap else 'nearest'
    dx = ndi.convolve1d(H, [.5, 0, -.5], axis=1, mode=m); dy = ndi.convolve1d(H, [.5, 0, -.5], axis=0, mode=m)
    n = np.stack([-dx*strength, dy*strength, np.ones_like(H)], -1); return unit(n)*.5+.5
def cavity(H, s=6, wrap=True):
    d = H-ndi.gaussian_filter(H, s, mode='wrap' if wrap else 'nearest'); return np.clip(d/(d.std()*2.5+1e-9), -1, 1)
def voronoi(h, w, pts, k=2, wrap=True, metric=(1, 1)):
    """Abstaende und Nummern der k naechsten Punkte; pts in 0..1 (x,y)."""
    from scipy.spatial import cKDTree
    pts = np.asarray(pts); n = len(pts); m = np.array(metric, float)
    P = np.concatenate([pts+(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]) if wrap else pts
    yy, xx = np.mgrid[0:h, 0:w]; q = np.stack([(xx+.5)/w, (yy+.5)/h], -1)
    d, i = cKDTree(P*m).query(q.reshape(-1, 2)*m, k=k); return d.reshape(h, w, k), (i % n).reshape(h, w, k)
def u8(a): return (np.clip(a, 0, 1)*255+.5).astype(np.uint8)
def save(rel, a):
    a = u8(a) if a.dtype != np.uint8 else a
    Image.fromarray(a).save(path(rel), optimize=True); return rel
def load(rel): return np.asarray(Image.open(os.path.join(ROOT, rel))).astype(float)/255
def bleed(rgba, it=40):
    """Farbe unter durchsichtige Pixel fortsetzen."""
    a = rgba[..., 3] > .35
    if a.all() or not a.any(): return rgba
    i = ndi.distance_transform_edt(~a, return_distances=False, return_indices=True)
    c = rgba[..., :3][i[0], i[1]]; c = np.where(a[..., None], rgba[..., :3], np.stack([ndi.gaussian_filter(c[..., k], 2) for k in range(3)], -1))
    return np.dstack([c, rgba[..., 3]])

# ---------------------------------------------------------------- Netz
class Mesh:
    def __init__(s): s.parts = []
    def add(s, P, F, UV=None, C=None, mat=0, N=None, crease=40):
        P = np.asarray(P, float).reshape(-1, 3); F = np.asarray(F, int).reshape(-1, 3)
        UV = np.zeros((len(P), 2)) if UV is None else np.asarray(UV, float).reshape(-1, 2)
        if C is None: C = np.ones((len(P), 3))
        C = np.asarray(C, float); C = np.broadcast_to(C, (len(P), C.shape[-1])).copy()
        if C.shape[1] == 4: C = C[:, :3]
        s.parts.append(dict(P=P, F=F, UV=UV, C=C, mat=mat, N=None if N is None else np.asarray(N, float), crease=crease)); return s
    def join(s, o, R=None, t=(0, 0, 0), sc=1.):
        for p in o.parts:
            q = dict(p); P = p['P']*sc; q['P'] = (P@R.T if R is not None else P)+np.asarray(t, float); q['C'] = p['C'].copy()
            if p['N'] is not None: q['N'] = p['N']@R.T if R is not None else p['N']
            s.parts.append(q)
        return s
    def tint(s, c):
        for p in s.parts: p['C'] = p['C']*np.asarray(c, float)[:3]
        return s
    def tris(s): return sum(len(p['F']) for p in s.parts)
    def bounds(s): P = np.concatenate([p['P'] for p in s.parts]); return P.min(0), P.max(0)
    def map(s, fn):
        for p in s.parts: p['P'] = fn(p['P'])
        return s
    def ao(s, y0, y1, lo=.6):
        """Einfache Verdunklung nach unten ueber Vertexfarbe."""
        for p in s.parts: p['C'] = p['C']*lerp(lo, 1, ss(y0, y1, p['P'][:, 1]))[:, None]
        return s

    # -- Grundformen
    def grid(s, P, UV, closed_u=False, flip=False, **k):
        P = np.asarray(P, float); h, w = P.shape[:2]; i = np.arange(h*w).reshape(h, w)
        a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()
        F = np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)])
        if flip: F = F[:, ::-1]
        p = P.reshape(-1, 3); A = np.linalg.norm(np.cross(p[F[:, 1]]-p[F[:, 0]], p[F[:, 2]]-p[F[:, 0]]), axis=1)
        return s.add(p, F[A > 1e-10], np.asarray(UV).reshape(-1, 2), **k)
    def quad(s, a, b, c, d, r=(0, 0, 1, 1), **k):
        """a unten links, b unten rechts, c oben rechts, d oben links; r = u0,v0,u1,v1 (v oben klein)"""
        return s.add([a, b, c, d], [[0, 1, 2], [0, 2, 3]], [[r[0], r[3]], [r[2], r[3]], [r[2], r[1]], [r[0], r[1]]], **k)
    def box(s, c, sz, r, m=1., bevel=0., R=None, skip='', off=None, uvrot=False, **k):
        """c Mitte, sz Groesse, r Atlasfeld, m Meter je Feldkante. skip: Seiten aus 'xXyYzZ' (klein = minus)."""
        c, h = np.asarray(c, float), np.asarray(sz, float)/2; b = min(bevel, h.min()*.95)
        faces = {'X': (0, 1, 2, 1), 'x': (0, 1, 2, -1), 'Y': (1, 0, 2, 1), 'y': (1, 0, 2, -1), 'Z': (2, 0, 1, 1), 'z': (2, 0, 1, -1)}
        ru, rv = r[2]-r[0], r[3]-r[1]; P, F, U = [], [], []; corner = {}
        rng = np.random.default_rng(int(abs(c@[131, 977, 353])*1000+h.sum()*7919) % 2**31)
        for key, (ax, ua, va, sg) in faces.items():
            if key in skip: continue
            uu, vv = (ua, va)
            if ax == 0: uu, vv = 2, 1
            fu, fv = min(2*h[uu]/m, 1), min(2*h[vv]/m, 1); o = rng.random(2)*(1-fu, 1-fv) if off is None else np.array(off)*(1-fu, 1-fv)
            n0 = len(P)
            for a, e in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = np.zeros(3); p[ax] = sg*h[ax]; p[uu] = a*(h[uu]-b); p[vv] = e*(h[vv]-b); P.append(p)
                tu, tv = o[0]+fu*(a+1)/2, o[1]+fv*(1-(e+1)/2)
                if uvrot: tu, tv = o[1]+fv*(1-(e+1)/2), o[0]+fu*(a+1)/2
                U.append((r[0]+ru*np.clip(tu, 0, 1), r[1]+rv*np.clip(tv, 0, 1)))
                q = np.zeros(3); q[ax] = sg; q[uu] = a; q[vv] = e; corner[(key, tuple(q))] = len(P)-1
            F += [[n0, n0+1, n0+2], [n0, n0+2, n0+3]]
        if b > 0:
            ks = [k_ for k_ in faces if k_ not in skip]
            for i, f1 in enumerate(ks):
                for f2 in ks[i+1:]:
                    a1, a2 = faces[f1][0], faces[f2][0]
                    if a1 == a2: continue
                    a3 = 3-a1-a2; q = np.zeros(3); q[a1] = faces[f1][3]; q[a2] = faces[f2][3]; q1 = q.copy(); q2 = q.copy(); q1[a3] = -1; q2[a3] = 1
                    A, B, C_, D = corner[(f1, tuple(q1))], corner[(f1, tuple(q2))], corner[(f2, tuple(q2))], corner[(f2, tuple(q1))]
                    F += [[A, B, C_], [A, C_, D]]
            for q in np.array(np.meshgrid([-1, 1], [-1, 1], [-1, 1])).T.reshape(-1, 3).astype(float):
                t = [corner.get(('xX'[int(q[0] > 0)], tuple(q))), corner.get(('yY'[int(q[1] > 0)], tuple(q))), corner.get(('zZ'[int(q[2] > 0)], tuple(q)))]
                if None not in t: F.append(t)
        P = np.array(P); F = np.array(F)
        N = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); fl = (N*P[F].mean(1)).sum(1) < 0; F[fl] = F[fl][:, ::-1]
        if R is not None: P = P@R.T
        k.setdefault('crease', 30)
        return s.add(P+c, F, U, **k)
    def tube(s, pts, rad, sides=8, r=(0, 0, 1, 1), vm=1., um=None, caps=(False, False), capr=None, flat=False, twist=0, scale2=None, **k):
        """Rohr entlang pts. v laeuft laengs, vm Meter je Feldhoehe (None = einmal ueber die Laenge)."""
        pts = np.asarray(pts, float); n = len(pts); rad = np.broadcast_to(np.asarray(rad, float), (n,)).copy()
        t = unit(np.gradient(pts, axis=0)) if n > 2 else np.repeat(unit(pts[1:]-pts[:1]), 2, 0)
        u = np.cross(t[0], (0, 0, 1)) if abs(t[0][2]) < .9 else np.cross(t[0], (0, 1, 0)); u = unit(u); fr = []
        for i in range(n):
            u = unit(u-t[i]*(u@t[i])); fr.append((u, np.cross(t[i], u)))
        a = np.linspace(0, 2*np.pi, sides+1)+(np.pi/sides if sides == 4 else 0); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
        P = np.zeros((n, sides+1, 3)); U = np.zeros((n, sides+1, 2))
        vv = L/(L[-1] or 1) if vm is None else L/vm
        if vm is not None and vv[-1] > 1 and not k.pop('tile', False): vv = vv/vv[-1]
        k.pop('tile', None)
        for i in range(n):
            ca, sa = np.cos(a+twist*i), np.sin(a+twist*i); s2 = 1 if scale2 is None else scale2
            P[i] = pts[i]+rad[i]*(ca[:, None]*fr[i][0]+s2*sa[:, None]*fr[i][1])
            U[i] = np.stack([r[0]+(r[2]-r[0])*np.linspace(0, 1, sides+1)*(1 if um is None else um), np.full(sides+1, r[3]-(r[3]-r[1])*vv[i])], 1)
        s.grid(P, U, crease=1 if flat else 60, **k); C = k.get('C')
        for end, on in ((0, caps[0]), (n-1, caps[1])):
            if on and rad[end] > 1e-6:
                cr = capr or r; m = (np.array([cr[0]+cr[2], cr[1]+cr[3]])/2); q = P[end][:-1]; ci = pts[end]
                uv = m+np.stack([np.cos(a[:-1]), np.sin(a[:-1])], 1)*[(cr[2]-cr[0])/2, (cr[3]-cr[1])/2]
                F = [[sides, (j+1) % sides, j] if end == 0 else [sides, j, (j+1) % sides] for j in range(sides)]
                s.add(np.r_[q, [ci]], F, np.r_[uv, [m]], **{**k, 'C': None if C is None or np.ndim(C) > 1 else C})
        return s
    def lathe(s, prof, sides=12, r=(0, 0, 1, 1), c=(0, 0, 0), um=1., vm=None, a0=0, a1=360, flat=False, **k):
        """Drehkoerper aus (Radius, Hoehe) von unten nach oben."""
        prof = np.asarray(prof, float); a = np.radians(np.linspace(a0, a1, sides+1)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]
        P = np.stack([prof[:, 0, None]*np.sin(a), np.repeat(prof[:, 1, None], sides+1, 1), prof[:, 0, None]*np.cos(a)], -1)+np.asarray(c, float)
        v = L/L[-1] if vm is None else np.minimum(L/vm, 1)
        U = np.stack([np.repeat((r[0]+(r[2]-r[0])*np.linspace(0, 1, sides+1)*um)[None], len(prof), 0), np.repeat((r[3]-(r[3]-r[1])*v)[:, None], sides+1, 1)], -1)
        k.setdefault('crease', 1 if flat else 40); return s.grid(P, U, **k)
    def prism(s, poly, z0, z1, r, m=1., side_r=None, caps='zZ', sides=True, holes=False, **k):
        """Vieleck in XY (gegen den Uhrzeigersinn), von z0 bis z1."""
        poly = np.asarray(poly, float); n = len(poly); lo = poly.min(0); ext = np.ptp(poly, axis=0).max(); mm = max(m, ext)
        uv = np.stack([r[0]+(poly[:, 0]-lo[0])/mm*(r[2]-r[0]), r[3]-(poly[:, 1]-lo[1])/mm*(r[3]-r[1])], 1); T = earclip(poly)
        k.setdefault('crease', 30)
        if 'Z' in caps: s.add(np.c_[poly, np.full(n, z1)], T, uv, **k)
        if 'z' in caps: s.add(np.c_[poly, np.full(n, z0)], T[:, ::-1], uv, **k)
        if sides:
            q = np.r_[poly, poly[:1]]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; sr = side_r or r; d = min((z1-z0)/m, 1)
            for i in range(n):
                f = min((L[i+1]-L[i])/m, 1)
                s.add([[*q[i], z0], [*q[i+1], z0], [*q[i+1], z1], [*q[i], z1]], [[0, 1, 2], [0, 2, 3]],
                      [[sr[0], sr[3]], [sr[0]+f*(sr[2]-sr[0]), sr[3]], [sr[0]+f*(sr[2]-sr[0]), sr[3]-d*(sr[3]-sr[1])], [sr[0], sr[3]-d*(sr[3]-sr[1])]], **k)
        return s

def earclip(p):
    idx = list(range(len(p))); T = []; cr = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    g = 0
    while len(idx) > 3 and g < 9999:
        g += 1; best = None
        for i in range(len(idx)):
            a, b, c = idx[i-1], idx[i], idx[(i+1) % len(idx)]; ar = cr(p[a], p[b], p[c])
            if ar <= 1e-12: continue
            if any(cr(p[a], p[b], p[j]) >= 0 and cr(p[b], p[c], p[j]) >= 0 and cr(p[c], p[a], p[j]) >= 0 for j in idx if j not in (a, b, c)): continue
            best = i; T.append([a, b, c]); break
        if best is None:
            i = 0; best = min(range(len(idx)), key=lambda i: abs(cr(p[idx[i-1]], p[idx[i]], p[idx[(i+1) % len(idx)]])))
        idx.pop(best)
    T.append(idx); return np.array(T)

def corner_normals(P, F, crease):
    fn = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); un = unit(fn); co = F.ravel(); fi = np.repeat(np.arange(len(F)), 3)
    _, g = np.unique(np.round(P[co]*20000).astype(np.int64), axis=0, return_inverse=True); g = g.ravel()
    o = np.argsort(g, kind='stable'); st = np.r_[0, np.flatnonzero(np.diff(g[o]))+1, len(o)]; N = np.zeros((len(co), 3)); ct = np.cos(np.radians(crease))
    for a, b in zip(st[:-1], st[1:]):
        c = o[a:b]; f = fi[c]; D = un[f]@un[f].T >= ct-1e-6; N[c] = D@fn[f]
    return np.where(np.linalg.norm(N, axis=1, keepdims=True) > 1e-14, unit(N), np.repeat(un, 3, 0))

def flatten(mesh):
    """Je Material verschweisste Arrays P,N,UV,C,F."""
    out = {}
    for m in sorted({p['mat'] for p in mesh.parts}):
        A = []
        for p in mesh.parts:
            if p['mat'] != m or not len(p['F']): continue
            f = p['F'].ravel(); n = p['N'][f] if p['N'] is not None else corner_normals(p['P'], p['F'], p['crease'])
            A.append(np.c_[p['P'][f], n, p['UV'][f], p['C'][f]])
        A = np.concatenate(A); K = np.round(A*[20000]*3+0) if False else np.round(A*np.r_[[20000]*3, [500]*3, [20000]*2, [255]*3]).astype(np.int64)
        _, i, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); o = np.argsort(np.argsort(i)); i = np.sort(i); B = A[i]
        out[m] = (B[:, :3], unit(B[:, 3:6]), B[:, 6:8], np.clip(B[:, 8:], 0, 1), o[inv].reshape(-1, 3))
    return out

def material(name, f=None, n=None, r=None, e=None, rough=1., metal=0., alpha=None, double=False, color=None, ecolor=(0, 0, 0), nscale=None):
    """f/n/r/e: Texturpfade relativ zum Repository."""
    return dict(name=name, f=f, n=n, r=r, e=e, rough=rough, metal=metal, alpha=alpha, double=double, color=color, ecolor=ecolor, nscale=nscale)

def write_glb(rel, mesh, mats, name=None, nodes=None):
    """mesh: Mesh oder dict Name -> (Mesh, Verschiebung)."""
    groups = mesh if isinstance(mesh, dict) else {name or os.path.basename(rel)[:-4]: (mesh, (0, 0, 0))}
    imgs, texs, gm = [], [], []; base = os.path.dirname(rel)
    def tex(p):
        q = os.path.relpath(os.path.join(ROOT, p), os.path.normpath(os.path.join(ROOT, base))).replace(os.sep, '/')
        if q not in imgs: imgs.append(q); texs.append({'sampler': 0, 'source': len(imgs)-1})
        return {'index': imgs.index(q)}
    used = sorted({p['mat'] for g, _ in groups.values() for p in g.parts}); mi = {m: i for i, m in enumerate(used)}
    for m in used:
        d = mats[m]; pb = {'metallicFactor': d['metal'], 'roughnessFactor': d['rough']}; g = {'name': d['name'], 'pbrMetallicRoughness': pb, 'doubleSided': d['double']}
        if d['f']: pb['baseColorTexture'] = tex(d['f'])
        if d['color'] is not None: pb['baseColorFactor'] = [*map(float, d['color']), 1.][:4]
        if d['r']: pb['metallicRoughnessTexture'] = tex(d['r'])
        if d['n']:
            g['normalTexture'] = tex(d['n'])
            if d['nscale']: g['normalTexture']['scale'] = d['nscale']
        if d['e']: g['emissiveTexture'] = tex(d['e'])
        if d['e'] or any(d['ecolor']): g['emissiveFactor'] = list(map(float, d['ecolor']))
        if d['alpha'] == 'BLEND': g['alphaMode'] = 'BLEND'
        elif d['alpha']: g['alphaMode'] = 'MASK'; g['alphaCutoff'] = d['alpha']
        gm.append(g)
    buf = bytearray(); views, acc, meshes, nds = [], [], [], []; tri = 0
    def put(a, tgt, ct, ty, mm=False):
        while len(buf) % 4: buf.append(0)
        views.append({'buffer': 0, 'byteOffset': len(buf), 'byteLength': a.nbytes, 'target': tgt}); buf.extend(a.tobytes())
        d = {'bufferView': len(views)-1, 'componentType': ct, 'count': len(a) if ty != 'SCALAR' else a.size, 'type': ty}
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        acc.append(d); return len(acc)-1
    for nm, (g, t) in groups.items():
        prims = []
        for m, (P, N, U, C, F) in flatten(g).items():
            at = {'POSITION': put(P.astype('<f4'), 34962, 5126, 'VEC3', True), 'NORMAL': put(N.astype('<f4'), 34962, 5126, 'VEC3')}
            if mats[m]['f']: at['TEXCOORD_0'] = put(U.astype('<f4'), 34962, 5126, 'VEC2')
            if C.min() < .998:
                c4 = np.c_[C, np.ones(len(C))]; at['COLOR_0'] = put(np.round(c4*65535).astype('<u2'), 34962, 5123, 'VEC4'); acc[-1]['normalized'] = True
            I = F.astype('<u2' if len(P) < 65535 else '<u4').ravel(); prims.append({'attributes': at, 'indices': put(I, 34963, 5123 if len(P) < 65535 else 5125, 'SCALAR'), 'material': mi[m]}); tri += len(F)
        meshes.append({'name': nm, 'primitives': prims}); d = {'name': nm, 'mesh': len(meshes)-1}
        if any(t): d['translation'] = list(map(float, t))
        nds.append(d)
    js = {'asset': {'version': '2.0', 'generator': 'Inselrunde werkzeug'}, 'scene': 0, 'scenes': [{'nodes': list(range(len(nds)))}], 'nodes': nds, 'meshes': meshes, 'materials': gm,
          'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    if imgs: js.update(images=[{'uri': i} for i in imgs], textures=texs, samplers=[{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497}])
    j = json.dumps(js, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); buf += b'\0'*(-len(buf) % 4)
    with open(path(rel), 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(buf))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(buf), 0x004E4942)+bytes(buf))
    return tri

# ---------------------------------------------------------------- Ausgabe je Asset
def slug(aid): return aid.lower()
def emit(aid, name, ver, build, mats, budget, levels=None):
    """build(d) -> Mesh je Stufe; prueft das Budget."""
    tr = []
    for d in range(len(budget)):
        g = build(d); rel = f"{folder(aid)}/{slug(aid)}_{name}_v{ver}_lod{d}.glb"; t = write_glb(rel, g, mats); tr.append(t)
        if t > budget[d]: print(f'  !! {aid} {name} lod{d}: {t} > {budget[d]}')
    print(f'{aid} {name}: {tr} / {list(budget)}'); return tr

# ---------------------------------------------------------------- Organisches
def decimate(P, F, target):
    """Reduktion mit dem Blender-Modifikator (Kantenkollaps); haelt das Budget sicher ein."""
    if len(F) <= target: return P, F
    import bpy, blend
    if len(bpy.data.objects) > 50 or 'dec' not in bpy.data.scenes: bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.name = 'dec'
    o = blend.add_mesh(P, F); m = o.modifiers.new('d', 'DECIMATE'); r = target/len(F)
    for _ in range(12):
        m.ratio = r; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); n = len(e.loop_triangles)
        if n <= target: break
        r *= min(.99, target/n*.995)
    p = np.empty(len(e.vertices)*3, np.float32); e.vertices.foreach_get('co', p); f = np.empty(n*3, np.int32); e.loop_triangles.foreach_get('vertices', f); bpy.data.objects.remove(o)
    return p.reshape(-1, 3).astype(float), f.reshape(-1, 3).astype(int)
def icosphere(n):
    t = (1+5**.5)/2; P = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    F = np.array([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    P = unit(np.array(P, float))
    for _ in range(n):
        E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); e, inv = np.unique(E, axis=0, return_inverse=True); inv = inv.ravel()+len(P)
        P = np.r_[P, unit(P[e[:, 0]]+P[e[:, 1]])]; k = len(F); a, b, c = inv[:k], inv[k:2*k], inv[2*k:]
        F = np.concatenate([np.stack(x, 1) for x in ((F[:, 0], a, c), (F[:, 1], b, a), (F[:, 2], c, b), (a, b, c))])
    return P, F
def boxuv(P, F, m, r=(0, 0, 1, 1)):
    """Wuerfelprojektion, trennt Punkte je Seite. Rueckgabe P,F,UV"""
    fn = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); un = unit(fn); ax = np.abs(un*[1, 1.0, 1.02]).argmax(1)
    f = F.ravel(); q = P[f]; a = np.repeat(ax, 3); U = np.where((a == 0)[:, None], q[:, [2, 1]], np.where((a == 1)[:, None], q[:, [0, 2]], q[:, [0, 1]]))
    U = U/m*[1, -1]; U = np.array([r[0], r[1]])+U*[r[2]-r[0], r[3]-r[1]]
    return q, np.arange(len(f)).reshape(-1, 3), U
def anchors_json(rel, A, extra=None):
    json.dump({'units': 'meters', 'up': '+Y', 'front': '+Z', 'anchors': [{'position': [round(float(x), 4) for x in p], 'direction': [round(float(x), 4) for x in unit(d)], 'size': round(float(s), 3)} for p, d, s in A], **(extra or {})}, open(path(rel), 'w'), indent=1)

def parallel(script, keys, n=4):
    """Je Auftrag ein eigener Prozess: bpy vertraegt fork nach dem Laden nicht (EXR haengt)."""
    import subprocess; from concurrent.futures import ThreadPoolExecutor
    def f(k):
        r = subprocess.run([sys.executable, script, '-1', k], capture_output=True, text=True); t = [l for l in (r.stdout+r.stderr).splitlines() if l.strip() and 'Saved' not in l and 'render' not in l and 'Warning' not in l and not l.startswith('  ')]; print(k, r.returncode, *t[-4:], flush=True)
    with ThreadPoolExecutor(n) as p: list(p.map(f, keys))
