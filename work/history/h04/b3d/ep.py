"""EP 04 'the man who shipped himself as paint' in 3D"""
import sys; sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
from stage import *
DAY = ('#FFF3D6', '#F9DDB2', '#A6D2DC', '#5AA3C6'); GREY = ('#E9E6DE', '#C9D0D2', '#9FB0B8', '#7F95A2'); HOT = ('#FFF0B8', '#FFD27A', '#F2B26A', '#6FB4C4'); HZ = srgb('#F2E8CC')
W2, D2, H2 = 3.1, 1.9, 2.55          # crate: width (x), depth (y), height; opening faces -y
wood = lambda: mat('crate', '#C08E54', .85, var=.25, vscale=1.6, bump=.35, bscale=9, stretch=(1, 1, 3)); wood2 = lambda: mat('crate2', '#A06E3A', .85, var=.22, bump=.3, bscale=9); inside = lambda: mat('cratein', '#8A5E34', .9, var=.25, bump=.3)
def panel(w, h, slats=5, vertical=False):
    """a plank wall in the xz plane, centred, thickness along y"""
    g = Geo(); n = slats
    for i in range(n): g.box((0, 0, -h / 2 + (i + .5) * h / n), (w, .09, h / n - .035), wood(), bev=.02)
    for sx in (-1, 1): g.box((sx * (w / 2 - .11), -.07, 0), (.22, .09, h), wood2(), bev=.02)
    for sz in (-1, 1): g.box((0, -.07, sz * (h / 2 - .11)), (w, .085, .22), wood2(), bev=.02)
    for sx in (-1, 1):
        for sz in (-1, 1): g.ball((sx * (w / 2 - .11), -.125, sz * (h / 2 - .11)), .035, mat('nail', '#5A5550', .4, .7), 8, 6)
    return g.done('panel')
def crate(loc=(0, 0, 0), front=True, label=True, name='cr'):
    """returns dict root/front; root pivots at the crate centre so it can be turned over"""
    R = empty(name, (loc[0], loc[1], loc[2] + H2 / 2)); g = Geo(); g.box((0, 0, -H2 / 2 + .05), (W2, D2, .10), inside(), bev=.02); g.box((0, 0, H2 / 2 - .05), (W2 + .06, D2 + .06, .10), wood(), bev=.02)
    for sx in (-1, 1):
        for i in range(5): g.box((sx * (W2 / 2 - .045), 0, -H2 / 2 + (i + .5) * H2 / 5), (.09, D2, H2 / 5 - .03), wood(), bev=.02)
        for sy in (-1, 1): g.box((sx * (W2 / 2 + .03), sy * (D2 / 2 - .1), 0), (.09, .2, H2), wood2(), bev=.02)
    for i in range(5): g.box((0, D2 / 2 - .045, -H2 / 2 + (i + .5) * H2 / 5), (W2, .09, H2 / 5 - .03), inside(), bev=.02)
    obj(g.done('box'), parent=R); C = {'root': R}
    hinge = empty('hinge', (0, -D2 / 2, -H2 / 2), R); C['hinge'] = hinge; f = obj(panel(W2, H2), (0, 0, H2 / 2), parent=hinge); C['front'] = f
    if label: C['paint'] = text3d('PAINT', (0, -.10, .12), .98, mat('stencil', '#7A1F18', .8, var=.1), parent=f, ext=.015)
    f.hide_render = not front
    if label: C['paint'].hide_render = not front
    return C
def sitpose(P, t, ph=0):
    """sitting with the knees up, arms round them"""
    for k, s in (('L', 1), ('R', -1)): P['leg' + k].rotation_euler = (-1.62, s * .16, 0); P['arm' + k].rotation_euler = (-1.0, s * .30, 0); P['fore' + k].rotation_euler = (-.55, -s * .35, 0)
    P['hip'].location.z = .16 + .008 * math.sin(t * 2.4 + ph); P['hip'].rotation_euler = (-.05, 0, 0); P['neck'].rotation_euler = (.05 + .02 * math.sin(t * 2), .03 * math.sin(t * 1.3), .06 * math.sin(t * .9))
def reg(loc=(0, 0, 0), rz=0, sc=1.0, suit=False):
    P = person('reg', '#2F3B52' if suit else '#E2A32E', '#2F3B52' if suit else '#2F6B4F', None, loc, rz, sc, tie=suit); hair(P, '#7A4A22'); return P
def tinfoil(): return mat('tin', '#D5D7D6', .25, .85)
def can(col='#3E8E7E'): g = Geo(); g.tube((0, 0, 0), (0, 0, .34), .14, .14, tinfoil(), 18); g.tube((0, 0, .04), (0, 0, .30), .146, .146, mat('lab' + col, col, .6), 18); return g.done('can')
def bottle(): g = Geo(); gl = mat('glass', '#5E9B7A', .1, var=.05, coat=1); g.tube((0, 0, 0), (0, 0, .42), .13, .13, gl, 18); g.tube((0, 0, .42), (0, 0, .56), .13, .05, gl, 18); g.tube((0, 0, .56), (0, 0, .72), .05, .05, gl, 14); return g.done('bottle')
def floor(col, rough=.9, name='floor', col2=None, bump=.3, bscale=9): g = Geo(); g.add([(-90, -60, 0), (90, -60, 0), (90, 160, 0), (-90, 160, 0)], [[0, 1, 2, 3]], mat(name, col, rough, var=.2, vscale=.5, bump=bump, bscale=bscale, col2=col2)); obj(g.done(name))
def drop(o, t, a, z, h=3.2, d=.28):
    q = u(t, a, a + d); o.hide_render = q <= 0; b = max(0, 1 - abs(t - a - d) * 7) if t > a else 0; o.location.z = z + h * (1 - q) ** 2; o.scale = (1 + .10 * b, 1 + .10 * b, 1 - .16 * b)
# ---------- 1 hook: the lid closes on him and says PAINT
def warehouse():
    Lk.sky(DAY); Lk.sun(-50, 40, 3.0, '#FFE4B8'); K.fog(.012, 14, srgb('#EBD9B4')); floor('#B9A88C', name='conc'); g = Geo(); wl = mat('wall', '#8FA9A6', .9, var=.12, bump=.15); g.box((0, 7, 9), (40, .3, 18), wl)
    for x in range(-18, 19, 4): g.box((x, 6.75, 9), (.35, .3, 18), mat('wall2', '#7A9490', .9))
    g.box((0, 6.7, 7.2), (40, .4, .5), mat('beam', '#C8583C', .7, var=.12)); obj(g.done('wh')); r = random.Random(5); cr = panel(1.7, 1.5, 4)
    for i in range(9):
        x = r.choice((-1, 1)) * r.uniform(3.6, 8); y = r.uniform(2.5, 5.4); g = Geo(); g.box((0, 0, .8), (1.7, 1.5, 1.6), wood(), bev=.04); [g.box((0, -.77, z), (1.7, .06, .2), wood2(), bev=.02) for z in (.15, 1.45)]; [g.box((s * .75, -.77, .8), (.2, .07, 1.6), wood2(), bev=.02) for s in (-1, 1)]; o = obj(g.done('b'), (x, y, 1.6 * (i % 3 == 2)), (0, 0, r.uniform(-.2, .2)))
def b_hook():
    warehouse(); A['c'] = crate(); A['p'] = reg((0, .22, .10), 0, .98); A['m'] = obj(can(), (-1.05, -.45, .10)); A['m2'] = obj(bottle(), (1.12, -.45, .10)); Lk.area((1.5, -9, 6), (0, 0, 1.4), 750, 4, '#FFEBD0'); Lk.point((0, -.6, 2.25), 26, '#FFD9A0', .3)
