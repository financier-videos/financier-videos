"""EP 09 'the whale' in 3D"""
import sys; sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
from stage import *
SKY = ('#FFF0CF', '#F7D3A6', '#9CC6CC', '#5A9BB4'); HZ = srgb('#F3E2C2')
def beach(az=-62, el=30, e=4.4, dunes=True, fog=(.0028, 26)):
    Lk.sky(SKY); Lk.sun(az, el, e, '#FFE0AE'); K.fog(fog[0], fog[1], HZ); n, m = 150, 120; V = []
    for j in range(m):
        for i in range(n):
            x = (i / (n - 1) - .5) * 240; y = -90 + 110 * j / (m - 1); z = -.055 * max(0, y - 6) + .10 * mn.noise(Vector((x * .22, y * .22, 0))) + .03 * mn.noise(Vector((x * .9, y * .9, 2)))
            if dunes and y < -26: d = sm((-26 - y) / 22); z += d * (3.2 + 2.6 * mn.noise(Vector((x * .06, y * .06, 5))) + .6 * mn.noise(Vector((x * .25, y * .25, 5))))
            V.append((x, y, z))
    obj(K.mesh('sand', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], mat('sand', '#E2C793', .95, var=.22, vscale=.5, bump=.55, bscale=5, col2='#C9A973'), True))
    n, m = 130, 90; A['sea0'] = []; V = []
    for j in range(m):
        for i in range(n): V.append(((i / (n - 1) - .5) * 420, 11 + (j / (m - 1)) ** 2 * 260, 0))
    A['sea0'] = V; me = K.mesh('sea', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], mat('sea', '#3E8FA0', .12, var=.3, vscale=.12, bump=.35, bscale=1.6, col2='#7FC2BE'), True); A['sea'] = me; obj(me)
    A['foam'] = []
    for k in range(3):
        V = []; 
        for i in range(160): x = (i / 159 - .5) * 240; y = 13 + k * 9 + 1.3 * mn.noise(Vector((x * .12, k * 7, 0))) + .4 * mn.noise(Vector((x * .5, k * 7, 0))); V += [(x, y, 0), (x, y + (.9 + .5 * mn.noise(Vector((x * .3, k, 3)))) * (1.2 if k else 1.8), 0)]
        A['foam'].append(obj(K.mesh('foam', V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(159)], mat('foam', '#FBFAF2', .8, var=.05), True)))
    g = Geo(); hm = mat('hills', '#6F8A6A', 1, var=.2, vscale=.05); 
    for i, (x, w, h) in enumerate(((-120, 60, 15), (-70, 38, 8), (115, 60, 19), (75, 30, 7))): g.ball((x, 175, -3), (w, 26, h), hm, 30, 14, rough=.3, seed=i)
    obj(g.done('hills'))
def sea(t):
    V = A['sea0']; co = np.empty(len(V) * 3, np.float32); P = np.array(V, np.float32); P[:, 2] = -.35 + .16 * np.sin(P[:, 1] * .55 + t * 1.6 + .6 * np.sin(P[:, 0] * .07)) + .07 * np.sin(P[:, 0] * .5 - t * 1.3 + P[:, 1] * .3); A['sea'].vertices.foreach_set('co', P.ravel()); A['sea'].update()
    for k, o in enumerate(A['foam']): o.location = (0, -1.3 * math.sin(t * .8 + k * 1.7), -.13 - .06 * k)
def whale(cut=0):
    sk = mat('whale', '#5D7183', .32, var=.35, vscale=.5, bump=.35, bscale=2.2, col2='#8798A3', coat=.35); be = mat('belly', '#B9BFC0', .5, var=.15); g = Geo(); n, a = 46, 34; V = []
    for i in range(n + 1):
        v = i / n; x = -7.5 + 14 * v
        if v < .06: r = 1.75 * math.sqrt(v / .06) * .98 + .02
        elif v < .36: r = 1.75 + .12 * math.sin((v - .06) / .3 * pi)
        else: r = 1.53 * (1 - ((v - .36) / .64) ** 1.35) + .22
        zc = r * .92 - .15 * sm((v - .4) * 2) + .5 * sm((v - .75) * 4)
        for j in range(a):
            th = 2 * pi * j / a; q = sm((v - .22) / .16); ry, rz = r * (.93 + .07 * q), r * (1.06 - .06 * q); sq = 1 + .10 * abs(math.sin(2 * th)) * (1 - sm((v - .2) * 3)); V.append((x, ry * sq * math.cos(th), zc + rz * sq * math.sin(th)))
    F = [(i * a + j, (i + 1) * a + j, (i + 1) * a + (j + 1) % a, i * a + (j + 1) % a) for i in range(n) for j in range(a)]
    if cut: F = [f for f in F if not (cut_in(V[f[0]]))]
    if cut:
        pk = mat('blub', '#E9B7A6', .45, var=.2, vscale=2, bump=.2, coat=.4, col2='#F6DACB')
        for q, p in enumerate(V):
            d = (p[0] - 2.2) ** 2 + (p[1] + .3) ** 2 * .5 + (p[2] - 3.1) ** 2 - 3.0 - .8 * math.sin(p[0] * 5)
            if abs(d) < .62: g.ball((p[0], p[1] * .97, p[2] - .06), (.27, .22, .20), pk, 10, 7, rough=.35, seed=q % 11)
    g.add(V, F, sk, True); g.add(V, [list(range(a))], sk, True)
    fl = [(6.3, 0, .75), (7.4, -2.5, .95), (8.5, -2.9, 1.0), (7.8, -.9, .95), (7.6, 0, .9), (7.8, .9, .95), (8.5, 2.9, 1.0), (7.4, 2.5, .95)]; g.add([(x, y, z + .13) for x, y, z in fl] + [(x, y, z - .10) for x, y, z in fl], [[0, 1, 2, 3, 4, 5, 6, 7], [15, 14, 13, 12, 11, 10, 9, 8]] + [[i, i + 8, (i + 1) % 8 + 8, (i + 1) % 8] for i in range(8)], sk)
    g.ball((-2.2, -2.0, .55), (1.0, .55, .16), sk, 16, 8); g.ball((-5.0, 0, .30), (2.2, .42, .22), be, 18, 8)   # flipper, jaw
    for sgn in (-1, 1): 
        dk = mat('pupil', '#120F0E'); c = Vector((-3.6, -1.70, 1.35)); g.tube(c + Vector((-.22, -.03, -.22 * sgn)), c + Vector((.22, -.03, .22 * sgn)), .055, .055, dk, 8)
    g.tube((-7.1, -1.10, .72), (-3.9, -1.66, .62), .05, .05, mat('mouthline', '#3C4A56', .6), 8)
    for i in range(16): r = random.Random(i); x = r.uniform(-6.8, -1); g.ball((x, -1.62 + .1 * r.random(), r.uniform(.9, 2.3)), (.13, .05, .13), mat('barn', '#C9C7B8', .9), 8, 6)
    return obj(g.done('whale'))
