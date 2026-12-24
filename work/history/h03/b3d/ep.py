"""EP 03 'the dead jockey' in 3D"""
import sys; sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
from stage import *
from horse import *
SKY = ('#FFF3D6', '#F9DDB2', '#A6D2DC', '#5AA3C6'); HZ = srgb('#F2E8CC'); RY = pi / 2   # rz=RY -> runs towards +x
TR = '#F4EDE0'
def tree(seed):
    r = random.Random(seed); g = Geo(); g.tube((0, 0, 0), (0, 0, 2.6), .28, .18, mat('trunk', '#6B4A33', .9, var=.2), 10); lf = mat('leaf%d' % (seed % 3), ['#6E9A45', '#5C8A4A', '#88A84C'][seed % 3], .95, var=.3, vscale=.8, bump=.6, bscale=3)
    for i in range(7): g.ball((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(3, 5)), r.uniform(1.1, 1.8), lf, 16, 12, rough=.45, seed=i + seed)
    return g.done('tree')
def track(x0=-45, x1=95, hur=(), stand_=True, finish=None):
    Lk.sky(SKY); Lk.sun(-48, 36, 4.6, '#FFE4B8'); K.fog(.0035, 26, HZ); g = Geo(); g.add([(-260, -60, 0), (300, -60, 0), (300, 220, 0), (-260, 220, 0)], [[0, 1, 2, 3]], mat('turf', '#7FA84A', .95, var=.25, vscale=.25, bump=.5, bscale=5, col2='#94B55A')); st = mat('turf2', '#8DBB55', .95, var=.15, vscale=.6, bump=.5, bscale=6)
    for i in range(int((x1 - x0) / 4)): 
        if i % 2: x = x0 + i * 4; g.add([(x, -40, .012), (x + 4, -40, .012), (x + 4, 5.5, .012), (x, 5.5, .012)], [[0, 1, 2, 3]], st)
    w = mat('rail', '#FBF8F0', .5, var=.03, coat=.2); g.tube((x0, 5.6, 1.15), (x1, 5.6, 1.15), .075, .075, w, 8); [g.tube((x, 5.6, 0), (x, 5.75, 1.15), .055, .055, w, 6) for x in np.arange(x0, x1, 2.6)]; obj(g.done('turf')); r = random.Random(3); T = [tree(i) for i in range(5)]
    for i in range(46): x = r.uniform(-90, 150); y = r.uniform(34, 70); obj(T[i % 5], (x, y, -.2), (0, 0, r.uniform(0, 6)), r.uniform(1.0, 1.8))
    for h in hur: hedge(h)
    if stand_: grandstand(20 if finish is None else finish - 4)
    if finish is not None: arch(finish)
def hedge(x):
    g = Geo(); lf = mat('hedge', '#4F7E3A', .95, var=.35, vscale=1.6, bump=.8, bscale=6); r = random.Random(int(x)); g.box((0, -.6, .5), (.8, 8.6, 1.0), lf, bev=.15); [g.ball((r.uniform(-.28, .28), -4.7 + i * .33, .98 + r.uniform(-.06, .08)), r.uniform(.22, .34), lf, 10, 7, rough=.4, seed=i) for i in range(26)]; w = mat('rail', '#FBF8F0'); g.box((-.45, -.6, .22), (.08, 8.8, .3), w, bev=.02); [g.tube((0, y, 0), (0, y, 1.7), .07, .07, w, 8) for y in (-5.1, 3.9)]; return obj(g.done('hedge'), (x, 0, 0))
