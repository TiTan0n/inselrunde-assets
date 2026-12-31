"""ST-001 Panorama und ST-005 Felstuerme aus gerechnetem Gelaende."""
from laub import *
import blend, sys
def perlin(X, Y, seed, p=None):
    """Gradientenrauschen -1..1, periodisch in X (p Zellen)."""
    xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); u, v = X-xi, Y-yi; f = lambda t: t*t*t*(t*(t*6-15)+10)
    def g(i, j): a = hashn(seed, np.mod(i, p) if p else i, j)*2*np.pi; return np.cos(a), np.sin(a)
    def d(i, j): gx, gy = g(xi+i, yi+j); return gx*(u-i)+gy*(v-j)
    U, V_ = f(u), f(v); return ((d(0, 0)*(1-U)+d(1, 0)*U)*(1-V_)+(d(0, 1)*(1-U)+d(1, 1)*U)*V_)*1.5
def ridged(x, y, seed, f, octv=6, per=None, gain=.5, sharp=2.):
    """Gratrauschen (multifraktal) mit Gradientenrauschen, 0..1; per: Zellen je Periode in x."""
    r, a, t, w = 0, 1., 0, 1.
    for o in range(octv):
        n = 1-np.abs(perlin(x*f*2**o+.37*o, y*f*2**o+o*5.17, seed+o*13, per*2**o if per else None)); n = np.clip(n, 0, 1)**sharp*w; w = np.clip(n*2, 0, 1); r = r+a*n; t += a; a *= gain
    return r/t
def shade_layers(H, dx, layer, X, Y, seed, W=None):
    """Farbe des Gelaendes aus Hoehe, Neigung und Rauschen."""
    gy, gx = np.gradient(H, dx); sl = np.hypot(gx, gy); n0 = lambda f, s, X=X: noise3(np.stack([X*f, Y*f, 0*X+s], -1), seed+s)
    def n(f, s):
        if not W: return n0(f, s)
        w = ss(.8, 1, X/W); return (n0(f, s)*(1-w)+n0(f, s, X-W)*w)/np.sqrt(w*w+(1-w)**2)
    lay = np.sin(H*.05+2.5*n(.004, 3)+.9*n(.02, 4))*.45; f = n(.05, 5)*.5+n(.17, 6)*.5
    lap = ndi.gaussian_filter(H, 3)-H; ao = np.clip(1-lap/ (lap.std()*3+1e-6)*.35, .55, 1.25)
    rock = ramp(.5+.22*lay+.3*f, '6f6a66', '938c85', 'b0a89e', 'c9c1b6')*ao[..., None]; grass = ramp(.5+.4*n(.02, 7)+.2*f, '5c7038', '75864a', '8b9558'); wood = ramp(.5+.5*n(.12, 8)+.2*f, '1f3a28', '2c4a30', '3d5a36')*ao[..., None]; scree = ramp(.5+.4*f, '8f877c', 'aaa196')
    return sl, f, rock, grass, wood, scree, n
