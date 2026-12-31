import logging; logging.disable(logging.INFO)
"""Blender (bpy) als Zeichner: Vorschauen, Karten von vorn/oben, Backen."""
import bpy, numpy as np, os, math
from kit import *
THREADS = 0
PRUEF = True  # Rueckseiten magenta; fuer endgueltige Vorschauen aus
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.view_settings.view_transform = 'Standard'
    s.cycles.use_denoising = False; s.render.threads_mode = 'FIXED' if THREADS else 'AUTO'; s.render.threads = THREADS or 4; s.render.image_settings.file_format = 'PNG'; return s
def z_up(P): return np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)
def add_mesh(P, F, C=None, mat=None, smooth=False, name='m'):
    me = bpy.data.meshes.new(name); P = np.asarray(P, np.float32); F = np.asarray(F, np.int32)
    me.vertices.add(len(P)); me.vertices.foreach_set('co', P.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F))
    me.polygons.foreach_set('loop_start', np.arange(0, F.size, 3, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(F), 3, np.int32)); me.update(calc_edges=True)
    if smooth: me.polygons.foreach_set('use_smooth', np.ones(len(F), bool))
    if C is not None:
        a = me.color_attributes.new('C', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.asarray(C)[:, :3], np.ones(len(P))].astype(np.float32).ravel())
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def s2l(c): c = np.asarray(c, float); return np.where(c <= .04045, c/12.92, ((np.maximum(c, 0)+.055)/1.055)**2.4)
def vcol_mat(mode='diffuse'):
    m = bpy.data.materials.new(mode); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial')
    if mode == 'diffuse':
        b = nt.nodes.new('ShaderNodeBsdfDiffuse'); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'C'; nt.links.new(a.outputs['Color'], b.inputs[0]); nt.links.new(b.outputs[0], out.inputs[0])
    else:  # Normale oder Hoehe als Farbe
        e = nt.nodes.new('ShaderNodeEmission'); g = nt.nodes.new('ShaderNodeNewGeometry')
        if mode == 'height':
            x = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'], x.inputs[0]); nt.links.new(x.outputs['Z'], e.inputs[0])
        else:
            v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = (.5, .5, .5); v.inputs[2].default_value = (.5, .5, .5); nt.links.new(g.outputs['Normal'], v.inputs[0]); nt.links.new(v.outputs[0], e.inputs[0])
        nt.links.new(e.outputs[0], out.inputs[0])
    return m
def read_img(p):
    im = bpy.data.images.load(p); im.colorspace_settings.name = 'Non-Color'; a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], -1)[::-1]; bpy.data.images.remove(im); return a
def ortho(P, F, C, x0, x1, y0, y1, w, h, view='front', spp=48, passes=('color', 'normal'), sun=.9, sky=1., smooth=False, light=(-.35, .75, .55)):
    """P in Y-oben. front: Blick entlang -Z auf XY; top: Blick nach unten, Bild-oben = -Z. Rueckgabe dict."""
    s = reset(); Q = np.asarray(P, float) if view == 'front' else np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)
    o = add_mesh(Q, F, s2l(C), vcol_mat('diffuse'), smooth)
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(x1-x0, y1-y0); cam.clip_end = 1e4; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); s.camera = co
    co.location = ((x0+x1)/2, (y0+y1)/2, Q[:, 2].max()+5); s.render.resolution_x = w; s.render.resolution_y = h; s.render.film_transparent = True; s.cycles.transparent_max_bounces = 48; s.cycles.samples = spp; s.cycles.pixel_filter_type = 'BLACKMAN_HARRIS'; s.cycles.max_bounces = 4
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (sky, sky, sky, 1)
    if sun:
        l = bpy.data.lights.new('s', 'SUN'); l.energy = sun; l.angle = 1.2; lo = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(lo)
        from mathutils import Vector; lo.rotation_euler = Vector(light).to_track_quat('Z', 'Y').to_euler()
    s.render.image_settings.color_mode = 'RGBA'; out = {}
    if 'color' in passes:
        s.render.filepath = f'/tmp/w/o{os.getpid()}.png'; s.render.image_settings.color_depth = '8'; bpy.ops.render.render(write_still=True); out['color'] = read_img(s.render.filepath).astype(float)
    s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '32'
    for ps in ('normal', 'height'):
        if ps in passes:
            o.data.materials.clear(); o.data.materials.append(vcol_mat(ps)); s.cycles.transparent_max_bounces = 48; s.cycles.samples = 8; s.render.filepath = f'/tmp/w/o{os.getpid()}.exr'; bpy.ops.render.render(write_still=True); a = read_img(s.render.filepath).astype(float)
            if ps == 'normal':
                al = np.maximum(a[..., 3:4], 1e-4); n = a[..., :3]/al*2-1; n[..., 2] = np.abs(n[..., 2])+.15; n = unit(n)*.5+.5; out['normal'] = np.where(a[..., 3:4] > .02, n, [.5, .5, 1])
            else: out['height'] = a[..., 0]/np.maximum(a[..., 3], 1e-4)
    return out