def f_hook(t):
    P = A['p']; k = u(t, 2.05, 2.42) ** 2.2; bo = .10 * math.exp(-max(0, t - 2.42) * 7) * abs(math.sin((t - 2.42) * 16)) if t > 2.42 else 0; A['c']['hinge'].rotation_euler.x = 1.62 * (1 - k) + bo; rest(P, 'idle', t, 0, 'smile' if t < 1.6 else 'worry', (0, .05) if t < 1.7 else (0, -.5)); sitpose(P, t); w = sm(u(t, .15, .45)) * (1 - sm(u(t, 1.5, 1.8))); P['armR'].rotation_euler = (lerp(-1.0, -.5, w), lerp(-.3, -2.2 + .25 * math.sin(t * 15), w), 0); P['foreR'].rotation_euler = (lerp(-.55, -.2, w), .35 * w * math.sin(t * 15), 0)
    s = .10 * math.exp(-max(0, t - 2.42) * 6) * (t > 2.42); P['root'].hide_render = False; aim(cam, (.25 - .1 * t + s * math.sin(t * 70), -8.6 + .42 * min(t, 2.4), 2.15 + s * math.cos(t * 60)), (0, 0, 1.05), .25 * s * math.sin(t * 50), 25)
def b_hookb():   # stronger first second: the crate drops in, thud, dust
    b_hook(); g = Geo(); dm = mat('dust', '#CDBD9B', 1, var=.04, emit=.10); [g.ball((dx, dy, dz), rr, dm, 20, 14) for dx, dy, dz, rr in ((0, 0, 0, .75), (.6, .1, .05, .5), (-.55, -.1, 0, .55), (.1, .2, .5, .5), (-.2, -.3, .35, .42))]; m = g.done('dust'); r = random.Random(9); A['du'] = [(obj(m), (i / 34) * 2 * math.pi + r.uniform(-.08, .08), r.uniform(.6, 1.3)) for i in range(34)]
def f_hookb(t):
    f_hook(t); P = A['p']; q = t / .22; dz = 1.75 * (1 - q * q) if q < 1 else .16 * math.exp(-(t - .22) * 9) * abs(math.sin((t - .22) * 17)); C = A['c']['root']
    if 'z0' not in A: A['z0'] = (C.location.z, P['root'].location.z, .10, .10)
    a = A['z0']; C.location.z = a[0] + dz; hop = 0 if q < 1 else .55 * max(0, math.sin((t - .22) * 9.5)) * (t < .55); P['root'].location.z = a[1] + dz + .45 * hop; tl_ = 0
    for k, o, ph in (('m', A['m'], 1.0), ('m2', A['m2'], .75)): o.location.z = .10 + dz + hop * ph; o.rotation_euler.y = (1 if k == 'm' else -1) * .5 * hop
    face(P, 'shock' if t < .75 else 'smile' if t < 1.6 else 'worry', (0, .05) if t < 1.7 else (0, -.5), 0)
    for o, an, sp in A['du']: e = u(t, .20, 1.0); o.hide_render = not 0 < e < 1; d = 1.5 + 1.9 * sp * (1 - (1 - e) ** 3); o.location = (d * math.cos(an) * 1.05, d * math.sin(an) * .8, .12 + .45 * e * sp); o.scale = ((.10 + .17 * e * sp) * (1 - e ** 2),) * 3; o.rotation_euler = (0, 0, an * 3)
    s = .13 * math.exp(-max(0, t - .22) * 8) * (t > .22); cam.location.z += s * math.cos(t * 70); cam.location.x += .6 * s * math.sin(t * 55)
# ---------- 2 stuck in London
def london():
    Lk.sky(GREY); Lk.sun(-40, 38, 1.7, '#E8EEF2'); K.fog(.010, 16, srgb('#C9D0D2')); floor('#8B9094', .35, 'wet', '#6F767B', .25, 14); g = Geo(); br = mat('brick', '#9A5A48', .9, var=.2, bump=.3, bscale=12); br2 = mat('brick2', '#7D5A50', .9, var=.2, bump=.3, bscale=12); wn = mat('win', '#4C6E7C', .1, coat=1); wh = mat('trimw', '#EFE9DC', .7)
    for i, x in enumerate((-9.6, -5.4, 4.6, 8.8)):
        h = (6.6, 8.2, 7.6, 6.2)[i]; g.box((x, 7, h / 2), (4.1, 3, h), br if i % 2 else br2, bev=.05); g.box((x, 5.45, h), (4.3, .3, .3), wh, bev=.03)
        for c in (-1.2, 0, 1.2):
            for z in np.arange(1.6, h - .8, 1.9): g.box((x + c, 5.47, z), (.72, .08, 1.1), wh, bev=.02); g.box((x + c, 5.43, z), (.58, .08, .95), wn, bev=.01)
    st = mat('stone', '#D9C08E', .85, var=.15, bump=.2); g.box((-.4, 26, 8), (3.4, 3.4, 16), st, bev=.1); g.box((-.4, 26, 17.6), (3.9, 3.9, 3.6), st, bev=.1); g.tube((-.4, 26, 19.4), (-.4, 26, 24), 2.4, .1, mat('roofg', '#4E6B63', .7), 4); g.tube((-.4, 24.02, 17.6), (-.4, 23.95, 17.6), 1.5, 1.5, mat('clockf', '#FFF6DC', emit=.9), 28); g.box((-.4, 23.9, 18.1), (.14, .05, 1.1), mat('pupil', '#120F0E')); g.box((0, 23.9, 17.6), (.8, .05, .14), mat('pupil', '#120F0E'))
    rd = mat('pbox', '#C8302A', .35, var=.05, coat=.5); g.box((3.0, 2.6, 1.6), (1.3, 1.3, 3.2), rd, bev=.06); g.box((3.0, 1.93, 1.75), (.95, .05, 2.2), wn, bev=.01); [g.box((3.0 + d, 1.89, 1.75), (.06, .05, 2.2), rd) for d in (-.24, .0, .24)]; [g.box((3.0, 1.89, z), (.95, .05, .06), rd) for z in (1.0, 1.5, 2.0, 2.5)]; g.ball((3.0, 2.6, 3.2), (.66, .66, .25), rd, 20, 8); obj(g.done('lon'))
def b_stuck():
    london(); A['p'] = reg((-.55, -1.2, 0), .1, 1.05); g = Geo(); g.tube((0, 0, -1.9), (0, 0, 1.9), .035, .035, mat('jav', '#E9E4D6', .4), 8); g.tube((0, 0, 1.9), (0, 0, 2.3), .05, .004, tinfoil(), 8); g.tube((0, 0, -.2), (0, 0, .2), .05, .05, mat('grip', '#C8302A', .8), 8); A['j'] = obj(g.done('jav'), (-1.75, -1.15, 1.95), (0, .05, 0)); A['ra'] = []; g = Geo(); g.tube((0, 0, 0), (.02, 0, .36), .009, .009, mat('rain', '#DCE8EE', .2, emit=.35), 4, False); me = g.done('rain'); r = random.Random(1); A['ra'] = [(obj(me), r.uniform(-6, 6), r.uniform(-5, 6), r.random()) for i in range(170)]
    A['co'] = []; g = Geo(); g.tube((0, 0, -.02), (0, 0, .02), .09, .09, mat('coin', '#D9A63A', .3, .9), 16); A['co'] = [obj(g.done('coin')) for i in range(2)]; g = Geo(); g.ball((.10, 0, 0), (.13, .05, .17), mat('pocket', '#F4EDE0', .9), 10, 8); pk = g.done('pk'); A['pk'] = [obj(pk, (s * .34 - .1, -.05, .12), parent=A['p']['hip']) for s in (-1, 1)]
    R = empty('bub'); A['b'] = R; g = Geo(); wb = mat('bub', '#FFFDF6', .8, emit=.28); g.ball((0, .1, 0), (1.45, .12, 1.12), wb, 34, 18); [g.ball((-1.05 - .33 * i, .1, -1.15 - .30 * i), (.20 - .06 * i, .06, .20 - .06 * i), wb, 14, 10) for i in range(2)]; obj(g.done('bub'), parent=R); obj(cake(), (0, -.18, -.72), sc=.62, parent=R); R.location = (1.55, -1.6, 4.35); Lk.area((2, -11, 7), (0, -1, 1.8), 1000, 6, '#FFF3E2')
