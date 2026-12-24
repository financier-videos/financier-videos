"""Lake set: polar water mesh with a real funnel + shaft, shore, cypress trees, dock, rig, salt cavern under it."""
import bpy, math, random, numpy as np
from mathutils import Vector, noise as mn
import kit as K
from kit import mat, Geo, obj, empty, sm, u, srgb
ZC = -30.0   # cavern ceiling height; floor = ZC-15
class Water:
    N1, M, SEG = 300, 130, 512
    def __init__(s, R=95):
        s.R = R; n = s.N1 + s.M; s.th = np.linspace(0, 2 * np.pi, s.SEG, endpoint=False); s.ct, s.st = np.cos(s.th), np.sin(s.th)
        me = bpy.data.meshes.new('water'); i = np.arange(n - 1)[:, None]; j = np.arange(s.SEG)[None, :]; a = i * s.SEG + j; b = i * s.SEG + (j + 1) % s.SEG; F = np.stack([a, b, b + s.SEG, a + s.SEG], -1).reshape(-1, 4)
        me.vertices.add(n * s.SEG); me.loops.add(F.size); me.polygons.add(len(F)); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True)
        me.attributes.new('sw', 'FLOAT_VECTOR', 'POINT'); me.attributes.new('foam', 'FLOAT', 'POINT'); me.attributes.new('tube', 'FLOAT', 'POINT'); s.me = me; me.materials.append(s.material()); s.ob = obj(me, name='water')
    def material(s):
        m = bpy.data.materials.new('water'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; out = N['Material Output']
        def at(n): a = N.new('ShaderNodeAttribute'); a.attribute_name = n; return a
        def mix(f, c1, c2):
            x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'
            for so, v in ((x.inputs['Factor'], f), (x.inputs[6], c1), (x.inputs[7], c2)):
                if hasattr(v, 'links') or isinstance(v, bpy.types.NodeSocket): L.new(v, so)
                else: so.default_value = v
            return x.outputs[2]
        def ma(op, a, b_=0.0, c=0.0):
            x = N.new('ShaderNodeMath'); x.operation = op
            for k, v in enumerate((a, b_, c)):
                if isinstance(v, bpy.types.NodeSocket): L.new(v, x.inputs[k])
                else: x.inputs[k].default_value = v
            return x.outputs[0]
        sw, fo, tu = at('sw'), at('foam'), at('tube'); geo = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sp.inputs[0])
        nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.1; nz.inputs['Detail'].default_value = 7; nz.inputs['Roughness'].default_value = .62; L.new(sw.outputs['Vector'], nz.inputs['Vector'])
        th = ma('SUBTRACT', 1.0, fo.outputs['Fac']); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; L.new(nz.outputs['Fac'], mr.inputs[0]); L.new(th, mr.inputs[1]); L.new(ma('ADD', th, .13), mr.inputs[2]); foam = mr.outputs[0]
        n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = .9; n2.inputs['Detail'].default_value = 5; L.new(sw.outputs['Vector'], n2.inputs['Vector']); water = mix(n2.outputs['Fac'], srgb('#1F5B4E'), srgb('#5E9C78'))
        # rock strata seen through the thin sheet of water in the shaft
        wv = N.new('ShaderNodeTexNoise'); wv.noise_dimensions = '3D'; wv.inputs['Scale'].default_value = 1.0; wv.inputs['Detail'].default_value = 3; cx = N.new('ShaderNodeCombineXYZ'); L.new(ma('MULTIPLY', sp.outputs[0], .12), cx.inputs[0]); L.new(ma('MULTIPLY', sp.outputs[1], .12), cx.inputs[1]); L.new(ma('MULTIPLY', sp.outputs[2], .55), cx.inputs[2]); L.new(cx.outputs[0], wv.inputs['Vector'])
        cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .30; e[0].color = srgb('#3E2A20'); e[1].position = .72; e[1].color = srgb('#D9B07A')
        for p, c in ((.40, '#8A5A38'), (.47, '#5B3D2C'), (.53, '#B9834F'), (.60, '#7B4B34')): q = e.new(p); q.color = srgb(c)
        cr.color_ramp.interpolation = 'EASE'; L.new(wv.outputs['Fac'], cr.inputs[0])
        base = mix(ma('MULTIPLY', tu.outputs['Fac'], .82), water, cr.outputs[0]); col = mix(foam, base, srgb('#F1EFDD')); L.new(col, b.inputs['Base Color'])
        ro = N.new('ShaderNodeMapRange'); ro.inputs[3].default_value = .07; ro.inputs[4].default_value = .65; L.new(foam, ro.inputs[0]); L.new(ro.outputs[0], b.inputs['Roughness'])
        s.rip = N.new('ShaderNodeTexNoise'); s.rip.noise_dimensions = '4D'; s.rip.inputs['Scale'].default_value = .85; s.rip.inputs['Detail'].default_value = 4; L.new(geo.outputs['Position'], s.rip.inputs['Vector']); hh = ma('ADD', ma('MULTIPLY', s.rip.outputs['Fac'], .5), ma('MULTIPLY', foam, .35)); hh = ma('ADD', hh, ma('MULTIPLY', nz.outputs['Fac'], fo.outputs['Fac']))
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .30; bp.inputs['Distance'].default_value = .5; L.new(hh, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Specular IOR Level'].default_value = .6
        g = N.new('ShaderNodeGroup'); g.node_tree = K.foggroup(); L.new(b.outputs[0], g.inputs[0]); L.new(g.outputs[0], out.inputs[0]); return m
    def depth(s, r, o):
        """funnel surface height (scalar or array) for openness o"""
        w = 4.2 + 5.0 * o; return -o * 11.5 / (1 + (np.maximum(r, .01) / w) ** 2.0)
    def swirl(s, r): return 2.3 / (1 + (r / 7.5) ** 1.25)
    def update(s, t, o, clock=None):
        t2 = clock if clock is not None else t; o = max(1e-4, o); rt = .15 + 2.7 * o ** .8
        r = np.exp(np.linspace(math.log(s.R), math.log(rt), s.N1)); z = s.depth(r, o); zt = z[-1]; q = np.linspace(0, 1, s.M + 1)[1:]; zz = zt + (ZC - .6 - zt) * q if o > .25 else zt - 3 * o * q
        rr = rt * (1 + .10 * np.sin(q * 9 + 1)) if o > .25 else rt * (1 - .5 * q); r = np.concatenate([r, rr]); z = np.concatenate([z, zz]); tube = np.concatenate([np.clip((-z[:s.N1] - 6.5) / 3, 0, 1) * (o > .25), np.ones(s.M) * (o > .25)])
        lr = np.concatenate([np.log(r[:s.N1] + 1), np.log(rt + 1) - q * 5.2]); R, T = r[:, None], s.th[None, :]; w = s.swirl(r)[:, None] * o ** .5; TA = T + w * (t2 + 2.0)
        env = o * np.exp(-((np.log(np.maximum(R, .1)) - math.log(9)) ** 2) / 1.1); arm = np.sin(3 * T + 7 * np.log(R + .5) + 2.4 * t2) * .42 * env + np.sin(7 * T + 13 * np.log(R + .5) + 4.1 * t2) * .16 * env
        chop = .06 * (np.sin(R * s.ct[None] * .9 + t2 * 1.6) + np.sin(R * s.st[None] * 1.1 - t2 * 1.3)) * np.clip((R - 3) / 6, 0, 1); arm[s.N1:] = 0; chop[s.N1:] = 0
        n = s.N1 + s.M; co = np.empty((n, s.SEG, 3), np.float32); Rw = R.copy(); Rw = Rw * (1 + (tube[:, None] * .05 * np.sin(4 * T + z[:, None] * .5 + t2 * 3))); co[..., 0] = Rw * s.ct; co[..., 1] = Rw * s.st; co[..., 2] = z[:, None] + arm + chop
        s.me.vertices.foreach_set('co', co.ravel()); a = np.empty((n, s.SEG, 3), np.float32); a[..., 0] = np.cos(TA) * 1.5; a[..., 1] = np.sin(TA) * 1.5; a[..., 2] = (lr * 3.6)[:, None] + t2 * (.35 + 1.5 * tube[:, None]) * o; s.me.attributes['sw'].data.foreach_set('vector', a.ravel())
        f = o * (.62 * np.exp(-((np.log(np.maximum(r, .1)) - math.log(8)) ** 2) / 1.5) + .10 * np.exp(-r / 40)); f = np.maximum(f, .47 * tube * o); f = np.minimum(f, .60); s.me.attributes['foam'].data.foreach_set('value', np.repeat(f.astype(np.float32), s.SEG)); s.me.attributes['tube'].data.foreach_set('value', np.repeat(tube.astype(np.float32), s.SEG)); s.me.update(); s.rip.inputs['W'].default_value = t2 * .45
    def z(s, x, y, o): return float(s.depth(math.hypot(x, y), o))
def outline(th): return 50 + 6 * math.sin(2 * th + .6) + 4 * math.sin(3 * th + 2) + 2 * math.sin(7 * th)
def ground(hole=20, drained=False):
    n = 230; S = 300; V = []; C = []
    for i in range(n):
        for j in range(n):
            a = (i / (n - 1) * 2 - 1); b = (j / (n - 1) * 2 - 1); x = S / 2 * (abs(a) ** 1.5) * (1 if a > 0 else -1); y = S / 2 * (abs(b) ** 1.5) * (1 if b > 0 else -1); r = math.hypot(x, y); th = math.atan2(y, x); d = r - outline(th); nn = mn.noise(Vector((x * .06, y * .06, 0))); n2 = mn.noise(Vector((x * .35, y * .35, 3)))
            z = -3.2 + 4.3 * sm((d + 7) / 11) + max(0, d) * .05 * (1 + nn) + .35 * n2 + 5.5 * sm((d - 22) / 60) * (1 + .7 * nn)
            if drained: z = min(z, z) + (-1.2 * sm((-d) / 26) + .55 * nn * 2 * sm(-d / 8) + .22 * n2) - 9 * math.exp(-(r / 7.5) ** 2)
            V.append((x, y, z)); C.append(z)
    F = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]
    if hole: F = [f for f in F if min(math.hypot(V[k][0], V[k][1]) for k in f) > hole]
    m = bpy.data.materials.new('ground' + str(drained)); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; g0 = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g0.outputs['Position'], sp.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 7; L.new(g0.outputs['Position'], nz.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L.new(nz.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = 2.4; L.new(sp.outputs[2], ad.inputs[2]); mr = N.new('ShaderNodeMapRange'); L.new(ad.outputs[0], mr.inputs[0]); mr.inputs[1].default_value = -4; mr.inputs[2].default_value = 8
    cr = N.new('ShaderNodeValToRGB'); L.new(mr.outputs[0], cr.inputs[0]); e = cr.color_ramp.elements; e[0].position = 0; e[0].color = srgb('#5A3F2C'); e[1].position = 1; e[1].color = srgb('#7F8A3E')
    for p, c in ((.22, '#7C5A3D'), (.36, '#94724B'), (.45, '#8A7F43'), (.55, '#66793A'), (.75, '#8C9444')): q = e.new(p); q.color = srgb(c)
    n3 = N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 3.0; n3.inputs['Detail'].default_value = 6; L.new(g0.outputs['Position'], n3.inputs['Vector']); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs['Factor'].default_value = .55; L.new(cr.outputs[0], mx.inputs[6]); L.new(n3.outputs['Color'] if False else n3.outputs['Fac'], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .25; L.new(n3.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    if drained:   # wet mud: glossy puddles in the low noise
        r2 = N.new('ShaderNodeMapRange'); L.new(nz.outputs['Fac'], r2.inputs[0]); r2.inputs[1].default_value = .42; r2.inputs[2].default_value = .50; r2.inputs[3].default_value = .06; r2.inputs[4].default_value = .8; L.new(r2.outputs[0], b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value = .92
    g = N.new('ShaderNodeGroup'); g.node_tree = K.foggroup(); L.new(b.outputs[0], g.inputs[0]); L.new(g.outputs[0], N['Material Output'].inputs[0])
    return obj(K.mesh('ground', V, F, m, True))
def forest(n=95, keep=lambda x, y: True, seed=3):
    r = random.Random(seed); T = [K.cypress(i) for i in range(6)]; O = []; k = 0; tries = 0
    while k < n and tries < 4000:
        tries += 1; th = r.uniform(0, 2 * math.pi); d = r.choice([r.uniform(-3, 3), r.uniform(1, 14), r.uniform(8, 45)]); R = outline(th) + d; x, y = R * math.cos(th), R * math.sin(th)
        if not keep(x, y) or any((x - a) ** 2 + (y - b) ** 2 < 12 for a, b in O): continue
        O.append((x, y)); s = r.uniform(.8, 1.5); obj(T[r.randrange(6)], (x, y, -1.6 if d < 0 else .2 + max(0, d) * .05 + 5 * sm((d - 22) / 60)), (0, 0, r.uniform(0, 6.28)), (s, s, s * r.uniform(.9, 1.2))); k += 1
    rd = Geo(); m = mat('reed', '#8C8A45', .9, var=.3)
    for i in range(900):
        th = r.uniform(0, 6.28); R = outline(th) + r.uniform(-4, 1.5); x, y = R * math.cos(th), R * math.sin(th)
        if keep(x, y): h = r.uniform(.8, 2.0); rd.tube((x, y, -1), (x + r.uniform(-.3, .3), y + r.uniform(-.3, .3), h * .8), .05, .012, m, 4, False)
    obj(rd.done('reeds'))
def dock(y0=-60, y1=-27, w=2.1, z=1.25):
    g = Geo(); wd = mat('plank', '#A77B50', .85, var=.28, vscale=2, bump=.3, bscale=9, stretch=(4, .5, 1)); p = mat('pile', '#6B4A33', .9, var=.25, bump=.3); r = random.Random(1); y = y0
    while y < y1: g.box((r.uniform(-.05, .05), y, z), (w * 2 + r.uniform(-.12, .12), .56, .16), wd, rot=(0, r.uniform(-.012, .012), r.uniform(-.015, .015)), bev=.03); y += .62
    for sx in (-1, 1):
        g.box((sx * (w - .3), (y0 + y1) / 2, z - .2), (.22, y1 - y0, .3), p, bev=.02); y = y1 - .3
        while y > y0: g.tube((sx * (w + .05), y, -3), (sx * (w + .05), y, z + .95), .17, .15, p, 9); y -= 4.4
    return obj(g.done('dock'))
def sky(cols=('#FFE2AE', '#F6B884', '#8DB6B0', '#4E8794'), strength=1.0, clouds=.5):
    w = bpy.data.worlds.get('sky') or bpy.data.worlds.new('sky'); K.S.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputWorld'); b = N.new('ShaderNodeBackground'); tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); cr = N.new('ShaderNodeValToRGB'); L.new(sp.outputs[2], cr.inputs[0]); e = cr.color_ramp.elements; e[0].position = 0; e[0].color = srgb(cols[0]); e[1].position = .85; e[1].color = srgb(cols[3])
    for p, c in ((.10, cols[1]), (.32, cols[2])): q = e.new(p); q.color = srgb(c)
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 5); L.new(tc.outputs['Generated'], mp.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.8; nz.inputs['Detail'].default_value = 6; L.new(mp.outputs[0], nz.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; L.new(nz.outputs['Fac'], mr.inputs[0]); mr.inputs[1].default_value = .50; mr.inputs[2].default_value = .72; mr.inputs[4].default_value = clouds; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs['Factor']); L.new(cr.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = srgb('#FFEBCB'); L.new(mx.outputs[2], b.inputs[0]); b.inputs[1].default_value = strength; L.new(b.outputs[0], o.inputs[0])
def sun(az=-55, el=20, e=4.5, col='#FFCF8E'):
    d = bpy.data.lights.new('sun', 'SUN'); d.energy = e; d.color = srgb(col)[:3]; d.angle = .03; o = obj_light(d); a, l = math.radians(az), math.radians(el); v = Vector((math.sin(a) * math.cos(l), math.cos(a) * math.cos(l), math.sin(l))); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'Y'); return o
def obj_light(d, loc=(0, 0, 0)): o = bpy.data.objects.new(d.name, d); o.location = loc; return K.link(o)
def point(loc, e, col='#FFDDB5', r=.35): d = bpy.data.lights.new('pt', 'POINT'); d.energy = e; d.color = srgb(col)[:3]; d.shadow_soft_size = r; return obj_light(d, loc)
def area(loc, to, e, size=6, col='#FFFFFF'): d = bpy.data.lights.new('ar', 'AREA'); d.energy = e; d.size = size; d.color = srgb(col)[:3]; o = obj_light(d, loc); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(loc) - Vector(to)).to_track_quat('Z', 'Y'); return o
def salt(): return mat('salt', '#E6D9DE', .42, var=.25, vscale=.35, bump=.8, bscale=1.7, col2='#FFFDFB', coat=.2)
def cavern():
    """great salt hall; ceiling hole at (0,0)"""
    m = salt(); n1, n2 = 150, 60; V = []; A, B, H = 46, 30, 15.0; zf = ZC - H
    for i in range(n2 + 1):
        ph = math.pi * .5 * (1 - i / n2)   # wall/ceiling dome from floor to top
        for j in range(n1):
            th = 2 * math.pi * j / n1; e = .45; cx, sx_ = math.cos(ph), math.sin(ph); rr = abs(sx_ if False else math.cos(math.pi / 2 - ph)) ; r = math.sin(ph) ** .55 if ph > 0 else 0; zz = math.cos(ph) ** .5
            p = Vector((A * r * math.cos(th), B * r * math.sin(th), zf + H * zz)); k = mn.noise(p * .16) * 1.6 + mn.noise(p * .5) * .55; d = math.hypot(p.x, p.y); k *= min(1, max(0, (d - 2.6) / 4)); V.append(p + Vector((math.cos(th), math.sin(th), -.55)).normalized() * -k)
    F = [[i * n1 + j, i * n1 + (j + 1) % n1, (i + 1) * n1 + (j + 1) % n1, (i + 1) * n1 + j] for i in range(n2) for j in range(n1)]; F = [f for f in F if max(math.hypot(V[k][0], V[k][1]) for k in f) > 3.3]; obj(K.mesh('hall', V, F, m, True))
    n = 90; V = [(-50 + 100 * i / n, -34 + 68 * j / n, zf + .28 * mn.noise(Vector((i * .25, j * .25, 0))) + .1 * mn.noise(Vector((i * .9, j * .9, 1)))) for i in range(n + 1) for j in range(n + 1)]; obj(K.mesh('floor', V, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], mat('saltfloor', '#CDBFC4', .5, var=.25, vscale=.6, bump=.7, bscale=2.5, col2='#F1E8E6'), True))
    for q, (x, y, r) in enumerate(((-17, 9, 3.3), (15, 12, 3.6), (-27, -7, 3.2), (27, -5, 3.4), (-6, 20, 3.0), (33, 9, 2.8), (-36, 6, 2.8), (12, -19, 3.3), (-15, -19, 3.2))):
        V = []; a, b = 40, 26
        for i in range(b + 1):
            z = i / b; w = r * (1 + 1.1 * abs(2 * z - 1) ** 3.5)
            for j in range(a): th = 2 * math.pi * j / a; k = 1 + .16 * mn.noise(Vector((math.cos(th) * 1.4 + q * 5, math.sin(th) * 1.4, z * 4))) + .05 * mn.noise(Vector((math.cos(th) * 5, math.sin(th) * 5 + q, z * 14))); V.append((x + w * k * math.cos(th), y + w * k * math.sin(th), zf - .4 + (H + 1.2) * z))
        obj(K.mesh('pillar', V, [[i * a + j, i * a + (j + 1) % a, (i + 1) * a + (j + 1) % a, (i + 1) * a + j] for i in range(b) for j in range(a)], m, True))
    return zf
def lamp_post(x, y, zf, e=900):
    g = Geo(); st = mat('metal', '#77797A', .35, .9); g.tube((0, 0, 0), (0, 0, 4.2), .07, .06, st, 8); g.box((0, 0, .1), (.7, .7, .2), mat('yel', '#E3A92B'), bev=.04); g.box((0, 0, 4.35), (1.3, .35, .55), st, bev=.05); g.box((0, -.19, 4.35), (1.1, .04, .4), mat('bulb', '#FFE3A8', emit=22), bev=0); o = obj(g.done('post'), (x, y, zf)); o.rotation_euler.z = math.atan2(-x, y) if False else 0; point((x, y - .8, zf + 4.2), e); return o
def loader(x, y, zf, rz=0, col='#E3A92B'):
    g = Geo(); ye = mat('m' + col, col, .45, .1, var=.12, coat=.3); dk = mat('tire', '#25211F', .85, var=.1, bump=.3); g.box((0, 0, 1.25), (2.0, 4.0, 1.1), ye, bev=.14); g.box((0, .7, 2.4), (1.5, 1.5, 1.4), ye, bev=.1); g.box((0, -.08, 2.5), (1.2, .06, .8), mat('win', '#4C6E7C', .1, coat=1)); g.box((0, -3.1, .75), (2.5, 1.2, .9), mat('steel2', '#C9C3B4'), rot=(.35, 0, 0), bev=.08)
    for sx in (-1, 1):
        g.tube((sx * .8, -1.6, 1.1), (sx * .8, -2.8, .8), .12, .12, ye, 8)
        for yy in (-1.3, 1.3): g.tube((sx * .95, yy, .72), (sx * 1.5, yy, .72), .72, .72, dk, 22); g.tube((sx * 1.4, yy, .72), (sx * 1.53, yy, .72), .3, .3, ye, 14)
        g.ball((sx * .6, -2.03, 1.5), (.16, .06, .16), mat('lampglow', '#FFF0C0', emit=14), 12, 6)
    return obj(g.done('loader'), (x, y, zf), (0, 0, rz))
