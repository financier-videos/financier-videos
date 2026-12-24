"""EP 02 'the fake captain of Koepenick' in 3D"""
import sys; sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
from stage import *
DAY = ('#FFF3D6', '#F9DDB2', '#A6D2DC', '#5AA3C6'); DULL = ('#EFE6D2', '#D8CDB6', '#A9B7B4', '#7F98A2'); HZ = srgb('#EFE3C6')
BLUE = '#3A4A74'; COAT = '#8E98A6'; RED = '#C8302A'; GOLD = lambda: mat('goldb', '#E8B33A', .25, .9, var=.05)
def must(P, col='#5A4030', big=1.0):
    g = Geo(); m = mat('must' + col, col, .8, var=.1); [g.tube((0, -.47, .345), (s * .20 * big, -.45, .36), .055 * big, .045 * big, m, 10) for s in (-1, 1)]; [g.tube((s * .20 * big, -.45, .36), (s * .33 * big, -.40, .47), .045 * big, .008, m, 10) for s in (-1, 1)]; obj(g.done('must'), parent=P['neck'])
def capcap(P):   # officer's peaked cap
    g = Geo(); b = mat('capb', BLUE, .7, var=.08); r = mat('capr', RED, .7, var=.06); g.tube((0, .02, .84), (0, .02, 1.02), .50, .53, r, 32); g.tube((0, .02, 1.02), (0, .02, 1.16), .53, .66, b, 32); g.ball((0, .02, 1.16), (.66, .64, .09), b, 32, 10); g.ball((0, -.40, .85), (.38, .26, .035), mat('visor', '#17130F', .2, coat=1), 22, 6); g.ball((0, -.50, 1.0), (.07, .03, .07), GOLD(), 12, 8); obj(g.done('cap'), parent=P['neck'])
def spike(P):   # soldier's helmet
    g = Geo(); b = mat('helm', '#211D1C', .25, var=.05, coat=.8); g.ball((0, .02, .76), (.56, .54, .52), b, 30, 14, cut=pi / 2); g.ball((0, -.10, .78), (.60, .62, .04), b, 28, 6); g.tube((0, .02, 1.24), (0, .02, 1.30), .13, .11, GOLD(), 16); g.tube((0, .02, 1.30), (0, .02, 1.62), .055, .008, GOLD(), 12); g.ball((0, -.505, 1.0), (.17, .04, .15), GOLD(), 14, 8); obj(g.done('helm'), parent=P['neck'])
def buttons(P, epaulet=False):
    g = Geo(); [g.ball((s * .10, -.315 + .012 * i, .28 + .12 * i), .032, GOLD(), 8, 6) for i in range(4) for s in ((-1, 1) if epaulet else (0,))]; g.tube((0, -.02, .70), (0, -.02, .80), .20, .19, mat('capr', RED, .7), 18); [g.box((s * .27, 0, .78), (.24, .24, .05), GOLD() if epaulet else mat('capr', RED, .7), bev=.02) for s in (-1, 1)]; obj(g.done('but'), parent=P['hip'])
def captain(loc=(0, 0, 0), rz=0, sc=1.08, uniform=True):
    P = person('cap', COAT if uniform else '#8A6A48', BLUE if uniform else '#5B4F3C', None, loc, rz, sc); must(P, '#8A8178', 1.1)
    if uniform:
        capcap(P); buttons(P, True); g = Geo(); g.tube((.34, -.05, .12), (.44, .30, -.42), .035, .02, mat('chrome', '#D5D7D6', .2, .95), 8); g.ball((.33, -.08, .17), .06, GOLD(), 10, 8); obj(g.done('sab'), parent=P['hip']); g = Geo(); [g.tube((s * .15, -.02, .10), (s * .15, -.02, -.02), .33, .36, mat('sh' + COAT, COAT, .85), 18) for s in (0,)]; obj(g.done('skirt'), parent=P['hip'])
    else: hair(P, '#9A9288')
    return P
def soldier(i, loc, rz=0, rifle=True):
    P = person(f's{i}', BLUE, '#2B2F3E', None, loc, rz, .98); spike(P); buttons(P); 
    if i % 3 != 1: must(P, ['#5A4030', '#2E2320', '#B07A3E'][i % 3], .8)
    if rifle: g = Geo(); g.tube((0, 0, -.75), (0, 0, .25), .055, .045, mat('stock', '#7A4A2A', .6, var=.15), 8); g.tube((0, 0, .2), (0, 0, 1.15), .03, .025, mat('metal', '#77797A', .35, .9), 8); P['gun'] = obj(g.done('gun'), (.30, .16, .85), (-.12, 0, 0), parent=P['hip'])
    return P
def march(P, t, ph=0, on=1):
    w = (t + ph) * 2 * pi * 1.75; pose(P, 'idle', t, ph); s = math.sin(w) * on; P['legL'].rotation_euler = (-.85 * max(0, s) + .45 * max(0, -s), 0, 0); P['legR'].rotation_euler = (-.85 * max(0, -s) + .45 * max(0, s), 0, 0); P['armL'].rotation_euler = (.75 * s, .10, 0); P['armR'].rotation_euler = (-.35 * s, -.10, 0); P['hip'].location.z = .62 + .055 * abs(math.cos(w)) * on; P['hip'].rotation_euler = (0, 0, .06 * s); P['neck'].rotation_euler = (0, 0, 0)