def cake():
    g = Geo(); g.tube((0, 0, 0), (0, 0, .06), 1.15, 1.15, mat('plate', '#E8EEF0', .3, coat=.5), 30); pk = mat('ice', '#F2A7B5', .5, var=.05, coat=.3); sp = mat('sponge', '#E9C27A', .9, var=.15); g.tube((0, 0, .06), (0, 0, .75), .95, .95, sp, 32); g.tube((0, 0, .62), (0, 0, .84), .985, .985, pk, 32); g.tube((0, 0, .84), (0, 0, 1.32), .60, .60, sp, 28); g.tube((0, 0, 1.2), (0, 0, 1.42), .635, .635, pk, 28)
    for i in range(12): a = 2 * pi * i / 12; g.ball((.98 * math.cos(a), .98 * math.sin(a), .60), (.13, .13, .15), pk, 10, 8)
    for i in range(3): a = 2 * pi * i / 3 + .5; x, y = .33 * math.cos(a), .33 * math.sin(a); g.tube((x, y, 1.4), (x, y, 1.82), .055, .055, mat(f'cn{i}', ('#4A9BD0', '#F2C230', '#5EA36A')[i], .6), 10); g.ball((x, y, 1.95), (.06, .06, .12), mat('flame', '#FFB030', emit=7), 10, 8)
    return g.done('cake')
def f_stuck(t):
    P = A['p']; rest(P, 'idle', t, 0, 'worry', (.1, -.5) if t < 3.0 else (.7, .8)); k = sm(u(t, 1.7, 2.1)); q = sm(u(t, 3.1, 3.4)); 
    for i, (s, a) in enumerate(((1, 'L'), (-1, 'R'))): P['arm' + a].rotation_euler = (.0, s * lerp(.14, .75, k * (1 - q)), 0); P['fore' + a].rotation_euler = (-.2, s * .9 * k * (1 - q), 0); A['pk'][i].scale = (max(.001, k),) * 3
    P['neck'].rotation_euler = (lerp(.16 * k, -.22, q), 0, lerp(0, .45, q))
    for i, o in enumerate(A['co']): a = 2.05 + .12 * i; h = t - a; o.hide_render = h < 0; z = max(.04, 1.0 - 4.9 * h * h) if h < .45 else .04 + .25 * abs(math.sin((h - .45) * 9)) * math.exp(-(h - .45) * 5); o.location = (-.55 + (.55 + .5 * h * (h < 1) + .5 * (h >= 1)) * (1 if i else -1), -1.65, z); o.rotation_euler = (h * 14 * (h < .8), .3, 0)
    b = sm(u(t, 3.25, 3.6)); A['b'].scale = (max(.001, b * (1 + .12 * math.exp(-max(0, t - 3.5) * 6) * math.sin((t - 3.5) * 22) * (t > 3.5))),) * 3; A['b'].location.z = 4.35 + .05 * math.sin(t * 2.2)
    for o, x, y, h in A['ra']: z = ((h - t * 1.6) % 1) * 8; o.location = (x, y, z)
    zz = sm(u(t, 2.9, 3.7)); aim(cam, (.2, lerp(-10.4, -12.0, zz), lerp(2.0, 2.4, zz)), (lerp(-.25, .25, zz), 0, lerp(2.0, 2.75, zz)), 0, 25)
# ---------- 3 the crate gets built and packed
def workshop():
    Lk.sky(DAY); Lk.sun(-58, 42, 3.4, '#FFE0AE'); K.fog(.012, 14, srgb('#EBD0A4')); floor('#B98F5C', .8, 'planks', '#A87A48', .4, 6); g = Geo(); wl = mat('wallw', '#D9B98A', .9, var=.14, bump=.2, stretch=(3, 3, .5)); g.box((0, 5.2, 9), (30, .3, 18), wl); rk = mat('rack', '#7A4E2A', .85, var=.2)
    g.box((-4.2, 4.95, 3.9), (3.6, .12, 2.6), rk, bev=.04); mt = mat('metal', '#77797A', .35, .9); rd = mat('redp', '#C8402F', .5)
    for i, x in enumerate((-5.4, -4.7, -4.0, -3.3)): g.tube((x, 4.8, 3.2), (x, 4.8, 4.2), .06, .05, rd if i % 2 else rk, 10); g.box((x, 4.8, 4.4), (.45, .16, .22) if i % 2 else (.12, .12, .8), mt, bev=.03)
    g.box((4.6, 4.95, 4.4), (2.8, .1, 2.6), mat('trimw', '#EFE9DC', .7), bev=.03); g.box((4.6, 4.88, 4.4), (2.4, .1, 2.2), mat('skyw', '#BFE0E6', emit=1.1)); g.box((4.6, 4.8, 4.4), (.12, .1, 2.2), mat('trimw', '#EFE9DC')); g.box((4.6, 4.8, 4.4), (2.4, .1, .12), mat('trimw', '#EFE9DC')); obj(g.done('ws'))
def b_build():
    workshop(); c = crate(label=False); A['c'] = c; c['front'].hide_render = True; A['f'] = person('john', '#B5503C', '#3B4652', None, (2.32, -1.5, 0), -.35, 1.0); hair(A['f'], '#2E2320'); g = Geo(); g.tube((0, 0, -.1), (0, 0, .62), .035, .04, mat('grip2', '#A06E3A', .7), 8); g.box((0, 0, .66), (.42, .15, .16), mat('metal', '#77797A', .35, .9), bev=.02); obj(g.done('ham'), (0, -.03, -.33), (1.5, 0, 0), parent=A['f']['foreL'])
    A['p'] = reg((-2.3, -1.5, 0), .35, 1.05); A['it'] = [obj(can(k), (x, -.35, .1), sc=1.3) for k, x in (('#3E8E7E', -1.1), ('#C8583C', -.68), ('#E0A63A', -.9))]; g = Geo(); bl = mat('blanket', '#4A72B0', .95, var=.2, bump=.4, bscale=18); [g.box((0, 0, .09 + .17 * i), (1.0, .8, .16), bl if i % 2 == 0 else mat('blanket2', '#EDE6D6', .95), bev=.07) for i in range(3)]; A['bl'] = obj(g.done('bl'), (.12, -.2, .1)); A['bo'] = obj(bottle(), (1.0, -.45, .1), sc=1.55)
    ye = mat('tapew', '#FFFFFF', .5, emit=.55); g = Geo(); g.box((0, 0, 0), (W2, .05, .09), ye); [g.box((s * W2 / 2, 0, 0), (.07, .05, .34), ye) for s in (-1, 1)]; A['m1'] = obj(g.done('m1'), (0, -1.25, 2.95)); A['t1'] = text3d('5 FEET', (0, -1.27, 3.36), .72, ye, ext=.03); g = Geo(); g.box((0, 0, 0), (.09, .05, H2 / 1.15), ye); [g.box((0, 0, s * H2 / 2.3), (.34, .05, .07), ye) for s in (-1, 1)]; A['m2'] = obj(g.done('m2'), (1.22, -1.1, H2 / 2 + .02)); A['t2'] = text3d('3 FEET', (.02, -1.12, H2 / 2 - .05), .60, ye, ext=.03); Lk.area((1, -11, 7), (0, 0, 1.6), 1000, 6, '#FFEBD0')