def cut_in(p): return (p[0] - 2.2) ** 2 + (p[1] + .3) ** 2 * .5 + (p[2] - 3.1) ** 2 < 3.0 + .8 * math.sin(p[0] * 5)
def gull(bib=False):
    g = Geo(); w = mat('gullw', '#F7F5EE', .7, var=.04); gr = mat('gullg', '#8E9AA3', .7, var=.08); ye = mat('beak', '#F2A321', .4); g.ball((0, 0, .42), (.17, .34, .18), w, 16, 10); g.ball((0, -.30, .72), (.135, .15, .14), w, 14, 10); g.tube((0, -.25, .5), (0, -.29, .68), .10, .09, w, 12); g.tube((0, -.42, .70), (0, -.62, .67), .045, .012, ye, 8); g.ball((0, .38, .44), (.09, .2, .05), gr, 10, 6)
    for sx in (-1, 1): g.ball((sx * .16, .06, .46), (.05, .30, .13), gr, 12, 8); g.ball((sx * .085, -.385, .76), .045, mat('eye', '#FFFFFF', .15), 10, 8); g.ball((sx * .098, -.420, .76), .022, mat('pupil', '#120F0E'), 8, 6); g.tube((sx * .07, 0, .28), (sx * .07, -.02, .03), .018, .018, ye, 6); g.ball((sx * .07, -.07, .02), (.05, .10, .015), ye, 8, 4)
    if bib: rd = mat('bib', '#D8433A', .8); g.ball((0, -.315, .50), (.13, .06, .15), rd, 12, 8); g.tube((-.10, -.24, .60), (.10, -.24, .60), .03, .03, rd, 6)
    return g.done('gull')
def crate():
    g = Geo(); wd = mat('crate', '#C08E54', .85, var=.25, bump=.3, bscale=9); g.box((0, 0, .32), (.95, .7, .62), wd, bev=.03)
    for z in (.08, .56): g.box((0, 0, z), (1.0, .75, .09), mat('crate2', '#A67640', .85, var=.2), bev=.02)
    for i in range(6): g.tube((-.36 + .145 * i, 0, .62), (-.36 + .145 * i, 0, .92), .06, .06, mat('dyn', '#D23B2E', .6), 10); g.tube((-.36 + .145 * i, 0, .92), (-.34 + .145 * i, .02, 1.04), .012, .008, mat('fuse', '#EFE6CF', .8), 5)
    return g.done('crate')
def plunger():
    g = Geo(); g.box((0, 0, .32), (.62, .5, .64), mat('redp', '#C8402F', .5, var=.12, coat=.2), bev=.04); b = obj(g.done('plb')); g = Geo(); st = mat('metal', '#77797A', .35, .9); g.tube((0, 0, 0), (0, 0, .75), .04, .04, st, 10); g.tube((-.34, 0, .75), (.34, 0, .75), .06, .06, mat('grip', '#2B2725', .8), 10); h = obj(g.done('plh'), (0, 0, .55), parent=b); return b, h
def wheels(g, L, y=.95, r=.48):
    for x in L:
        for sy in (-1, 1): g.tube((x, sy * (y - .22), r), (x, sy * y, r), r, r, mat('tire', '#25211F', .85), 24); g.tube((x, sy * (y - .02), r), (x, sy * (y + .02), r), r * .55, r * .5, mat('hub', '#D5D7D6', .25, .9), 18)