def salute(P, k=1): P['armR'].rotation_euler = (-.35 * k, -1.55 * k - .14 * (1 - k), 0); P['foreR'].rotation_euler = (-.2 - .3 * k, -2.25 * k, 0)
# ---------- sets
def street(hall=False, dull=False):
    Lk.sky(DULL if dull else DAY); Lk.sun(-48, 38, 2.6 if dull else 4.0, '#F2E6D0' if dull else '#FFE4B8'); K.fog(.007, 20, HZ); g = Geo(); r = random.Random(4); cb = mat('cobble', '#A39A8C', .85, var=.25, vscale=2.2, bump=.9, bscale=5, col2='#8C8478'); g.add([(-60, -40, 0), (60, -40, 0), (60, 60, 0), (-60, 60, 0)], [[0, 1, 2, 3]], cb); g.box((0, 6.2, .10), (60, 3, .2), mat('pave', '#C9BEA8', .9, var=.15), bev=.03); wn = mat('win', '#4C6E7C', .1, coat=1); wh = mat('trimw', '#EFE9DC', .7)
    cols = ('#E3C08A', '#C98B6A', '#A9BFA4', '#D9A6A0', '#B8B0C4', '#E0D2A8'); x = -17
    for i in range(9):
        if hall and 2 <= i <= 6: x = -17 + (i + 1) * 4.1; continue
        w, h = 4.0, r.uniform(6.2, 8.4); c = mat('ho%d' % (i % 6), cols[i % 6], .9, var=.1, bump=.1); g.box((x, 9.5, h / 2), (w, 4, h), c, bev=.05); rf = mat('tile', '#A8483A', .8, var=.2, bump=.4, bscale=10); g.add([(x - w / 2 - .15, 7.35, h), (x + w / 2 + .15, 7.35, h), (x + w / 2 + .15, 9.5, h + 2.4), (x - w / 2 - .15, 9.5, h + 2.4)], [[0, 1, 2, 3]], rf)
        for cx in (-1.15, 0, 1.15):
            for z in np.arange(1.5 if cx else 3.5, h - .8, 1.95): g.box((x + cx, 7.47, z), (.78, .08, 1.15), wh, bev=.02); g.box((x + cx, 7.43, z), (.60, .08, .97), wn, bev=.01)
        g.box((x, 7.46, 1.1), (.9, .1, 2.1), mat('door', '#6B4A33', .7), bev=.03); x += 4.1
    obj(g.done('street'))
    if hall: cityhall()
def cityhall():
    g = Geo(); br = mat('hbrick', '#A8523E', .9, var=.18, bump=.25, bscale=12); st = mat('hstone', '#E6D6B0', .8, var=.1); wn = mat('win', '#4C6E7C', .1, coat=1); rf = mat('hroof', '#5E7A6E', .7, var=.15); g.box((0, 11, 4.6), (17, 5, 9.2), br, bev=.06); g.box((0, 8.42, 9.3), (17.4, .4, .4), st, bev=.04); g.box((0, 8.42, 4.9), (17.2, .25, .25), st, bev=.03); g.box((0, 10, 9), (4.4, 4.6, 18), br, bev=.06); g.tube((0, 10, 18), (0, 10, 24), 3.4, .1, rf, 4); g.tube((0, 7.66, 14.2), (0, 7.58, 14.2), 1.25, 1.25, mat('clockf', '#FFF6DC', emit=.8), 28); g.box((0, 7.5, 14.6), (.12, .05, .9), mat('pupil', '#120F0E')); g.box((.3, 7.5, 14.2), (.65, .05, .12), mat('pupil', '#120F0E'))
    for x in (-7, -5, -3.1, 3.1, 5, 7):
        for z in (2.6, 6.7): g.box((x, 8.45, z), (1.25, .12, 2.1), st, bev=.03); g.box((x, 8.38, z), (.95, .1, 1.75), wn, bev=.02)
    for z in (7.4, 10.9): g.box((0, 7.65, z), (1.6, .12, 2.0), st, bev=.03); g.box((0, 7.58, z), (1.25, .1, 1.65), wn, bev=.02)
    g.box((0, 7.6, 2.1), (3.0, .3, 4.2), st, bev=.05); g.box((0, 7.42, 1.9), (2.2, .1, 3.6), mat('hdoor', '#4A2E1C', .6, var=.15), bev=.03); [g.box((0, 7.0 - .45 * i, .42 - .14 * i), (4.4 + .5 * i, 1.0, .28), st, bev=.03) for i in range(3)]; obj(g.done('hall')); text3d('CITY HALL', (0, 7.30, 4.95), .95, mat('goldt', '#F2D27A', .4), ext=.05)
def office():
    Lk.sky(DAY); Lk.sun(-52, 42, 2.8, '#FFE4B8'); K.fog(.010, 15, srgb('#E8D4AE')); g = Geo(); g.add([(-20, -30, 0), (20, -30, 0), (20, 6, 0), (-20, 6, 0)], [[0, 1, 2, 3]], mat('parq', '#A9713F', .5, var=.2, bump=.2, bscale=6, stretch=(1, 5, 1), coat=.2)); g.box((0, 5.2, 9), (40, .3, 18), mat('ofw', '#5E7F72', .9, var=.08)); g.box((0, 5.0, 1.1), (40, .15, 2.2), mat('wain', '#7A4E2A', .6, var=.2, coat=.2)); g.box((0, 4.95, 2.25), (40, .25, .14), mat('wain2', '#93613A', .5), bev=.03)
    gd = GOLD(); g.box((0, 5.0, 5.6), (2.5, .12, 3.0), gd, bev=.06); g.box((0, 4.93, 5.6), (2.1, .1, 2.6), mat('canvas', '#6B4A3A', .8, var=.3)); g.ball((0, 4.88, 5.3), (.62, .06, .8), mat('capb', BLUE, .7), 20, 12); g.ball((0, 4.86, 6.15), (.33, .06, .40), mat('skin#F3D9B4', '#F3D9B4', .55), 20, 12); g.ball((0, 4.82, 6.02), (.26, .04, .06), mat('must#5A4030', '#5A4030', .8), 14, 8); g.tube((0, 4.86, 6.5), (0, 4.86, 6.72), .30, .22, mat('helm', '#211D1C', .25), 14); obj(g.done('office'))
def desk(x=0, y=0, book=True):
    g = Geo(); wd = mat('desk', '#7A4E2A', .6, var=.25, coat=.2); g.box((0, 0, .75), (3.4, 1.2, 1.5), wd, bev=.05); [g.box((s * 1.0, -.62, .75), (1.1, .06, 1.1), mat('desk2', '#93613A', .5, coat=.3), bev=.03) for s in (-1, 1)]; g.box((0, 0, 1.55), (3.7, 1.4, .12), mat('desk2', '#93613A', .5), bev=.03); book and g.box((-1.1, 0, 1.72), (.7, .5, .22), mat('bookr', '#8E2F2A', .6), bev=.03); g.tube((1.3, .1, 1.61), (1.3, .1, 1.80), .13, .10, mat('inkw', '#1E2A3A', .15, coat=1), 14); return obj(g.done('dsk'), (x, y, 0))