def f_build(t):
    k = sm(u(t, .05, .35)); b = 1 + .12 * math.exp(-max(0, t - .3) * 6) * math.sin(t * 24); A['c']['root'].scale = (k * b, k * b, k / b) if t < 1.2 else (1, 1, 1); F = A['f']; ham = t < 2.0; rest(F, 'idle', t, 0, 'effort' if ham else 'smile', (-.7, -.1)); w = max(0, math.sin(t * 13)); F['armL'].rotation_euler = (lerp(-.9, -2.3, w) if ham else .05, .1, 0)
    if ham: F['foreL'].rotation_euler = (-.5, 0, 0)
    m = sm(u(t, 1.75, 2.05)); n = sm(u(t, 2.45, 2.7)); out = 1 - sm(u(t, 3.6, 3.85)); 
    for o, q in ((A['m1'], m), (A['t1'], m), (A['m2'], n), (A['t2'], n)): o.scale = (max(.001, q * out),) * 3
    for i, o in enumerate(A['it']): drop(o, t, 4.0 + .16 * i, .1 + (.44 if i == 2 else 0)); o.scale = [1.3 * x for x in o.scale]
    drop(A['bl'], t, 5.0, .1); drop(A['bo'], t, 6.0, .1, d=.34); A['bo'].scale = [1.55 * x for x in A['bo'].scale]; e = sm(u(t, 6.7, 7.05)); P = A['p']; rest(P, 'idle', t, .5, 'smile' if t < 6.6 else 'worry', (.8, -.2) if t < 6.9 else (0, 0)); P['armR'].rotation_euler = (-1.15 * (3.8 < t < 6.6), -.2, 0); P['root'].rotation_euler.z = lerp(.45, .05, e)
    if t > 6.8: face(F, 'worry', (-.9, 0))
    z = sm(u(t, 3.6, 4.3)); z2 = sm(u(t, 6.6, 7.2)); aim(cam, (lerp(.1, 0, z), lerp(-12.6, -10.6, z), 2.5), (lerp(0, -.25, z2), 0, lerp(2.15, 1.75, z)), 0, 25)
# ---------- 4 the label
def b_label():
    warehouse(); A['c'] = crate(); f = A['c']['front']; A['c']['paint'].location = (0, -.12, .55); A['c']['paint'].scale = (.78,) * 3; ink = mat('ink', '#2B2320', .8); A['a'] = text3d('SUPREME SHOE CO.', (0, -.12, -.12), .315, ink, parent=f, ext=.012); g = Geo(); [g.tube((-.62 + .42 * i, 0, 0), (-.62 + .42 * i, -.02, 0), .001, .001, ink, 6) for i in range(1)]; R = empty('stamp', (0, -.16, -.68), f); A['s'] = R; rd = mat('stampr', '#B3261E', .7, var=.12); g = Geo(); [g.box((0, 0, s * .24), (2.35, .02, .05), rd) for s in (-1, 1)]; [g.box((s * 1.16, 0, 0), (.05, .02, .53), rd) for s in (-1, 1)]; obj(g.done('st'), parent=R); text3d('CASH ON DELIVERY', (0, -.01, 0), .28, rd, parent=R, ext=.01)
    A['e'] = [];  # two eyes peeking between the planks
    for sx in (-1, 1): e = Geo(); e.ball((0, 0, 0), (.115, .05, .115), mat('eye', '#FFFFFF', .15), 16, 12); eo = obj(e.done('e'), (sx * .16, -.075, 1.02), parent=f); p = Geo(); p.ball((0, 0, 0), (.05, .03, .055), mat('pupil', '#120F0E', .1), 12, 8); A['e'].append((eo, obj(p.done('p'), (0, -.045, 0), parent=eo)))
    Lk.area((1, -10, 6), (0, 0, 1.4), 900, 5, '#FFEBD0')
def pop(o, t, a, s=1.0): k = sm(u(t, a, a + .14)); o.scale = (max(.001, s * (k + 1.0 * k * (1 - u(t, a + .05, a + .22)))),) * 3
def f_label(t):
    pop(A['c']['paint'], t, .75, .78); pop(A['a'], t, 1.75); k = u(t, 3.55, 3.70); A['s'].scale = (max(.001, lerp(2.6, 1, sm(k)) if k > 0 else .001),) * 3; A['s'].rotation_euler.y = -.07; bl = 1 if 1.35 < t % 2.6 < 1.45 else 0; op = sm(u(t, 2.55, 2.75)); 
    for eo, p in A['e']: eo.scale = (1, 1, max(.02, op * (1 - .95 * bl))); eo.hide_render = op < .05; p.location.x = .055 * (1 if t < 3.2 else -1 if t < 3.6 else .0); p.location.z = -.03 * (t > 3.6)
    sh = .06 * math.exp(-max(0, t - 3.68) * 7) * (t > 3.68); aim(cam, (.15 - .05 * t + sh * math.sin(t * 70), -9.4 + .30 * t, 2.05 + sh * math.cos(t * 60)), (.0, 0, 1.15), 0, 25)
# ---------- 5 plane over Paris
def airliner(nm='pl'):
    R = empty(nm); wh = mat('plw', '#F7F5EE', .3, var=.03, coat=.5); rd = mat('plr', '#D8432F', .35, var=.05, coat=.4); wn = mat('win', '#4C6E7C', .1, coat=1); mt = mat('metal', '#77797A', .35, .9); g = Geo(); g.tube((-3.6, 0, 0), (2.6, 0, 0), .62, .62, wh, 26); g.ball((-3.6, 0, 0), (1.05, .62, .62), wh, 22, 14); g.tube((2.6, 0, 0), (4.9, 0, .38), .62, .10, wh, 24); g.box((-.2, 0, .10), (7.4, 1.26, .16), rd, bev=.06)
    for sy in (-1, 1):
        g.add([(-1.3, sy * .4, -.18), (.7, sy * .4, -.18), (2.5, sy * 4.9, .12), (1.7, sy * 4.9, .12), (-1.3, sy * .4, -.30), (.7, sy * .4, -.30), (2.5, sy * 4.9, .06), (1.7, sy * 4.9, .06)], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 3, 7, 4], [1, 5, 6, 2], [3, 2, 6, 7]], wh); g.add([(3.9, sy * .1, .42), (4.7, sy * .1, .42), (5.3, sy * 1.7, .55), (4.9, sy * 1.7, .55), (3.9, sy * .1, .34), (4.7, sy * .1, .34), (5.3, sy * 1.7, .50), (4.9, sy * 1.7, .50)], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 3, 7, 4], [1, 5, 6, 2]], wh)
        for y in (1.7, 3.1): g.tube((-.25 + .36 * (y - 1.7) * 1, sy * y, -.50), (.95 + .36 * (y - 1.7), sy * y, -.50), .24, .17, mt, 16)
        [g.ball((x, sy * .60, .26), (.09, .04, .11), wn, 8, 6) for x in np.arange(-3.0, 2.7, .42)]
    g.add([(3.5, -.06, .45), (4.8, -.06, .45), (5.5, -.06, 2.2), (4.9, -.06, 2.2), (3.5, .06, .45), (4.8, .06, .45), (5.5, .06, 2.2), (4.9, .06, 2.2)], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 3, 7, 4], [1, 5, 6, 2], [3, 2, 6, 7]], rd); g.box((-4.25, 0, .24), (.34, .82, .20), wn, bev=.06); obj(g.done('plane'), parent=R); return R
def cloud(seed, s=1): r = random.Random(seed); g = Geo(); m = mat('cloud', '#FFFFFF', 1, var=.02, emit=.35); [g.ball((r.uniform(-1.6, 1.6), r.uniform(-.5, .5), r.uniform(-.1, .5)), r.uniform(.55, 1.0), m, 16, 10, rough=.2, seed=i) for i in range(8)]; return g.done('cloud')
def b_paris():
    Lk.sky(DAY); Lk.sun(-50, 36, 4.2, '#FFE4B8'); K.fog(.004, 24, HZ); floor('#8FB05E', name='grass'); g = Geo(); ir = mat('iron', '#8A5F42', .6, .3, var=.15); H = 15; lv = [(0, 3.4), (3.6, 2.0), (7.4, 1.05), (15, .16)]
    for (z0, w0), (z1, w1) in zip(lv, lv[1:]):
        for sx in (-1, 1):
            for sy in (-1, 1): g.tube((sx * w0, sy * w0, z0), (sx * w1, sy * w1, z1), .30 * (1 - z0 / 22), .30 * (1 - z1 / 20), ir, 6)
        n = 4 if z0 < 7 else 7
        for i in range(n):
            a, b = i / n, (i + 1) / n; wa, wb = w0 + (w1 - w0) * a, w0 + (w1 - w0) * b; za, zb = z0 + (z1 - z0) * a, z0 + (z1 - z0) * b
            for sy in (-1, 1): g.tube((-wa, sy * wa, za), (wb, sy * wb, zb), .07, .07, ir, 5); g.tube((wa, sy * wa, za), (-wb, sy * wb, zb), .07, .07, ir, 5)
    g.box((0, 0, 3.6), (4.9, 4.9, .4), ir, bev=.05); g.box((0, 0, 7.4), (2.7, 2.7, .35), ir, bev=.05); g.tube((0, 0, 15), (0, 0, 16.6), .08, .03, ir, 8); obj(g.done('eif'), (3.2, 12, 0)); g = Geo(); r = random.Random(3); bg = mat('par', '#E9DCC2', .85, var=.1); rf = mat('parr', '#6F7F8C', .7, var=.1)
    for i in range(16): x = -22 + i * 3; 
    for i in range(16):
        x = -23 + i * 3; h = r.uniform(3.0, 4.6); g.box((x, 25, h / 2), (2.8, 3, h), bg, bev=.05); g.box((x, 25, h + .45), (2.6, 2.7, .9), rf, bev=.25); [g.box((x + c, 23.45, z), (.42, .06, .75), mat('win', '#4C6E7C')) for c in (-.8, 0, .8) for z in (1.0, 2.2)]
    obj(g.done('par')); A['pl'] = airliner(); A['cl'] = [(obj(cloud(i), sc=s), x, y, z) for i, (x, y, z, s) in enumerate(((-7, 22, 13, 1.5), (9, 26, 15, 1.7), (-3, 30, 17.5, 1.4), (12, 18, 9, 1.0)))]