def grandstand(cx):
    g = Geo(); wd = mat('stand', '#D9C7A0', .85, var=.12); rf = mat('roof', '#A8443A', .7, var=.12); [g.box((0, 11 + i * 1.25, .5 + i * .62), (44, 1.3, .3 + i * .02), wd) for i in range(8)]; g.box((0, 22, 3.4), (44, .3, 7), wd); g.add([(-23, 9.5, 8.7), (23, 9.5, 8.7), (23, 23, 10), (-23, 23, 10)], [[0, 1, 2, 3]], rf); g.box((0, 9.5, 8.6), (46, .2, .7), mat('trim', '#F4EDE0'), bev=.03); [g.tube((x, 10.2, 0), (x, 10.2, 8.6), .13, .13, mat('trim', '#F4EDE0'), 8) for x in range(-21, 22, 7)]; obj(g.done('stand'), (cx, 0, 0)); r = random.Random(6); A['pp'] = []; cols = ['#D9566B', '#4A72B0', '#E0A63A', '#3E8E7E', '#7A5C9E', '#EDE6D6', '#C8583C']
    ms = []
    for c in cols: g = Geo(); g.ball((0, 0, .42), (.27, .2, .42), mat('sh' + c, c, .85), 10, 8); g.ball((0, 0, 1.08), (.30, .29, .36), mat('skin#F3D9B4', '#F3D9B4', .55), 10, 8); g.ball((0, 0, 1.24), (.34, .33, .24), mat('hh' + c, r.choice(['#5A3A22', '#2E2320', '#D8C49A', '#6B4A2E']), .8), 10, 6, cut=pi * .55); [g.tube((s * .25, 0, .7), (s * .42, -.05, 1.25), .07, .06, mat('sh' + c, c), 6) for s in (-1, 1)]; ms.append(g.done('fan'))
    for i in range(8):
        for k in range(38):
            if r.random() < .82: x = cx - 21 + k * 1.13 + r.uniform(-.2, .2); y = 11 + i * 1.25; z = .65 + i * .62; A['pp'].append((obj(ms[r.randrange(7)], (x, y, z)), z, r.uniform(0, 6)))
def crowd(t, on=1):
    for o, z, ph in A['pp']: o.location.z = z + .22 * on * max(0, math.sin(t * 9 + ph)); o.rotation_euler.z = .2 * math.sin(t * 5 + ph)
def arch(x):
    g = Geo(); w = mat('rail', '#FBF8F0'); r_ = mat('redw', '#C8402F', .6, var=.05); [g.tube((0, y, 0), (0, y, 5.8), .16, .16, r_, 12) for y in (-5.6, 5.9)]; g.box((0, .15, 5.2), (.18, 11.6, 1.5), w, bev=.04)
    for i in range(12):
        for j in range(2): g.box((0, -5.2 + i * .97, .03 + 0), (.0, .0, .0), w) if False else g.box((-.25 + .5 * j, -4.9 + i * .9, .02), (.5, .9, .02), mat('chk0', '#1E1B1A', .8) if (i + j) % 2 else w)
    a = obj(g.done('arch'), (x, 0, 0)); [text3d('FINISH', (s * .11, .15, 5.2), 1.15, mat('redt', '#C8402F', .6), rot=(pi / 2, 0, s * pi / 2), parent=a, ext=.03) for s in (-1, 1)]; return a
def field(names):
    H0 = []
    for i, (c, m, s, cp, n) in enumerate(names): Q = horse(f'h{i}', c, m, silks=s, num=n); H0.append((Q, rider(Q, f'r{i}', s, cp)))
    return H0
SK = ('#8A5330', '#3A2418', '#2F6FB0', '#F2C230', 7); FV = ('#2E2826', '#151211', '#C8402F', '#F4EDE0', 1); G3 = ('#B9A88F', '#EDE3CF', '#3E8E5E', '#C8402F', 4)
def jh(x, hs, r=3.4):
    for h in hs:
        if abs(x - h) < r: q = (x - h) / r; return math.cos(q * pi / 2) ** .8, .32 * q
    return 0, 0