def mayor(loc, rz=0):
    P = person('mayor', '#2E3A34', '#2B2B30', None, loc, rz, 1.0, tie=True); hair(P, '#7A6A5A'); must(P, '#7A6A5A', 1.25); g = Geo(); g.ball((0, -.10, .34), (.38, .32, .36), mat('sh#2E3A34', '#2E3A34', .85), 20, 14); g.ball((0, -.25, .34), (.23, .20, .30), mat('vest', '#E9DFC8', .8), 16, 10); [g.tube((-.28 + .055 * i, -.42 + .02 * abs(i - 5), .30 - .05 * math.sin(pi * i / 10)), (-.28 + .055 * (i + 1), -.42 + .02 * abs(i - 4), .30 - .05 * math.sin(pi * (i + 1) / 10)), .015, .015, GOLD(), 5) for i in range(10)]; obj(g.done('belly'), parent=P['hip']); return P
def train():
    R = empty('train'); g = Geo(); bk = mat('loco', '#26302E', .35, var=.08, coat=.5); rd = mat('locor', '#B8302A', .5, var=.08); st = mat('chrome', '#D5D7D6', .2, .95); g.tube((-3.4, 0, 1.55), (.6, 0, 1.55), .78, .78, bk, 28); g.ball((-3.4, 0, 1.55), (.16, .74, .74), bk, 20, 12); g.tube((-3.56, 0, 1.75), (-3.66, 0, 1.75), .20, .22, mat('lampglow', '#FFF0C0', emit=5), 14); g.tube((-2.7, 0, 2.2), (-2.7, 0, 3.2), .20, .20, bk, 16); g.tube((-2.7, 0, 3.1), (-2.7, 0, 3.4), .22, .36, bk, 16); g.ball((-1.4, 0, 2.35), (.30, .30, .30), GOLD(), 16, 10); g.box((1.4, 0, 1.95), (1.9, 1.75, 2.1), bk, bev=.06); g.box((1.4, 0, 3.05), (2.2, 2.0, .14), rd, bev=.04); g.box((1.4, -.90, 2.25), (.9, .06, .8), mat('win', '#4C6E7C', .1, coat=1), bev=.02); g.box((-1, 0, .72), (6.4, 1.3, .22), rd, bev=.04); wm = []
    obj(g.done('loco'), parent=R); wh = Geo(); wh.tube((0, -.09, 0), (0, .09, 0), .52, .52, rd, 26); wh.tube((0, -.11, 0), (0, -.09, 0), .54, .54, st, 26); [wh.box((0, -.13, 0), (.07, .03, .9), st, rot=(0, a, 0)) for a in (0, pi / 3, 2 * pi / 3)]; me = wh.done('wh'); R_ = {'root': R, 'w': [obj(me, (x, -.72, .54), parent=R) for x in (-2.6, -1.4, -.2, 1.5)]}
    for k in range(3):
        g = Geo(); c = mat('wag', '#3E6B52', .5, var=.08, coat=.3); g.box((0, 0, 1.75), (5.4, 1.9, 1.9), c, bev=.08); g.box((0, 0, 2.80), (5.6, 2.1, .20), mat('wagr', '#8A8478', .7), bev=.08); [g.box((x, -.965, 2.0), (.72, .05, .85), mat('wing', '#FFE9B0', emit=.9), bev=.02) for x in (-2.0, -1.0, 0, 1.0, 2.0)]; g.box((0, -.965, 1.35), (5.3, .04, .08), GOLD()); g.box((0, 0, .72), (5.0, 1.2, .2), bk); o = obj(g.done('wag'), (5.4 + 5.8 * k, 0, 0), parent=R); R_['w'] += [obj(me, (5.4 + 5.8 * k + x, -.72, .54), parent=R) for x in (-1.8, 1.8)]
    A['sm'] = [(obj(puff_()), random.Random(i).random(), random.Random(i + 50).random()) for i in range(26)]; return R_
def puff_():
    g = Geo(); g.ball((0, 0, 0), 1, mat('steam', '#FBF8F0', 1, var=.03, emit=.25), 18, 12, rough=.35, seed=2); return g.done('puff')
def runtrain(T, x, y, t, v): 
    T['root'].location = (x, y, 0); [w.rotation_euler.__setattr__('y', -x / .54) for w in T['w']]
    for o, a, b in A['sm']: q = (t * .8 + a) % 1; o.location = (x - 2.7 + (v * .5 + .8) * q, y + .5 * (b - .5), 3.5 + 2.6 * q + .4 * b); k = (.22 + .85 * q) * (1 - q ** 4); o.scale = (k,) * 3
def rails(y):
    g = Geo(); [g.box((x, y, .06), (.28, 2.4, .12), mat('sleeper', '#6B4A33', .9, var=.2), bev=.02) for x in np.arange(-30, 40, .8)]; [g.box((5, y + s * .72, .16), (70, .09, .12), mat('metal', '#77797A', .35, .9)) for s in (-1, 1)]; obj(g.done('rails'))