def f_paris(t):
    x = lerp(9.5, -4.0, u(t, 0, 2.1)); A['pl'].location = (x, 3.5, 6.6 - .42 * t + .06 * math.sin(t * 5)); A['pl'].rotation_euler = (.05 * math.sin(t * 2), .06, 0); A['pl'].scale = (.92,) * 3
    for o, a, y, z in A['cl']: o.location = (a + .25 * t, y, z)
    aim(cam, (.3, -14.5, 4.6), (.3 - .12 * t, 6, 6.5), 0, 25)
# ---------- 6 Bombay, upside down, cutaway
def b_bombay():
    Lk.sky(HOT); Lk.sun(-48, 52, 5.6, '#FFD890'); K.fog(.006, 20, srgb('#FFE2A6')); floor('#C9B393', .9, 'tarmac', '#B59C78', .3, 14); A['c'] = crate(label=True); A['c']['front'].hide_render = True; A['c']['paint'].hide_render = True; text3d('PAINT', (W2 / 2 + .09, 0, 0), .6, mat('stencil', '#7A1F18'), rot=(pi / 2, 0, pi / 2), parent=A['c']['root']); A['p'] = reg((0, .22, -H2 / 2 + .10), 0, .98); A['p']['root'].parent = A['c']['root']
    A['pl'] = airliner(); A['pl'].location = (-3.0, 13, 2.0); g = Geo(); [g.tube((x, y, .9), (x, y, .32), .10, .10, mat('metal', '#77797A', .35, .9), 8) for x, y in ((-6, 13), (-2.6, 12), (-2.6, 14))]; [g.tube((x, y - .14, .32), (x, y + .14, .32), .32, .32, mat('tire', '#25211F', .85), 18) for x, y in ((-6, 13), (-2.6, 12), (-2.6, 14))]; obj(g.done('gear'))
    for x, y, h in ((6.6, 9, 7.5), (9.6, 13, 9), (-10, 17, 8.5)):
        g = Geo(); tr = mat('palmt', '#A67B4E', .9, var=.25, bump=.5, bscale=5); lf = mat('palm', '#5E8A3A', .8, var=.2); n = 9; P = [(1.0 * (i / n) ** 2, 0, h * i / n) for i in range(n + 1)]; [g.tube(P[i], P[i + 1], .26 - .012 * i, .25 - .012 * i, tr, 10) for i in range(n)]
        for k in range(11): 
            a = 2 * pi * k / 11; Q = [(1.0 + math.cos(a) * r, math.sin(a) * r, h + .55 * r - .30 * r * r) for r in (0, .8, 1.6, 2.4, 3.1)]
            for i in range(4): w0, w1 = (.12, .38, .42, .28)[i], (.38, .42, .28, .02)[i]; nx, ny = -math.sin(a), math.cos(a); g.add([(Q[i][0] - nx * w0, Q[i][1] - ny * w0, Q[i][2]), (Q[i][0] + nx * w0, Q[i][1] + ny * w0, Q[i][2]), (Q[i + 1][0] + nx * w1, Q[i + 1][1] + ny * w1, Q[i + 1][2]), (Q[i + 1][0] - nx * w1, Q[i + 1][1] - ny * w1, Q[i + 1][2])], [[0, 1, 2, 3]], lf)
        obj(g.done('palm'), (x, y, 0), (0, 0, x))
    g = Geo(); g.ball((0, 0, 0), 1.7, mat('sunb', '#FFE9A0', emit=7), 28, 18); obj(g.done('sun'), (3.4, 60, 26), sc=1.9); A['sw'] = Spray(26, 8, .035, '#9FD4E6'); A['m'] = obj(can('#C8583C'), (0, 0, 0)); A['bo'] = obj(bottle(), (0, 0, 0)); A['w'] = [person('h%d' % i, '#F0E9D8', '#7A6A52', None, (0, 0, 0), 0, 1.0, skin='#C98F62') for i in range(1)]; hair(A['w'][0], '#1E1713'); Lk.area((1.5, -10, 6), (0, 0, 1.4), 900, 5, '#FFE9C4')
def f_bombay(t):
    T0 = 2.75; k = u(t, T0, T0 + .42); a = pi * sm(k); b = .16 * math.exp(-max(0, t - T0 - .42) * 6) * math.sin((t - T0 - .42) * 20) * (t > T0 + .42); R = A['c']['root']; R.rotation_euler.y = -(a + b); R.location.z = H2 / 2 + .75 * math.sin(pi * k) + .02 * (t < .2); P = A['p']; ud = k > .6
    rest(P, 'idle', t, 0, 'worry' if t < T0 else 'shock' if t < T0 + .9 else 'worry', (.4 * math.sin(t * 2), .2) if t < T0 else (0, 0), mouth=(1.0, .9, .55) if .6 < t < T0 else None); sitpose(P, t)
    if ud: P['hip'].rotation_euler.x = .0; P['root'].location.z = -H2 / 2 + .10 + .34 * sm(u(t, T0 + .3, T0 + .6)); P['neck'].rotation_euler = (.12, .10 * math.sin(t * 3), 0); [P['arm' + s].rotation_euler.__setattr__('x', -2.2 + .25 * math.sin(t * 6 + i)) for i, s in enumerate('LR')]; [P['arm' + s].rotation_euler.__setattr__('y', q * 1.0) for s, q in (('L', 1), ('R', -1))]
    else: P['root'].location.z = -H2 / 2 + .10; P['armR'].rotation_euler = (-1.9 + .5 * math.sin(t * 13), -.35, 0); P['foreR'].rotation_euler = (-1.0, 0, 0)
    for o, x, L in ((A['m'], -1.05, .34), (A['bo'], 1.1, .72)):   # they turn with the crate, then drop to the new floor and lie there
        if k < 1: o.rotation_euler = (0, R.rotation_euler.y, 0); q = R.rotation_euler.y; zz = .1 - H2 / 2; o.location = (R.location.x + x * math.cos(q) + zz * math.sin(q), -.55, R.location.z - x * math.sin(q) + zz * math.cos(q))
        else: d = u(t, T0 + .42, T0 + .70) ** 2; bn = .10 * abs(math.sin((t - T0 - .70) * 13)) * math.exp(-max(0, t - T0 - .70) * 6) * (t > T0 + .70); sg = -1 if x > 0 else 1; o.rotation_euler = (0, -pi + (pi / 2) * d * sg, 0); o.location = (-x + (.38 if x > 0 else .12) * d, -.62, lerp(H2 - .1, .1 + .15, d) + bn)
    for o, z, r in A['sw'].O: L = .8; q = ((t + z[0] * L) % L) / L; o.location = (-.55 + 1.1 * z[1], -.55, lerp(1.95, 1.3, q) if not ud else lerp(.95, .15, q)); o.scale = (.03 * (1 - q * .5),) * 3; o.hide_render = not (.7 < t < T0 or t > T0 + .8)
    W_ = A['w'][0]; w = sm(u(t, 1.9, 2.6)); gone = sm(u(t, T0 + .9, T0 + 1.9)); W_['root'].location = (lerp(5.5, 2.35, w) + 4.5 * gone, -.6, 0); rest(W_, 'idle', t, 0, 'effort' if T0 - .2 < t < T0 + .5 else 'calm', (-.8, 0) if gone < .1 else (.8, 0)); W_['root'].rotation_euler.z = lerp(-1.1, 1.3, sm(u(t, T0 + .8, T0 + 1.1))); q = T0 - .3 < t < T0 + .55; [W_['arm' + s].rotation_euler.__setattr__('x', -1.6 if q else .1) for s in 'LR']; mv = (0 < w < 1) or (0 < gone < 1); [W_['leg' + s].rotation_euler.__setattr__('x', sg * .6 * math.sin(t * 11) * mv) for s, sg in (('L', 1), ('R', -1))]
    s = .10 * math.exp(-max(0, t - T0 - .42) * 6) * (t > T0 + .42); aim(cam, (.2 + s * math.sin(t * 70), -10.6 + .22 * t, 2.3 + s * math.cos(t * 60)), (.35, 0, 1.55), .3 * s * math.sin(t * 50), 25)