def truck():
    g = Geo(); og = mat('hwy', '#F08A24', .4, var=.08, coat=.4); wn = mat('win', '#4C6E7C', .1, coat=1); st = mat('chrome', '#D5D7D6', .2, .95); g.box((-1.5, 0, 1.05), (1.5, 1.95, .75), og, bev=.14); g.box((-.35, 0, 1.45), (1.35, 1.9, 1.55), og, bev=.16); g.box((-1.02, 0, 1.80), (.10, 1.6, .62), wn, bev=.03, rot=(0, .15, 0))
    for sy in (-1, 1): g.box((-.38, sy * .955, 1.80), (.85, .03, .55), wn, bev=.01)
    g.box((1.55, 0, 1.1), (2.5, 2.0, .16), og, bev=.03); [g.box((1.55, sy * .98, 1.45), (2.5, .09, .62), og, bev=.03) for sy in (-1, 1)]; g.box((-2.32, 0, .80), (.14, 1.95, .22), st, bev=.05); [g.ball((-2.27, sy * .68, 1.12), (.07, .17, .17), mat('lampglow', '#FFF0C0', emit=5), 14, 8) for sy in (-1, 1)]; g.ball((-.35, 0, 2.28), (.16, .16, .14), mat('beacon', '#FFB020', emit=9), 14, 8); wheels(g, (-1.45, 1.7), .98, .52); o = obj(g.done('truck')); text3d('HIGHWAY DEPT', (1.55, -1.035, 1.45), .36, mat('txt', '#FFFFFF', .6), parent=o); return o
def car(col='#D63A34'):
    R = empty('car'); p = mat('carp', col, .22, var=.03, coat=1); wn = mat('win', '#4C6E7C', .1, coat=1); st = mat('chrome', '#D5D7D6', .2, .95); g = Geo(); g.box((0, 0, .72), (5.0, 1.95, .62), p, bev=.17); g.box((0, 0, .50), (5.05, 1.98, .10), st, bev=.03); [g.box((s * 2.50, 0, .55), (.16, 1.9, .20), st, bev=.05) for s in (-1, 1)]; [g.ball((-2.47, sy * .70, .80), (.06, .16, .14), mat('lampglow', '#FFF0C0', emit=5), 14, 8) for sy in (-1, 1)]; [g.box((2.50, sy * .70, .80), (.05, .36, .16), mat('tail', '#FF4A30', emit=2)) for sy in (-1, 1)]; b = obj(g.done('cb'), parent=R)
    g = Geo(); g.box((.25, 0, .30), (2.5, 1.70, .62), wn, bev=.22); g.box((.25, 0, .60), (1.95, 1.62, .10), p, bev=.04); [g.box((x, sy * .78, .30), (.09, .07, .58), p, rot=(0, r, 0)) for x, r in ((-.95, .5), (.3, 0), (1.42, -.45)) for sy in (-1, 1)]; c = obj(g.done('cc'), (0, 0, 1.0), parent=R); g = Geo(); wheels(g, (-1.6, 1.6), .96, .42); w = obj(g.done('cw'), parent=R); g = Geo(); rb = mat('ribbon', '#FFD23C', .4, coat=.4); g.box((0, 0, 0), (.24, 1.99, .02), rb); g.box((0, -.99, -.30), (.24, .02, .6), rb); [g.ball((sx * .28, 0, .16), (.30, .16, .17), rb, 16, 10) for sx in (-1, 1)]; g.ball((0, 0, .15), .13, rb, 12, 8); bw = obj(g.done('bow'), (.25, 0, .66), parent=c); A.update(cR=R, cb=b, cc=c, cw=w, bow=bw); return R
def chunkmesh(s, seed=0):
    g = Geo(); g.ball((0, 0, 0), (s, s * .72, s * .42), mat('blub', '#E9B7A6', .45, var=.2, vscale=2, bump=.2, coat=.4, col2='#F6DACB'), 14, 10, rough=.5, seed=seed); g.ball((0, 0, s * .16), (s * .97, s * .70, s * .36), mat('whale', '#5D7183'), 14, 10, rough=.5, seed=seed); return g.done('chunk')
def highway(name, loc, rz=0, hat='#F08A24', shirt='#F08A24'): return person(name, shirt, '#3B4652', hat, loc, rz)
def expert(loc, rz=0): P = person('ex', '#8A7B5E', '#5B4F3C', None, loc, rz, tie=True); hair(P, '#8A8178'); fedora(P, wide=.09); return P
CR = [('#3E8E7E', '#7A4A2A', 0), ('#D9566B', '#E0B04A', 1), ('#4A72B0', '#2E2320', 0), ('#E0A63A', '#5A3A22', 1), ('#7A5C9E', '#C9763A', 0), ('#C8583C', '#2E2320', 1), ('#5E9BC4', '#8A5A30', 0)]
def civ(i, loc, rz=0, sc=1): c, h, l = CR[i % 7]; P = person(f'cv{i}', c, ['#33475C', '#6B5A46', '#4A4A52'][i % 3], None, loc, rz, sc); hair(P, h, l); return P
# ------------ shots
def b_hook():
    beach(); A['w'] = whale(); A['bm'] = Boom((1.2, 0, .3), 1.9); A['b'], A['h'] = plunger(); A['b'].location = (-1.5, -20.6, 0); A['p'] = highway('boss', (-1.5, -19.6, 0), 0); r = random.Random(4); A['ch'] = [(obj(chunkmesh(r.uniform(.25, .6), i)), Vector((r.uniform(-7, 7), r.uniform(-9, 2), r.uniform(9, 17))), r.uniform(0, 6)) for i in range(26)]; Lk.area((2, -30, 8), (-1.5, -20, 1.5), 900, 6, '#FFF0D8')