def billboard(files, px, W, y0, yaw=0, spp=48):
    """Belaubten Baum frontal und neutral beleuchtet zeichnen; W Meter Feldbreite, y0 Meter unter dem Stammfuss."""
    from mathutils import Vector
    s = reset()
    for f in files: bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, f))
    e = bpy.data.objects.new('dreh', None); bpy.context.collection.objects.link(e)
    for o in bpy.data.objects:
        if o.parent is None and o is not e: o.parent = e
    e.rotation_euler = (0, 0, math.radians(yaw))
    def cull(em_n):
        for mt in bpy.data.materials:
            nt = mt.node_tree
            if not nt or mt.users == 0: continue
            ou = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]; bs = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; msk = bs.inputs['Alpha'].is_linked; sr = bs.outputs[0]
            if em_n:
                e = nt.nodes.new('ShaderNodeEmission'); g = nt.nodes.new('ShaderNodeNewGeometry'); v = nt.nodes.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = (.5, .5, .5); v.inputs[2].default_value = (.5, .5, .5); nn = bs.inputs['Normal']; nt.links.new(nn.links[0].from_socket if nn.is_linked and not msk else g.outputs['Normal'], v.inputs[0]); nt.links.new(v.outputs[0], e.inputs[0]); sr = e.outputs[0]
                if msk: t = nt.nodes.new('ShaderNodeBsdfTransparent'); x = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(bs.inputs['Alpha'].links[0].from_socket, x.inputs[0]); nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(sr, x.inputs[2]); sr = x.outputs[0]
            else: bs.inputs['Specular IOR Level'].default_value = 0
            if msk: t = nt.nodes.new('ShaderNodeBsdfTransparent'); g = nt.nodes.new('ShaderNodeNewGeometry'); x = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(g.outputs['Backfacing'], x.inputs[0]); nt.links.new(sr, x.inputs[1]); nt.links.new(t.outputs[0], x.inputs[2]); sr = x.outputs[0]
            nt.links.new(sr, ou.inputs[0])
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = W; cam.clip_end = 200; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); s.camera = co; co.location = (0, -60, W/2-y0); co.rotation_euler = (math.pi/2, 0, 0)
    s.render.resolution_x = s.render.resolution_y = px; s.render.film_transparent = True; s.cycles.transparent_max_bounces = 64; s.cycles.max_bounces = 4; s.cycles.samples = spp; s.cycles.use_denoising = False
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (1.15, 1.15, 1.15, 1)
    l = bpy.data.lights.new('s', 'SUN'); l.energy = .9; l.angle = 1.; lo = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(lo); lo.rotation_euler = Vector((-.2, -.7, .8)).to_track_quat('Z', 'Y').to_euler(); s.render.image_settings.color_mode = 'RGBA'; out = {}
    cull(False); s.render.filepath = f'/tmp/w/o{os.getpid()}.png'; bpy.ops.render.render(write_still=True); out['color'] = read_img(s.render.filepath).astype(float)
    cull(True); s.cycles.samples = 12; s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '32'; s.render.filepath = f'/tmp/w/o{os.getpid()}.exr'; bpy.ops.render.render(write_still=True); a = read_img(s.render.filepath).astype(float); al = np.maximum(a[..., 3:4], 1e-4); n = (a[..., :3]/al*2-1)[..., [0, 2, 1]]*[1, 1, -1]; n[..., 2] = np.abs(n[..., 2])+.25; out['normal'] = np.where(a[..., 3:4] > .02, unit(n)*.5+.5, [.5, .5, 1]); return out