# ---------- 7 Perth: out of the box
def b_perth():
    warehouse(); g = Geo(); g.box((0, 0, 0), (6.4, .12, 1.5), mat('sign', '#1F7A4D', .5, var=.05), bev=.05); o = obj(g.done('sg'), (0, 6.3, 5.0)); text3d('PERTH, AUSTRALIA', (0, -.08, 0), .66, mat('txt', '#FFFFFF', .6), parent=o); A['c'] = crate(); A['p'] = reg((0, .22, -H2 / 2 + .10), 0, .98); A['p']['root'].parent = A['c']['root']; A['du'] = Spray(70, 4, .05, '#D8C39A'); Lk.area((1.5, -10, 6), (0, 0, 1.4), 900, 5, '#FFEBD0'); Lk.point((0, -.6, 2.25), 26, '#FFD9A0', .3)
def f_perth(t):
    q = u(t, 0, .28); b = max(0, 1 - abs(t - .28) * 7) if t > .1 else 0; R = A['c']['root']; R.location.z = H2 / 2 + 3.4 * (1 - q) ** 2; R.scale = (1 + .06 * b, 1, 1 - .09 * b); A['du'].ring(t, 1.7, .05, 1.6, sm(u(t, .24, .3)) * (1 - sm(u(t, .8, 1.3))), 1.5, (0, -.2)); T1 = 1.75; wob = .05 * abs(math.sin(t * 24)) * (1.05 < t < 1.55); k = u(t, T1, T1 + .32) ** 2; bo = .10 * math.exp(-max(0, t - T1 - .32) * 6) * abs(math.sin((t - T1 - .32) * 14)) * (t > T1 + .32); A['c']['hinge'].rotation_euler.x = 1.57 * k + wob - bo
    P = A['p']; rest(P, 'idle', t, 0, 'worry' if t < T1 + .6 else 'happy', (.7 * math.sin(t * 5), .1) if t < T1 + .7 else (0, .1)); sitpose(P, t); w = sm(u(t, T1 + .45, T1 + 1.0)); 
    if w > 0: P['root'].location = (0, lerp(.22, -2.0, w), lerp(-H2 / 2 + .10, -H2 / 2 + .10, w)); [P['leg' + s].rotation_euler.__setattr__('x', lerp(-1.62, 0, w)) for s in 'LR']; P['hip'].location.z = lerp(.16, .62, w); [(P['arm' + s].rotation_euler.__setattr__('x', lerp(-1.0, 0, w)), P['arm' + s].rotation_euler.__setattr__('y', q2 * lerp(.3, 2.5, w))) for s, q2 in (('L', 1), ('R', -1))]; [P['fore' + s].rotation_euler.__setattr__('x', lerp(-.55, 0, w)) for s in 'LR']; [P['fore' + s].rotation_euler.__setattr__('y', 0) for s in 'LR']
    s = .08 * math.exp(-max(0, t - .28) * 7) * (t > .28); aim(cam, (.2 + s * math.sin(t * 70), -11.6 + .2 * t, 2.4 + s * math.cos(t * 60)), (0, 0, 1.75), 0, 25)
# ---------- 7b the wall
def b_wall():
    Lk.sky(DAY); Lk.sun(-42, 38, 4.6, '#FFE0AE'); K.fog(.005, 22, HZ); floor('#C9965E', .95, 'redearth', '#D9AE74', .5, 6); g = Geo(); ti = mat('tinw', '#A9BDB8', .5, .25, var=.12, stretch=(1, 1, .3)); HX, HR = 0, 1.02; A['HR'] = HR
    # corrugated wall with an arched hole (x in -HR..HR, z up to 2.75), built from strips
    zt = lambda x: 1.72 + math.sqrt(max(0, HR * HR - x * x)) if abs(x) <= HR else 0
    xs = sorted(set([-12 + 24 * i / 160 for i in range(161)] + [-HR, HR] + [HR * math.sin(pi * (i / 40 - .5)) for i in range(41)])); wy = lambda x: .10 * math.sin(x * 9); pg = Geo()
    for x0, x1 in zip(xs, xs[1:]):
        if x1 - x0 < 1e-6: continue
        xm = (x0 + x1) / 2; inn = abs(xm) < HR; g.add([(x0, wy(x0), zt(x0) if inn else 0), (x1, wy(x1), zt(x1) if inn else 0), (x1, wy(x1), 7), (x0, wy(x0), 7)], [[0, 1, 2, 3]], ti, True)
        if inn: pg.add([(x0, wy(x0), 0), (x1, wy(x1), 0), (x1, wy(x1), zt(x1)), (x0, wy(x0), zt(x0))], [[0, 1, 2, 3]], ti, True)
    g.box((0, .1, 7.1), (24.4, .7, .3), mat('roofp', '#B8503A', .6, var=.12), bev=.04); obj(g.done('shed')); text3d('CARGO', (0, -.22, 5.35), 1.25, mat('cargo', '#B8503A', .7), ext=.03); g = Geo(); g.box((0, 4, 3), (9, .2, 7), mat('dark', '#2A221C', 1)); g.box((0, 2, .01), (9, 4, .02), mat('dark2', '#4A3C30', 1)); obj(g.done('in'))
    g = Geo(); m = 22; V = []; pts = [(-HR, 0)] + [(-HR, 1.72)] + [(HR * math.cos(pi - pi * i / m), 1.72 + HR * math.sin(pi - pi * i / m)) for i in range(m + 1)] + [(HR, 1.72), (HR, 0)]; A['pc'] = empty('pc', (0, -.004, 0)); obj(pg.done('cut'), parent=A['pc']); A['pts'] = pts
    g = Geo(); g.ball((0, 0, 0), (.045, .02, .045), mat('cutl', '#2A221C', 1), 8, 6); me = g.done('dot'); N = 80; L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(pts, pts[1:])]; A['dots'] = []
    for i in range(N): s = L[-1] * i / (N - 1); j = max(k for k in range(len(L)) if L[k] <= s); j = min(j, len(pts) - 2); q = (s - L[j]) / max(1e-6, L[j + 1] - L[j]); x = lerp(pts[j][0], pts[j + 1][0], q); z = lerp(pts[j][1], pts[j + 1][1], q); A['dots'].append((obj(me, (x, -.13, z)), x, z))
    g = Geo(); g.box((0, 0, 0), (.05, .02, .9), mat('metal', '#77797A', .35, .9)); [g.box((.045, 0, -.42 + .06 * i), (.05, .02, .03), mat('metal', '#77797A')) for i in range(15)]; A['saw'] = obj(g.done('saw')); A['p'] = reg((0, 1.6, 0), 0, 1.05, suit=True); A['sp'] = Spray(40, 5, .03, '#FFD27A'); g = Geo(); r = random.Random(4); [g.tube((x, y, 0), (x + r.uniform(-.1, .1), y, r.uniform(.3, .7)), .03, .005, mat('drygrass', '#D9B45E', .9), 4) for x, y in [(r.uniform(-7, 7), r.uniform(-3, -.4)) for _ in range(110)] if abs(x) > 1.4]; obj(g.done('gr')); g = Geo(); g.box((0, 0, .42), (1.15, .5, .72), mat('case', '#7A4A2A', .6, var=.12, coat=.2), bev=.08); Lk.area((1, -11, 6), (0, 0, 1.8), 900, 5, '#FFEBD0')