def f_hook(t):
    T0 = .42; sea(t); P = A['p']; k = sm(u(t, .12, .36)); A['h'].location.z = .55 - .42 * k; rest(P, 'idle', t, 0, 'effort' if t < T0 else 'shock', (0, -.4) if t < T0 else (0, .4)); P['hip'].rotation_euler.x = .15 + .45 * k * (t < .75); P['armL'].rotation_euler = (-1.25 + .35 * k, .12, 0); P['armR'].rotation_euler = (-1.25 + .35 * k, -.12, 0); P['foreL'].rotation_euler = P['foreR'].rotation_euler = (-.15, 0, 0)
    turn = sm(u(t, .8, 1.15)); P['root'].rotation_euler.z = pi * (1 - turn) if t < 5 else 0; P['root'].location = (-1.5, -21.7 + .2 * turn, 0); 
    if t > 1.15: rest(P, 'shrug', t, 0, 'worry', (.1, .1))
    A['bm'].at(t - T0); A['w'].hide_render = t > T0 + .10 and False
    for o, v, ph in A['ch']: q = t - T0; p = Vector((1.2, 0, 1.5)) + v * q - Vector((0, 0, 5.2 * q * q)); o.hide_render = q < 0 or p.z < .1; o.location = p; o.rotation_euler = (ph + q * 5, ph * 2 + q * 4, 0)
    sh = .16 * math.exp(-max(0, t - T0) * 2.4) * (t > T0); aim(cam, (.7 + sh * math.sin(t * 70), -29.2 + .4 * t, 2.2 + sh * math.cos(t * 61)), (.0, -8, 5.0), .5 * sh * math.sin(t * 50), 24)
def b_long():
    beach(); A['w'] = whale(); A['p'] = civ(2, (2.2, -4.6, 0), 0); A['q'] = highway('hw', (4.4, -4.2, 0), 0); A['fl'] = Spray(26, 9, .03, '#2A2622'); g = Geo(); ye = mat('tape', '#FFD23C', .5); g.box((0, -3.0, .10), (14.6, .16, .05), ye); [g.box((x, -3.0, .5), (.09, .09, 1.0), ye) for x in (-7.4, 7.2)]; obj(g.done('tape')); text3d('45 FEET', (-1.8, -3.05, .62), 1.0, mat('txtd', '#FFD23C', .5), ext=.08); Lk.area((6, -18, 9), (0, -3, 1.5), 1100, 7, '#FFF0D8')
def f_long(t):
    sea(t); k = sm(u(t, 0, 2.6)); s = t > 3.0; rest(A['p'], 'idle', t, 0, 'worry' if s else 'calm', (-.6, .2)); P = A['p']; q = sm(u(t, 3.0, 3.35)); P['armR'].rotation_euler = (-1.9 * q, -.1 + .65 * q, 0); P['foreR'].rotation_euler = (-1.75 * q, .2 * q, 0); P['neck'].rotation_euler.x -= .16 * q
    Q = A['q']; rest(Q, 'idle', t, 1, 'worry' if s else 'calm', (.5, .1)); q2 = sm(u(t, 3.3, 3.7)); Q['armL'].rotation_euler = (-1.9 * q2, .1 - .65 * q2, 0); Q['foreL'].rotation_euler = (-1.75 * q2, -.2 * q2, 0)
    for o, z, r in A['fl'].O: o.location = (3 * math.sin(t * 2 * z[0] + z[1] * 6) + 1 + 3 * (z[2] - .5), -2 + math.cos(t * 2.4 * z[3] + z[4] * 6), 3.4 + z[5] * 1.8 + .3 * math.sin(t * 7 + z[6] * 6)); o.scale = (.05,) * 3
    aim(cam, (lerp(-7.2, 2.9, k), lerp(-11.0, -11.5, sm(u(t, 2.4, 3.4))), 2.1), (lerp(-5.6, 2.9, k), 0, 2.35), 0, lerp(23, 25, k))
def b_road():
    beach(); A['w'] = whale(); A['w'].location = (0, 6, 0); g = Geo(); ye = mat('lane', '#FFD23C', .7, var=.1); [g.box((x, -3.0, .14), (1.7, .28, .04), ye) for x in range(-24, 25, 3)]; wh = mat('lanew', '#F7F5EE', .7, var=.08); g.box((0, -7.0, .13), (60, .22, .04), wh); g.box((0, 1.0, .13), (60, .22, .04), wh); obj(g.done('lanes')); A['t'] = truck(); A['t2'] = None
    g = Geo(); st = mat('metal', '#77797A', .35, .9); g.tube((0, .10, 0), (0, .10, 4.0), .08, .08, st, 10); g.box((0, 0, 4.3), (2.9, .10, 1.7), mat('sign', '#1F7A4D', .5, var=.05), bev=.03); g.box((0, .02, 4.3), (3.05, .08, 1.85), mat('signw', '#F7F5EE', .5), bev=.03); A['s'] = obj(g.done('sign'), (2.0, -1.0, 0)); text3d('HIGHWAY DEPT.', (0, -.07, 4.60), .47, mat('txt', '#FFFFFF', .6), parent=A['s']); text3d('(YES, THE BEACH TOO)', (0, -.07, 3.96), .34, mat('txt', '#FFFFFF', .6), parent=A['s']); A['p'] = highway('d1', (0, 0, 0), 0); A['q'] = highway('d2', (0, 0, 0), 0, '#F2B417'); A['du'] = Spray(110, 4, .06, '#E2C793'); A['g'] = [obj(gull(), (3.6 + i * .8, -4.2 - .3 * i, .05), (0, 0, .6 - .3 * i)) for i in range(2)]; Lk.area((3, -20, 9), (0, -4, 2), 1100, 7, '#FFF0D8')
