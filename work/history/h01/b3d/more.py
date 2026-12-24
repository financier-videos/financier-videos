import bpy, math, random
from mathutils import Vector, Euler, noise as mn
def register(G):
    globals().update({k: v for k, v in G.items() if not k.startswith('__')}); A = G['A']; SH = G['SH']; WARM = srgb('#F5CB94')
    def rowboat():
        g = Geo(); wd = mat('plank', '#A77B50', .85, var=.28, vscale=2, bump=.3, bscale=9, stretch=(4, .5, 1)); p = mat('pile', '#6B4A33', .9, var=.25, bump=.3); n = 11; V = []
        for i in range(n): v = i / (n - 1); y = -2.2 + 4.4 * v; w = max(.05, 1.05 * math.sin(math.pi * (.10 + .80 * v)) ** .6); zt = .62 + .28 * (2 * v - 1) ** 2; V += [(-w, y, zt), (-w * .75, y, -.05), (0, y, -.25), (w * .75, y, -.05), (w, y, zt)]
        F = [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(n - 1) for j in range(4)]; g.add(V, F, wd, True); g.add(V, [[0, 1, 2, 3, 4], [n * 5 - 5, n * 5 - 4, n * 5 - 3, n * 5 - 2, n * 5 - 1]], wd)
        for i in range(n - 1):
            for j in (0, 4): g.tube(V[i * 5 + j], V[(i + 1) * 5 + j], .07, .07, p, 6)
        for y in (-1.1, .3, 1.4): g.box((0, y, .42), (1.8, .38, .08), p, bev=.02)
        return g.done('rowboat')
    south = lambda x, y: not (abs(x) < 13 and y < -18)
    def sit(P):
        P['legL'].rotation_euler = (-1.45, .1, 0); P['legR'].rotation_euler = (-1.45, -.1, 0); P['hip'].location.z = .52
    # ---- calm
    def b_calm():
        A.update(lakeset(south)); K.fog(.0066, 19, WARM); A['rig'], *_ = rigset(); A['rb'] = obj(rowboat(), (-1.7, -27, .05), (0, 0, .9)); A['p'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.7, -27.2, .45), .25); g = Geo(); g.tube((0, 0, 0), (0, 0, .26), .13, .13, mat('mug', '#EFE7D6', .3, coat=.5), 14); g.tube((.13, 0, .07), (.13, 0, .19), .03, .03, mat('mug', '#EFE7D6'), 6); obj(g.done('mug'), (0, -.10, -.36), parent=A['p']['foreR']); Lk.area((5, -44, 8), (-1, -27, 2), 700, 7, '#FFE4C0')
        A['cr'] = [person(f'c{i}', c, '#3B4652', '#F2B417', (x, y, 3.1), rz) for i, (x, y, c, rz) in enumerate(((1.9, -3.4, '#B5533C', .3), (-1.0, -3.6, '#C08A4A', -.4)))]
    def f_calm(t):
        A['water'].update(t, 0.0); P = A['p']; rest(P, 'idle', t, 0, 'smile', (.5, .15), 1); sit(P); P['armR'].rotation_euler = (-1.0 - .25 * sm(u(t, 1.6, 2.4)), -.05, 0); P['foreR'].rotation_euler = (-1.35, .3, 0); bob = .05 * math.sin(t * 1.7); P['root'].location.z = .45 + bob; A['rb'].location.z = .05 + bob; A['rb'].rotation_euler = (.02 * math.sin(t * 1.3), .03 * math.sin(t * 1.7), .9); P['root'].rotation_euler.z = .30
        for i, c in enumerate(A['cr']): rest(c, 'idle', t, i, 'calm')
        k = sm(u(t, -.5, 4.2)); aim(cam, (lerp(3.6, 1.6, k), lerp(-40.5, -36.4, k), lerp(2.6, 2.4, k)), (lerp(.6, -.5, k), -20, lerp(5.0, 4.4, k)), 0, 25)
    # ---- stuck
    def b_stuck():
        A.update(lakeset(south, 80)); K.fog(.0066, 17, WARM); A['rig'], *_ = rigset(); R = A['rig']; g = Geo(); st = mat('pipe', '#5A5550', .4, .8); g.tube((0, 0, -.2), (0, 0, 7), .20, .20, st, 16); g.tube((0, 0, 1.15), (0, 0, 1.55), .30, .30, mat('steel2', '#C9C3B4'), 16); g.tube((0, 0, .0), (0, 0, .25), .7, .7, mat('redp', '#B8402C'), 20); A['pipe'] = obj(g.done('pp'), (0, -3.0, .1), parent=R)
        g = Geo(); rd = mat('wrench', '#C03A28', .4, .2, var=.12, coat=.4); g.box((0, 0, 0), (3.6, .24, .20), rd, bev=.05); g.box((0, 0, 0), (.95, .75, .34), rd, bev=.10); g.tube((-1.75, 0, 0), (-1.2, 0, 0), .15, .15, mat('grip', '#2B2725', .8), 12); g.tube((1.2, 0, 0), (1.75, 0, 0), .15, .15, mat('grip', '#2B2725', .8), 12); A['wr'] = obj(g.done('wrench'), (0, -3.0, 1.45), parent=R)
        A['p1'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.55, -2.65, .1), 0, blush=1, skin='#F2C4A0'); A['p2'] = person('b', '#C08A4A', '#5A4A3A', '#F2B417', (1.55, -3.35, .1), 0, blush=1, skin='#F2C4A0')
        for k in ('p1', 'p2'): A[k]['root'].parent = R
        A['sp'] = Spray(60, 3, .07, '#FFE9B0'); Lk.area((2, -14, 9), (0, -3, 4.5), 700, 5, '#FFE4C0')
    def f_stuck(t):
        A['water'].update(t, 0.0); w = math.sin(t * 2 * pi * 3.2); A['wr'].rotation_euler = (0, 0, .10 * w); A['pipe'].location.x = .02 * math.sin(t * 60)
        for k, s in (('p1', 1), ('p2', -1)): P = A[k]; P['root'].rotation_euler.z = s * .95; pose(P, 'pull', t * 1.9, 0 if s > 0 else .25); face(P, 'effort', (s * .7, 0))
        A['sp'].ring(t, .35, 4.6, 3.5, 1, .3, (0, -3.0)); aim(cam, (.5 * math.sin(t), -11.2 + 1.1 * t, 5.0), (.02 * math.sin(t * 50), -3, 4.95 + .02 * math.cos(t * 43)), .02 * math.sin(t * 9), 27)
    # ---- lean
    def b_lean():
        A.update(lakeset(south, 80)); K.fog(.0066, 17, WARM); A['rig'], *_ = rigset(); R = A['rig']; A['P'] = []
        for i, (x, y, c) in enumerate(((-2.2, -3.3, '#3E6C9E'), (.3, -3.5, '#C08A4A'), (1.2, -2.6, '#B5533C'))): p = person(f'q{i}', c, '#3B4652', '#F2B417', (x, y, .1)); p['root'].parent = R; A['P'].append((p, x, y))
        A['ba'] = []
        for i, (x, y) in enumerate(((-1.2, -3.8), (-3.0, -1.6), (2.6, -3.6))): g = Geo(); g.tube((0, 0, -.45), (0, 0, .45), .33, .33, mat('redp', '#B8402C') if i % 2 else mat('blued', '#2F6276', .5, .1, var=.2), 16); A['ba'].append((obj(g.done('brl'), (x, y, .45), (pi / 2, 0, 0), parent=R), x, y))
        A['sp'] = Spray(220); Lk.area((-3, -20, 9), (0, -3, 4), 900, 6, '#FFE4C0')
    def f_lean(t):
        o = .10 + .16 * sm(u(t, 0, 2)); A['water'].update(t, o); k = sm(u(t, .0, 1.9)); R = A['rig']; ang = lerp(3, 21, k); R.rotation_euler = (math.radians(-2), math.radians(ang), 0); R.location = (.4 * k, 0, 3 - 1.2 * k + .03 * math.sin(t * 50)); s = 3.2 * sm(u(t, .25, 2.2))
        for i, (P, x, y) in enumerate(A['P']): xx = min(3.5 - i * .1, x + s * (1 - .1 * i)); P['root'].location = (xx, y, .1); P['root'].rotation_euler = (0, -math.radians(ang) * .55, 0); rest(P, 'panic', t * 1.1, i * .3, 'shock' if i != 1 else 'fear', (.5, .1))
        for b, x, y in A['ba']: xx = min(4.6, x + s * 1.7); b.location.x = xx; b.rotation_euler = (pi / 2, 0, xx * 3) ; b.rotation_euler = (Euler((pi / 2, 0, 0)).to_matrix() @ Euler((0, 0, -xx * 3)).to_matrix()).to_euler()
        A['sp'].ring(t, 4.5, -.2, 5, .8, 3, (1.5, -1)); aim(cam, (-1.2 + .3 * t, -17.5 + .9 * t, 3.3), (.6, -1, 5.6), math.radians(-3 * k) + .012 * math.sin(t * 31), 25)
    # ---- ran (side view of the same escape)
    def b_ran(): b_run()
    def f_ran(t):
        o = .55 + .3 * t; A['water'].update(t, o); R = A['rig']; R.location = (.4, 0, .6 - 1.5 * t); R.rotation_euler = (math.radians(5), math.radians(17 + 6 * t), 0)
        for i, b in enumerate(A['b']): th = 2.1 * i + .9; b.location = (24 * math.cos(th), 24 * math.sin(th), .5); b.rotation_euler = (0, 0, th)
        A['bo'].location = (33, 12, 0); A['sp'].ring(t, 7, A['water'].z(7, 0, o), 6, 1, 5); y = -29 - t * 5.5
        A['p1']['root'].location = (-1.0, y, 1.33); A['p2']['root'].location = (1.0, y + 1.3, 1.33); rest(A['p1'], 'run', t * 1.15, 0, 'shock', (.2, .5), .5); rest(A['p2'], 'panic', t * 1.15, .17, 'shock', (-.2, .5), .5); A['p1']['neck'].rotation_euler.x = -.30; A['p2']['neck'].rotation_euler.x = -.30; aim(cam, (-3.6, y - 5.4, 1.9), (.7, y + 2.6, 3.7), .05, 24)
    # ---- sink + closeup
    def b_sink():
        A.update(lakeset(south)); K.fog(.0066, 18, WARM); A['rig'], *_ = rigset(); A['sp'] = Spray(320); A['p'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-2.3, -24.5, -1.25)); Lk.area((4, -42, 8), (-2, -25, 1), 900, 6, '#FFE4C0')
    def f_sink(t):
        k = u(t, .0, 4.3); o = .03 + .10 * sm(k * 2) - .08 * sm(u(t, 3.8, 5)); A['water'].update(t, o); R = A['rig']; R.location = (.6, 0, 1.6 - 19.5 * k ** 1.25); R.rotation_euler = (math.radians(3), math.radians(7 - 3 * k), .12 * t); A['sp'].ring(t, 4.6, .2, 9, 1 - sm(u(t, 4.0, 4.7)), 3.4, (.6, 0)); P = A['p']; bob = .04 * math.sin(t * 2)
        P['root'].location.z = -1.25 + bob; turn = sm(u(t, .5, 1.0)) * (1 - sm(u(t, 2.7, 3.2))); P['root'].rotation_euler.z = -.25 * (1 - turn) + 2.5 * turn
        if t < 2.8: rest(P, 'idle', t, 0, 'worry', (0, .5))
        else: rest(P, 'shrug', t, 0, 'worry', (0, .1), mouth=(.55, .6, .55))
        P['armL'].rotation_euler.y = max(.75, P['armL'].rotation_euler.y); P['armR'].rotation_euler.y = min(-.75, P['armR'].rotation_euler.y); aim(cam, (1.2 - .25 * t, -35.6 + .35 * t, 2.6), (-.35, -14, 5.4 - 2.2 * sm(k)), 0, 25)
    def f_where(t):
        A['water'].update(t + 5, .06); A['rig'].location.z = -30; A['sp'].ring(t, 4, .1, 3, .5 * (1 - u(t, 0, 1.5)), 2, (.6, 0)); P = A['p']; P['root'].location.z = -1.25 + .04 * math.sin(t * 2); turn = sm(u(t, .55, .85)); P['root'].rotation_euler.z = 0; rest(P, 'shrug', t, 0, 'worry', (.9 * turn, -.75 * turn), mouth=(.5, .6, .5 + .3 * abs(math.sin(t * 9))) if t < 1.2 else None); P['neck'].rotation_euler = (.30 * turn, .12 * math.sin(t * 2), .45 * turn); P['armL'].rotation_euler.y = max(.8, P['armL'].rotation_euler.y); P['armR'].rotation_euler.y = min(-.8, P['armR'].rotation_euler.y); aim(cam, (-2.15, -30.6 + .45 * t, 1.55), (-2.2, -24.5, 1.25), 0, 27)
    # ---- plug seen from above
    def b_plug():
        A.update(lakeset(lambda x, y: True, 110)); K.fog(.0028, 34, WARM); A['b'] = [obj(K.barge()) for _ in range(6)]; A['bo'] = obj(K.shrimpboat()); g = Geo(); rb = mat('rubber', '#23282B', .45, var=.1, coat=.3); ch = mat('chain', '#C9CCCB', .25, 1.0, var=.05); g.tube((0, 0, 0), (0, 0, 1.5), 2.9, 3.7, rb, 48); g.tube((0, 0, 1.5), (0, 0, 2.0), 4.1, 4.1, rb, 48); g.tube((0, 0, 2.0), (0, 0, 2.5), .7, .5, ch, 20)
        for i in range(40):
            z = 3.1 + i * 1.05; V = []; n1, n2 = 18, 8; F = []
            for a in range(n1):
                th = 2 * pi * a / n1
                for c in range(n2): ph = 2 * pi * c / n2; r = .42 + .13 * math.cos(ph); x = r * math.cos(th); zz = r * math.sin(th) * 1.75; y = .13 * math.sin(ph); V.append((x, y, z + zz) if i % 2 else (y, x, z + zz))
            F = [[a * n2 + c, ((a + 1) % n1) * n2 + c, ((a + 1) % n1) * n2 + (c + 1) % n2, a * n2 + (c + 1) % n2] for a in range(n1) for c in range(n2)]; g.add(V, F, ch, True)
        A['pl'] = obj(g.done('plug')); A['sp'] = Spray(320, 2, .2)
    def f_plug(t):
        o = lerp(.55, 1.0, sm(u(t, -.2, 1.0))); A['water'].update(t, o); k = sm(u(t, .05, 1.9)); A['pl'].location = (.25 * math.sin(t * 3), .2 * math.cos(t * 2.4), lerp(-7, 15, k)); A['pl'].rotation_euler = (.05 * math.sin(t * 3), .06 * math.sin(t * 2.3), t * .9)
        for i, b in enumerate(A['b'] + [A['bo']]): th = 1.05 * i + t * (.55 + .05 * (i % 3)); r = [14, 19, 25, 16.5, 22, 29, 33][i] - t * 1.1; z = A['water'].z(r, 0, o) + .5; sl = math.atan(2 * 11.5 * o * r / (9.2 ** 2) / (1 + (r / 9.2) ** 2) ** 2); b.location = (r * math.cos(th), r * math.sin(th), z); b.rotation_euler = (Euler((0, 0, th)).to_matrix() @ Euler((0, -sl, 0)).to_matrix()).to_euler()
        A['sp'].ring(t, 9, A['water'].z(9, 0, o), 7, 1, 7); aim(cam, (4 - 1.0 * t, -37 + 1.0 * t, 35), (0, 1.5, 2.5), .06 * t - .05, 27)
    # ---- barges over the edge
    def b_barge(): 
        A.update(lakeset(lambda x, y: not (x > 5 and y < 0))); K.fog(.0066, 17, WARM); A['b'] = [obj(K.barge()) for _ in range(4)]; A['sp'] = Spray(320); Lk.area((16, -22, 9), (3, -6, -1), 900, 6, '#FFE4C0'); A['p'] = person('cap', '#EDE6D6', '#33475C', None, (0, 0, 0))
    def f_barge(t):
        o = 1.0; A['water'].update(t + 2, o); ks = [(.0, 13.0, 5.6), (-1.35, 19.5, 2.6), (2.0, 15, 3.0), (3.4, 23, 2.4)]
        for i, b in enumerate(A['b']):
            a0, r0, v = ks[i]; th = -.75 + a0 + t * (.42 + .1 * (i == 0)); r = max(2.5, r0 - v * t - (1.2 * t * t if i == 0 else 0)); z = A['water'].z(r, 0, o) + .45; sl = math.atan(2 * 11.5 * o * r / (9.2 ** 2) / (1 + (r / 9.2) ** 2) ** 2) * (1.15 if i == 0 else 1); b.location = (r * math.cos(th), r * math.sin(th), z); M = Euler((0, 0, th + .9 if i == 0 else th)).to_matrix(); b.rotation_euler = (Euler((0, 0, th)).to_matrix() @ Euler((0, -sl, 0)).to_matrix() @ Euler((0, 0, .9 if i == 0 else 0)).to_matrix()).to_euler()
        A['p']['root'].hide_render = True; b0 = A['b'][0]; P = A['p']; mw = b0.rotation_euler.to_matrix(); P['root'].location = b0.location + mw @ Vector((0, -3.6, .75)); P['root'].rotation_euler = (mw @ Euler((0, 0, .8)).to_matrix()).to_euler(); rest(P, 'panic', t, 0, 'shock', (0, .3)); A['sp'].ring(t, 8, A['water'].z(8, 0, o), 7, 1, 7); aim(cam, (17.5 - 1.2 * t, -19 + 1.4 * t, 5.4), (4.0 - .8 * t, -3.5, -1.6 - .5 * t), .05, 26)
    # ---- canal
    def b_canal():
        Lk.sky(); Lk.sun(-58, 20, 4.6); K.fog(.0066, 21, WARM); V = [(x * .6 - 9, y * 1.0 - 20, .10 * math.sin(x * .9 + y * .35) + .07 * math.sin(y * 1.1 - x * .4)) for y in range(180) for x in range(31)]; me = K.mesh('cw', V, [(y * 31 + x, y * 31 + x + 1, (y + 1) * 31 + x + 1, (y + 1) * 31 + x) for y in range(179) for x in range(30)], None, True); m = fallmat(); N = m.node_tree.nodes; mp = N['mp']; mp.inputs['Scale'].default_value = (.55, .075, 1); e = [n for n in N if n.type == 'VALTORGB'][0].color_ramp.elements; e[0].position = .44; e[0].color = srgb('#2E6A57'); e[1].position = .68; b = N['Principled BSDF']
        for l in list(b.inputs['Alpha'].links): m.node_tree.links.remove(l)
        b.inputs['Alpha'].default_value = 1; b.inputs['Roughness'].default_value = .12; me.materials.append(m); A['cw'] = obj(me); A['mp'] = mp; r = random.Random(5)
        for sd in (-1, 1):
            V = []; nx, ny = 34, 130
            for j in range(ny):
                for i in range(nx): x = 7.2 + i * 1.3 + mn.noise(Vector((j * .13, sd * 3, 0))) * 1.6 * (i < 3); y = j * 1.4 - 20; V.append((sd * x, y, -1.2 + 2.6 * sm((x - 7) / 2.6) + .5 * mn.noise(Vector((x * .3, y * .3, sd))) + .05 * max(0, x - 12)))
            f = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]; f = [q if sd > 0 else q[::-1] for q in f]; obj(K.mesh('bank', V, f, mat('grass', '#7C8B3C', .95, var=.4, vscale=.5, bump=.9, bscale=2.2, col2='#A08A4A'), True))
        T = [K.cypress(i) for i in range(6)]
        for k in range(64): sd = 1 if k % 2 else -1; s = r.uniform(.75, 1.25); obj(T[k % 6], (sd * r.uniform(10, 26), k * 2.5 - 14 + r.uniform(-1, 1), 1.0), (0, 0, r.uniform(0, 6)), s)
        g = Geo(); rd = mat('reed', '#8C8A45', .9, var=.3)
        for i in range(700): sd = r.choice((-1, 1)); x = sd * r.uniform(7.3, 9.6); y = r.uniform(-18, 150); g.tube((x, y, -.5), (x + r.uniform(-.3, .3), y + r.uniform(-.3, .3), r.uniform(1.2, 2.6)), .05, .012, rd, 4, False)
        obj(g.done('reeds')); A['bo'] = obj(K.shrimpboat()); A['bo'].rotation_mode = 'XYZ'; A['p'] = person('cap', '#EDE6D6', '#33475C', '#2F5C8A', (0, 0, 0), sc=.8); A['sp'] = Spray(560, 4, .075); Lk.area((0, 0, 9), (0, 14, 2), 1000, 6, '#FFE4C0'); A['ar'] = bpy.data.objects[-1]
    def f_canal(t):
        y = 14 + 9.5 * t; A['mp'].inputs['Location'].default_value = (0, -t * .95, 0); B = A['bo']; w = math.sin(t * 5); B.location = (.7 * math.sin(t * 2.1), y, .30 + .16 * math.sin(t * 6)); B.rotation_euler = (.07 * math.sin(t * 6 + 1) - .05, .12 * w, pi + .16 * math.sin(t * 2.1 + 1)); mw = B.rotation_euler.to_matrix(); P = A['p']; P['root'].location = B.location + mw @ Vector((0, 2.15, .95)); P['root'].rotation_euler = (mw @ Euler((0, 0, pi)).to_matrix()).to_euler(); rest(P, 'panic', t * 1.1, 0, 'shock', (.3 * w, .1)); A['sp'].ring(t, 2.2, .1, 5, 1, 1.6, (B.location.x, y + 1.5)); aim(cam, (1.5 - .5 * t, y - 11.6, 3.5), (0, y + 2, 2.6), .03 * w, 25)
    # ---- electrician
    def b_elec():
        w = bpy.data.worlds.new('dark'); K.S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6A5C70'); w.node_tree.nodes['Background'].inputs[1].default_value = .12; K.fog(.013, 11, srgb('#5E5868')); m = Lk.salt(); n1, n2 = 60, 90; V = []
        for i in range(n2):
            y = -14 + i * .8
            for j in range(n1): th = pi * (j / (n1 - 1)) ; p = Vector((5.4 * math.cos(th) * 1.05, y, 7.2 * math.sin(th) ** .8 - .3)); k = mn.noise(p * .35) * .9 + mn.noise(p * 1.1) * .3; V.append((p.x * (1 + k * .16), p.y, p.z * (1 + k * .10)))
        obj(K.mesh('tun', V, [(i * n1 + j, i * n1 + j + 1, (i + 1) * n1 + j + 1, (i + 1) * n1 + j) for i in range(n2 - 1) for j in range(n1 - 1)], m, True)); A['wat'] = obj(K.mesh('fw', [(x - 6, y * .8 - 14, .05 * math.sin(x * 1.3 + y * .7)) for y in range(90) for x in range(13)], [(y * 13 + x, y * 13 + x + 1, (y + 1) * 13 + x + 1, (y + 1) * 13 + x) for y in range(89) for x in range(12)], mat('flood', '#4F8472', .06, var=.35, vscale=.9, bump=.55, bscale=3, col2='#CFE0CF'), True), (0, 0, .2))
        g = Geo(); gr = mat('cab', '#5E7B74', .45, .3, var=.15); g.box((0, 0, 1.7), (1.9, .7, 2.6), gr, bev=.08); g.box((0, -.38, 2.3), (1.5, .08, .9), mat('panel', '#CFC8B2', .5), bev=.02); [g.ball((-.5 + .5 * i, -.45, 2.45), (.12, .06, .12), mat(f'led{i}', ['#FF5A3C', '#FFD25A', '#6ADB7A'][i], emit=6), 12, 8) for i in range(3)]; g.tube((-.7, 0, 3.0), (-.7, 0, 8), .08, .08, mat('metal', '#77797A', .35, .9), 8); g.tube((.6, 0, 3.0), (.6, 0, 8), .06, .06, mat('metal', '#77797A'), 8); obj(g.done('cabinet'), (1.75, .9, 0), (0, 0, -.35)); g = Geo(); g.tube((0, 0, 0), (0, 0, 1.05), .07, .07, mat('metal', '#77797A', .35, .9), 10); g.ball((0, 0, 1.12), .17, mat('knob', '#D8382A', .3, coat=.6), 14, 10); A['lev'] = obj(g.done('lever'), (1.35, .42, 1.55))
        A['L'] = []; bm = []
        for i in range(6):
            y = -2 + i * 7.5; g = Geo(); g.tube((0, 0, 0), (0, 0, 1.4), .03, .03, mat('metal', '#77797A'), 6); g.tube((0, 0, -.15), (0, 0, .1), .42, .12, gr, 16); mm = mat(f'bulb{i}', '#FFE3A8', emit=24); g.ball((0, 0, -.2), .22, mm, 14, 10); obj(g.done('hl'), (-.4 if i % 2 else .3, y, 5.4)); p = Lk.point((-.4 if i % 2 else .3, y, 4.7), 420, '#FFE6C6', .3); A['L'].append((p, mm))
        A['p'] = person('el', '#C08A4A', '#3B4652', '#EDE6D6', (.15, -.05, .15), .55, lamp=True); A['mi'] = [person(f'r{i}', c, '#3B4652', '#F2B417', (x, y, .15), 0, lamp=True) for i, (x, y, c) in enumerate(((-2.2, 9, '#B5533C'), (-.8, 12, '#3E6C9E'), (-2.6, 15, '#6E7F4A'), (.6, 17, '#7A5C86')))]; A['fill'] = Lk.area((-3, -8, 4.5), (.6, 0, 2), 260, 3, '#FFEBD8')
    def f_elec(t):
        on = 1 if t < 1.35 else (int((t - 1.35) * 2.7) % 2 == 1)
        for p, m in A['L']: p.data.energy = 420 if on else 6; m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 24 if on else .3
        A['fill'].data.energy = 260 if on else 70; A['wat'].location.z = .15 + .16 * t; A['wat'].location.y = -.6 * math.sin(t * 1.4); P = A['p']; k = sm(u(t, .95, 1.3)); lv = (.5 if t < 1.35 else (.5 if on else -.45)); A['lev'].rotation_euler = (lv * -1.0 + .0, -.1, 0)
        rest(P, 'idle', t, 0, 'worry' if t < .9 else 'effort' if t < 2.6 else 'shock', (-.7, -.8) if t < .8 else (.8, .1)); P['root'].rotation_euler.z = lerp(-.1, .75, k); P['neck'].rotation_euler = (lerp(.25, 0, k), 0, lerp(-.5, -.35, k)); P['armR'].rotation_euler = (-1.75 * k - .12 * (lv < 0) + .35 * (lv < 0), -.35, 0); P['armL'].rotation_euler = (-1.7 * k, .15, 0); P['foreL'].rotation_euler = P['foreR'].rotation_euler = (-.25, 0, 0)
        for i, M in enumerate(A['mi']): M['root'].location.y = [9, 12, 15, 17][i] - max(0, t - 1.7) * 4.2; rest(M, 'lookup' if t < 1.7 else 'run', t, i * .2, 'shock', (0, .5))
        aim(cam, (-2.3 + .35 * t, -8.6 + .55 * t, 2.7), (.55, 1.5, 2.75), 0, 25)
    # ---- everybody out
    def b_out():
        Lk.sky(('#FFE9C0', '#F9CFA0', '#8FC0C4', '#4E93A8')); Lk.sun(-140, 34, 4.6, '#FFDDA8'); K.fog(.0085, 16, srgb('#F6DDB4')); n = 90; V = [(i * 2 - 90, j * 2 - 40, .35 * mn.noise(Vector((i * .23, j * .23, 0))) + 5 * sm((j * 2 - 40 - 30) / 70)) for i in range(n) for j in range(n)]; obj(K.mesh('gr', V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], mat('grass', '#7C8B3C', .95, var=.4, vscale=.5, bump=.9, bscale=2.2, col2='#A08A4A'), True)); T = [K.cypress(i) for i in range(6)]; r = random.Random(9)
        for k in range(46): x = r.uniform(-60, 60); y = r.uniform(26, 85); s = r.uniform(.8, 1.4); obj(T[k % 6], (x, y, .5 + 5 * sm((y - 30) / 70)), (0, 0, r.uniform(0, 6)), s)
        h = obj(K.derrick(13, 2.7, 1.3), (0, 9, 0)); g = Geo(); st = mat('metal', '#77797A', .35, .9); red = mat('redp', '#B8402C', .5, .1, var=.2); n2 = 28
        for q in range(n2): a, b_ = 2 * pi * q / n2, 2 * pi * (q + 1) / n2; g.tube((0, 1.9 * math.cos(a), 1.9 * math.sin(a)), (0, 1.9 * math.cos(b_), 1.9 * math.sin(b_)), .13, .13, red, 7)
        for q in range(8): a = 2 * pi * q / 8; g.tube((0, 0, 0), (0, 1.9 * math.cos(a), 1.9 * math.sin(a)), .06, .06, st, 6)
        A['wh'] = obj(g.done('wheel'), (0, 9, 15.0)); g = Geo(); cg = mat('yel', '#E3A92B', .45, .1, var=.12)
        for sx in (-1, 1):
            for sy in (-1, 1): g.tube((sx * 1.9, sy * 1.5, 0), (sx * 1.9, sy * 1.5, 4.2), .11, .11, cg, 8)
        g.box((0, 0, 4.3), (4.2, 3.4, .22), cg, bev=.04); g.box((0, 0, .06), (4.2, 3.4, .2), st, bev=.03); g.box((0, 1.5, 2.1), (3.8, .05, 4.0), st); obj(g.done('cage'), (0, 6.5, .15)); A['P'] = []; col = ['#3E6C9E', '#B5533C', '#6E7F4A', '#C08A4A', '#7A5C86', '#4B8C86', '#C46A7A', '#3E6C9E', '#8A6B3E']
        for i, (x, y, s) in enumerate(((-1.7, -5.2, 'cheer'), (1.5, -4.6, 'cheer'), (0, -2.8, 'cheer'), (-3.4, -1.6, 'cheer'), (3.4, -1.2, 'panic'), (-1.6, .6, 'cheer'), (1.8, 1.2, 'run'), (-.4, 3.4, 'cheer'), (.9, 5.2, 'cheer'))): A['P'].append((person(f'o{i}', col[i], '#3B4652', ['#F2B417', '#EDE6D6', '#E0752E'][i % 3], (x, y, .25), 0, lamp=True), x, y, s))
        Lk.area((3, -17, 8), (0, -3, 2), 900, 6, '#FFF0DA')
    def f_out(t):
        A['wh'].rotation_euler.x = t * 3
        for i, (P, x, y, s) in enumerate(A['P']): yy = y - (1.0 * t if i < 6 else 2.2 * t); P['root'].location = (x, yy, .25); P['root'].rotation_euler.z = .25 * math.sin(i * 2.1); rest(P, s, t * (1 + .07 * i), i * .37, 'happy', (.3 * math.sin(i), .2), i)
        aim(cam, (-1.0 + .5 * t, -13.2 - .45 * t, 2.5 + .35 * t), (0, 0, 4.3 + .15 * t), 0, 25)
    # ---- barges pop up
    def b_pop():
        A.update(lakeset(south)); K.fog(.0066, 18, WARM); A['b'] = [obj(K.barge()) for _ in range(5)]; A['sp'] = [Spray(260, 2 + i, .10) for i in range(5)]; A['rb'] = obj(rowboat(), (-1.9, -26, .05), (0, 0, 1.2)); A['p'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.9, -26.1, .45), .4); Lk.area((5, -44, 8), (-1, -27, 2), 700, 7, '#FFE4C0')
    def f_pop(t):
        A['water'].update(t, .0); T0 = [.80, 1.0, 1.28, 1.5, 1.72]; XY = [(3.2, -9), (-6.5, -4), (8.5, 2), (-1.0, 4), (-13, 6)]
        for i, b in enumerate(A['b']):
            q = t - T0[i]; x, y = XY[i]; z = -9 if q < 0 else (-4.5 + 15.5 * q - 11.5 * q * q); 
            if q > .72: z = max(z, .35 + .5 * math.exp(-(q - .72) * 3) * math.sin((q - .72) * 9))
            b.location = (x, y, z); a = max(0, 1 - q / 1.25) if q >= 0 else 1; b.rotation_euler = ((-1.05 if i % 2 else 1.0) * a, .45 * a, .5 + i * 1.1); on = sm(u(q, -.05, .12)) * (1 - sm(u(q, .95, 1.6))); A['sp'][i].ring(t, 2.4, .1, 11, on, 2.2, (x, y))
        P = A['p']; bob = .05 * math.sin(t * 2) + .12 * sm(u(t, .9, 1.2)) * math.sin(t * 8); A['rb'].location.z = .05 + bob; P['root'].location.z = .45 + bob; rest(P, 'idle' if t < .85 else 'grab', t, 0, 'smile' if t < .8 else 'shock', (.6, .3)); sit(P); P['root'].rotation_euler.z = .4 + 1.1 * sm(u(t, .85, 1.1)); aim(cam, (1.8 - .2 * t, -36.0 + .3 * t, 2.7), (.3, -14, 4.6 + .5 * sm(u(t, .8, 1.3))), .008 * math.sin(t * 40) * (t > .8), 25)
    # ---- end: the lake is back
    def b_end():
        A.update(lakeset(lambda x, y: not (abs(x) < 7 and y < -30))); K.fog(.0066, 18, WARM); Lk.dock(-60, -27); A['p1'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.05, -30, 1.33)); A['p2'] = person('b', '#C08A4A', '#5A4A3A', '#F2B417', (1.05, -30.2, 1.33)); g = Geo(); g.box((0, 0, 0), (.2, .24, 2.4), mat('wrench', '#C03A28', .4, .2, var=.12, coat=.4), bev=.05); g.box((0, 0, 1.25), (.5, .3, .6), mat('wrench', '#C03A28'), bev=.08); obj(g.done('w2'), (0, -.05, -.2), (1.3, 0, 0), parent=A['p1']['foreL']); g = Geo(); ye = mat('duck', '#FFC928', .35, var=.05, coat=.5); g.ball((0, 0, 0), (.55, .75, .42), ye, 18, 12); g.ball((0, -.42, .55), .38, ye, 16, 12); g.ball((0, -.80, .52), (.17, .16, .07), mat('bill', '#F07B24', .4), 10, 8); g.ball((0, .7, .2), (.25, .3, .2), ye, 10, 8)
        for sx in (-1, 1): g.ball((sx * .2, -.70, .68), .06, mat('pupil', '#120F0E'), 8, 6)
        A['dk'] = obj(g.done('duck'), (2.2, -21, .3)); A['sp'] = Spray(70, 3, .12); Lk.area((-5, -44, 8), (0, -30, 3), 800, 6, '#FFE4C0')
    def f_end(t):
        A['water'].update(t, 0.0); k = sm(u(t, 1.15, 1.55)); A['dk'].location = (2.6 - .5 * t, -20, .30 + .06 * math.sin(t * 3)); A['dk'].rotation_euler = (.05 * math.sin(t * 3), .06 * math.sin(t * 2), .9 + .2 * t); A['sp'].ring(t, .5, .05, 2.6, 1 - u(t, 2.0, 2.7), 1.0, (0, -6))
        for P, s, ph in ((A['p1'], 1, 0), (A['p2'], -1, .5)): rest(P, 'idle' if t < 1.5 else ('shrug' if s < 0 else 'idle'), t, ph, 'calm' if t < 1.2 else 'worry', (s * .8 * k, 0), ph + .2); P['root'].rotation_euler.z = lerp(pi - .25 * s, s * 1.0, k)
        aim(cam, (.5 - .15 * t, -39.4 + .5 * t, 3.9), (0, -22, 3.5), 0, 25)
    # ---- dry lake
    def b_dry():
        Lk.sky(); Lk.sun(-58, 22, 4.8); K.fog(.0050, 22, WARM); Lk.ground(9, True); Lk.forest(95, lambda x, y: not (abs(x) < 13 and y < -18)); L = [(-7.5, -14, .5, .30, .5), (8.5, -9, -.7, -.22, 1.9), (3.0, 11, .3, .34, .2), (-15, 3, .2, -.3, 2.6), (15, 13, -.2, .25, 1.1)]
        for x, y, a, b, c in L: gz = gzz(x, y); obj(K.barge(), (x, y, gz + .55), (a * .6, b * .8, c))
        x, y = 1.2, -15.0; A['bo'] = obj(K.shrimpboat(), (x, y, gzz(x, y) + .75), (0, .55, 2.5)); A['p1'] = person('a', '#3E6C9E', '#33475C', '#F2B417', (-1.05, -25.6, gzz(-1.05, -25.6) + .05)); A['p2'] = person('b', '#C08A4A', '#5A4A3A', '#F2B417', (1.25, -25.2, gzz(1.25, -25.2) + .05)); r = random.Random(4); g = Geo(); fm = mat('fish', '#9FB4B8', .25, .3, coat=.6)
        for i in range(10): x, y = r.uniform(-7, 7), r.uniform(-27, -12); z = gzz(x, y) + .12; a = r.uniform(0, 6); d = Vector((math.cos(a), math.sin(a), 0)); g.ball((x, y, z), (.30, .16, .10), fm, 12, 8); q = Vector((x, y, z)) + d * .38; g.tube((x, y, z), q, .05, .14, fm, 6)
        obj(g.done('fish')); g = Geo(); dk = mat('pit', '#120C08', 1, var=.1); V = []; n = 60
        for q, (rr, z) in enumerate(((10.2, 99), (9.6, -14), (9.0, -22), (8.6, -40))): V += [(rr * math.cos(2 * pi * j / n), rr * math.sin(2 * pi * j / n), z if z < 90 else gzz(rr * math.cos(2 * pi * j / n), rr * math.sin(2 * pi * j / n)) - .25) for j in range(n)]
        g.add(V, [(q * n + j, (q + 1) * n + j, (q + 1) * n + (j + 1) % n, q * n + (j + 1) % n) for q in range(3) for j in range(n)] + [list(range(3 * n, 4 * n))], dk, True); obj(g.done('pit')); Lk.area((4, -44, 9), (0, -27, 2), 1000, 7, '#FFE4C0')
    def gzz(x, y):
        import bpy as B; o = [q for q in B.data.objects if q.name.startswith(GN)][0]; ok, p, n, i = o.ray_cast(Vector((x, y, 60)), Vector((0, 0, -1))); return p.z if ok else 0
    GN = 'ground'
    def f_dry(t):
        k = sm(u(t, .1, .45)); 
        for P, s, ph in ((A['p1'], 1, .5), (A['p2'], -1, .8)): rest(P, 'grab' if t > .25 else 'idle', t, ph, 'shock', (.5 * s, .1), .5); P['root'].rotation_euler.z = lerp(pi, s * .55, k); P['neck'].rotation_euler.x = -.55 * k
        aim(cam, (.25 - .2 * t, -36.4 + 1.1 * t, 4.4), (.1, -18, .35), .0, 25)
    SH.update(dry=(b_dry, f_dry, 1.6), calm=(b_calm, f_calm, 4.1), stuck=(b_stuck, f_stuck, 1.7), lean=(b_lean, f_lean, 2.1), ran=(b_ran, f_ran, 1.4), sink=(b_sink, f_sink, 5.0), where=(b_sink, f_where, 1.9), plug=(b_plug, f_plug, 2.9), barge=(b_barge, f_barge, 2.4), canal=(b_canal, f_canal, 2.7), elec=(b_elec, f_elec, 3.7), out=(b_out, f_out, 3.0), pop=(b_pop, f_pop, 3.0), end=(b_end, f_end, 3.2))
