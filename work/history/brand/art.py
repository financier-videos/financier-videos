"""channel art: art.py avatar|banner out.png [scale]"""
import sys, math; sys.path.insert(0, '/home/claude/financier-videos/engine/history/b3d')
import bpy, kit as K, lake as Lk
from kit import *
what, out = sys.argv[1], sys.argv[2]; sc = float(sys.argv[3]) if len(sys.argv) > 3 else 1
W, H = ((800, 800) if what == 'avatar' else (2560, 1440)); S = K.reset(int(W * sc), int(H * sc), 40 if what == 'avatar' else 20, 24); cam = S.camera; pi = math.pi; S.render.image_settings.file_format = 'PNG'
def leafs(P):
    g = Geo(); go = mat('gold', '#E8B33A', .28, .9, var=.05)
    for sd in (-1, 1):
        for i in range(12):
            a = -pi / 2 + sd * (.10 + i * .245); x, y = .53 * math.cos(a), .50 * math.sin(a); z = .97 + .008 * i
            for up in (-1, 1):   # pointed leaf, tilted backwards along the band
                pt = lambda q: (( .53 + .10 * q) * math.cos(a + sd * .27 * q), (.50 + .10 * q) * math.sin(a + sd * .27 * q), z + up * (.02 + .10 * q)); rad = [.01, .042, .055, .042, .004]
                for m in range(4): g.tube(pt(m / 4), pt((m + 1) / 4), rad[m], rad[m + 1], go, 10, False)
        for i in range(24): a = 2 * pi * i / 24; b = 2 * pi * (i + 1) / 24; g.tube((.525 * math.cos(a), .495 * math.sin(a), .97), (.525 * math.cos(b), .495 * math.sin(b), .97), .028, .028, go, 6)
    obj(g.done('laurel'), parent=P['neck'])
def curls(P, col='#DDD6CA'):
    g = Geo(); m = mat('hair' + col, col, .6, var=.08, bump=.2)
    for i in range(16):
        a = 2 * pi * i / 16
        for r, z in ((.43, .95), (.30, 1.09), (.12, 1.16)): g.ball((r * math.cos(a + r * 3), r * .92 * math.sin(a + r * 3), z), .125 + .03 * ((i * 7) % 3 - 1), m, 10, 8)
    for sd in (-1, 1): g.ball((sd * .49, -.02, .66), (.08, .13, .2), m, 10, 8)
    obj(g.done('hair'), parent=P['neck'])
def toga(P):
    g = Geo(); r = mat('sash', '#B4342C', .8, var=.15, bump=.2)
    for i in range(14): t = i / 13; a = -1.9 + 2.6 * t; g.ball((.34 * math.sin(a * .7), -.24 * math.cos(a * .55) - .02, .68 - .62 * t), (.10, .075, .10), r, 10, 8)
    obj(g.done('sash'), parent=P['hip'])
def caesar(loc, rz=0):
    P = person('cz', '#EFEAE0', '#E6E0D4', None, loc, rz, skin='#F1ECE3'); curls(P); leafs(P); toga(P); return P
def cap(P, col, peak='#1B1A1C'):
    g = Geo(); m = mat('cap' + col, col, .6, var=.08); g.tube((0, 0, .82), (0, 0, 1.02), .53, .60, m, 28); g.ball((0, 0, 1.03), (.62, .60, .10), m, 28, 8); g.tube((0, 0, .82), (0, 0, .90), .55, .55, mat('band', '#B4342C', .6), 28); g.ball((0, -.44, .80), (.36, .24, .035), mat('peak', peak, .2, coat=.8), 20, 6); g.ball((0, -.58, .98), (.06, .03, .06), mat('gold', '#E8B33A', .28, .9)); obj(g.done('cap'), parent=P['neck'])
def goggles(P):
    g = Geo(); m = mat('leather', '#6B4027', .55, var=.15); g.ball((0, .03, .64), (.56, .50, .58), m, 28, 20, cut=pi * .55); br = mat('brass', '#D9A63A', .3, .8, var=0)
    for sd in (-1, 1): g.tube((sd * .19, -.40, 1.0), (sd * .19, -.50, 1.03), .15, .15, br, 18); g.tube((sd * .19, -.48, 1.025), (sd * .19, -.515, 1.035), .12, .12, mat('win', '#4C6E7C', .1, coat=1), 18)
    obj(g.done('gog'), parent=P['neck'])
def shrug(P, ph, mood='worry', look=(0, .15), mouth=(.5, .55, .35)):
    pose(P, 'shrug', .6, ph); face(P, mood, look, 0, mouth)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = srgb('#CFE6E4'); bg.inputs[1].default_value = .8; K.fog(0, 999, srgb('#FFFFFF'))
g = Geo(); col = '#2AA3A6'; V = []; n = 40
for i in range(n + 1):
    q = i / n; y, z = (-20 + 26 * min(1, q * 2), 0) if q < .5 else (6 + 6 * math.sin((q - .5) * 2 * pi / 2), 6 - 6 * math.cos((q - .5) * 2 * pi / 2)) ; V += [(-60, y, z), (60, y, z)]
V += [(-60, 12, 60), (60, 12, 60)]; obj(K.mesh('cyc', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n + 1)], mat('cyc', col, .9, var=.04, vscale=.2), True))
if what == 'avatar':
    P = caesar((0, 0, 0), .0); shrug(P, 0); Lk.area((-4, -6, 6), (0, 0, 1.6), 900, 4, '#FFE9CC'); Lk.area((5, -3, 3), (0, 0, 1.6), 200, 3, '#9FD8FF'); Lk.area((0, 5, 5), (0, 0, 2), 500, 3, '#FFD9A0'); aim(cam, (0, -7.2, 2.2), (0, 0, 1.86), 0, 98)
else:
    L = [('#33507A', None, 2.6, 'cap'), (None, None, 3.8, 'cz'), ('#C08A4A', '#F2B417', 5.0, 'hat'), ('#7A5C3E', None, 6.2, 'gog')]
    for i, (c, h, x, k) in enumerate(L):
        P = caesar((x, 0, 0)) if k == 'cz' else person('p%d' % i, c, '#2E3742', h, (x, .25 * (i % 2), 0), lamp=k == 'lamp')
        if k == 'cap': cap(P, '#33507A')
        if k == 'gog': goggles(P)
        shrug(P, i * .21, ['worry', 'calm', 'worry', 'calm', 'worry'][i], (-.15, .1)); P['root'].rotation_euler.z = -.12 + .05 * i
    Lk.area((-3, -10, 9), (4, 0, 1.6), 3600, 6, '#FFE9CC'); Lk.area((12, -6, 5), (5, 0, 1.6), 700, 4, '#9FD8FF'); Lk.area((4, 6, 7), (4.7, 0, 2), 1100, 5, '#FFD9A0'); aim(cam, (2.3, -21, 2.2), (2.3, 0, 1.30), 0, 74)
S.render.filepath = out; bpy.ops.render.render(write_still=True)