def f_road(t):
    sea(t); k = sm(u(t, -.1, .45)); b = 1 + .25 * math.exp(-t * 5) * math.sin(t * 26); A['s'].scale = (k * b, k * b, k * b + .001); x = lerp(17, -.9, sm(u(t, 2.35, 3.6)) ); T = A['t']; T.location = (x, -5.0, .1 + .03 * math.sin(t * 40) * (t < 3.6)); T.rotation_euler = (0, -.05 * math.exp(-max(0, t - 3.5) * 4) * (t > 3.4), 0); A['du'].ring(t, .7, .1, 2.2, sm(u(t, 2.4, 2.7)) * (1 - sm(u(t, 3.5, 4.2))), 1.0, (x + 3, -5.0))
    for i, (P, dx) in enumerate(((A['p'], -2.9), (A['q'], -4.1))): on = sm(u(t, 3.5 + .12 * i, 3.85 + .12 * i)); P['root'].location = ((-2.4, -1.05)[i] + x + .9, lerp(-6.25, -6.7 - .25 * i, on), lerp(.62, .1, on) + .5 * math.sin(pi * on)); rest(P, 'idle', t, i, 'smile', (.4 - .8 * i, .1)); P['root'].rotation_euler.z = (.25, -.25)[i]
    for i, o in enumerate(A['g']): o.rotation_euler.z = (.6 - .3 * i) + (.9 if (t * .9 + i * .4) % 1 < .5 else 0)
    j = sm(u(t, 2.2, 3.4)); aim(cam, (lerp(1.2, .6, j), lerp(-13.5, -16.0, j), 2.2), (lerp(1.6, .3, j), -2, lerp(3.35, 2.75, j)), 0, 25)
def b_plan():
    beach(); A['w'] = whale(); r = random.Random(2); cr = crate(); L = [(-3.6, -3.0, 0), (-2.5, -3.1, 0), (-1.4, -2.95, 0), (-.3, -3.1, 0), (.8, -3.0, 0), (1.9, -3.1, 0), (-3.0, -3.0, .66), (-1.9, -3.05, .66), (-.8, -3.0, .66), (.3, -3.0, .66), (-2.4, -3, 1.32), (-1.3, -3, 1.32), (-.2, -3, 1.32)]; A['c'] = [(obj(cr, (x, y, z)), x, y, z) for x, y, z in L]; A['p'] = highway('d1', (2.9, -4.6, 0), .3); A['q'] = highway('d2', (-4.6, -4.3, 0), -.3, '#F2B417'); A['g'] = [obj(gull(True), (-1.1 + .85 * i, -7.4 - .25 * (i % 2), .02), (0, 0, .25 - .22 * i), 1.35) for i in range(4)]; Lk.area((3, -18, 9), (0, -4, 1.5), 1100, 7, '#FFF0D8')
def f_plan(t):
    sea(t)
    for i, (o, x, y, z) in enumerate(A['c']): q = u(t, .10 + i * .10, .34 + i * .10); o.hide_render = q <= 0; o.location.z = z + 4.5 * (1 - q) ** 2; o.rotation_euler.z = .3 * (1 - q); b = max(0, 1 - abs(q - 1) * 8); o.scale = (1 + .06 * b, 1 + .06 * b, 1 - .1 * b)
    rest(A['p'], 'cheer' if t < 1.0 else 'idle', t, 0, 'happy', (-.4, 0)); rest(A['q'], 'idle', t, .3, 'smile', (.6, 0)); k = sm(u(t, 2.55, 3.15)); up = sm(u(t, 2.7, 3.0))
    for i, o in enumerate(A['g']): o.location.z = lerp(-1.4, .02, sm(u(t, 2.55 + .07 * i, 2.85 + .07 * i))); o.rotation_euler = (.12 * math.sin(t * 11 + i * 1.7) * up, 0, .25 - .22 * i + (.5 if (t * 1.1 + i * .37) % 1 < .3 else 0)); o.hide_render = t < 2.5
    aim(cam, (lerp(1.2, .2, k), lerp(-14.2, -13.2, k), lerp(2.9, 1.5, k)), (lerp(-.4, .15, k), lerp(-2, -6, k), lerp(2.1, 1.55, k)), 0, lerp(25, 27, k))