_fig = None
def figure():
    """1,8 m grosse Vergleichsfigur."""
    m = Mesh(); r = (0, 0, 1, 1)
    m.lathe([(0, 1.56), (.07, 1.58), (.1, 1.68), (.08, 1.77), (0, 1.8)], 10, r); m.tube([(0, .95, 0), (0, 1.15, 0), (0, 1.42, 0), (0, 1.52, 0), (0, 1.6, 0)], [.16, .15, .2, .08, .05], 10, r, scale2=.6)
    for s in (-1, 1): m.tube([(s*.09, 0, 0), (s*.09, .5, 0), (s*.08, .98, 0)], [.05, .07, .09], 8, r, caps=(True, False)); m.tube([(s*.2, 1.44, 0), (s*.25, 1.1, 0), (s*.26, .8, .04)], [.06, .045, .035], 8, r, caps=(True, True))
    return m
def _entdoppelt(f):
    """Blender verwirft beim Import Flaechen mit gleichen Eckpunkten (Vorder- und Rueckseite der Blattkarten). Kopie mit eigenen Punkten schreiben."""
    import struct, json as J
    p = os.path.join(ROOT, f); b = open(p, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = J.loads(b[20:20+n]); B = bytearray(b[28+n:]); ch = False; CT = {5123: '<u2', 5125: '<u4', 5126: '<f4', 5121: 'u1'}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
    def get(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); c = NC[a['type']]; return np.frombuffer(bytes(B), CT[a['componentType']], a['count']*c, o).reshape(-1, c), a
    def put(x, a):
        while len(B) % 4: B.append(0)
        j['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': x.nbytes}); B.extend(x.tobytes()); a = dict(a, bufferView=len(j['bufferViews'])-1, count=len(x)); a.pop('byteOffset', None); j['accessors'].append(a); return len(j['accessors'])-1
    for m in j['meshes']:
        for pr in m['primitives']:
            I, ia = get(pr['indices']); F = I.reshape(-1, 3).astype(int); _, u = np.unique(np.sort(F, 1), axis=0, return_index=True); d = np.setdiff1d(np.arange(len(F)), u)
            if not len(d): continue
            ch = True; F = F.copy(); at = {k: get(v) for k, v in pr['attributes'].items()}; nv = len(at['POSITION'][0]); idx = F[d].ravel(); F[d] = nv+np.arange(len(idx)).reshape(-1, 3)
            pp = at['POSITION'][0][idx].reshape(-1, 3, 3); nn = np.cross(pp[:, 1]-pp[:, 0], pp[:, 2]-pp[:, 0]); nn = nn/np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12); at['POSITION'] = (np.concatenate([at['POSITION'][0], (pp+nn[:, None]*.001).reshape(-1, 3).astype('<f4')]), at['POSITION'][1]); at = {k: (x if k == 'POSITION' else np.concatenate([x, x[idx]]), a) for k, (x, a) in at.items()}
            pr['attributes'] = {k: put(x, a) for k, (x, a) in at.items()}; pr['indices'] = put(F.astype('<u4').reshape(-1, 1), dict(ia, componentType=5125))
    if not ch: return p, None
    j['buffers'][0]['byteLength'] = len(B); B += b'\0'*(-len(B) % 4); js = J.dumps(j).encode(); js += b' '*(-len(js) % 4); t = p[:-4]+f'.tmp{os.getpid()}.glb'
    open(t, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(js)+len(B))+struct.pack('<II', len(js), 0x4E4F534A)+js+struct.pack('<II', len(B), 0x004E4942)+bytes(B)); return t, t