# ---------- shots
def b_hook():   # he walks out of city hall with the town's money, the soldiers bring the mayor
    street(hall=True); A['p'] = captain((0, 0, 0)); A['m'] = mayor((0, 0, 0)); A['s'] = [soldier(i, (0, 0, 0), 0, False) for i in range(10)]; r = random.Random(11)
    sk = mat('sack', '#C9A873', .95, var=.2, bump=.4, bscale=14); g = Geo(); g.ball((0, 0, 0), (.62, .52, .58), sk, 20, 14, rough=.15, seed=2); g.tube((0, 0, .46), (0, 0, .74), .17, .30, sk, 14); g.tube((0, 0, .50), (0, 0, .56), .20, .20, mat('rope', '#8A5E3A', .9), 14); A['bg'] = obj(g.done('sack')); bn = mat('bnote', '#8FB56E', .8, var=.1); bn2 = mat('bnote2', '#E9DFC8', .8); g = Geo(); g.box((0, 0, 0), (.34, .19, .012), bn); g.box((0, 0, 0), (.15, .11, .02), bn2); me = g.done('bn'); A['bn'] = [(obj(me), r.uniform(-2.6, 2.6), r.uniform(-2.6, 3.0), r.uniform(0, 5.2), r.uniform(0, 6.3), r.uniform(.8, 1.4)) for _ in range(46)]
    A['tg'] = empty('tag', (0, 0, 0), A['p']['root']); A['bg'].scale = (.80,) * 3; g = Geo(); g.tube((0, 0, .02), (0, 0, .30), .012, .012, mat('strg', '#2A211C', .8), 6); g.box((0, 0, -.22), (1.06, .05, .54), mat('tagc', '#F2D98A', .7), bev=.04); obj(g.done('tgb'), parent=A['tg']); text3d('USED', (0, -.045, -.22), .34, mat('stamp', '#C8302A', .5), parent=A['tg'], ext=.006); Lk.area((2, -12, 7), (0, 0, 1.8), 1300, 6, '#FFF0D8')
def f_hook(t):   # 0 out of the door, money in the air | 2.3 stops, the price tag swings out: USED
    P, M = A['p'], A['m']; T = 2.25; go = max(0, T - t); mv = t < T; march(P, t * 1.15, 0, 1 if mv else 0); face(P, 'smile', (0, .05) if t < T + .35 else (.7, -.6) if t < T + 1.0 else (0, 0)); P['root'].location = (.42, -2.5 + 1.5 * go, 0); P['root'].rotation_euler.z = -.12
    P['armR'].rotation_euler = (-1.35, .1, 0); P['armL'].rotation_euler = (-1.35, -.1, 0); P['foreR'].rotation_euler = (-.25, -.55, 0); P['foreL'].rotation_euler = (-.25, .55, 0); A['bg'].location = (P['root'].location.x + .08, P['root'].location.y - .86, 1.18 + .06 * abs(math.sin(t * 11)) * mv); A['bg'].rotation_euler = (0, .10 * math.sin(t * 9) * mv, 0)
    k = u(t, T + .05, T + .30); A['tg'].scale = (max(.001, sm(k)),) * 3; A['tg'].location = (.98, -.62, 2.55); A['tg'].rotation_euler = (0, .55 * math.exp(-max(0, t - T - .1) * 2.2) * math.sin((t - T) * 11) * (t > T), 0)
    ym = .2 + 1.25 * go; M['root'].location = (-1.28, ym, .42 + .10 * abs(math.sin(t * 7))); M['root'].rotation_euler = (0, .10 * math.sin(t * 8), .15); rest(M, 'idle', t, 0, 'shock', (.8, 0)); M['armL'].rotation_euler = (0, 1.7, 0); M['armR'].rotation_euler = (0, -1.7, 0); [M['leg' + q].rotation_euler.__setattr__('x', w * 1.0 * math.sin(t * 15)) for q, w in (('L', 1), ('R', -1))]
    for i, S_ in enumerate(A['s']):
        if i < 2: S_['root'].location = (-1.28 + (-1 if i == 0 else 1) * .98, ym + .15, 0); march(S_, t * 1.15, 0, 1 if mv else 0); face(S_, 'calm', (0, 0)); S_['arm' + 'LR'[i]].rotation_euler = (-.2, (1.35 if i == 0 else -1.35), 0)
        else: c, w = (i - 2) % 4, (i - 2) // 4; S_['root'].location = ((1.75 + .95 * w) if i < 6 else (-2.9 - .95 * (w - 1)), .9 + 1.35 * c, 0); rest(S_, 'idle', t, i * .3, 'calm', (0, 0), i); salute(S_, 1); S_['root'].rotation_euler.z = -.25 if i < 6 else .25
    for o, x, y, z, a, sp in A['bn']: zz = 4.6 - ((4.6 - z + 1.25 * t * sp) % 4.9); o.location = (x + .30 * math.sin(t * 2.6 * sp + a), y, zz); o.rotation_euler = (1.1 * math.sin(t * 4 * sp + a), 1.2 * math.cos(t * 3.4 * sp + a), a + t * 1.5); o.hide_render = zz < .02
    q = sm(u(t, T - .15, T + .55)); aim(cam, (lerp(.1, .45, q), lerp(-10.9, -9.4, q), lerp(2.5, 2.6, q)), (lerp(-.05, .35, q), 0, lerp(2.35, 2.0, q)), 0, 25)
def b_shoe():
    street(dull=True); A['c'] = captain((-.2, -1.4, 0), .1, uniform=False); A['p'] = captain((-.2, -1.4, 0), .1); A['s'] = [soldier(i, (0, 0, 0)) for i in range(4)]; g = Geo(); g.box((0, 0, .5), (1.5, .6, .12), mat('bench', '#8A5A30', .8, var=.2), bev=.03); [g.tube((s * .6, 0, 0), (s * .6, 0, .5), .06, .06, mat('bench', '#8A5A30', .8), 8) for s in (-1, 1)]; bt = mat('boot', '#5B3A22', .6); [(g.ball((x, -.12, .66), (.13, .26, .11), bt, 14, 8), g.tube((x, .04, .64), (x, .04, 1.05), .12, .13, bt, 14)) for x in (-.45, -.15, .25, .55)]; A['bn'] = obj(g.done('bench'), (1.75, -1.2, 0)); g = Geo(); g.box((0, 0, 0), (2.5, .08, .8), mat('shs', '#7A3A2A', .6), bev=.04); o = obj(g.done('sgn'), (1.7, 7.2, 3.6), sc=1.2); text3d('SHOES', (0, -.06, 0), .5, mat('goldt', '#F2D27A', .4), parent=o); A['cf'] = Spray(60, 4, .05, '#F7F1DE'); Lk.area((2, -12, 7), (0, 0, 1.8), 1000, 6, '#FFF3E2')
