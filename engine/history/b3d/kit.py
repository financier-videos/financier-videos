"""Procedural Blender (bpy 5.3) kit for the history channel: painted-clay look, Cycles CPU. Everything is code, no external assets."""
import bpy, math, random, numpy as np
from mathutils import Vector, Matrix, Euler, noise as mn
SSS = False; S = None; FOG = {}; RNG = random.Random(4)
def reset(w=720, h=1280, spp=24, fps=24):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; r = S.render
    r.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 1; c.transparent_max_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.use_light_tree = True
    r.resolution_x, r.resolution_y = w, h; r.fps = fps; r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; r.use_motion_blur = False
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'; S.view_settings.exposure = .35
    cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); S.collection.objects.link(cam); S.camera = cam; cd.lens = 26; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_end = 900; cd.clip_start = .05
    return S
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]
# ---------- fog value nodes shared by all materials: one node group, animated per shot
def foggroup():
    g = bpy.data.node_groups.get('Fog')
    if g: return g
    g = bpy.data.node_groups.new('Fog', 'ShaderNodeTree'); g.interface.new_socket('Shader', in_out='INPUT', socket_type='NodeSocketShader'); g.interface.new_socket('Shader', in_out='OUTPUT', socket_type='NodeSocketShader')
    N = g.nodes; L = g.links; i = N.new('NodeGroupInput'); o = N.new('NodeGroupOutput'); cam = N.new('ShaderNodeCameraData'); lp = N.new('ShaderNodeLightPath')
    k = N.new('ShaderNodeValue'); k.name = 'dens'; k.outputs[0].default_value = .01; st = N.new('ShaderNodeValue'); st.name = 'start'; st.outputs[0].default_value = 8
    col = N.new('ShaderNodeRGB'); col.name = 'col'; col.outputs[0].default_value = srgb('#F3C98B'); em = N.new('ShaderNodeEmission'); L.new(col.outputs[0], em.inputs[0]); em.name = 'em'
    def m(op, a, b=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for j, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[j].default_value = v
            else: L.new(v, n.inputs[j])
        return n.outputs[0]
    d = m('MAXIMUM', m('SUBTRACT', cam.outputs['View Distance'], st.outputs[0]), 0); f = m('SUBTRACT', 1, m('EXPONENT', m('MULTIPLY', m('MULTIPLY', d, k.outputs[0]), -1))); f = m('MULTIPLY', f, lp.outputs['Is Camera Ray'])
    mx = N.new('ShaderNodeMixShader'); L.new(f, mx.inputs[0]); L.new(i.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0]); return g
def fog(dens, start, col, e=1.0):
    n = foggroup().nodes; n['dens'].outputs[0].default_value = dens; n['start'].outputs[0].default_value = start; n['col'].outputs[0].default_value = col if len(col) == 4 else (*col, 1); n['em'].inputs[1].default_value = e