def f_wall(t):
    T1 = 1.75; k = u(t, .15, T1); n = len(A['dots']); cur = int(k * (n - 1)); 
    for i, (o, x, z) in enumerate(A['dots']): o.hide_render = i > cur or t > T1 + .12
    _, x, z = A['dots'][cur]; A['saw'].location = (x, -.12 - .22 * abs(math.sin(t * 26)), z); A['saw'].rotation_euler = (1.57, 0, 0); A['saw'].hide_render = t > T1; [A['sp'].ring(t, .05, z, 1.6, 1 if t < T1 else 0, .2, (x, -.25))]
    f = u(t, T1 + .08, T1 + .55) ** 2; bn = .05 * abs(math.sin((t - T1 - .55) * 14)) * math.exp(-max(0, t - T1 - .55) * 5) * (t > T1 + .55); A['pc'].rotation_euler.x = 1.54 * f - bn; A['pc'].location.y = -.004 - .12 * f; A['pc'].location.z = .10 * f
    P = A['p']; w = sm(u(t, T1 + .75, T1 + 1.75)); P['root'].location = (0, lerp(.75, -1.5, w), .02 * (w < .5)); rest(P, 'idle', t, 0, 'smile' if t > T1 + 1.2 else 'calm', (0, .05)); mv = 0 < w < 1; [P['leg' + s].rotation_euler.__setattr__('x', sg * .55 * math.sin(t * 11) * mv) for s, sg in (('L', 1), ('R', -1))]; ti = sm(u(t, T1 + 1.75, T1 + 2.0)); P['armR'].rotation_euler = (lerp(.1, -1.15, ti), lerp(-.14, .35, ti), 0); P['foreR'].rotation_euler = (lerp(-.2, -1.35, ti), .15 * math.sin(t * 16) * ti, 0); P['neck'].rotation_euler.x = -.08 * ti
    aim(cam, (.25 - .05 * t, -11.4 + .16 * t, 2.35), (.05, 0, 2.0), 0, 25)
# ---------- 8 hitchhiking
def b_hitch():
    Lk.sky(DAY); Lk.sun(-46, 34, 4.8, '#FFD9A0'); K.fog(.0045, 26, srgb('#F6DDB0')); floor('#D08A54', .95, 'redearth2', '#C27644', .55, 5); g = Geo(); g.box((0, 40, .02), (5.4, 220, .04), mat('asph', '#6C6A68', .95, var=.2, bump=.3, bscale=20)); [g.box((0, y, .05), (.16, 1.6, .02), mat('lanew', '#F7F5EE', .7)) for y in range(-20, 120, 4)]; obj(g.done('road')); r = random.Random(8); g = Geo(); bs = mat('bush', '#8A9A5A', .95, var=.3, bump=.6, bscale=5)
    for i in range(46): x = r.choice((-1, 1)) * r.uniform(4.2, 26); y = r.uniform(1, 80); s = r.uniform(.3, .9); g.ball((x, y, s * .5), (s, s, s * .75), bs, 12, 8, rough=.5, seed=i)
    obj(g.done('bushes')); g = Geo(); ye = mat('sgn', '#F2C230', .5); g.tube((0, .05, 0), (0, .05, 2.2), .06, .06, mat('metal', '#77797A', .35, .9), 8); g.box((0, 0, 2.9), (1.35, .07, 1.35), ye, rot=(0, pi / 4, 0), bev=.06); bk = mat('pupil', '#120F0E'); [g.ball(c, q, bk, 14, 10) for c, q in (((-.05, -.06, 2.85), (.20, .03, .30)), ((.13, -.06, 3.18), (.10, .03, .12)), ((-.02, -.06, 2.55), (.30, .03, .07)), ((.13, -.06, 3.33), (.04, .03, .12)))]; g.tube((-.15, -.06, 2.65), (-.50, -.06, 2.48), .06, .02, bk, 8); obj(g.done('roo'), (3.9, 4.5, 0)); A['p'] = reg((-1.9, -1.0, 0), .2, 1.05, suit=True)
    R = empty('ute'); p = mat('carp', '#3E8E9E', .25, var=.04, coat=1); wn = mat('win', '#4C6E7C', .1, coat=1); st = mat('chrome', '#D5D7D6', .2, .95); g = Geo(); g.box((0, 0, .78), (1.95, 4.6, .62), p, bev=.18); g.box((0, .1, 1.40), (1.7, 1.7, .75), p, bev=.24); g.box((0, -.80, 1.45), (1.45, .08, .52), wn, rot=(.35, 0, 0), bev=.03); g.box((0, -2.30, .55), (1.9, .14, .2), st, bev=.05); [g.ball((s * .68, -2.28, .86), (.17, .08, .17), mat('lampglow', '#FFF0C0', emit=5), 14, 8) for s in (-1, 1)]; g.box((0, -2.29, .84), (.85, .06, .22), st, bev=.03)
    for y in (-1.5, 1.5): [g.tube((s * .75, y, .42), (s * .98, y, .42), .42, .42, mat('tire', '#25211F', .85), 22) for s in (-1, 1)]
    obj(g.done('ute'), parent=R); A['u'] = R; A['du'] = Spray(70, 4, .06, '#D9A674'); Lk.area((2, -12, 7), (0, 0, 1.8), 900, 6, '#FFEBD0')
def f_hitch(t):
    P = A['p']; q = u(t, .1, 1.5); y = lerp(46, 1.8, 1 - (1 - q) ** 1.9); A['u'].location = (.75, y, .03 * math.sin(t * 40) * (q < 1)); A['u'].rotation_euler.x = -.03 * math.exp(-max(0, t - 1.5) * 5) * (t > 1.4); A['du'].ring(t, .5, .1, 1.8, 1 if q < 1 else 0, 1.2, (.75, y + 2.6)); k = sm(u(t, 0, .2)); rest(P, 'idle', t, 0, 'smile' if t < 1.4 else 'happy', (.3, .1)); P['armR'].rotation_euler = (-.55, -1.45 - .10 * math.sin(t * 7), 0); P['foreR'].rotation_euler = (-.1, 0, 0); P['root'].rotation_euler.z = -.15; aim(cam, (.5, -11.6 + .3 * t, 2.2), (.35, 3, 2.05), 0, 25)