def preview(rel, files, cols=None, w=1160, h=580, gap=.25, az=28, el=14, person=True, spp=40, leaves=None, bg=(.45, .45, .45), ground=True, offs=None, hdr=None):
    """GLBs per glTF-Import nebeneinander zeichnen. Prueft damit zugleich die Dateien."""
    from mathutils import Vector
    s = reset(); x = 0; row = []; allo = []; H = 0; D = 0
    for f in files:
        before = set(bpy.data.objects); q, t = _entdoppelt(f); bpy.ops.import_scene.gltf(filepath=q); t and os.remove(t); new = [o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
        for o in new:
            for ms in o.material_slots:
                mt = ms.material
                if mt and mt.use_backface_culling and not mt.get('chk') and (PRUEF or any(x.type == 'BSDF_PRINCIPLED' and x.inputs['Alpha'].is_linked for x in mt.node_tree.nodes)):  # falsch gedrehte Flaechen magenta zeigen
                    mt['chk'] = 1; nt = mt.node_tree; ou = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]; sr = ou.inputs[0].links[0].from_socket
                    mx = nt.nodes.new('ShaderNodeMixShader'); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, 0, 1, 1); ge = nt.nodes.new('ShaderNodeNewGeometry'); lp = nt.nodes.new('ShaderNodeLightPath'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; bs = next((x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'), None); msk = bs is not None and bs.inputs['Alpha'].is_linked
                    if msk: em = nt.nodes.new('ShaderNodeBsdfTransparent')  # Blattkarten mit zwei Seiten
                    nt.links.new(ge.outputs['Backfacing'], mu.inputs[0]); (nt.links.new(lp.outputs['Is Camera Ray'], mu.inputs[1]) if not msk else setattr(mu.inputs[1], 'default_value', 1.)); nt.links.new(mu.outputs[0], mx.inputs[0]); nt.links.new(sr, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], ou.inputs[0])
        c = np.array([o.matrix_world@Vector(b) for o in new if o.type == 'MESH' for b in o.bound_box]); lo, hi = c.min(0), c.max(0); row.append((new, lo, hi)); H = max(H, hi[2]); D = max(D, hi[1]-lo[1])
    W = max(r[2][0]-r[1][0] for r in row); g = gap*max(W, .15); zmin = min(r[1][2] for r in row)
    for new, lo, hi in row:
        for o in new:
            if o.parent is None: o.location.x += x-lo[0]
        x += hi[0]-lo[0]+g
    x -= g
    if person:
        m = figure(); p = m.parts; P = np.concatenate([q['P'] for q in p]); o = np.cumsum([0]+[len(q['P']) for q in p]); F = np.concatenate([q['F']+k for q, k in zip(p, o)]); pm = bpy.data.materials.new('p'); pm.use_nodes = True; pm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.045, .065, .09, 1); ob = add_mesh(z_up(P), F, None, pm, True); ob.location.x = x+max(.35, g*.6)+.2; x += max(.35, g*.6)+.5; H = max(H, 1.8)
    if ground:
        gm = bpy.data.materials.new('g'); gm.use_nodes = True; gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*bg, 1); gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1
        q = 400; go = add_mesh([(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [(0, 1, 2), (0, 2, 3)], None, gm); go.location = (x/2, 0, min(0, zmin)-.002)
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.72, .8, .92, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .75
    l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.2; l.color = (1, .94, .84); l.angle = .05; lo_ = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(lo_); lo_.rotation_euler = Vector((-.55, -.75, 1.0)).to_track_quat('Z', 'Y').to_euler()
    cam = bpy.data.cameras.new('c'); cam.lens = 70; cam.clip_end = 5000; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); s.camera = co
    A, E = math.radians(az), math.radians(el); d = Vector((math.sin(A)*math.cos(E), -math.cos(A)*math.cos(E), math.sin(E))); co.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); bpy.context.view_layer.update()
    s.render.resolution_x, s.render.resolution_y = w, h
    pts = []
    for o in bpy.data.objects:
        if o.type == 'MESH' and not (ground and o == go): pts += [c for b in o.bound_box for c in (o.matrix_world@Vector(b))[:]]
    dg = bpy.context.evaluated_depsgraph_get(); loc, _ = co.camera_fit_coords(dg, pts); co.location = Vector(loc)+d*(Vector(loc)-Vector((x/2, 0, H/2))).length*.06
    s.cycles.transparent_max_bounces = 48; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.use_adaptive_sampling = True; s.cycles.max_bounces = 3; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 88; s.render.filepath = path(rel); bpy.ops.render.render(write_still=True)