def b_warn():
    beach(); A['w'] = whale(); A['w'].location.y = 3; cr = crate(); [obj(cr, (-4.2 + 1.08 * (i % 7) + .4 * (i // 7), -1.6 - .1 * (i % 2), .66 * (i // 7))) for i in range(19)]; A['e'] = expert((-1.05, -7.0, 0), 0); A['p'] = highway('boss', (1.15, -6.7, 0), 0); g = Geo(); g.box((0, 0, 0), (.62, .05, .8), mat('clip', '#B98A54', .8), bev=.02); g.box((0, -.03, -.02), (.52, .03, .68), mat('paper', '#FBF8EE', .9)); obj(g.done('clip'), (0, -.12, -.34), (1.1, 0, 0), parent=A['p']['foreL']); Lk.area((2, -17, 8), (0, -7, 1.7), 900, 6, '#FFF0D8')
def f_warn(t):
    sea(t); E = A['e']; ig = t > 3.55; rest(E, 'panic' if not ig else 'grab', t * .75, 0, 'shock' if ig else 'fear', (.8, 0) if t < 3.5 else (0, .1), mouth=talk(t, 1.0) if not ig else None); E['legL'].rotation_euler = E['legR'].rotation_euler = (0, 0, 0); E['root'].rotation_euler.z = .72 if not ig else lerp(.72, .05, sm(u(t, 3.6, 4.0)))
    if not ig: w = t * 5.0; E['armL'].rotation_euler = (-1.0 + .5 * math.sin(w), .5, 0); E['armR'].rotation_euler = (-1.7 + .6 * math.sin(w * 1.3), -.2, 0); E['foreL'].rotation_euler = E['foreR'].rotation_euler = (-.6, 0, 0); E['hip'].location.z = .62 + .04 * abs(math.sin(w))
    P = A['p']; rest(P, 'idle', t, 0, 'calm' if t < 3.6 else 'smile', (-.1, -.7) if t < 3.6 else (0, .1)); P['root'].rotation_euler.z = lerp(.15, .15 + 0, 0) ; P['foreL'].rotation_euler = (-1.35, 0, 0); P['armL'].rotation_euler = (-.35, .15, 0); P['foreR'].rotation_euler = (-1.5, .4 + .1 * math.sin(t * 9), 0); P['neck'].rotation_euler.x = .18 if t < 3.6 else 0
    aim(cam, (.35 - .1 * t, -14.6 + .32 * t, 2.35), (.05, -4, 2.05), 0, 27)
def crowdset(n=7, y0=-31):
    A['cv'] = []
    for i, (x, y, s) in enumerate(((-2.6, y0 - 4.6, 1), (-1.2, y0 - 5.3, .72), (.35, y0 - 4.2, 1), (1.8, y0 - 5.2, 1), (3.0, y0 - 3.9, .78), (-4.0, y0 - 3.6, 1), (4.4, y0 - 4.6, 1))): A['cv'].append((civ(i, (x, y, dz(x, y)), pi, s), x, y, s))
def dz(x, y):
    d = sm((-26 - y) / 22); return .10 * mn.noise(Vector((x * .22, y * .22, 0))) + d * (3.2 + 2.6 * mn.noise(Vector((x * .06, y * .06, 5))) + .6 * mn.noise(Vector((x * .25, y * .25, 5))))
def b_crowd():
    beach(); A['w'] = whale(); A['w'].location = (1, 2, 0); crowdset(); x, y = 2.6, -33.2; z = dz(x, y); g = Geo(); g.tube((0, 0, 0), (.15, 0, 3.0), .05, .05, mat('signw', '#F7F5EE', .5), 8); n = 16
    for i in range(n): a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n; g.add([(.16, 0, 3.2), (.15 + 1.9 * math.cos(a), 1.9 * math.sin(a), 2.45), (.15 + 1.9 * math.cos(b), 1.9 * math.sin(b), 2.45)], [[0, 1, 2]], mat('um1', '#E2543F', .8) if (i // 2) % 2 else mat('um2', '#FBF3DE', .8))
    obj(g.done('umb'), (x + 1.4, y, z)); g = Geo(); [g.box((-1.8 + .6 * i, 0, .05), (.6, 2.0, .06), mat('um1', '#E2543F') if i % 2 else mat('um2', '#FBF3DE')) for i in range(5)]; g.box((-.6, .1, .32), (.8, .55, .5), mat('bask', '#A9773F', .9, var=.3, bump=.4), bev=.05); obj(g.done('pic'), (-1.0, y + .3, dz(-1.0, y + .3) + .05), (-.10, 0, .1)); A['bm'] = Boom((1.5, 2, .3), 2.6); Lk.area((0, -46, 13), (0, -35, 5), 700, 7, '#FFF0D8')
def f_crowd(t):
    sea(t); T0 = A.get('T0', 99)
    for i, (P, x, y, s) in enumerate(A['cv']): 
        P['root'].location.z = dz(x, y); 
        if t < T0: rest(P, 'cheer' if i % 3 == 0 else 'idle', t * .8, i * .3, 'happy', (0, 0)); P['root'].rotation_euler.z = pi + .25 * math.sin(i * 2 + t * .4)
        else: rest(P, 'cheer' if t < T0 + .15 else 'grab', t, i * .3, 'shock', (0, .3)); tt = sm(u(t, T0 + .5 + .05 * i, T0 + .85 + .05 * i)); P['root'].rotation_euler.z = pi * (1 - tt) + .2 * math.sin(i * 2)
    A['bm'].at(t - T0); sh = .10 * math.exp(-max(0, t - T0) * 2.0) * (t > T0); zc = dz(.4, -43) + 2.5; aim(cam, (.4 + sh * math.sin(t * 66), -43.5 + .35 * t, zc + sh * math.cos(t * 57)), (.4, -20, zc - .3 + (1.2 * sm(u(t, T0, T0 + .6)))), .4 * sh * math.sin(t * 47), 26)
def b_boom(): b_crowd(); A['T0'] = 1.38
def b_rain():
    b_crowd(); A['w'].hide_render = False; r = random.Random(7); A['ch'] = [(obj(chunkmesh(r.uniform(.22, .55) * (1.6 if i % 9 == 0 else 1), i % 8)), r.uniform(-5.5, 6), r.uniform(-38, -29), r.uniform(-.2, 1.25), r.uniform(0, 6)) for i in range(34)]; A['du'] = [Spray(16, 20 + i, .13, '#E2C793') for i in range(0)]
def f_rain(t):
    sea(t); A['bm'].at(t + 1.25)
    for i, (P, x, y, s) in enumerate(A['cv']): d = -1 if i % 2 else 1; xx = x + d * t * 1.8 * (.6 + .1 * i); yy = y - .9 * t; P['root'].location = (xx, yy, dz(xx, yy)); rest(P, 'panic', t, i * .23, 'shock', (.2 * d, .5)); P['root'].rotation_euler.z = d * .75; P['neck'].rotation_euler.x -= .15
    for o, x, y, t0, ph in A['ch']:
        q = t - t0; g = dz(x, y) + .15; z = g + 11.5 * (.62 - q) * 1.4 if q < .62 else g + .55 * abs(math.sin((q - .62) * 9)) * math.exp(-(q - .62) * 5); o.location = (x + .6 * (q - .62) * (q < .62), y, z); o.rotation_euler = (ph + min(q, .7) * 6, ph + min(q, .7) * 4, 0); o.hide_render = z > 16
    zc = dz(.4, -43) + 2.6; aim(cam, (.4, -44.2, zc), (.4, -20, zc + .1), .02 * math.sin(t * 23), 25)
def b_still():
    beach(); A['w'] = whale(1); g = Geo(); pk = mat('blub', '#E9B7A6', .45, var=.2, vscale=2, bump=.2, coat=.4, col2='#F6DACB'); g.ball((2.2, -.05, .98), (1.5, .98, .98), pk, 24, 16, rough=.25, seed=3); [g.ball((2.2 + 1.72 * math.cos(q), -.05 - .3 * math.sin(q), 1.62 + .30 * abs(math.cos(q)) + .1 * math.sin(3 * q)), (.36, .42, .30), pk, 14, 9, rough=.35, seed=int(q * 10)) for q in [i * .33 for i in range(20)]]; obj(g.done('hole')); r = random.Random(5); [obj(chunkmesh(r.uniform(.2, .5), i), (r.uniform(-8, 8), r.uniform(-8, -2.6), .12), (0, 0, r.uniform(0, 6))) for i in range(15)]; A['p'] = highway('boss', (-1.6, -7.2, 0), 0); A['b'], A['h'] = plunger(); A['b'].location = (-.2, -7.4, 0); A['h'].location.z = .13; g = Geo(); g.ball((0, 0, 0), (2.6, 2.0, .06), mat('scorch', '#6B5A44', 1, var=.4), 24, 6); obj(g.done('sc'), (2.2, -2.8, .12)); V = Geo(); so = mat('soot', '#4A423A', 1); [V.ball((sx * .3, -.40, .50 + .1 * sx), (.10, .05, .08), so, 10, 6) for sx in (-1, 1)]; obj(V.done('soot'), parent=A['p']['neck']); Lk.area((3, -18, 8), (0, -6, 1.7), 1000, 6, '#FFF0D8')
def f_still(t):
    sea(t); P = A['p']; a = t > 2.05; rest(P, 'idle' if t < 3.0 else 'shrug', t, 0, 'worry', (.9, .1) if t < 1.7 else (0, .95) if t < 3.0 else (0, .1)); P['root'].rotation_euler.z = -.0; k = sm(u(t, 1.9, 2.3)) * (1 - sm(u(t, 2.95, 3.2))); P['neck'].rotation_euler = (-.42 * k, 0, .45 * (1 - sm(u(t, 1.5, 1.9))) - .0); aim(cam, (.6 - .12 * t, -15.2 + .25 * t, 2.4), (.35, -4, 2.55 + .7 * k), 0, 26)
def lot():
    beach(az=-50, el=34, dunes=True); g = Geo(); g.box((0, -30, 0), (60, 12, .1), mat('asph', '#6C6A68', .95, var=.2, bump=.3, bscale=20)); [g.box((x, -30, .06), (.14, 5.0, .02), mat('lanew', '#F7F5EE', .7)) for x in (-10.5, -3.5, 3.5, 10.5)]; o = obj(g.done('lot'), (0, 30 - 2, 0)); car(); A['cR'].location = (0, -2, .05); A['cR'].rotation_euler.z = -.42
def b_car():
    lot(); A['w'] = whale(1); A['w'].location = (-26, 9, 0); A['w'].scale = (.5,) * 3; g = Geo(); r = 1.15; g.ball((0, 0, 0), (1.45, 1.1, .42), mat('blub', '#E9B7A6', .45, var=.2, vscale=2, bump=.2, coat=.4, col2='#F6DACB'), 26, 16, rough=.35, seed=4); g.ball((0, 0, .20), (1.42, 1.08, .36), mat('whale', '#5D7183'), 26, 16, rough=.35, seed=4); A['ck'] = obj(g.done('big')); A['sp'] = Spray(110, 6, .10, '#CFE3E8'); A['e'] = expert((3.0, -4.2, .05), -.5); A['g'] = [obj(gull(), (-3.4, -5.2, .05), (0, 0, .5))]; Lk.area((3, -15, 8), (0, -3, 1.3), 1000, 6, '#FFF0D8')
def crush(k):
    A['cc'].scale = (1 + .10 * k, 1 + .14 * k, 1 - .86 * k); A['cc'].location.z = 1.0 - .22 * k; A['cb'].scale = (1 + .03 * k, 1 + .12 * k, 1 - .34 * k); A['cw'].scale = (1, 1 + .28 * k, 1); A['bow'].hide_render = k > .5
def f_car(t):
    TH = 4.45; sea(t); q = u(t, 1.9, TH); fly = Vector((lerp(-7, .10, q), lerp(66, -2.05, q), 1.15 + 17 * 4 * q * (1 - q) * (1 - .45 * q))); hit = t >= TH; k = sm(u(t, TH, TH + .07)); wob = math.exp(-max(0, t - TH) * 6) * math.sin((t - TH) * 38) * .10 if hit else 0; crush(max(0, min(1, k + wob))); A['ck'].location = fly if not hit else (.10, -2.05, .98 + .05 * wob); A['ck'].rotation_euler = (t * 4 * (not hit), t * 3 * (not hit), .4); A['ck'].hide_render = t < 1.9
    A['cR'].location.z = .05 + (.12 * max(0, math.sin((t - TH) * 16)) * math.exp(-(t - TH) * 5) if hit else 0)
    for o, z, r in A['sp'].O: qq = t - TH; o.hide_render = qq < 0 or qq > 1.1; th = z[0] * 6.28; v = 2 + z[1] * 5; o.location = (.1 + v * qq * math.cos(th), -2 + v * qq * math.sin(th), 1.0 + (2 + 5 * z[2]) * qq - 8 * qq * qq); o.scale = (.03 + .07 * z[3],) * 3
    E = A['e']; E['root'].hide_render = False; E['root'].location = (2.9, -5.0, .05); rest(E, 'cheer' if t < 1.6 else 'idle', t * .8, 0, 'smile' if t < 3.6 else 'shock', (-.7, .1) if not (2.2 < t < TH) else (-.3, .9)); E['root'].rotation_euler.z = -.65 if t < TH + .2 else lerp(-.65, -.2, sm(u(t, TH + .5, TH + .9)))
    if hit: rest(E, 'grab', t, 0, 'shock', (-.8, 0)); E['root'].rotation_euler.z = -.65
    sh = .16 * math.exp(-max(0, t - TH) * 3) * hit; z = .8 * sm(u(t, 2.0, 3.2)) * (1 - sm(u(t, 4.0, TH))); aim(cam, (.9 + sh * math.sin(t * 70), -13.6 + .22 * t, 2.7 + sh * math.cos(t * 63)), (.35, -2, 1.75 + 2.2 * z), .4 * sh * math.sin(t * 50), 24)
def b_end(): b_car()
def f_end(t):
    sea(t); crush(1); A['ck'].location = (.10, -2.05, .98); A['ck'].rotation_euler = (0, 0, .4); E = A['e']; E['root'].location = (1.0, -6.4, .05); k = sm(u(t, .9, 1.25)); rest(E, 'idle', t, 0, 'worry', (-.8 * (1 - k), .0), blinkseed=1.4, mouth=(.7, .5, .10)); E['root'].rotation_euler.z = lerp(-.9, 0, k); 
    for o, z, r in A['sp'].O: o.hide_render = True
    A['g'][0].location = (-1.35, -2.4, 1.36); A['g'][0].rotation_euler.z = .4 + (.8 if (t * .9) % 1 < .4 else 0); A['g'][0].scale = (1.3,) * 3; A['g'][0].hide_render = t < 1.7
    aim(cam, (.75, -13.4 + .75 * t, 2.35), (.35, -3, 1.72), 0, lerp(26, 31, sm(u(t, 0, 2.4))))
ZM.update(plan=1.0, hook=1.0, car=1.05)
SH = dict(hook=(b_hook, f_hook, 4), long=(b_long, f_long, 4.3), road=(b_road, f_road, 5), plan=(b_plan, f_plan, 4.4), warn=(b_warn, f_warn, 4.7), crowd=(b_crowd, f_crowd, 4), boom=(b_boom, f_crowd, 2), rain=(b_rain, f_rain, 1.3), still=(b_still, f_still, 3.5), car=(b_car, f_car, 6), end=(b_end, f_end, 2.5))
if __name__ == '__main__': run(SH, __file__)