def run_(Q, x, y, t, ph=0, hs=(), look=(0, 0)): Q['root'].location = (x, y, 0); Q['root'].rotation_euler = (0, 0, RY); j, p = jh(x, hs); gallop(Q, t, ph, j, p, look); return j
def dust(n=90): A['du'] = Spray(n * 2, 4, .05, '#A9B26A')
def key(x, y, e=900): return Lk.area((x + 2, y - 12, 8), (x, y, 2), e, 6, '#FFF3DE')
# ---- shots
def b_hook(): track(finish=12); A['F'] = field([SK]); dust(); A['cf'] = [Spray(110, 11 + i, .042, c) for i, c in enumerate(('#F2C230', '#D9566B', '#4A9BD0'))]; A['k'] = key(8, 0)
def f_hook(t):
    x = 1.5 + 8.6 * t; Q, P = A['F'][0]; run_(Q, x, 0, t, 0); Q['mouth'].location.z = .42; slump(P, t); crowd(t); A['du'].ring(t, .9, .05, 2.0, 1, 1.4, (x - .8, 0)); A['k'].location = (x + 6, -12, 7)
    for i, s in enumerate(A['cf']): s.ring(t + i, 3.5, 4.2, 4, sm(u(t, 1.0, 1.3)), 6, (x + 1, 0))
    aim(cam, (x + 7.4 - .35 * t, -4.5, 2.5), (x + .25, .1, 2.35), .03 * math.sin(t * 9), 25)
