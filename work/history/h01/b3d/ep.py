"""EP1 'lost lake' in 3D. usage: ep.py SHOT still t1,t2.. outdir [scale] | ep.py SHOT frames a b outdir"""
import sys, os, math, random, time
sys.path.insert(0, '/home/claude/financier-videos/work/history/h01/b3d'); sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
import bpy, numpy as np
from mathutils import Vector, Euler, noise as mn
import kit as K, lake as Lk
from kit import mat, Geo, obj, empty, sm, u, srgb, person, face, pose, spline, aim
NK = float(os.environ.get('NK', -.62)); FPS = 24; pi = math.pi
shot, mode = sys.argv[1], sys.argv[2]; scale = float(sys.argv[5]) if mode == 'still' and len(sys.argv) > 5 else 1
BW = int(os.environ.get('BW', 720)); W, H = int(BW * scale) // 2 * 2, int(BW * 16 / 9 * scale) // 2 * 2; S = K.reset(W, H, int(os.environ.get('SPP', 28)), FPS); cam = S.camera
lerp = lambda a, b, k: a + (b - a) * k
def camE(p, pitch, yaw, roll=0, lens=None): cam.rotation_mode = 'XYZ'; cam.location = p; cam.rotation_euler = (math.radians(90 + pitch), 0, math.radians(yaw)); cam.rotation_euler = (Euler((0, 0, math.radians(yaw))).to_matrix() @ Euler((math.radians(90 + pitch), 0, 0)).to_matrix() @ Euler((0, 0, math.radians(roll))).to_matrix()).to_euler(); cam.data.lens = lens or cam.data.lens
def lakeset(keep=lambda x, y: True, n=95, hole=20, az=-58, el=17, e=4.6):
    Lk.sky(); Lk.sun(az, el, e); C = {}; C['water'] = Lk.Water(); C['ground'] = Lk.ground(hole); Lk.forest(n, keep); return C
def rigset(z=3.0, loc=(0, 0)):
    R = empty('rig', (loc[0], loc[1], z)); d = obj(K.derrick(), parent=R); p = obj(K.platform(), parent=R); return R, d, p
class Spray:
    """white water drops: one mesh of small balls following ballistic paths"""
    def __init__(s, n=260, seed=2, r=.095, col='#F4F3E8'):
        rr = random.Random(seed); s.O = []; me = [None] * 3
        for k in range(3): g = Geo(); g.ball((0, 0, 0), 1, mat('drop', col, .35, var=.02), 7, 5); me[k] = g.done('drop')
        for i in range(n): o = obj(me[i % 3]); s.O.append((o, [rr.random() for _ in range(8)], r))
    def ring(s, t, R, z, v=5, on=1, spread=1.5, c=(0, 0)):
        for o, q, r in s.O:
            L = .7 + q[0] * .9; a = (t / L + q[1]) % 1 * L; th = q[2] * 6.283 + q[7] * .4 + 1.0 * t; rad = R + (q[3] - .5) * spread + a * (q[4] - .3) * 2.0; o.location = (c[0] + rad * math.cos(th), c[1] + rad * math.sin(th), z + v * (.4 + q[5] * .8) * a - 6.5 * a * a); k = r * (.4 + q[6] * 1.3) * on * (1 - (a / L) ** 3); o.scale = (k, k, k * 1.25); o.hide_render = k < .01
def rest(P, st, t, ph=0, mood='calm', look=(0, 0), blinkseed=0, mouth=None):
    pose(P, st, t, ph); b = 1 if ((t * .43 + blinkseed * .37) % 1) < .045 else 0; face(P, mood, look, b, mouth)
A = {}
# ------------------------------------------------------------------ shots
def b_run():
    C = lakeset(lambda x, y: not (abs(x) < 9 and y < -24)); A.update(C); K.fog(.0065, 16, srgb('#F5CB94')); A['rig'], *_ = rigset(); Lk.dock(-60, -20)
    A['p1'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.15, -44, 1.33)); A['p2'] = person('b', '#C08A4A', '#5A4A3A', '#F2B417', (1.05, -42.5, 1.33)); A['sp'] = Spray(300); A['b'] = [obj(K.barge()) for _ in range(3)]; A['bo'] = obj(K.shrimpboat()); Lk.area((4, -52, 10), (0, -32, 3), 1100, 7, '#FFE4C0')