def panorama(k):
    """Orthografischer Streifen; Breite W periodisch."""
    name = ('near', 'mid', 'far')[k]; W, D, hm, per, seed = [(4800, 1500, 340, 8, 301), (7200, 2400, 900, 6, 317), (9600, 3400, 1700, 5, 333)][k]; DR = 'DRAFT' in os.environ; nx, ny = 1536//(2 if DR else 1), [420, 420, 440][k]//(2 if DR else 1); x = np.arange(nx+1)/nx*W; y = np.arange(ny)/ny*D; X, Y = np.meshgrid(x, y); dx = W/nx; f0 = per/W
    v = Y/D; env = np.sin(np.pi*np.clip(v*.95+.04, 0, 1))**.8; X0 = X % W
    warp = [perlin(X0*f0*2, Y*f0*2, seed+50+q, per*2)*[60, 90, 110][k] for q in (0, 1)]; Xw, Yw = X0+warp[0], Y+warp[1]; R = ridged(Xw, Yw, seed, f0*[1, 1, 1][k], [5, 7, 7][k], per, [.36, .44, .47][k], 1.6)
    big = .5+.5*perlin(X0*f0, 0*Y+.5, seed+90, per)+.28*perlin(X0*f0*2, Y*f0*2, seed+91, per*2); H = hm*env*(.05+1.15*R)*(.45+.80*big)*[1.1, 1.2, 1.25][k]
    for _ in range(3): H = np.maximum(H*.55+.45*ndi.gaussian_filter(H, 1.2, mode=('nearest', 'wrap')), H*.9)
    if k: H += hm*.016*(ridged(Xw, Yw, seed+70, f0*12, 3, per*12)-.4)*ss(.2, .5, H/hm)
    if k == 2: H = np.minimum(H, W/4*.93*np.tanh(H/(W/4*.93)*1.05)**.9)
    H[:, -1] = H[:, 0]; sl, f, rock, grass, wood, scree, n = shade_layers(H, dx, k, X, Y, seed, W)
    h = H/hm; h = h/np.percentile(h, 99.7); q50, q95 = np.percentile(sl[ny//6:], [50, 95]); sl = sl/q50*.72; q95 = q95/q50*.72
    if k == 0: C = lerp(grass, wood, ss(-.25, .1, n(.006, 9)+.3*n(.02, 10))[..., None]); C = lerp(C, rock, ss(q95*1.05, q95*1.4, sl)[..., None])
    elif k == 1: C = lerp(wood, grass, ss(.27, .40, h+.05*f+.1*n(.004, 9))[..., None]); C = lerp(C, scree, (ss(.45, .56, h+.05*f)*.7)[..., None]); C = lerp(C, rock, np.maximum(ss(.75, 1.05, sl)*ss(.17, .30, h+.05*f), ss(.56, .68, h+.04*f))[..., None]); s = ss(.66, .76, h+.08*f)*(1-ss(.8, 1.25, sl)); C = lerp(C, col('eef2f6')*np.ones(3), (s*.9)[..., None])
    else: C = lerp(grass*.9, scree, ss(.24, .36, h+.05*f)[..., None]); C = lerp(wood, C, ss(.14, .22, h+.04*f)[..., None]); C = lerp(C, rock, np.maximum(ss(.7, 1.0, sl)*ss(.17, .28, h+.05*f), ss(.36, .48, h+.04*f))[..., None]); s = ss(.40, .60, h+.10*f)*(1-ss(1.0, 1.7, sl+.25*f)); C = lerp(C, col('f1f5f9')*np.ones(3), (s*.97)[..., None])
    P = np.stack([X, H, -Y], -1); i = np.arange((nx+1)*ny).reshape(ny, nx+1); T = []; c = C.reshape(-1, 3); c = np.clip(c, 0, 1); e_ = (C[:, :1]+C[:, -1:])/2; q_ = np.arange(nx+1); w1 = ss(6, 0, q_)[None, :, None]; w2 = ss(nx-6, nx, q_)[None, :, None]; C2 = C*(1-w1-w2)+e_*(w1+w2)
    a, b, cc, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel(); F = np.r_[np.c_[a, b, cc], np.c_[a, cc, d]]; V_ = P.reshape(-1, 3); K = np.clip(C2.reshape(-1, 3), 0, 1)
    parts = [(V_+(s*W, 0, 0), F, K) for s in (-1, 0, 1)]
    if k == 0:  # Baumkulisse auf den nahen Ruecken
        rng = np.random.default_rng(9); m = 26000; xi = rng.integers(0, nx, m); yi = rng.integers(0, ny-1, m); keep = ss(-.3, .1, n(.006, 9)+.3*n(.02, 10))[yi, xi] > rng.random(m); xi, yi = xi[keep], yi[keep]; hh = rng.uniform(13, 26, len(xi)); cone = np.array([(np.cos(q)*.22, 0, np.sin(q)*.22) for q in np.linspace(0, 2*np.pi, 6)[:-1]]+[(0, 1, 0)]); fc = np.array([[j, 5, (j+1) % 5] for j in range(5)]); cl = np.tile(col('2a4a2e'), (6, 1))*np.r_[np.full(5, .75), 1.25][:, None]
        for s in (-1, 0, 1): parts.append(inst((cone, fc, cl), np.tile(np.eye(3), (len(xi), 1, 1)), np.c_[X[yi, xi]+s*W+rng.uniform(-4, 4, len(xi))*0, H[yi, xi]-1, -Y[yi, xi]], hh, hue(None, np.random.default_rng(4), len(xi), .2, .08)))
    T = cat(parts); hw = W/4; o = blend.ortho(*T, 0, W, 0, hw, 4096, 1024, 'front', 3 if DR else 12, ('color',), sun=1.1, sky=.72, light=(-.55, .75, .5), smooth=k > 0)['color']; ok = o[..., 3] > .5; low = 1023-ok[::-1].argmax(0); yy = np.arange(1024)[:, None]; src = np.minimum(yy, low[None]-3-(yy-low[None]).clip(0) % 60); o = np.where((yy > low[None]-3)[..., None], np.take_along_axis(o, np.repeat(src[..., None], 4, 2), 0), o); o[..., 3] = np.where(yy > low[None]-3, 1, o[..., 3]); o = bleed(o)
    d = np.abs(o[:, 0, :3]-o[:, -1, :3]).mean(); print('Naht', name, round(float(d), 4), 'Hoehe', round(float((o[..., 3] > .5).any(1).mean()), 2)); save(f'stelvio/ST-001/st-001_{name}_v2_f.png', o)
def tower(j):
    """Hochaufgeloestes Gelaende -> wenige Dreiecke, Farbe und Normale nach UV gebacken."""
    name, W, D, HH, seed = [('needles', 110, 70, 125, 401), ('ridge', 240, 100, 120, 412), ('castle', 200, 120, 175, 425), ('tooth', 85, 70, 70, 438)][j]; n = 700 if j != 1 else 800; ny = int(n*D/W); x = np.linspace(-W/2, W/2, n+1); y = np.linspace(-D/2, D/2, ny+1); X, Y = np.meshgrid(x, y); rng = np.random.default_rng(seed); wx = X+7*noise3(np.stack([X/19, Y/19, 0*X], -1), seed)+2.5*noise3(np.stack([X/6, Y/6, 0*X], -1), seed+1); wy = Y+7*noise3(np.stack([X/19, Y/19, 0*X+5], -1), seed)+2.5*noise3(np.stack([X/6, Y/6, 0*X+5], -1), seed+1)
    er = np.hypot(X/(W/2), Y/(D/2))*(1+.10*noise3(np.stack([X/25, Y/25, 0*X+9], -1), seed+8)+.05*noise3(np.stack([X/8, Y/8, 0*X+9], -1), seed+9)); sock = np.clip(1.02-er, 0, 1); H = HH*.52*sock**1.25*(1+.10*noise3(np.stack([X/14, Y/14, 0*X+2], -1), seed+12))
    T = {'needles': [(-30, 0, 15, .72), (-9, 4, 13, 1.0), (10, -3, 14, .86), (31, 2, 12, .6), (0, -9, 26, .45)], 'ridge': [(-80, 3, 24, .62), (-48, -3, 26, .85), (-14, 4, 27, 1.0), (20, -2, 24, .82), (52, 3, 26, .72), (84, 0, 20, .5), (0, 0, 60, .4), (-50, 0, 40, .42), (45, 0, 40, .4)], 'castle': [(-52, 0, 30, .72), (-18, 5, 33, .97), (16, -4, 34, 1.0), (50, 3, 29, .78), (0, 0, 58, .5), (-74, 0, 16, .5), (72, -3, 17, .52)], 'tooth': [(-4, 0, 19, 1.0), (14, 4, 13, .7), (-19, -3, 11, .55)]}[name]
    for tx, ty, r, h in T:
        d = np.maximum(np.abs(wx-tx)*.92, np.abs(wy-ty))*.6+np.hypot(wx-tx, (wy-ty))*.45; f = ss(r*1.12, r*.80, d) if h > .56 else ss(r*1.35, r*.55, d)*.9; cap = HH*h*(1-.22*(d/r)**2+.05*noise3(np.stack([X/9, Y/9, 0*X+tx], -1), seed+3)); H = np.maximum(H, H+(cap-H)*f*(H < cap))
    v = HH/12; t = H/v+.35*noise3(np.stack([X/30, Y/30, 0*X], -1), seed+6); st = np.floor(t); tf = t-st; H = lerp(H, (st+ss(.45, .98, tf))*v-.35*v*noise3(np.stack([X/30, Y/30, 0*X], -1), seed+6)*0, .62*ss(.30, .42, H/HH)) # Baender
    H += (2.6*fbm3(np.stack([X/7, Y/7, H/11], -1), seed+7, 4))*ss(.02, .25, H/HH)-3.2*np.clip(1-np.abs(noise3(np.stack([wx/9, wy/9, 0*X+3], -1), seed+11))*5, 0, 1)*ss(.25, .45, H/HH); e = ss(1.02, .96, er); H = H*e-1.5*(1-e); dx = W/n
    P = np.stack([X, H, -Y], -1); i = np.arange((n+1)*(ny+1)).reshape(ny+1, n+1); a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel(); F = np.r_[np.c_[a, b, c], np.c_[a, c, d]]; F = F[(H.ravel()[F] > -1.45).any(1)]
    sl, f, rock, grass, wood, scree, nn = shade_layers(H, dx, 1, X, Y, seed); q = P.reshape(-1, 3); vert = fbm3(q*[.35, .05, .35], seed+20, 3).reshape(H.shape); band = np.sin(H*.55+2*noise3(q/22, seed+21).reshape(H.shape)); fine = fbm3(q/2.2, seed+22, 4).reshape(H.shape); rk = ramp(.50+.14*band+.35*vert+.45*fine, '6d675f', '918a80', 'b3aa9d', 'd2c9bb')
    cv = np.clip(cavity(H, 6, False)*.5+cavity(H, 2, False)*.5, -1, 1); rk *= (1+.25*cv)[..., None]; C = lerp(rk, ramp(.5+.6*fine, '948b7e', 'b5ab9c'), (ss(1.05, .7, sl))[..., None]); C = lerp(C, ramp(.5+.7*fine, '66753c', '7f8a4c', '979a5c'), (ss(.8, .5, sl)*ss(-.3, .1, fine+.28-.9*H/HH))[..., None]); C = np.clip(C, 0, 1).reshape(-1, 3)
    if 'backen' and True:
        import bpy
        b = (6000, 2000, 500); p0, f0 = decimate(q, F, b[0]); base = f'stelvio/ST-005/st-005_{name}_v1'
        # UV: Blender entfaltet LOD0; LOD1/2 werden aus LOD0 mit UV-Erhalt reduziert
        s = blend.reset(); hi = blend.add_mesh(blend.z_up(q), F, blend.s2l(C), blend.vcol_mat('diffuse'), False, 'hi'); lo = blend.add_mesh(blend.z_up(p0), f0, None, None, True, 'lo'); bpy.context.view_layer.objects.active = lo; hi.select_set(False); lo.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=np.radians(62), island_margin=.006, area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT')
        mt = bpy.data.materials.new('b'); mt.use_nodes = True; lo.data.materials.append(mt); hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active = lo; s.render.bake.use_selected_to_active = True; s.render.bake.cage_extrusion = 4.; s.render.bake.max_ray_distance = 9.; s.render.bake.margin = 12; s.cycles.samples = 4; out = {}
        for ps in ('F', 'N'):
            im = bpy.data.images.new(ps, 1024, 1024, float_buffer=ps == 'N'); im.colorspace_settings.name = 'sRGB' if ps == 'F' else 'Non-Color'; tn = mt.node_tree.nodes.new('ShaderNodeTexImage'); tn.image = im; mt.node_tree.nodes.active = tn
            if ps == 'F': bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'})
            else: bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT')
            a = np.empty(1024*1024*4, np.float32); im.pixels.foreach_get(a); a = a.reshape(1024, 1024, 4)[::-1, :, :3].astype(float); out[ps] = a
        save(base+'_f.png', out['F']); save(base+'_n.png', out['N']); mats = {0: material('st005_'+name, base+'_f.png', base+'_n.png', rough=.92)}; tr = []
        for d_ in range(3):
            if d_: mo = lo.modifiers.new('d', 'DECIMATE'); mo.ratio = b[d_]/len(f0)*.985
            e = lo.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); k = len(e.loop_triangles); pv = np.empty(len(e.vertices)*3, np.float32); e.vertices.foreach_get('co', pv); pv = pv.reshape(-1, 3); vi = np.empty(k*3, np.int32); e.loop_triangles.foreach_get('vertices', vi); li = np.empty(k*3, np.int32); e.loop_triangles.foreach_get('loops', li); uv = np.empty(len(e.loops)*2, np.float32); e.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)[li]; pp = pv[vi][:, [0, 2, 1]]*[1, 1, -1]
            if d_: lo.modifiers.remove(mo)
            m = Mesh().add(pp, np.arange(k*3).reshape(-1, 3), np.c_[uv[:, 0], 1-uv[:, 1]], crease=180); tr.append(write_glb(f'{base}_lod{d_}.glb', m, mats)); 
            if tr[-1] > b[d_]: print('  !! ST-005', name, d_, tr[-1])
        print('ST-005', name, tr)
if __name__ == '__main__':
    if sys.argv[1:2] == ['-1']: blend.THREADS = 1; k = sys.argv[2]; (panorama if k[0] == 'p' else tower)(int(k[1]))
    else: parallel(__file__, sys.argv[1:] or ['p0', 'p1', 'p2', 't0', 't1', 't2', 't3'], 2)