def f_shoe(t):
    T0 = 2.75; on = t >= T0; P, C = A['p'], A['c']; C['root'].location.z = -90 if on else 0; P['root'].location.z = 0 if on else -90; A['bn'].location.z = 0
    rest(C, 'idle', t, 0, 'worry', (.7, -.5) if t < 1.4 else (0, .1)); sq = 1 + .18 * math.exp(-max(0, t - T0) * 7) * math.cos((t - T0) * 22) * on; P['root'].scale = (1.08 / sq, 1.08 / sq, 1.08 * sq); A['cf'].ring(max(0, t - T0), .4, 1.0, 3.0, 1 if on and t < T0 + .6 else 0, .8, (-.2, -1.6))
    spin = sm(u(t, T0 - .35, T0 + .1)); C['root'].rotation_euler.z = .1 + pi * 2 * spin * (not on); rest(P, 'idle', t, 0, 'calm', (0, .1)); st = sm(u(t, 4.0, 4.25)); cm = sm(u(t, 5.35, 5.6)); P['armR'].rotation_euler = (lerp(0, -1.5, st) * (1 - cm) + .1, lerp(-.14, -.2, st), 0); P['foreR'].rotation_euler = (-.2 * (1 - st), 0, 0); P['root'].rotation_euler.z = lerp(.1, .95, st) if t < 5.3 else lerp(.95, -.9, cm); 
    go = max(0, t - 5.7); x0 = -.2 - 2.2 * go; P['root'].location.x = x0
    if go > 0: march(P, t); face(P, 'calm', (0, 0)); P['root'].rotation_euler.z = -1.35
    for i, S_ in enumerate(A['s']):
        xs = lerp(8.5, 1.5, sm(u(t, 3.0, 4.35))) + .95 * i; w = 3.0 < t < 4.35; march(S_, t, .0, 1 if w or go > .15 * i + .1 else 0); face(S_, 'calm' if t < 4.3 else 'shock' if t < 5.0 else 'calm', (0, 0)); S_['root'].rotation_euler.z = -1.35; S_['root'].location = (xs - 2.2 * max(0, go - .15 * i - .1), -1.0 + .35 * (i % 2), 0); k = sm(u(t, 4.45, 4.65)) * (1 - sm(u(t, 5.5, 5.75))); 
        if k > 0: salute(S_, k)
    A['bn'].hide_render = t > T0
    aim(cam, (.45, lerp(-10.6, -12.4, sm(u(t, 2.9, 4.2))), 2.35), (lerp(.45, .75, sm(u(t, 2.9, 4.2))), 0, 2.0), 0, 25)
def b_train(sign=True):
    Lk.sky(DAY); Lk.sun(-50, 36, 4.4, '#FFE4B8'); K.fog(.005, 24, HZ); g = Geo(); g.add([(-90, -50, 0), (90, -50, 0), (90, 160, 0), (-90, 160, 0)], [[0, 1, 2, 3]], mat('field', '#93AE58', .95, var=.25, vscale=.3, bump=.5, bscale=5, col2='#B9B25E')); r = random.Random(4)
    for i in range(40): x, y = r.uniform(-50, 50), r.uniform(12, 70); s = r.uniform(1.2, 2.2); g.tube((x, y, 0), (x, y, 1.6 * s), .18, .12, mat('trunk', '#6B4A33', .9), 7); g.ball((x, y, 2.3 * s), (s, s, s * 1.1), mat('leafy%d' % (i % 2), ('#6E9A45', '#88A84C')[i % 2], .95, var=.3, bump=.6, bscale=3), 14, 10, rough=.4, seed=i)
    obj(g.done('field')); rails(2); A['t'] = train(); g = Geo(); g.box((0, .06, 2.6), (3.4, .1, .95), mat('sgw', '#FBF6EA', .6), bev=.03); [g.tube((s * 1.4, .1, 0), (s * 1.4, .1, 2.6), .07, .07, mat('drk', '#2A211C', .6), 8) for s in (-1, 1)]; o = obj(g.done('kp'), (1.0, -1.6, 0 if sign else -60)); text3d('KÖPENICK', (0, -.02, 2.6), .58, mat('drk', '#2A211C', .6), parent=o)