def f_run(t):
    o = .92 + .05 * math.sin(t); A['water'].update(t, o); R = A['rig']; k = sm(u(t, -.5, 3.4)); R.location = (.4, 0, lerp(-2.6, -9.5, k)); R.rotation_euler = (math.radians(lerp(9, 17, k)), math.radians(lerp(13, 26, k)), t * .5)
    for i, b in enumerate(A['b']):
        th = 2.1 * i + .6 + t * (.35 + .1 * i); r = [15.5, 12.5, 19][i] - t * .7; z = A['water'].z(r, 0, o) + .5; b.location = (r * math.cos(th), r * math.sin(th), z); sl = math.atan(2 * 11.5 * r / (9.2 ** 2) / (1 + (r / 9.2) ** 2) ** 2); b.rotation_euler = (0, 0, th + .15); b.rotation_euler = (Euler((0, 0, th)).to_matrix() @ Euler((0, -sl, 0)).to_matrix()).to_euler()
    th = 5.12 + t * .3; A['bo'].location = (22 * math.cos(th), 22 * math.sin(th), -60); A['bo'].rotation_euler = (.1, .15, th)
    A['sp'].ring(t, 9.5, A['water'].z(9.5, 0, o), 6, 1, 5)
    y = -27.5 - t * 3.6; A['p1']['root'].location = (-1.1 + .1 * math.sin(t * 5), y, 1.33); A['p2']['root'].location = (1.05, y + 1.1, 1.33); rest(A['p1'], 'panic', t, 0, 'shock', (.4 * math.sin(t * 5), .9), .5); rest(A['p2'], 'run', t, .17, 'shock', (-.3, .9), .5); A['p1']['neck'].rotation_euler.x = A['p2']['neck'].rotation_euler.x = NK
    aim(cam, (1.6 + .4 * math.sin(t * .8), y - 6.6 + .3 * t, 7.6 + .3 * t), (.9, y + 3.6, 2.6 - .1 * t), .02 * math.sin(t * 7) - .03, 23)
def b_dive():
    C = lakeset(lambda x, y: not (abs(x) < 12 and y < -20)); A.update(C); A['up'] = K.CUR[0]; A['rig'], A['der'], A['pla'] = rigset(); A['sp'] = Spray(260); A['b'] = [obj(K.barge()) for _ in range(3)]
    c = K.coll('cave'); zf = Lk.cavern(); A['zf'] = zf
    for x, y in ((-11, 2), (11, 3), (-7, -13), (13, -9), (-20, -3), (22, 5), (0, 14), (-3, -26)): Lk.lamp_post(x, y, zf, 1300)
    Lk.loader(-7.5, 3.0, zf, 2.3); Lk.loader(9.0, -3.5, zf, -2.2, '#C8553A'); A['m'] = []; r = random.Random(8); col = ['#3E6C9E', '#B5533C', '#6E7F4A', '#C08A4A', '#7A5C86', '#4B8C86']
    for i, (x, y, st) in enumerate(((-2.6, -11.5, 'panic'), (2.2, -9.8, 'lookup'), (-5.0, -7.5, 'lookup'), (5.6, -7.0, 'grab'), (-1.0, -6.6, 'lookup'), (7.6, -12.5, 'panic'), (-7.6, -10.6, 'grab'), (3.2, -5.2, 'lookup'), (-4.2, 6.5, 'lookup'), (4.8, 6.6, 'lookup'))):
        p = person(f'm{i}', col[i % 6], '#3B4652', ['#F2B417', '#EDE6D6', '#E0752E'][i % 3], (x, y, zf + .25), lamp=True); A['m'].append((p, st, x, y, r.random() * 3))
    w = Geo(); V = []; n = 60; q = 40   # falling water: rough column under the hole
    for i in range(q + 1):
        z = Lk.ZC + .4 - 15.2 * i / q; rad = 2.55 - .75 * math.sin(pi * i / q) + 1.6 * max(0, i / q - .86) * 7
        for j in range(n): th = 2 * pi * j / n; V.append((rad * math.cos(th), rad * math.sin(th), z))
    me = K.mesh('fall', V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(q) for j in range(n)], None, True); me.materials.append(fallmat()); A['fall'] = obj(me); A['pool'] = pool(zf); A['sp2'] = Spray(340, 5, .085); K.CUR[0] = None; A['cave'] = c
    Lk.area((3, -30, zf + 9), (0, -8, zf + 2), 1700, 9, '#FFE9DC'); Lk.area((-14, -20, zf + 11), (0, -4, zf + 5), 900, 8, '#BFD4FF'); A['cl'] = Lk.point((0, 0, 0), 0, '#FFF0DA', .6)
