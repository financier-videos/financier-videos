"""shared stage for 3D history episodes. In ep.py: `from stage import *`, define shots, then run(SH, __file__).
usage: ep.py SHOT still t1,t2 outdir [scale] | ep.py SHOT tl x outdir   (env BW, SPP, STEP, OFF)"""
import sys, os, math, random, time, json
import bpy, numpy as np
from mathutils import Vector, Euler, Matrix, noise as mn
import kit as K, lake as Lk
from kit import mat, Geo, obj, empty, sm, u, srgb, person, face, pose, spline, aim
FPS = 24; pi = math.pi; shot, mode = sys.argv[1], sys.argv[2]; scale = float(sys.argv[5]) if mode == 'still' and len(sys.argv) > 5 else 1
BW = int(os.environ.get('BW', 648)); W, H = int(BW * scale) // 2 * 2, int(BW * 16 / 9 * scale) // 2 * 2; S = K.reset(W, H, int(os.environ.get('SPP', 10)), FPS); cam = S.camera
if os.environ.get('TH'): S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ['TH'])
lerp = lambda a, b, k: a + (b - a) * k
A = {}; ZM = {}
# rest: pose + face; no blink in the first half second, so a shot never opens on closed eyes
def rest(P, st, t, ph=0, mood='calm', look=(0, 0), blinkseed=0, mouth=None):
    pose(P, st, t, ph); b = 1 if t > .5 and ((t * .43 + blinkseed * .37) % 1) < .045 else 0; face(P, mood, look, b, mouth)
def grin(P, w=.17, h=.15):
    """a real open smile (flat top, round bottom, teeth) in place of the round mouth; call once in b_, then P['mouth'] stays hidden"""
    yy = lambda x, z: -.425 + 1.25 * x * x + .55 * z * z; g = Geo(); n = 18; mo = mat('mouth', '#4A1418', .5, var=0); wt = mat('teeth', '#FFFDF6', .4, var=0)
    top = [(-w + 2 * w * i / n) for i in range(n + 1)]; bz = lambda x: -h * math.sqrt(max(0, 1 - (x / w) ** 2)); up = lambda x: .035 * (x / w) ** 2
    for m, d, f in ((mo, 0, 1.0), (wt, -.006, .30)):
        for a, b in zip(top[:-1], top[1:]):
            q = [(a, up(a)), (b, up(b)), (b, up(b) + (bz(b) - up(b)) * f), (a, up(a) + (bz(a) - up(a)) * f)]; g.add([(x, yy(x, z) + d, z) for x, z in q], [[0, 1, 2, 3]], m)
    o = obj(g.done('grin'), (0, 0, .30), parent=P['mouth'].parent); [setattr(c, 'hide_render', True) for c in P['mouth'].children]; return o
def talk(t, a=.7): return (.8, .7, .25 + a * abs(math.sin(t * 13) * math.sin(t * 5.3 + 1)))
class Spray:
    def __init__(s, n=260, seed=2, r=.095, col='#F4F3E8'):
        rr = random.Random(seed); s.O = []; g = Geo(); g.ball((0, 0, 0), 1, mat('drop' + col, col, .5, var=.02), 7, 5); me = g.done('drop')
        for i in range(n): s.O.append((obj(me), [rr.random() for _ in range(8)], r))
    def ring(s, t, R, z, v=5, on=1, spread=1.5, c=(0, 0)):
        for o, q, r in s.O:
            L = .7 + q[0] * .9; a = (t / L + q[1]) % 1 * L; th = q[2] * 6.283 + q[7] * .4 + t; rad = R + (q[3] - .5) * spread + a * (q[4] - .3) * 2; o.location = (c[0] + rad * math.cos(th), c[1] + rad * math.sin(th), z + v * (.4 + q[5] * .8) * a - 6.5 * a * a); k = r * (.4 + q[6] * 1.3) * on * (1 - (a / L) ** 3); o.scale = (k, k, k * 1.25); o.hide_render = k < .01