def mat(name, col, rough=.75, metal=0, var=.12, vscale=1.4, bump=.0, bscale=8, emit=None, sss=0, col2=None, attr=None, stretch=(1, 1, 1), coat=0):
    """painted material: base colour with soft noise variation + optional bump; attr = colour attribute instead of flat colour"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; out = N['Material Output']
    if emit:
        b.inputs['Emission Color'].default_value = srgb(col); b.inputs['Emission Strength'].default_value = emit; b.inputs['Base Color'].default_value = srgb(col)
    else:
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(tc.outputs['Object'], mp.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = vscale; nz.inputs['Detail'].default_value = 4; L.new(mp.outputs[0], nz.inputs['Vector'])
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; c = srgb(col); lo = [x * (1 - var * 1.6) for x in c[:3]] + [1]; hi = srgb(col2) if col2 else [min(1, x * (1 + var * 1.3)) for x in c[:3]] + [1]
        cr = N.new('ShaderNodeMapRange'); cr.inputs[1].default_value = .32; cr.inputs[2].default_value = .68; L.new(nz.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs[0], mx.inputs['Factor']); mx.inputs[6].default_value = lo; mx.inputs[7].default_value = hi; co = mx.outputs[2]
        if attr:
            a = N.new('ShaderNodeVertexColor'); a.layer_name = attr; mm = N.new('ShaderNodeMix'); mm.data_type = 'RGBA'; mm.blend_type = 'MULTIPLY'; mm.inputs['Factor'].default_value = 1; L.new(a.outputs[0], mm.inputs[6]); L.new(co, mm.inputs[7]); co = mm.outputs[2]
        L.new(co, b.inputs['Base Color'])
        if bump:
            n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = bscale; n2.inputs['Detail'].default_value = 5; L.new(mp.outputs[0], n2.inputs['Vector']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .1; L.new(n2.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sss and SSS: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.25, .12, .08); b.inputs['Subsurface Scale'].default_value = .3
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .15
    g = N.new('ShaderNodeGroup'); g.node_tree = foggroup(); L.new(b.outputs[0], g.inputs[0]); L.new(g.outputs[0], out.inputs[0]); return m
# ---------- mesh helpers
def link(ob, parent=None, coll=None):
    (coll or CUR[0] or S.collection).objects.link(ob)
    if parent: ob.parent = parent
    return ob
CUR = [None]
def coll(name):
    c = bpy.data.collections.new(name); S.collection.children.link(c); CUR[0] = c; return c
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc; return link(o, parent)
def mesh(name, V, F, m=None, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.update()
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return me
def obj(me, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), parent=None, name=None):
    o = bpy.data.objects.new(name or me.name, me); o.location = loc; o.rotation_euler = rot; o.scale = sc if hasattr(sc, '__len__') else (sc,) * 3; return link(o, parent)
class Geo:
    """collects many primitives in one mesh with material slots"""
    def __init__(s): s.V = []; s.F = []; s.M = []; s.mats = []; s.sm = []
    def slot(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, V, F, m, smooth=False):
        n = len(s.V); s.V += [tuple(v) for v in V]; s.F += [[i + n for i in f] for f in F]; k = s.slot(m); s.M += [k] * len(F); s.sm += [smooth] * len(F)
    def box(s, c, size, m, rot=None, bev=.0):
        x, y, z = [a / 2 for a in size]; b = min(bev, x * .9, y * .9, z * .9)
        if b > 0:
            V = []
            for sx in (-1, 1):
                for sy in (-1, 1):
                    for sz in (-1, 1): V += [(sx * x, sy * (y - b), sz * (z - b)), (sx * (x - b), sy * y, sz * (z - b)), (sx * (x - b), sy * (y - b), sz * z)]
            import bmesh; bm = bmesh.new(); vs = [bm.verts.new(v) for v in V]; bmesh.ops.convex_hull(bm, input=vs); bm.verts.index_update(); VV = [v.co.copy() for v in bm.verts]; FF = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
        else:
            VV = [Vector((sx * x, sy * y, sz * z)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]; FF = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
        R = Euler(rot).to_matrix() if rot else Matrix.Identity(3); s.add([R @ Vector(v) + Vector(c) for v in VV], FF, m)
    def tube(s, a, b, r0, r1, m, n=8, cap=True, smooth=True):
        a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); V = []
        for p, r in ((a, r0), (b, r1)):
            for i in range(n): t = 2 * math.pi * i / n; V.append(p + (u * math.cos(t) + w * math.sin(t)) * r)
        s.add(V, [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], m, smooth)
        if cap: s.add(V, [list(range(n))[::-1], [n + i for i in range(n)]], m)
    def ball(s, c, r, m, seg=16, ring=10, sq=None, cut=None, rough=0, seed=0):
        r = r if hasattr(r, '__len__') else (r,) * 3; V = []; c = Vector(c)
        for i in range(ring + 1):
            ph = math.pi * i / ring
            if cut is not None: ph = cut * i / ring
            for j in range(seg):
                th = 2 * math.pi * j / seg; v = Vector((math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th), math.cos(ph)))
                k = 1 + rough * mn.noise(v * 1.7 + Vector((seed, seed * 2, 0))) if rough else 1; V.append(c + Vector((v.x * r[0], v.y * r[1], v.z * r[2])) * k)
        s.add(V, [[i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg] for i in range(ring) for j in range(seg)], m, True)
    def done(s, name):
        me = bpy.data.meshes.new(name); me.from_pydata(s.V, [], s.F); 
        for m in s.mats: me.materials.append(m)
        me.polygons.foreach_set('material_index', s.M); me.polygons.foreach_set('use_smooth', s.sm); me.update(); return me
# ---------- the hero: egg-headed worker
def person(name, shirt='#3E6C9E', trousers='#33475C', hat='#F2B417', loc=(0, 0, 0), rz=0, sc=1.0, lamp=False, tie=False, skin='#F3D9B4', blush=0):
    root = empty(name, loc); root.rotation_euler = (0, 0, rz); root.scale = (sc,) * 3
    sk = mat('skin' + skin, skin, .55, var=.05, sss=.25); eye = mat('eye', '#FFFFFF', .15, var=0, coat=.5); blk = mat('pupil', '#120F0E', .1, var=0, coat=1); sh = mat('sh' + shirt, shirt, .85, var=.12, vscale=5, bump=.12, bscale=26); tr = mat('tr' + trousers, trousers, .9, var=.15, vscale=5, bump=.12, bscale=26); bt = mat('boot', '#5B3A22', .6); mo = mat('mouth', '#4A1418', .5, var=0); tg = mat('tongue', '#C8505A', .5, var=0)
    P = {'root': root}; hip = empty('hip', (0, 0, .62), root); P['hip'] = hip
    g = Geo(); g.ball((0, 0, .40), (.33, .25, .42), sh, 20, 14); g.ball((0, 0, .08), (.31, .24, .20), tr, 18, 10); g.box((0, 0, .15), (.60, .46, .07), mat('belt', '#3A2618', .5), bev=.03)
    g.box((0, -.25, .15), (.10, .03, .08), mat('brass', '#D9A63A', .3, .8, var=0), bev=.01)
    if tie: g.box((0, -.25, .52), (.09, .03, .3), mat('tie', '#A33327', .6), bev=.01)
    obj(g.done('torso'), parent=hip)
    for sd, k in ((-1, 'L'), (1, 'R')):
        leg = empty('leg' + k, (sd * .15, 0, .04), hip); g = Geo(); g.tube((0, 0, .04), (0, 0, -.44), .125, .105, tr, 12); g.ball((0, -.06, -.55), (.115, .19, .10), bt, 14, 8); g.tube((0, 0, -.40), (0, 0, -.54), .115, .11, bt, 12); obj(g.done('leg'), parent=leg); P['leg' + k] = leg
        arm = empty('arm' + k, (sd * .30, 0, .64), hip); g = Geo(); g.ball((0, 0, 0), .115, sh, 12, 8); g.tube((0, 0, 0), (0, 0, -.27), .105, .09, sh, 12); obj(g.done('arm'), parent=arm); P['arm' + k] = arm
        fo = empty('fore' + k, (0, 0, -.27), arm); g = Geo(); g.ball((0, 0, 0), .09, sh, 12, 8); g.tube((0, 0, 0), (0, 0, -.12), .095, .095, sh, 12); g.tube((0, 0, -.1), (0, 0, -.25), .065, .06, sk, 10); g.ball((0, 0, -.31), (.095, .085, .105), sk, 12, 8); g.ball((-sd * .08, -.03, -.27), (.035, .035, .06), sk, 8, 6); obj(g.done('fore'), parent=fo); P['fore' + k] = fo
    neck = empty('neck', (0, 0, .78), hip); P['neck'] = neck
    g = Geo(); V = []; seg, ring = 36, 26
    for i in range(ring + 1):
        ph = math.pi * i / ring; z = math.cos(ph); rad = math.sin(ph) * (1 - .10 * z); 
        for j in range(seg): th = 2 * math.pi * j / seg; V.append((rad * math.cos(th) * .50, rad * math.sin(th) * .46, .56 + z * .60))
    g.add(V, [[i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg] for i in range(ring) for j in range(seg)], sk, True)
    g.ball((0, -.475, .47), (.05, .06, .045), sk, 12, 8)
    if blush:
        for sd in (-1, 1): g.ball((sd * .31, -.345, .42), (.09, .03, .06), mat('blush', '#E58C74', .7, var=0), 12, 8)
    obj(g.done('head'), parent=neck)
    if hat:
        hm = mat('hat' + hat, hat, .35, var=.06, coat=.6); g = Geo(); g.ball((0, 0, .80), (.56, .53, .50), hm, 32, 12, cut=math.pi / 2); g.ball((0, -.06, .80), (.66, .70, .055), hm, 32, 8); g.ball((0, 0, .84), (.10, .555, .50), hm, 16, 14, cut=math.pi / 2)
        for sd in (-1, 1): g.ball((sd * .27, 0, .82), (.07, .52, .44), hm, 14, 12, cut=math.pi / 2)
        if lamp: g.tube((0, -.50, .98), (0, -.62, .98), .10, .12, mat('metal', '#77797A', .35, .9), 14); g.ball((0, -.60, .98), (.10, .05, .10), mat('lampglow', '#FFF0C0', emit=14), 14, 8)
        P['hat'] = obj(g.done('hat'), parent=neck)
    P['eyes'] = []
    for sd in (-1, 1):
        e = empty('eye', (sd * .185, -.375, .62), neck); g = Geo(); g.ball((0, 0, 0), (.150, .085, .165), eye, 20, 14); obj(g.done('eyeb'), parent=e); p = Geo(); p.ball((0, 0, 0), (.055, .03, .06), blk, 14, 10); p.ball((.018, -.026, .022), (.014, .01, .016), mat('spec', '#FFFFFF', emit=1.2), 8, 6); po = obj(p.done('pup'), (0, -.078, 0), parent=e); br = Geo(); br.tube((-.11, 0, 0), (.11, 0, 0), .024, .024, mat('brow', '#3B2A1E', .8), 8); bo = obj(br.done('brow'), (sd * .185, -.43, .845), parent=neck); P['eyes'].append((e, po, bo, sd))
    m = empty('mouth', (0, -.405, .27), neck); g = Geo(); g.ball((0, 0, 0), (.13, .07, .13), mo, 20, 14); g.ball((0, -.03, -.06), (.085, .05, .055), tg, 14, 10); obj(g.done('mouthm'), parent=m); P['mouth'] = m
    return P
def face(P, mood='calm', look=(0, 0), blink=0, mouth=None):
    M = {'calm': (1, 0, .0, (.55, .5, .10)), 'shock': (1.18, .10, .22, (1.0, 1, 1.25)), 'fear': (1.15, .07, .30, (1.15, 1, .85)), 'effort': (.78, -.03, -.35, (1.0, .8, .35)), 'happy': (1.0, .05, .10, (1.25, .9, .62)), 'worry': (1.05, .04, .30, (.5, .6, .30)), 'smile': (1.0, .02, .05, (.8, .5, .16)), 'angry': (.95, -.05, -.38, (1.1, .9, .75))}[mood]
    for e, po, br, sd in P['eyes']: e.scale = (M[0], 1, M[0] * max(.08, 1 - blink)); po.location = (look[0] * .075, -.078 + .012 * abs(look[0]), look[1] * .085); br.location = (sd * .185, -.43, .845 + M[1]); br.rotation_euler = (0, sd * M[2], 0)
    mm = mouth or M[3]; P['mouth'].scale = (mm[0], mm[1], max(.05, mm[2])); P['mouth'].location = (0, -.415, .27)
def pose(P, st, t, ph=0, amp=1.0):
    s = math.sin; T = t + ph; aL, aR, fL, fR, lL, lR, hip, nk = P['armL'], P['armR'], P['foreL'], P['foreR'], P['legL'], P['legR'], P['hip'], P['neck']
    z0 = .62
    if st == 'run':
        w = T * 2 * math.pi * 2.6; lL.rotation_euler = (s(w) * 1.0, 0, 0); lR.rotation_euler = (-s(w) * 1.0, 0, 0); aL.rotation_euler = (-s(w) * 1.1 - .2, .55, 0); aR.rotation_euler = (s(w) * 1.1 - .2, -.55, 0); fL.rotation_euler = (-1.5, 0, 0); fR.rotation_euler = (-1.5, 0, 0); hip.location.z = z0 + abs(s(w)) * .15; hip.rotation_euler = (.22, s(w) * .06, s(w) * .16); nk.rotation_euler = (-.10 + .06 * s(2 * w), 0, -s(w) * .10)
    elif st == 'panic':
        w = T * 2 * math.pi * 2.6; lL.rotation_euler = (s(w) * 1.0, 0, 0); lR.rotation_euler = (-s(w) * 1.0, 0, 0); aL.rotation_euler = (0, 2.55 + .3 * s(w * 1.0), 0); aR.rotation_euler = (0, -2.55 + .3 * s(w * 1.0 + 1), 0); fL.rotation_euler = (-.3, .4 * s(w), 0); fR.rotation_euler = (-.3, .4 * s(w), 0); hip.location.z = z0 + abs(s(w)) * .15; hip.rotation_euler = (.15, s(w) * .07, s(w) * .12); nk.rotation_euler = (-.05 + .06 * s(2 * w), s(w) * .06, 0)
    elif st == 'cheer':
        w = T * 2 * math.pi * 1.5; j = max(0, s(w)); lL.rotation_euler = (0, .12 * j, 0); lR.rotation_euler = (0, -.12 * j, 0); aL.rotation_euler = (0, 2.7 + .25 * s(w), 0); aR.rotation_euler = (0, -2.7 - .25 * s(w), 0); fL.rotation_euler = (0, 0, 0); fR.rotation_euler = (0, 0, 0); hip.location.z = z0 + .32 * j; hip.rotation_euler = (0, .05 * s(w), 0); nk.rotation_euler = (-.12, .05 * s(w), 0)
    elif st == 'pull':
        w = T * 2 * math.pi * 1.6; lL.rotation_euler = (-.35, .15, 0); lR.rotation_euler = (.35, -.15, 0); aL.rotation_euler = (-1.35, .25, 0); aR.rotation_euler = (-1.35, -.25, 0); fL.rotation_euler = (-.2, 0, 0); fR.rotation_euler = (-.2, 0, 0); hip.location.z = z0 - .07; hip.rotation_euler = (-.28 - .13 * s(w), 0, 0); nk.rotation_euler = (.12, .05 * s(w * 3), 0)
    elif st == 'lookup':
        aL.rotation_euler = (.1, .18, 0); aR.rotation_euler = (.1, -.18, 0); fL.rotation_euler = (-.15, 0, 0); fR.rotation_euler = (-.15, 0, 0); lL.rotation_euler = (0, 0, 0); lR.rotation_euler = (0, 0, 0); hip.location.z = z0 + .012 * s(T * 3); hip.rotation_euler = (-.06, 0, 0); nk.rotation_euler = (-.42, .04 * s(T * 1.3), .08 * s(T * .9))
    elif st == 'shrug':
        k = .5 + .5 * s(T * 3); aL.rotation_euler = (-.3, .75 + .12 * k, 0); aR.rotation_euler = (-.3, -.75 - .12 * k, 0); fL.rotation_euler = (-1.0, .9, 0); fR.rotation_euler = (-1.0, -.9, 0); lL.rotation_euler = lR.rotation_euler = (0, 0, 0); hip.location.z = z0 + .02 * k; hip.rotation_euler = (0, 0, 0); nk.rotation_euler = (0, .10 * s(T * 1.6), 0)
    elif st == 'grab':   # both hands on the head
        aL.rotation_euler = (-.5, 2.25, 0); aR.rotation_euler = (-.5, -2.25, 0); fL.rotation_euler = (-.5, 1.1, 0); fR.rotation_euler = (-.5, -1.1, 0); lL.rotation_euler = lR.rotation_euler = (0, 0, 0); hip.location.z = z0 + .01 * s(T * 9); hip.rotation_euler = (.03 * s(T * 9), 0, 0); nk.rotation_euler = (.03 * s(T * 11), .07 * s(T * 2.2), 0)
    else:
        aL.rotation_euler = (.08 + .05 * s(T * 1.7), .14, 0); aR.rotation_euler = (.08 + .05 * s(T * 1.7 + 1), -.14, 0); fL.rotation_euler = (-.2, 0, 0); fR.rotation_euler = (-.2, 0, 0); lL.rotation_euler = lR.rotation_euler = (0, 0, 0); hip.location.z = z0 + .012 * s(T * 2.4); hip.rotation_euler = (0, 0, 0); nk.rotation_euler = (.02 * s(T * 2.4), .04 * s(T * 1.1), .1 * s(T * .8))
# ---------- nature and props
def cypress(seed):
    r = random.Random(seed); g = Geo(); bark = mat('bark', '#6E5644', .95, var=.25, vscale=3, bump=.5, bscale=7, stretch=(1, 1, .25)); H = r.uniform(9, 13); n = 10; V = []; rings = 12
    for i in range(rings + 1):
        u = i / rings; z = H * u; rad = .30 * (1 - .75 * u) + .75 * math.exp(-u * 11); bx = .5 * math.sin(u * 2.2 + seed); 
        for j in range(n): th = 2 * math.pi * j / n; k = 1 + (.35 * math.exp(-u * 8)) * math.cos(th * 5 + seed); V.append((bx + rad * k * math.cos(th), rad * k * math.sin(th), z))
    g.add(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(rings) for j in range(n)], bark, True)
    gm = [mat('leaf1', '#5E7A35', .9, var=.35, vscale=1.2, bump=.9, bscale=4.5), mat('leaf2', '#7C8B3C', .9, var=.35, vscale=1.2, bump=.9, bscale=4.5), mat('leaf3', '#A08A3A', .9, var=.35, vscale=1.2, bump=.9, bscale=4.5)]; moss = mat('moss', '#9A9A78', .95, var=.2)
    for k in range(r.randint(9, 12)):
        u = r.uniform(.45, 1.02); th = r.uniform(0, 6.28); d = r.uniform(.5, 2.6) * (1.35 - u); c = (.5 * math.sin(u * 2.2 + seed) + d * math.cos(th), d * math.sin(th), H * u + .2); rr = r.uniform(.8, 1.5); g.ball(c, (rr, rr, rr * .55), gm[r.randrange(3) if r.random() < .5 else 0], 14, 9, rough=.75, seed=k + seed)
        if d > .8: g.tube((.5 * math.sin(u * 2.2 + seed), 0, H * u - .6), c, .09, .04, bark, 6)
        for q in range(r.randint(2, 4)): a = r.uniform(0, 6.28); x, y = c[0] + rr * .7 * math.cos(a), c[1] + rr * .7 * math.sin(a); L = r.uniform(.8, 2.0); g.tube((x, y, c[2] - .1), (x + .1, y, c[2] - L), .10, .01, moss, 5, False)
    return g.done(f'cyp{seed}')
def derrick(H=14, w0=1.7, w1=.55):
    g = Geo(); st = mat('steel', '#8C5B3F', .55, .35, var=.3, vscale=2.5, bump=.15, bscale=14); st2 = mat('steel2', '#C9C3B4', .5, .3, var=.15); red = mat('redp', '#B8402C', .5, .1, var=.2)
    lv = 9; W = lambda u: w0 + (w1 - w0) * u
    for sx in (-1, 1):
        for sy in (-1, 1): g.tube((sx * w0, sy * w0, 0), (sx * w1, sy * w1, H), .10, .07, st, 6)
    for i in range(lv):
        a, b = i / lv, (i + 1) / lv; wa, wb = W(a), W(b); za, zb = a * H, b * H
        for q in range(4):
            c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; p, n = c[q], c[(q + 1) % 4]; m = st if i % 3 else red
            g.tube((p[0] * wb, p[1] * wb, zb), (n[0] * wb, n[1] * wb, zb), .05, .05, m, 5); g.tube((p[0] * wa, p[1] * wa, za), (n[0] * wb, n[1] * wb, zb), .035, .035, st, 5); g.tube((n[0] * wa, n[1] * wa, za), (p[0] * wb, p[1] * wb, zb), .035, .035, st, 5)
    g.box((0, 0, H * .62), (W(.62) * 2 + .7, W(.62) * 2 + .7, .5), st2, bev=.05); g.box((0, 0, H + .15), (1.5, 1.5, .3), st2, bev=.05); g.box((0, 0, H + .6), (.9, .5, .7), red, bev=.06)
    g.tube((0, 0, H), (0, 0, -.2), .08, .08, mat('pipe', '#5A5550', .4, .8), 8); g.box((0, 0, H * .42), (.55, .4, .8), mat('yel', '#E3A92B', .45, .1, var=.12), bev=.08); return g.done('derrick')
def platform():
    g = Geo(); wd = mat('plank', '#A77B50', .85, var=.28, vscale=2, bump=.3, bscale=9, stretch=(4, .5, 1)); wd2 = mat('pile', '#6B4A33', .9, var=.25, bump=.3); st = mat('steel2', '#C9C3B4'); red = mat('redp', '#B8402C')
    for i in range(17): g.box((-4 + i * .5, 0, 0), (.46, 8.4, .18), wd, bev=.03)
    for x in (-3.8, -1.3, 1.3, 3.8):
        for y in (-3.8, 0, 3.8): g.tube((x, y, 0), (x, y, -4.2), .22, .24, wd2, 10)
    for y in (-3.8, 3.8): g.box((0, y, -.35), (8.4, .3, .35), wd2, bev=.03); g.tube((-3.8, y, -3.2), (3.8, y, -.5), .08, .08, wd2, 6)
    g.box((-2.9, 2.4, 1.15), (2.0, 2.2, 2.1), mat('cabin', '#D8CDB2', .7, var=.12), bev=.06); g.box((-2.9, 2.4, 2.3), (2.4, 2.6, .18), red, bev=.04); g.box((-2.9, 1.28, 1.35), (.9, .04, .7), mat('win', '#4C6E7C', .1, var=.05, coat=1), bev=.01)
    for k, (x, y) in enumerate(((3.1, 2.9), (3.1, 2.1), (2.5, 2.6), (3.2, -2.9))): g.tube((x, y, .1), (x, y, 1.0), .33, .33, [red, mat('blued', '#2F6276', .5, .1, var=.2), mat('yel', '#E3A92B')][k % 3], 16)
    for x in [-4 + i * 1.0 for i in range(9)]:
        for y in (-4.1,): 
            if abs(x) > .9: g.tube((x, y, .1), (x, y, 1.0), .04, .04, st, 6)
    for sg in (-1, 1): g.tube((sg * 1, -4.1, 1.0), (sg * 4, -4.1, 1.0), .04, .04, st, 6)
    return g.done('platform')
def barge():
    g = Geo(); r1 = mat('rust', '#9A4A2C', .75, .15, var=.4, vscale=1.1, bump=.3, bscale=6, col2='#C77B45'); r2 = mat('rustd', '#5E3325', .8, .1, var=.3); g.box((0, 0, 0), (3.2, 9, 1.3), r1, bev=.35); g.box((0, 0, .66), (2.7, 8.0, .1), r2, bev=.04)
    for y in (-2.7, 0, 2.7): g.box((0, y, .85), (2.2, 2.2, .35), mat('hatch', '#B99B72', .8, var=.2), bev=.06)
    for sx in (-1, 1):
        for y in (-4, 4): g.tube((sx * 1.2, y, .6), (sx * 1.2, y, 1.0), .1, .13, r2, 8)
    return g.done('barge')
def shrimpboat():
    g = Geo(); wh = mat('hullw', '#EEE6D3', .5, var=.1, bump=.05); bl = mat('hullb', '#2C5E6B', .5, var=.15); wd = mat('plank', '#A77B50'); n = 11; V = []
    for i in range(n):
        u = i / (n - 1); y = -3.4 + 6.8 * u; w = 1.35 * math.sin(math.pi * min(1, (u * .80 + .20))) ** .55 if u < .999 else .04; w = max(.04, w); zt = .85 + .55 * u ** 2.2; V += [(-w, y, zt), (-w * .72, y, -.1), (0, y, -.55 + .5 * u ** 3), (w * .72, y, -.1), (w, y, zt)]
    F = [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(n - 1) for j in range(4)]; g.add(V, [f for k, f in enumerate(F) if k % 4 in (0, 3)], wh, True); g.add(V, [f for k, f in enumerate(F) if k % 4 in (1, 2)], bl, True); g.add(V, [[0, 1, 2, 3, 4][::-1]], wh); g.add([(v[0] * .94, v[1], v[2] - .18) for v in V], [[i * 5, (i + 1) * 5, (i + 1) * 5 + 4, i * 5 + 4] for i in range(n - 1)], wd)
    for i in range(n - 1): 
        for j in (0, 4): g.tube(V[i * 5 + j], V[(i + 1) * 5 + j], .07, .07, bl, 6)
    g.box((0, .2, 1.45), (1.5, 1.8, 1.5), wh, bev=.08); g.box((0, .2, 2.28), (1.8, 2.2, .14), mat('redp', '#B8402C'), bev=.04); wi = mat('win', '#4C6E7C', .1, coat=1)
    g.box((0, 1.12, 1.7), (1.2, .04, .6), wi, bev=.01); g.box((.76, .2, 1.7), (.04, 1.2, .6), wi, bev=.01); g.box((-.76, .2, 1.7), (.04, 1.2, .6), wi, bev=.01); pm = mat('mast', '#7A5A3C', .8); g.tube((0, -.9, 0), (0, -.9, 5.2), .09, .06, pm, 8)
    for sx in (-1, 1): g.tube((0, -.9, 1.0), (sx * 2.6, -1.4, 4.4), .06, .045, pm, 7); g.tube((0, -.9, 5.1), (sx * 2.6, -1.4, 4.4), .015, .015, pm, 4); net = mat('net', '#5E7A5A', .95, var=.2); g.tube((sx * 2.6, -1.4, 4.4), (sx * 1.7, -1.6, 1.6), .04, .38, net, 10, False)
    return g.done('boat')
def aim(cam, p, t, roll=0, lens=None):
    p, t = Vector(p), Vector(t); q = (t - p).to_track_quat('-Z', 'Y'); cam.location = p; cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = q @ Euler((0, 0, roll)).to_quaternion()
    if lens: cam.data.lens = lens
def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def u(t, a, b): return max(0, min(1, (t - a) / (b - a)))
def spline(keys, t):
    """Catmull-Rom through [(t, (x,y,z..))]"""
    if t <= keys[0][0]: return Vector(keys[0][1])
    if t >= keys[-1][0]: return Vector(keys[-1][1])
    for i in range(len(keys) - 1):
        if keys[i][0] <= t <= keys[i + 1][0]:
            p = [Vector(keys[max(0, min(len(keys) - 1, i + k))][1]) for k in (-1, 0, 1, 2)]; T = [keys[max(0, min(len(keys) - 1, i + k))][0] for k in (-1, 0, 1, 2)]; h = T[2] - T[1]; x = (t - T[1]) / h
            m1 = (p[2] - p[0]) / max(1e-6, T[2] - T[0]) * h; m2 = (p[3] - p[1]) / max(1e-6, T[3] - T[1]) * h
            return p[1] * (2 * x ** 3 - 3 * x * x + 1) + m1 * (x ** 3 - 2 * x * x + x) + p[2] * (-2 * x ** 3 + 3 * x * x) + m2 * (x ** 3 - x * x)