def stable():
    Lk.sky(SKY); Lk.sun(-140, 34, 3.6, '#FFE0AE'); K.fog(.006, 22, HZ); wd = mat('barn', '#A8743F', .85, var=.3, vscale=1.4, bump=.4, bscale=7, stretch=(5, 5, .6)); dk = mat('barn2', '#7A4E2A', .85, var=.25, bump=.3); g = Geo(); g.box((0, 0, -.05), (30, 26, .1), mat('straw', '#D8B565', .95, var=.4, vscale=1.8, bump=.8, bscale=9, col2='#B98F45')); [g.box((-8 + i * .8, 4, 3), (.76, .2, 6), wd, bev=.03) for i in range(21)]
    for x in (-4.6, 0, 4.6): g.box((x, 3.86, 1.95), (2.9, .2, 3.6), mat('hole', '#241812', 1)); g.box((x, 3.7, .75), (3.1, .2, 1.5), dk, bev=.04); g.box((x, 3.6, 1.5), (3.3, .3, .16), dk, bev=.03); [g.box((x + s * 1.6, 3.65, 2), (.22, .3, 4), dk, bev=.03) for s in (-1, 1)]
    g.box((0, 3.6, 4.1), (17, .4, .3), dk, bev=.04); r = random.Random(2); [g.box((r.uniform(4.6, 6), 1.6 - .2 * i, .4 + .8 * (i // 2)), (1.5, .95, .78), mat('hay', '#E0BD62', .95, var=.4, vscale=3, bump=.9, bscale=12), rot=(0, 0, r.uniform(-.2, .2)), bev=.06) for i in range(4)]; obj(g.done('stable')); Lk.area((-3, -9, 6), (0, 0, 1.6), 900, 5, '#FFEBD0'); Lk.point((0, 1.5, 5), 260, '#FFD49A', .4)
def b_stable():
    stable(); A['Q'] = horse('sk', *SK[:2], silks='#2F6FB0', saddle=False); A['Q']['root'].location = (1.0, .2, 0); A['Q']['root'].rotation_euler.z = -1.05; A['h2'] = [horse('n%d' % i, c, m, saddle=False) for i, (c, m) in enumerate((('#2E2826', '#151211'), ('#B9A88F', '#EDE3CF')))]; [(h['root'].__setattr__('location', (x, 5.0, 0))) for h, x in zip(A['h2'], (-4.6, 4.6))]; A['p'] = person('frank', '#8E9AA8', '#6B5A46', None, (-1.35, -2.2, 0), -.4); jcap(A['p'], '#8A7B5E'); g = Geo(); g.box((0, 0, 0), (.16, .34, .12), mat('brush', '#8A5A30', .7), bev=.03); g.box((0, 0, -.09), (.13, .30, .08), mat('brist', '#EBD9A8', .9)); obj(g.done('brush'), (0, -.02, -.42), (1.2, 0, 0), parent=A['p']['foreL']); A['b'] = civ_boss()
def civ_boss(): P = person('boss', '#5E4A3A', '#3A3430', None, (4.2, -2.8, 0), .5, 1.05, tie=True); hair(P, '#8A8178'); fedora(P, '#4A3A2E'); return P
def f_stable(t):
    stand(A['Q'], t, 0, (0, .2), .12); [stand(h, t, 1 + i, (0, 0)) for i, h in enumerate(A['h2'])]; P = A['p']; w = t * 7; q = sm(u(t, 4.2, 4.7)); rest(P, 'idle', t, 0, 'smile' if t < 4.6 else 'worry', (.7, .4) if t < 4.4 else (.8, .1)); P['root'].rotation_euler.z = lerp(1.15, .55, q); P['armL'].rotation_euler = (-1.35 + .30 * math.sin(w) * (1 - q), .2 + .3 * math.cos(w) * (1 - q), 0); P['foreL'].rotation_euler = (-.3, 0, 0)
    B = A['b']; k = sm(u(t, 4.1, 5.0)); B['root'].location = (lerp(7.5, 2.7, k), -3.3, 0); walk(B, t, k < .99 and t > 4.1); face(B, 'angry' if t > 5 else 'calm', (-.5, 0)); B['root'].rotation_euler.z = lerp(-1.3, -.55, sm(u(t, 4.8, 5.1))); 
    if t > 5.0: B['neck'].rotation_euler = (0, 0, .5 * math.sin((t - 5) * 10) * (1 - u(t, 6.2, 6.6))); B['armR'].rotation_euler = (-1.7, -.2, .0); B['foreR'].rotation_euler = (-.2 + 0, .5 * math.sin((t - 5) * 10), 0)
    aim(cam, (.2 + .5 * k, lerp(-10.6, -12.2, sm(u(t, 3.6, 5))), 2.3), (.35 + .3 * k, 0, 1.95), 0, 25)
def walk(P, t, on=True):
    pose(P, 'idle', t, 0)
    if on: w = t * 9; P['legL'].rotation_euler = (.6 * math.sin(w), 0, 0); P['legR'].rotation_euler = (-.6 * math.sin(w), 0, 0); P['armL'].rotation_euler = (-.5 * math.sin(w), .14, 0); P['armR'].rotation_euler = (.5 * math.sin(w), -.14, 0); P['hip'].location.z = .62 + .05 * abs(math.sin(w))
def b_meet():
    track(x0=-60, x1=60, stand_=True); A['F'] = field([SK, FV, G3]); g = Geo(); g.tube((0, 0, 0), (0, 0, 3), .07, .07, mat('rail', '#FBF8F0'), 8); g.box((0, 0, 3.4), (3.4, .12, 1.1), mat('plq', '#F2C230', .5), bev=.04); o = obj(g.done('plq'), (-1.5, 2.4, 1.75)); text3d('SWEET KISS', (0, -.09, 3.4), .55, mat('drk', '#2A211C', .6), parent=o); A['s'] = o; key(0, 0, 1000)
def f_meet(t):
    crowd(t, .3); (Q, P), (Q2, P2), (Q3, P3) = A['F']
    for q, x, y, rz in ((Q, 0, -1.2, -.62), (Q2, 5.6, 3.2, -.5), (Q3, -6.0, 3.4, -.7)): q['root'].location = (x, y, 0); q['root'].rotation_euler.z = rz
    stand(Q, t, 0, (0, .1), .05); stand(Q2, t, 1); stand(Q3, t, 2); w = t > 3.4; [ (ride(p, 0, i * .1, m, l), p['hip'].rotation_euler.__setattr__('x', .15), p['neck'].rotation_euler.__setattr__('x', -.05)) for i, (p, m, l) in enumerate(((P, 'happy' if t < 4.6 else 'worry', (0, 0) if t < 4.6 else (.8, 0)), (P2, 'smile', (-.9, 0)), (P3, 'smile', (.9, 0))))]; P['neck'].rotation_euler.z = -.15 + .1 * math.sin(t * 2)
    if t < 2.8: q = sm(u(t, .3, .6)); P['armR'].rotation_euler = (0, -2.6 * q, 0); P['foreR'].rotation_euler = (0, .5 * math.sin(t * 12) * q, 0)
    k = sm(u(t, 3.5, 3.9)); b = 1 + .3 * math.exp(-max(0, t - 3.7) * 6) * math.sin(t * 24) * (t > 3.7); A['s'].scale = (max(.001, k * b),) * 3; c = sm(u(t, 4.6, 6.0)); eyes(Q, (0, .1), c); Q['mouth'].location.z = .45 - .07 * c; Q['mouth'].scale = (1 + .5 * c, 1 + .6 * c, 1 + 1.2 * c)
    z = sm(u(t, 4.2, 6.6)); aim(cam, (lerp(.2, .5, z), lerp(-13.2, -10.2, z), lerp(2.5, 2.4, z)), (lerp(-.2, .15, z), 0, lerp(2.7, 2.65, z)), 0, 25)
HS = (8, 26, 44)
def b_jump(): track(hur=(8, 26, 44)); A['F'] = field([SK, FV, G3]); dust(140); A['k'] = key(0, 0, 1000)
def f_jump(t):   # 0-3.5: first hedge at t~1.0 and heart stops at the second (t~3.1)
    x = -2.0 + 9.2 * t; F = A['F']; a = sm(u(t, 2.55, 3.05)); run_(F[0][0], x, -1.8, t, 0, HS); (ride(F[0][1], t, 0, 'happy') if t < 2.55 else slump(F[0][1], t, 0, a)); 
    run_(F[1][0], x + 2.6 - .5 * t, 1.2, t, .21, HS); ride(F[1][1], t, .21, 'effort'); run_(F[2][0], x - 3.0 - .5 * t, 3.4, t, .37, HS); ride(F[2][1], t, .37, 'effort'); crowd(t); A['du'].ring(t, 1.4, .05, 2.4, 1, 3, (x - 1, -1)); A['k'].location = (x + 3, -13, 8); z = sm(u(t, 2.3, 3.4)); aim(cam, (x + lerp(5.8, 4.4, z), lerp(-12.4, -9.6, z), 2.7), (x + lerp(.6, .35, z), 0, lerp(2.5, 2.7, z)), .015 * math.sin(t * 11), 24)
def b_flop(): track(hur=(8, 20, 32, 44)); A['F'] = field([SK, G3]); dust(120); A['k'] = key(0, 0, 1000)
def f_flop(t):
    x = 1.2 + 9.4 * t; hs = (8, 20, 32, 44); Q, P = A['F'][0]; j = run_(Q, x, -1.2, t, 0, hs, (0, .1)); slump(P, t, 0, 1, 1.25); P['hip'].location.z += .14 * j; P['hip'].rotation_euler.x -= .10 * j; [P['arm' + s].rotation_euler.__setattr__('x', P['arm' + s].rotation_euler.x - .25 * j) for s in 'LR']; q2, p2 = A['F'][1]; run_(q2, x - 2.6 - .9 * t, 2.4, t, .4, hs); ride(p2, t, .4, 'shock', (.8, 0)); crowd(t); A['du'].ring(t, 1.2, .05, 2.2, 1, 2, (x - 1, -1)); A['k'].location = (x + 4, -13, 8); aim(cam, (x + 6.3, -8.6, 2.5 + .1 * t), (x + .3, 0, 2.6), .02 * math.sin(t * 10), 25)
def b_fin(): track(finish=16); A['F'] = field([SK, FV]); dust(120); A['k'] = key(0, 0, 1000); A['cf'] = [Spray(140, 11 + i, .045, c) for i, c in enumerate(('#F2C230', '#D9566B', '#4A9BD0'))]
def f_fin(t):
    x = 16 - 1.45 * 7.4 + 7.4 * min(t, 1.45) + 2.6 * max(0, t - 1.45); tt = min(t, 1.45) + .35 * max(0, t - 1.45); Q, P = A['F'][0]; run_(Q, x, -1.6, tt); slump(P, tt); q, p = A['F'][1]; run_(q, x - 1.9, 1.0, tt, .2); ride(p, tt, .2, 'shock' if t > 1.5 else 'effort', (.9, 0)); p['neck'].rotation_euler.z = .5 * sm(u(t, 1.4, 1.8)); crowd(t); A['k'].location = (x + 3, -13, 8); A['du'].ring(tt, 1.3, .05, 2.4, 1, 3, (x - 1, 0))
    for i, s in enumerate(A['cf']): s.ring(t + i, 3, 4.6, 5, sm(u(t, 1.45, 1.7)), 7, (16.5, 0))
    aim(cam, (lerp(20.5, 21.3, u(t, 0, 3)), -10.8, 2.5), (lerp(x + .8, 16.6, .55), 0, 2.95), 0, 23)
def civ2(i, loc, rz=0, sc=1):
    c, h = [('#D9566B', '#5A3A22'), ('#4A72B0', '#2E2320'), ('#E0A63A', '#C9763A'), ('#3E8E7E', '#8A8178'), ('#7A5C9E', '#E0B04A'), ('#C8583C', '#2E2320')][i % 6]; P = person(f'cc{i}', c, ['#33475C', '#6B5A46', '#4A4A52'][i % 3], None, loc, rz, sc, tie=i % 2 == 1); hair(P, h, i % 2 == 0); 
    if i % 2: fedora(P, ['#6B4A2E', '#3E3A38', '#8A7B5E'][i // 2])
    return P
def b_cong(): track(finish=-9); A['F'] = field([SK]); A['c'] = [(civ2(i, (x, y, 0), rz), st) for i, (x, y, rz, st) in enumerate(((-3.0, -1.7, .9, 'cheer'), (-.35, -2.75, 2.55, 'shake'), (-1.6, 1.8, .3, 'cheer'), (3.9, .4, -1.0, 'cheer'), (4.4, -2.9, -.9, 'cheer'), (-4.4, .4, 1.0, 'cheer')))]; key(0, 0, 1100); A['cf'] = [Spray(90, 11 + i, .045, c) for i, c in enumerate(('#F2C230', '#D9566B', '#4A9BD0'))]
def f_cong(t):
    crowd(t); Q, P = A['F'][0]; Q['root'].location = (.4, 0, 0); Q['root'].rotation_euler.z = .75; stand(Q, t, 0, (0, 0), .05); slump(P, 0, .1, 1, .3); w = math.sin(t * 13) * (t < 3.0) ; [s.ring(t + i, 3.5, 4.2, 4, 1 - .9 * u(t, 1.8, 2.6), 6, (0, 0)) for i, s in enumerate(A['cf'])]
    qt = sm(u(t, 2.45, 2.8))
    for i, (C, st) in enumerate(A['c']):
        if st == 'cheer': rest(C, 'cheer' if qt < .5 else 'idle', t * (1 + .05 * i), i * .3, 'happy' if qt < .5 else 'worry', (.2, .5), i)
        else: rest(C, 'idle', t, 0, 'happy' if t < 2.5 else 'worry', (.1, .5) if t < 3 else (0, .1), i); C['armR'].rotation_euler = (-2.1 + .22 * w, -.1, 0); C['foreR'].rotation_euler = (-.1, 0, 0); C['neck'].rotation_euler.x = -.2
    P['armR'].rotation_euler = (-1.3 + .28 * w, -.35, 0); P['foreR'].rotation_euler = (.15 * w, 0, 0); aim(cam, (.5 - .1 * t, -12.0 + .55 * t, 2.7), (.35, 0, 2.35), 0, 26)
def b_judge():
    track(x0=-60, x1=60); g = Geo(); wd = mat('desk', '#7A4E2A', .6, var=.25, bump=.2, coat=.2); g.box((0, 0, 1.0), (6.0, 1.5, .16), wd, bev=.04); g.box((0, -.62, .5), (5.8, .12, 1.0), wd, bev=.02); [g.box((x, -.70, .5), (1.6, .06, .7), mat('desk2', '#93613A', .6), bev=.03) for x in (-1.9, 0, 1.9)]; bk = mat('book', '#8E2F2A', .6); pg = mat('page', '#FBF8EE', .9, var=.03); g.box((0, -.15, 1.13), (1.9, 1.1, .08), bk, rot=(.35, 0, 0), bev=.02); [g.box((s * .45, -.17, 1.21), (.88, 1.0, .08), pg, rot=(.35, s * .06, 0), bev=.02) for s in (-1, 1)]; [g.box((s * .45, -.40 + .17 * i, 1.19 + .062 * i), (.62, .03, .01), mat('ink', '#3A3430'), rot=(.35, 0, 0)) for s in (-1, 1) for i in range(5)]; obj(g.done('desk'), (0, -2.4, 0)); text3d('RULES', (0, -3.12, .52), .55, mat('goldt', '#E8B33A', .3, .8)); A['j'] = []
    for i, x in enumerate((-1.9, 0, 1.9)): P = person(f'j{i}', ['#3A4250', '#4A3A34', '#3E4A3E'][i], '#2B2B30', None, (x, -1.2, .25), 0, 1.05, tie=True); hair(P, ['#C9C4BA', '#EDEAE2', '#8A8178'][i]); fedora(P, ['#2B2B30', '#1E1B1A', '#4A3A2E'][i]); g = Geo(); [g.ball((s * .13, -.47, .33), (.16, .06, .07), mat('hair' + ['#C9C4BA', '#EDEAE2', '#8A8178'][i], '#CCCCCC'), 10, 8) for s in (-1, 1)]; obj(g.done('must'), parent=P['neck']); A['j'].append(P)
    g = Geo(); g.box((0, 0, 0), (4.6, .14, 1.5), mat('stampb', '#2F8F4E', .6), bev=.05); A['st'] = obj(g.done('stamp'), (0, -3.6, 4.75), (0, .06, 0)); text3d('IT COUNTS', (0, -.10, 0), .85, mat('txt', '#FFFFFF', .6), parent=A['st']); key(0, -2, 1000)
def f_judge(t):
    crowd(t, .1)
    for i, P in enumerate(A['j']):
        s = i - 1; r_ = t < 1.6; rest(P, 'shrug' if t > 2.0 and t < 2.95 else 'idle', t, i * .05, 'calm' if r_ else 'worry', (-s * .5, -.8) if r_ else (-s * .8 if s else math.sin(t * 6), 0), i); P['neck'].rotation_euler.x += .22 if r_ else 0; P['neck'].rotation_euler.z = -s * .35 if t < 2.0 else 0
        if i == 1 and r_: P['armR'].rotation_euler = (-1.15 + .1 * math.sin(t * 8), -.1 + .25 * math.sin(t * 3), 0)
        if t > 2.95: face(P, 'smile', (0, 0)); P['neck'].rotation_euler.x = .18 * max(0, math.sin((t - 2.95) * 9))
    k = sm(u(t, 2.95, 3.1)); A['st'].scale = (lerp(2.4, 1, k),) * 3; k and None; A['st'].location.z = 4.75 if t >= 2.95 else 90; A['st'].rotation_euler.y = .06 + .10 * math.exp(-max(0, t - 3.1) * 7) * math.sin(t * 40); aim(cam, (.25 - .1 * t, -13.4 + .35 * t, 2.9), (0, -2, 2.95), 0, 25)
def b_end():
    track(x0=-60, x1=60); A['F'] = field([SK]); g = Geo(); gd = mat('pod', '#F4EDE0', .6, var=.05); g.box((0, 0, .65), (4.4, 3.2, 1.3), gd, bev=.07); g.box((-3.4, 0, .4), (2.4, 2.8, .8), gd, bev=.06); g.box((3.4, 0, .28), (2.4, 2.8, .56), gd, bev=.06); obj(g.done('pod')); [text3d(s, (x, -y, z), h, mat('redt', '#C8402F', .6), ext=.03) for s, x, y, z, h in (('1', 0, 1.63, .66, 1.1), ('2', -3.4, 1.43, .42, .65), ('3', 3.4, 1.43, .30, .45))]; g = Geo(); rs = mat('rose', '#D0342C', .6, var=.2); lf = mat('rl', '#4F7E3A', .8)
    for i in range(26): a = 2 * pi * i / 26; p = (.62 * math.sin(a), -.12 - .30 * math.cos(a) * 1.0, -.10 + .62 * -math.cos(a) * .9 + .25); g.ball(p, .15, rs if i % 3 else lf, 10, 8, rough=.3, seed=i)
    obj(g.done('garl'), (0, -.15, .10), (-.55, 0, 0), parent=A['F'][0][0]['neck']); g = Geo(); go = mat('gold', '#E8B33A', .22, .9, var=.05); g.tube((0, 0, 0), (0, 0, .15), .34, .30, mat('drk2', '#3A2A20'), 20); g.tube((0, 0, .15), (0, 0, .5), .09, .07, go, 14); g.tube((0, 0, .5), (0, 0, 1.15), .18, .42, go, 22); [g.tube((s * .38, 0, 1.0), (s * .60, 0, .85), .04, .04, go, 8) for s in (-1, 1)]; [g.tube((s * .60, 0, .85), (s * .25, 0, .62), .04, .04, go, 8) for s in (-1, 1)]; obj(g.done('cup'), (1.6, -1.1, 1.3), sc=1.2); e = bpy.data.objects.new('capat', None); bpy.context.collection.objects.link(e); e.location = (-1.25, -1.15, 1.3 - .72 * .95); e.scale = (.95,) * 3; e.rotation_euler.z = -.4; jcap({'neck': e}, '#F2C230'); key(0, 0, 1100); A['cf'] = [Spray(90, 11 + i, .045, c) for i, c in enumerate(('#F2C230', '#D9566B', '#4A9BD0'))]
def f_end(t):
    crowd(t, .35); Q, P = A['F'][0]; Q['root'].location = (-.2, .25, 1.3); Q['root'].rotation_euler.z = .55; stand(Q, t, 0, (0, .1)); Q['neck'].rotation_euler.x = -.10 + .30 * sm(u(t, 2.3, 3.0)); Q['mouth'].scale = (1.3, 1.2, 1.4); P['root'].location.z = -90; aim(cam, (.9 - .25 * t, -13.8 + .35 * t, 2.2 + .28 * t), (0, 0, 3.15 + .05 * t), 0, 25)
ZM.update({k: 1.2 for k in ('hook', 'stable', 'meet', 'jump', 'flop', 'fin', 'cong', 'judge', 'end')})
ZM.update(cong=1.15, judge=1.38, end=1.3, meet=1.12, fin=1.1)
SH = dict(hook=(b_hook, f_hook, 3), stable=(b_stable, f_stable, 6.6), meet=(b_meet, f_meet, 7), jump=(b_jump, f_jump, 3.8), flop=(b_flop, f_flop, 4), fin=(b_fin, f_fin, 3), cong=(b_cong, f_cong, 3.5), judge=(b_judge, f_judge, 4), end=(b_end, f_end, 4))
if __name__ == '__main__': run(SH, __file__)