class Boom:
    """explosion: puffs of smoke/sand + ballistic grains; at(t) with t = seconds after the blast"""
    def __init__(s, c, size=1.0, puffs=150, grains=260, cols=('#FBEFD2', '#EAD6AA', '#D8BF8E', '#F4E4BE', '#C2AF8C', '#F7E8C8'), seed=3):
        r = random.Random(seed); s.c = Vector(c); s.k = size; s.P = []; s.G = []
        me = []
        for j in range(6): g = Geo(); g.ball((0, 0, 0), 1, mat('puff' + cols[j % len(cols)], cols[j % len(cols)], 1, var=.12, vscale=1.2, emit=.28), 26, 18, rough=.30, seed=j + seed); me.append(g.done('puff'))
        g = Geo(); g.ball((0, 0, 0), 1, mat('fire', '#FF9A2E', emit=5), 18, 12, rough=.3, seed=9); fm = g.done('fire'); s.F = [(obj(fm), Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1.6))), r.uniform(.6, 1.2)) for i in range(12)]
        for i in range(puffs): th = r.uniform(0, 2 * pi); el = r.random() ** .8; w = (.18 + .85 * (1 - el) ** 2 + .75 * max(0, el - .6)) * r.uniform(.3, 1.15); s.P.append((obj(me[i % 6]), Vector((math.cos(th) * w, math.sin(th) * w, .1 + el * 2.5)), r.uniform(.16, .62) , r.uniform(0, 6)))
        g = Geo(); g.ball((0, 0, 0), 1, mat('grain', '#D9C08C', .9), 6, 4); gm = g.done('grain')
        for i in range(grains): th = r.uniform(0, 2 * pi); v = r.uniform(3, 11); s.G.append((obj(gm), Vector((math.cos(th) * v * r.uniform(.2, .9), math.sin(th) * v * r.uniform(.2, .9), v * r.uniform(.8, 2.0))), r.uniform(.04, .16)))
        s.L = Lk.point(tuple(s.c + Vector((0, -1, 3 * size))), 0, '#FFC46A', 2.0)
    def at(s, t):
        on = t > 0; s.L.data.energy = 30000 * s.k ** 2 * max(0, 1 - t / .35) if on else 0; s.L.hide_render = not on or t > .35
        for o, d, r, ph in s.P:
            o.hide_render = not on
            if on: e = 1 - math.exp(-t * 3.2); o.location = s.c + d * (4.6 * s.k * e + .35 * t); z = r * s.k * (0.35 + 2.0 * e + .25 * t) * max(0, 1 - sm(u(t, 2.2, 4.5))); o.scale = (z,) * 3; o.rotation_euler = (ph, ph * 2, t * .3)
        for o, d, r in s.F: k = max(0, 1 - t / .55); o.hide_render = not on or k <= 0; e = 1 - math.exp(-t * 6); o.location = s.c + d * 3.4 * s.k * e + Vector((0, -.8 * s.k, 0)); o.scale = (r * s.k * (.3 + 1.7 * e) * k,) * 3
        for o, v, r in s.G:
            p = s.c + v * s.k * t - Vector((0, 0, 8.5 * t * t)); o.hide_render = not on or p.z < s.c.z - .2; o.location = p; o.scale = (r * s.k,) * 3
def text3d(s, loc, size, m, rot=(pi / 2, 0, 0), parent=None, ext=.02):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(m); f = '/home/claude/financier-videos/assets/fonts/LilitaOne-Regular.ttf'; c.font = bpy.data.fonts.load(f, check_existing=True); o = bpy.data.objects.new('t', c); o.location = loc; o.rotation_euler = rot; return K.link(o, parent)
def hair(P, col='#5A3A22', long=False):
    g = Geo(); m = mat('hair' + col, col, .7, var=.12, bump=.25, bscale=14); g.ball((0, .05, .72), (.545, .50, .52), m, 26, 16, cut=pi * .52)
    for i in range(7): g.ball((-.30 + .1 * i, -.36 + .05 * abs(i - 3), 1.0 - .03 * abs(i - 3)), (.10, .12, .10), m, 10, 8)
    if long: g.ball((0, .22, .42), (.50, .32, .55), m, 20, 12)
    obj(g.done('hair'), parent=P['neck'])
def fedora(P, col='#6B4A2E', wide=0):
    g = Geo(); m = mat('fed' + col, col, .8, var=.1); g.ball((0, 0, .86), (.74 + wide, .70 + wide, .045), m, 30, 8); g.tube((0, 0, .84), (0, 0, 1.22), .50 + wide, .40 + wide, m, 28); g.ball((0, 0, 1.21), (.40 + wide, .40 + wide, .07), m, 24, 8); g.tube((0, 0, .87), (0, 0, .96), .512 + wide, .49 + wide, mat('band2', '#2B2320', .6), 28); obj(g.done('fed'), parent=P['neck'])
def run(SH, here):
    if shot not in SH: raise SystemExit('Error: no shot ' + shot)
    b, f, D = SH[shot]; b(); out = sys.argv[4]; os.makedirs(out, exist_ok=True)
    if mode == 'tl':
        from scipy.interpolate import PchipInterpolator as PI
        q = [x for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(here)), 'tl.json'))) if x['shot'] == shot][0]; m = q.get('map')
        lt = lambda T: float(PI([a for a, _ in m], [c for _, c in m])(min(max(T - q['start'], m[0][0]), m[-1][0]))) if m else T - q['start'] + q.get('t0', 0)
        st, of = int(os.environ.get('STEP', 1)), int(os.environ.get('OFF', 0)); L = [(lt(i / FPS), f'{out}/{i:05d}.jpg') for i in range(round(q['start'] * FPS), round(q['end'] * FPS)) if i % st == of and (not os.environ.get('FR') or str(i) in os.environ['FR'].split(',')) and int(os.environ.get('FA', 0)) <= i <= int(os.environ.get('FB', 10**9))]
    else: L = [(float(x), f'{out}/{shot}_{float(x):05.2f}.jpg') for x in sys.argv[3].split(',')]
    for t, p in L:
        if mode == 'tl' and os.path.exists(p): continue
        t0 = time.time(); f(t); cam.data.lens *= ZM.get(shot, 1.12); S.render.filepath = p; bpy.ops.render.render(write_still=True); print('FR', shot, round(t, 2), round(time.time() - t0, 1), flush=True)