def f_train(t): x = lerp(9, -7.5, u(t, 0, 2.2)); runtrain(A['t'], x, 2, t, 6); aim(cam, (.5 - .1 * t, -12.5, 3.0), (.5, 2, 2.6), 0, 25)
def b_hall(): street(hall=True); A['p'] = captain(); A['s'] = [soldier(i, (0, 0, 0)) for i in range(10)]; Lk.area((2, -12, 9), (0, 0, 2), 1200, 7, '#FFF0D8')
def f_hall(t):
    P = A['p']; march(P, t); P['root'].rotation_euler.z = pi; P['root'].location = (0, -1.2 + 2.0 * t, 0)
    for i, S_ in enumerate(A['s']): march(S_, t); S_['root'].rotation_euler.z = pi; S_['root'].location = ((i % 2 - .5) * 1.35, -2.8 - 1.25 * (i // 2) + 2.0 * t, 0)
    aim(cam, (2.6, -14.0 + 1.1 * t, 3.0), (0, 4, 4.4), 0, 25)
def b_arrest():
    office(); desk(1.35, 1.2); A['m'] = mayor((1.35, 2.3, .80)); A['p'] = captain((-1.05, -1.0, 0), .9); A['s'] = [soldier(i, (-3.5 + 1.0 * i, 2.2 + .35 * (i % 2), 0), .35) for i in range(3)]; Lk.area((1.5, -10, 7), (0, 0, 1.8), 1000, 6, '#FFF0D8')
def f_arrest(t):   # 0 arrest | ~1.7 for what? | 2.6 he won't say | 4.0 warrant? | 5.9 points | 7.4 authorization
    M, P = A['m'], A['p']; q1 = 1.55 < t < 2.5; w = 3.95 < t < 5.7; up = sm(u(t, .3, .55)); rest(M, 'shrug' if q1 else 'idle', t, 0, 'shock' if t < 1.5 else 'worry' if t < 5.9 else 'fear', (-.8, 0), mouth=talk(t, .8) if q1 or w else None); M['root'].rotation_euler.z = -.55
    if t < 1.5: k = sm(u(t, .25, .45)); M['armL'].rotation_euler = (0, 2.6 * k, 0); M['armR'].rotation_euler = (0, -2.6 * k, 0)
    if w: M['armR'].rotation_euler = (-1.3 + .12 * math.sin(t * 9), -.1, 0); M['foreR'].rotation_euler = (-.3, 0, 0)
    rest(P, 'idle', t, .4, 'calm', (.7, 0)); P['root'].rotation_euler.z = .95; a = 1 - sm(u(t, 1.3, 1.6)); P['armL'].rotation_euler = (-1.55 * a + .05, .1, 0); P['foreL'].rotation_euler = (-.1, 0, 0)
    if 2.6 < t < 3.9: P['neck'].rotation_euler = (-.30, 0, -.75); face(P, 'calm', (-.4, .9)); P['armL'].rotation_euler = P['armR'].rotation_euler = (.35, 0, 0)   # looks away, whistles
    if 2.6 < t < 3.9: face(P, 'calm', (-.3, .9), 0, (.35, .6, .35))
    b = sm(u(t, 5.75, 6.0)); 
    if t > 5.7: P['armL'].rotation_euler = (lerp(.1, .25, b), lerp(.14, 1.62, b), 0); P['foreL'].rotation_euler = (-.05, 0, 0); P['root'].rotation_euler.z = lerp(.95, .30, b); face(P, 'smile', (.2, .1))
    for i, S_ in enumerate(A['s']): rest(S_, 'idle', t, i * .3, 'calm' if t < 6.3 else 'angry', (0, 0) if t < 6.0 else (.5, 0), i); h = .10 * math.exp(-max(0, t - 6.35) * 7) * abs(math.sin((t - 6.35) * 14)) * (t > 6.35); S_['root'].location.z = h
    z = sm(u(t, 5.6, 6.4)); aim(cam, (lerp(.35, -.35, z), lerp(-10.8, -11.6, z), 2.4), (lerp(.0, -.35, z), 0, 2.0), 0, 25)
def b_cash():
    office(); desk(0, 0, False); A['p'] = captain((-1.45, 1.0, .55), .35); A['m'] = mayor((1.5, 1.1, .55), -.35); g = Geo(); bx = mat('box', '#4E5A58', .4, .6, var=.1); g.box((0, 0, .22), (1.15, .7, .44), bx, bev=.04); A['bx'] = obj(g.done('bx'), (.05, .1, 1.61)); g = Geo(); g.box((0, -.35, .04), (1.17, .72, .09), bx, bev=.03); A['ld'] = obj(g.done('ld'), (0, .35, .44), parent=A['bx']); g = Geo(); [g.box((-.28 + .28 * (i % 3), -.08 + .16 * (i // 3), .40), (.25, .15, .10), mat('note', '#A9BF8E', .8, var=.1), bev=.01) for i in range(6)]; [g.tube((-.4 + .13 * i, -.24, .42), (-.4 + .13 * i, -.24, .47), .06, .06, GOLD(), 12) for i in range(7)]; obj(g.done('mon'), parent=A['bx']); A['c'] = []; me = Geo(); me.tube((0, 0, -.012), (0, 0, .012), .075, .075, GOLD(), 14); me = me.done('coin'); r = random.Random(3); A['c'] = [(obj(me), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(.6, 1.2)) for i in range(18)]
    g = Geo(); g.box((0, 0, 0), (.82, 1.05, .015), mat('paper', '#FBF8EE', .9, var=.02)); [g.box((-.02, .28 - .11 * i, .012), (.58 if i else .4, .025, .006), mat('ink', '#2B2320', .8)) for i in range(4)]; A['pp'] = obj(g.done('pp'), (-.05, -.42, 1.64), (.55, 0, .0)); A['sg'] = []; pts = [(-.28 + .56 * i / 26, -.32 + .06 * math.sin(i * 1.15) + .02 * math.sin(i * .5), .015) for i in range(27)]; g0 = mat('inkb', '#1F3F8F', .6)
    for a, b in zip(pts, pts[1:]): g = Geo(); g.tube(a, b, .013, .013, g0, 5); A['sg'].append(obj(g.done('sg'), parent=A['pp']))
    Lk.area((1, -10, 7), (0, 0, 1.8), 1050, 6, '#FFF0D8')
def f_cash(t):
    P, M = A['p'], A['m']; sgn = t > 3.35; A['bx'].hide_render = False; o = sm(u(t, .25, .55)); A['ld'].rotation_euler.x = -1.9 * o; mv = sm(u(t, 2.9, 3.25)); A['bx'].location = (lerp(.0, .05, mv), lerp(.05, .42, mv), 1.61); pk = sm(u(t, 3.05, 3.4)); A['pp'].scale = (max(.001, pk * 1.35),) * 3; k = u(t, 3.75, 4.9); n = len(A['sg'])
    for i, s in enumerate(A['sg']): s.hide_render = i >= k * n
    for i, (c, a, b, v) in enumerate(A['c']): q = t - .5 - a * 1.6; c.hide_render = not 0 < q < .75; c.location = (.05 + b * .9 * q, .1 - .2 * q, 2.0 + 3.0 * v * q - 5.2 * q * q); c.rotation_euler = (q * 9, a * 6, 0)
    rest(P, 'idle', t, 0, 'happy' if t < 2.8 else 'calm' if t < 5.0 else 'smile', (.6, -.5) if t < 5.1 else (.0, 0)); P['armL'].rotation_euler = (-1.25, .35 if sgn else .1, 0); P['foreL'].rotation_euler = (-.4, .3 + .12 * math.sin(t * 22) * (3.75 < t < 4.9), 0); rest(M, 'grab' if t < 3 else 'idle', t, 0, 'shock' if t < 3 else 'worry', (-.6, -.5)); wk = 5.15 < t < 5.35; 
    if wk: face(P, 'smile', (0, 0), 1)
    z = sm(u(t, 3.1, 3.8)); aim(cam, (.1, lerp(-10.4, -8.6, z), lerp(2.6, 3.1, z)), (0, 0, lerp(2.0, 1.75, z)), 0, 25)
def b_guard():
    street(hall=True); A['s'] = [soldier(i, ((-3.3, -2.2, 2.2, 3.3)[i], 4.6 - .3 * (i % 2), 0)) for i in range(4)]; A['p'] = captain((0, 0, 0)); g = Geo(); g.ball((0, 0, 0), (.42, .36, .40), mat('sack', '#C9A873', .95, var=.2, bump=.4, bscale=14), 18, 12, rough=.15, seed=2); g.tube((0, 0, .32), (0, 0, .52), .12, .20, mat('sack', '#C9A873', .95), 12); A['bg'] = obj(g.done('sack'), (0, -.12, -.52), parent=A['p']['foreR']); text3d('$', (0, -.37, 0), .4, mat('ink', '#2B2320', .8), parent=A['bg']) if False else None; Lk.area((2, -12, 9), (0, 0, 2), 1200, 7, '#FFF0D8')
def f_guard(t):
    P = A['p']; T = 2.3
    for i, S_ in enumerate(A['s']): rest(S_, 'idle', t, i * .3, 'calm', (0, 0), i); k = sm(u(t, 1.2, 1.4)) * (1 - sm(u(t, 2.2, 2.45))); salute(S_, k) if k > 0 else None; S_['neck'].rotation_euler = (0, 0, 0)
    if t < T: rest(P, 'idle', t, 0, 'calm', (0, 0)); P['root'].location = (0, .6, 0); P['root'].rotation_euler.z = pi - .5; P['armL'].rotation_euler = (-1.5, 0, 0) if t < 1.9 else (.05, 0, 0); P['neck'].rotation_euler.z = 0
    else: q = t - T; march(P, t * 1.3, 0, 1); P['root'].rotation_euler.z = .75; P['root'].location = (1.75 * q, .6 - 2.3 * q, 0); face(P, 'smile', (0, 0))
    aim(cam, (.6, -12.6 + .2 * t, 2.7), (.25, 2, 2.75), 0, 25)
def b_home(): b_train(False); A['p'] = captain(); A['p']['root'].parent = A['t']['root']; A['p']['root'].location = (3.6, -.95, 2.93 - .2); A['p']['root'].scale = (.8,) * 3
def f_home(t):
    x = lerp(3.0, -4.6, u(t, 0, 2.0)); runtrain(A['t'], x, 2, t, 5); P = A['p']; rest(P, 'idle', t, 0, 'happy', (0, 0)); P['root'].location = (5.4, -.3, 2.90); P['legL'].rotation_euler = P['legR'].rotation_euler = (-1.5, 0, 0); P['hip'].location.z = .12; P['armR'].rotation_euler = (0, -2.5 + .3 * math.sin(t * 13), 0); cx = x + 5.4 - .9 + .5 * t; aim(cam, (cx, -11.0, 3.3), (cx, 2, 3.2), 0, 25)
def b_jail():
    Lk.sky(DULL); Lk.sun(-40, 44, 1.8, '#E8EEF2'); K.fog(.010, 15, srgb('#C9C6BC')); g = Geo(); st = mat('jst', '#A8A296', .95, var=.2, vscale=1.2, bump=.4, bscale=6); g.add([(-20, -30, 0), (20, -30, 0), (20, 6, 0), (-20, 6, 0)], [[0, 1, 2, 3]], mat('jfl', '#8E887C', .9, var=.2, bump=.3)); g.box((0, 3.6, 9), (40, .3, 18), st); [g.box((-9 + 1.8 * (i % 11) + .9 * ((i // 11) % 2), 3.42, .5 + 1.0 * (i // 11)), (1.72, .1, .92), st, bev=.04) for i in range(99)]; g.box((1.6, 3.35, 5.2), (1.7, .12, 1.5), mat('skyw', '#BFE0E6', emit=1.1)); [g.tube((1.6 + d, 3.2, 4.4), (1.6 + d, 3.2, 6.0), .05, .05, mat('metal', '#77797A', .35, .9), 8) for d in (-.5, 0, .5)]; g.box((-1.6, 2.6, .7), (2.8, 1.3, .16), mat('bench', '#8A5A30', .8), bev=.03); obj(g.done('jail')); g = Geo(); ir = mat('bars', '#3A3F42', .35, .85, var=.1); [g.tube((x, -1.6, 0), (x, -1.6, 9), .075, .075, ir, 10) for x in np.arange(-6.3, 6.4, .9)]; [g.box((0, -1.6, z), (14, .14, .16), ir, bev=.02) for z in (.5, 4.6)]; A['bars'] = obj(g.done('bars')); A['c'] = captain((0, .2, 0), uniform=False); g = Geo(); [g.tube((0, 0, .06 + .11 * i), (0, 0, .11 + .11 * i), .345 - .012 * abs(i - 2), .345 - .012 * abs(i - 2), mat('stripe', '#F2EEE2', .85), 20) for i in range(6)]; obj(g.done('str'), parent=A['c']['hip']); A['tl'] = []; g = Geo(); g.box((0, 0, 0), (.06, .03, .62), mat('chalk', '#F7F5EE', .9, emit=.3)); me = g.done('tl'); A['tl'] = [obj(me, (-2.0 + .32 * i, 3.33, 4.7), (0, .06, 0)) for i in range(4)]
    g = Geo(); g.box((0, 0, 0), (1.7, .05, 1.15), mat('paper', '#FBF8EE', .9, var=.02), bev=.02); g.ball((.52, -.05, -.32), (.17, .04, .17), mat('seal', '#B3261E', .4, coat=.4), 18, 10); R = obj(g.done('pd')); text3d('PARDON', (0, -.04, .22), .36, mat('ink', '#2B2320', .8), parent=R, ext=.01); [obj(b_(w), (0, -.035, -.02 - .15 * i), parent=R) for i, w in enumerate((1.1, .9))]; A['pd'] = R; Lk.area((2, -11, 7), (0, 0, 1.8), 1000, 6, '#FFF3E2')
def b_(w): g = Geo(); g.box((0, 0, 0), (w, .01, .035), mat('ink', '#2B2320', .8)); return g.done('l')
def f_jail(t):   # 0 caught (bars drop) | 1.9 four years: four marks | 3.4 pardon
    q = u(t, .05, .32); A['bars'].location.z = 9.5 * (1 - q) ** 2 + .12 * math.exp(-max(0, t - .32) * 7) * abs(math.sin((t - .32) * 16)) * (t > .32); up = sm(u(t, 4.3, 4.9)); A['bars'].location.z += 8 * up; C = A['c']; 
    for i, o in enumerate(A['tl']): k = u(t, 1.75 + .17 * i, 1.87 + .17 * i); o.scale = (1, 1, max(.001, k))
    rest(C, 'idle', t, 0, 'worry' if t < 3.6 else 'happy', (0, .05) if t < 1.7 else (-.5, .7) if t < 3.2 else (.5, .5) if t < 4.4 else (0, 0)); 
    if t < 3.6: C['armL'].rotation_euler = (-1.35, .28, 0); C['armR'].rotation_euler = (-1.35, -.28, 0); C['foreL'].rotation_euler = C['foreR'].rotation_euler = (-.35, 0, 0); C['root'].location.y = -.55
    else: C['armL'].rotation_euler = (0, 2.4 * sm(u(t, 3.6, 3.85)), 0); C['armR'].rotation_euler = (0, -2.4 * sm(u(t, 3.6, 3.85)), 0)
    k = sm(u(t, 3.15, 3.45)); A['pd'].location = (.95, lerp(-6, -2.2, k), lerp(6.5, 3.95, k)); A['pd'].rotation_euler = (0, .10 * math.sin(t * 2) + 1.2 * (1 - k), .0); A['pd'].hide_render = t < 3.1; aim(cam, (.2, -11.0 + .15 * t, 2.4), (0, 0, 2.3), 0, 25)
def b_museum():   # today: bronze statue in front of the real city hall
    street(hall=True); g = Geo(); pd = mat('ped', '#B9B2A2', .7, var=.12, bump=.15, bscale=9); g.box((0, 0, .14), (3.0, 2.4, .28), pd, bev=.05); g.box((0, 0, .72), (2.2, 1.7, .95), pd, bev=.06); g.box((0, -.87, .72), (1.75, .05, .52), GOLD(), bev=.02); obj(g.done('ped')); text3d('CAPTAIN (NOT REALLY)', (0, -.91, .72), .165, mat('drk', '#2A211C', .6), ext=.005)
    R = captain((0, 0, 1.18), 0, 1.0); A['mq'] = R; bz = mat('bronze', '#A8743C', .34, .7, var=.18, bump=.10, bscale=10, col2='#5E8F7C')
    for o in R['root'].children_recursive if 'root' in R else R['hip'].parent.children_recursive:
        if o.type == 'MESH':
            for sl in o.material_slots: sl.link = 'OBJECT'; sl.material = bz
    g = Geo(); pg = mat('pig', '#8D97A6', .8, var=.15); g.ball((0, 0, .20), (.17, .27, .16), pg, 16, 12); g.ball((0, -.22, .42), (.105, .11, .11), mat('pigh', '#5E6C80', .6), 14, 10); g.ball((0, .32, .20), (.09, .20, .04), mat('pigt', '#5E6675', .8), 10, 6); g.tube((0, -.32, .41), (0, -.40, .39), .03, .008, mat('beak', '#E0A24A', .5), 8); [g.ball((s * .085, -.27, .45), .028, mat('pupil', '#120F0E'), 8, 6) for s in (-1, 1)]; [g.tube((s * .07, 0, .08), (s * .07, -.02, -.02), .018, .018, mat('pigl', '#D9705A', .6), 6) for s in (-1, 1)]; A['pg'] = obj(g.done('pigeon')); A['wg'] = []
    for s in (-1, 1): g = Geo(); g.ball((s * .22, 0, 0), (.24, .15, .03), mat('pigw', '#A9B2BF', .8), 12, 6); A['wg'].append(obj(g.done('pw'), (s * .12, 0, .26), parent=A['pg']))
    Lk.area((2.5, -9, 7), (0, 0, 2.6), 1500, 5, '#FFF0D8')
def f_museum(t):
    P = A['mq']; pose(P, 'idle', 0, 0); P['neck'].rotation_euler = (0, 0, 0); P['armR'].rotation_euler = (-.2, -.1, 0); q = sm(u(t, 2.55, 3.4)); TOP = (0.0, .05, HATZ); A['pg'].location = (lerp(3.6, TOP[0], q), lerp(-1.2, TOP[1], q), lerp(HATZ + 1.5, TOP[2], q) + .25 * math.sin(pi * q)); A['pg'].rotation_euler = (0, .25 * (1 - q), lerp(-1.3, -.5, q) + (.5 if t > 3.8 else 0)); fl = 1 - u(t, 3.3, 3.5)
    for i, w in enumerate(A['wg']): s = -1 if i == 0 else 1; w.rotation_euler = (0, -s * (.8 * math.sin(t * 34) * fl + 1.45 * (1 - fl)), 0)
    k = sm(u(t, .2, 2.4)); aim(cam, (lerp(1.6, .25, k), lerp(-13.5, -8.6, k), lerp(2.6, 4.1, k)), (0, 0, lerp(3.5, 2.55, k)), 0, 25)
HATZ = 3.93
ZM.update(hook=1.45, shoe=1.35, train=1.2, hall=1.15, arrest=1.42, cash=1.42, guard=1.25, home=1.45, jail=1.35, museum=1.25)
SH = dict(hook=(b_hook, f_hook, 3), shoe=(b_shoe, f_shoe, 7), train=(b_train, f_train, 2.2), hall=(b_hall, f_hall, 2.5), arrest=(b_arrest, f_arrest, 8), cash=(b_cash, f_cash, 5.5), guard=(b_guard, f_guard, 3.5), home=(b_home, f_home, 2), jail=(b_jail, f_jail, 5), museum=(b_museum, f_museum, 4))
if __name__ == '__main__': run(SH, __file__)