def fallmat():
    m = bpy.data.materials.new('fall'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.name = 'mp'; mp.inputs['Scale'].default_value = (1.6, 1.6, .16); L.new(tc.outputs['Object'], mp.inputs[0]); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 6; L.new(mp.outputs[0], nz.inputs['Vector']); cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .34; e[0].color = srgb('#8CC0B0'); e[1].position = .56; e[1].color = srgb('#FBFAF0'); L.new(nz.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35
    al = N.new('ShaderNodeMapRange'); al.inputs[1].default_value = .0; al.inputs[2].default_value = .05; L.new(nz.outputs['Fac'], al.inputs[0]); L.new(al.outputs[0], b.inputs['Alpha']); g = N.new('ShaderNodeGroup'); g.node_tree = K.foggroup(); L.new(b.outputs[0], g.inputs[0]); L.new(g.outputs[0], N['Material Output'].inputs[0]); return m
def pool(zf):
    g = Geo(); V = [(0, 0, 0)] + [(r * math.cos(a), r * math.sin(a), 0) for r in (1,) for a in [2 * pi * i / 80 for i in range(80)]]; me = K.mesh('pool', V, [(0, 1 + i, 1 + (i + 1) % 80) for i in range(80)], mat('poolm', '#7FA894', .08, var=.35, vscale=6, bump=.4, bscale=14, col2='#F0EFE2'), True); return obj(me, (0, 0, zf - .05))
def f_dive(t):
    T = t; o = sm(u(t, -1.0, 1.6)) * .95 + .02; A['water'].update(t, o)
    kr = u(t, 0, 5.2); zr = spline([(0, (-14, 0, 0)), (1.0, (-14.5, 0, 0)), (1.8, (-18, 0, 0)), (2.5, (-26, 0, 0)), (3.3, (-38, 0, 0)), (3.8, (A['zf'] - 1.2, 0, 0)), (20, (A['zf'] - 1.2, 0, 0))], t)[0]; R = A['rig']; tl = lerp(4, 11, sm(u(t, 0, 1.6))) * (1 - .55 * sm(u(t, 1.8, 2.8))); land = sm(u(t, 3.7, 4.1)); R.location = (0, 0, zr); R.rotation_euler = (math.radians(tl * .6 + 9 * land), math.radians(tl - 13 * land), t * .7 if t < 4.8 else 4.8 * .7); s = lerp(1, .62, sm(u(t, .6, 1.8))); A['pla'].scale = (s, s, 1); A['pla'].hide_render = t > 2.3
    for i, b in enumerate(A['b']): th = 2.1 * i + .2 + t * (.5 + .1 * i); r = max(3, [17, 13.5, 21][i] - t * 2.2 * sm(u(t, .4, 2))); b.location = (r * math.cos(th), r * math.sin(th), A['water'].z(r, 0, o) + .5); sl = math.atan(2 * 11.5 * o * r / (9.2 ** 2) / (1 + (r / 9.2) ** 2) ** 2); b.rotation_euler = (Euler((0, 0, th)).to_matrix() @ Euler((0, -sl, 0)).to_matrix()).to_euler()
    A['sp'].ring(t, 7.5, A['water'].z(7.5, 0, o), 6, o, 5)
    zf = A['zf']; p = spline([(0, (-9, -33, 8.5)), (1.3, (-6.0, -20, 11)), (2.2, (-1.2, -5.5, 6.5)), (2.8, (0, -.4, -3.5)), (3.4, (.25, 0, -13)), (4.1, (0, 0, -26.5)), (4.6, (0, -.6, -33.5)), (5.2, (.8, -6.5, zf + 6.4)), (6.0, (2.2, -15.5, zf + 3.4)), (8.6, (2.9, -19.0, zf + 2.6))], t)
    pit, yaw = spline([(0, (-17, -15, 0)), (1.3, (-34, -14, 0)), (2.2, (-66, -4, 0)), (2.8, (-88, 10, 0)), (3.4, (-90, 60, 0)), (4.1, (-88, 120, 0)), (4.6, (-70, 60, 0)), (5.2, (-22, 8, 0)), (6.0, (7, 6, 0)), (8.6, (9, 7.5, 0))], t)[:2]
    ln = spline([(0, (26, 0, 0)), (2.2, (24, 0, 0)), (3.0, (17, 0, 0)), (4.3, (17, 0, 0)), (6, (24, 0, 0)), (9, (26, 0, 0))], t)[0]; sh = .05 * math.exp(-((t - 4.95) / .35) ** 2) * 6
    camE((p.x + sh * math.sin(t * 60), p.y, p.z + sh * math.cos(t * 47)), pit, yaw, 0, ln); d = sm(u(-p.z, 2, 26)); K.fog(lerp(.0075, .0060, d), lerp(14, 14, d), [lerp(a, b, d) for a, b in zip(srgb('#F5CB94')[:3], srgb('#9FA6C4')[:3])])
    A['up'].hide_render if False else None
    A['cave'].hide_render = t < 1.35; g_ = sm(u(t, 1.8, 2.5)) * (1 - sm(u(t, 4.6, 5.3))); A['cl'].location = (p.x + .8, p.y + .3, p.z - 1.0); A['cl'].data.energy = 260 * g_; A['cl'].hide_render = g_ < .01
    fm = A['fall'].data.materials[0].node_tree.nodes['mp']; fm.inputs['Location'].default_value = (0, 0, t * 2.6); A['fall'].hide_render = p.z > -31.5 and False; g = sm(u(t, 4.2, 5.0)); A['pool'].scale = (2 + 6.5 * sm(u(t, 4.6, 8.6)),) * 2 + (1,); A['sp2'].ring(t, 2.6 + 1.0 * g, zf + .4, 7, g, 2.4)
    for q, (P, st, x, y, ph) in enumerate(A['m']):
        if st == 'panic': yy = y - (t - 4.6) * 1.8 * (1 if t > 4.6 else 0); P['root'].location = (x, yy, zf + .25); P['root'].rotation_euler.z = 0; rest(P, 'panic' if t > 4.6 else 'lookup', t, ph, 'shock', (0, .3))
        else:
            fac = math.atan2(-x, y) ; P['root'].rotation_euler.z = fac + (0 if st != 'grab' else (2.6 if x < 0 else -2.6)) + (2.25 * (1 if x < 0 else -1) if st == 'lookup' and y < 0 else 0); rest(P, st, t, ph, 'shock', (.5 * (1 if x > 0 else -1), .8 if st == 'lookup' else .2))
SH = {'run': (b_run, f_run, 3.2), 'dive': (b_dive, f_dive, 8.6)}
try:
    import more; more.register(globals())
except ImportError as e: print('Error more', e)
b, f, D = SH[shot]; b(); out = sys.argv[4] if mode != 'frames' else sys.argv[5]; os.makedirs(out, exist_ok=True)
if mode == 'tl':   # timeline mode: ep.py SHOT tl T0 T1 outdir : global 24 fps frames, local time from tl.json
    import json; TL = json.load(open('/home/claude/financier-videos/work/history/h01/b3d/tl.json')); q = [x for x in TL if x['shot'] == shot][0]
    def loc_t(T): m = q.get('map'); d = T - q['start']; return (lambda k: float(k))(__import__('scipy.interpolate', fromlist=['x']).PchipInterpolator([a for a, _ in m], [b for _, b in m])(min(max(d, m[0][0]), m[-1][0]))) if m else d + q.get('t0', 0)
    a, z = round(q['start'] * FPS), round(q['end'] * FPS); st_ = int(os.environ.get('STEP', 1)); of = int(os.environ.get('OFF', 0)); L = [(loc_t(i / FPS), f'{out}/{i:05d}.jpg') for i in range(a, z) if i % st_ == of and int(os.environ.get('FA', 0)) <= i <= int(os.environ.get('FB', 10**9))]
elif mode == 'still': L = [(float(x), f'{out}/{shot}_{float(x):05.2f}.jpg') for x in sys.argv[3].split(',')]
else: L = [(i / FPS, f'{out}/{i:04d}.jpg') for i in range(int(sys.argv[3]), int(sys.argv[4]), int(os.environ.get('STEP', 1)))]
for t, p in L:
    if mode != 'still' and os.path.exists(p): continue
    t0 = time.time(); f(t); S.render.use_persistent_data = bool(os.environ.get('PD')); S.render.filepath = p; bpy.ops.render.render(write_still=True); print('FR', shot, round(t, 2), round(time.time() - t0, 1), flush=True)