# ---------- 9 the birthday
def b_bday():
    Lk.sky(DAY); Lk.sun(-50, 40, 3.4, '#FFE4B8'); K.fog(.010, 14, srgb('#F6E2C4')); floor('#C98F5C', .7, 'floorb', '#B97F4E', .25, 6); g = Geo(); wl = mat('wallp', '#F0C9A8', .9, var=.06); g.box((0, 5, 9), (30, .3, 18), wl); [g.box((x, 4.82, 9), (.35, .05, 18), mat('wallp2', '#F6DCC4', .9)) for x in np.arange(-14, 14.1, 1.6)]; g.tube((0, -.2, .0), (0, -.2, 1.1), .18, .18, mat('leg', '#8A5A30', .7), 12); g.tube((0, -.2, 1.05), (0, -.2, 1.2), 1.55, 1.55, mat('cloth', '#FBF6EA', .85), 34); obj(g.done('rm')); obj(cake(), (0, -.2, 1.2), sc=.82); r = random.Random(2)
    fl = ['#D9566B', '#F2C230', '#4A9BD0', '#5EA36A', '#E08A3A']; g = Geo()
    for i in range(15): a = i / 14; x = -5 + 10 * a; z = 6.4 - 1.5 * (1 - (2 * a - 1) ** 2); g.add([(x - .30, 4.5, z), (x + .30, 4.5, z), (x, 4.5, z - .62)], [[0, 1, 2]], mat('fl%d' % (i % 5), fl[i % 5], .8)); g.tube((x - .36, 4.52, z + .02), (x + .36, 4.52, z + .02), .025, .025, mat('string', '#F7F5EE', .8), 5)
    obj(g.done('flags')); A['ba'] = []
    for i, (x, y, z) in enumerate(((-3.1, 2.5, 4.4), (3.0, 2.6, 4.7), (-2.4, 3, 5.4), (2.35, 3, 5.7), (3.7, 2.4, 3.6))): g = Geo(); g.ball((0, 0, 0), (.48, .48, .60), mat('bl%d' % i, fl[i], .3, var=.04, coat=.7), 20, 14); g.tube((0, 0, -.62), (0, 0, -2.2), .012, .012, mat('string', '#F7F5EE'), 4); A['ba'].append((obj(g.done('ba')), x, y, z))
    A['p'] = reg((1.95, .5, 0), -.45, 1.05, suit=True); A['d'] = person('kid', '#D9566B', '#F4EDE0', None, (-1.75, .1, 0), .45, .72); hair(A['d'], '#C98F4A', True); grin(A['d']); grin(A['p']); hatc(A['d'], '#F2C230'); hatc(A['p'], '#4A9BD0'); A['cf'] = [Spray(70, 11 + i, .045, c) for i, c in enumerate(('#F2C230', '#D9566B', '#4A9BD0'))]; Lk.area((1, -10, 7), (0, 0, 1.8), 1000, 6, '#FFF0D8')
def hatc(P, col): g = Geo(); g.tube((0, 0, 1.10), (0, 0, 1.85), .36, .02, mat('ph' + col, col, .6), 20); g.ball((0, 0, 1.88), .09, mat('trimw', '#EFE9DC', .7), 10, 8); obj(g.done('ph'), parent=P['neck'])
def f_bday(t):
    P, D = A['p'], A['d']; rest(D, 'cheer', t, 0, 'smile', (.6, .2), mouth=(1.25, .8, .30)); D['root'].rotation_euler.z = .55; rest(P, 'idle' if t < .6 else 'cheer', t * .8, 0, 'smile', (-.7, -.2), mouth=(1.2, .8, .28)); P['hip'].location.z = min(P['hip'].location.z, .74); [s.ring(t + i, 3, 5.2, 3, 1, 6, (0, 0)) for i, s in enumerate(A['cf'])]
    for i, (o, x, y, z) in enumerate(A['ba']): o.location = (x + .08 * math.sin(t * 1.3 + i), y, z + .10 * math.sin(t * 1.7 + i * 2))
    aim(cam, (.3 - .1 * t, -11.0 + .3 * t, 2.5), (.05, 0, 2.35), 0, 25)
# ---------- 10 the bill, and out
def b_bill():
    Lk.sky(DAY); Lk.sun(-50, 40, 3.2, '#FFE4B8'); K.fog(.010, 15, srgb('#E8DCC0')); floor('#A9B4B2', .5, 'lino', '#97A3A1', .15, 9); g = Geo(); g.box((0, 5, 9), (30, .3, 18), mat('wallo', '#A8C4C0', .9, var=.06)); g.box((0, 4.8, 1.2), (30, .1, 2.4), mat('wallo2', '#7FA39E', .9, var=.06)); obj(g.done('of')); ds = Geo(); ds.box((0, 0, .75), (3.0, 1.0, 1.5), mat('desk', '#7A4E2A', .6, var=.25, coat=.2), bev=.05); ds.box((0, 0, 1.54), (3.3, 1.2, .12), mat('desk2', '#93613A', .5, coat=.3), bev=.03); obj(ds.done('dk'), (-1.75, .3, 0)); g = Geo(); g.box((0, 0, 0), (2.6, .08, .8), mat('sgnr', '#C8402F', .5), bev=.04); o = obj(g.done('sg'), (-1.75, 4.6, 5.1), sc=1.3); text3d('AIR FREIGHT', (0, -.06, 0), .40, mat('txt', '#FFFFFF', .6), parent=o)
    A['q'] = person('clerk', '#F4EDE0', '#33475C', None, (-1.75, 1.35, .25), .25, 1.05, tie=True); hair(A['q'], '#5A3A22'); A['p'] = reg((1.6, -.5, 0), -.35, 1.05, suit=True); A['c'] = crate((1.1, 3.4, 0)); A['c']['root'].rotation_euler.z = -.12; V = []; n = 26; me = K.mesh('bill', [((-.42 if j == 0 else .42), 0, 0) for i in range(n) for j in (0, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], mat('paper', '#FBF8EE', .9, var=.02), False); A['me'] = me; A['b'] = obj(me); A['n'] = n; A['t'] = text3d('YOU OWE US', (0, 0, 0), .15, mat('ink', '#2B2320', .8), ext=.004); A['ln'] = []; g = Geo(); g.box((0, 0, 0), (.6, .008, .03), mat('ink', '#2B2320', .8)); l = g.done('ln'); A['ln'] = [obj(l) for i in range(14)]; Lk.area((1.5, -10, 7), (0, 0, 1.8), 1000, 6, '#FFF0D8')
def f_bill(t):
    k = sm(u(t, .55, 1.9)); X, Y, Z = -1.35, -.42, 1.63; L = 5.2 * k; n = A['n']; co = []
    def at(s):   # over the desk edge, down, along the floor to his feet
        if s < .35: return (X, Y + .35 - s, Z)
        s -= .35
        if s < 1.55: return (X + .10 * s, Y - .03 - .10 * math.sin(s * 2), Z - s)
        s -= 1.55; return (X + .155 + s * .75, Y - .15 - .10 * math.sin(s * 1.4), .06 + .05 * math.sin(s * 5) ** 2)
    for i in range(n):
        s = L * i / (n - 1); p = Vector(at(s)); q = Vector(at(s + .05)); d = (q - p).normalized(); fl = s > 1.9; sd = Vector((0, 1, 0)) if fl else Vector((1, 0, 0)); co += [tuple(p - sd * .42), tuple(p + sd * .42)]
    A['me'].vertices.foreach_set('co', np.array(co, np.float32).ravel()); A['me'].update()
    A['t'].location = (X + .03, Y - .10, Z - .28); A['t'].hide_render = L < .9; 
    for i, o in enumerate(A['ln']): s = .35 + .42 + .14 * i; o.hide_render = s > min(L, 1.75); p = at(s); o.location = (p[0], p[1] - .012, p[2])
    Q = A['q']; rest(Q, 'idle', t, 0, 'angry' if t < 2.4 else 'calm', (.7, 0), mouth=talk(t, .5) if t < 2.2 else None); Q['armL'].rotation_euler = (-1.25, .1, 0); Q['foreL'].rotation_euler = (-.2, 0, 0); P = A['p']; T1 = 2.45; rest(P, 'idle' if t < T1 else 'shrug', t, 0, 'worry' if t < 1.9 else 'calm' if t < T1 else 'smile', (-.6, -.6) if t < 1.9 else (-.7, .1) if t < T1 else (0, .05)); go = sm(u(t, T1 + .75, T1 + 1.5)); aim(cam, (.25 - .06 * t, -11.8 + .2 * t, 2.4), (.05, 0, 2.1), 0, 25)
ZM.update(hookb=1.5, hook=1.5, stuck=1.32, build=1.18, label=1.55, paris=1.15, bombay=1.45, perth=1.35, wall=1.35, hitch=1.3, bday=1.25, bill=1.25)
SH = dict(hookb=(b_hookb, f_hookb, 3), hook=(b_hook, f_hook, 4), stuck=(b_stuck, f_stuck, 5), build=(b_build, f_build, 8), label=(b_label, f_label, 5), paris=(b_paris, f_paris, 2), bombay=(b_bombay, f_bombay, 5), perth=(b_perth, f_perth, 3), wall=(b_wall, f_wall, 5), hitch=(b_hitch, f_hitch, 2), bday=(b_bday, f_bday, 3), bill=(b_bill, f_bill, 5))
if __name__ == '__main__': run(SH, __file__)
