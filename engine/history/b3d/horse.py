"""cartoon horse (faces -y like person) + rider poses"""
from stage import *
import os
def horse(name, col='#8A5330', mane='#3A2418', blaze=True, silks='#D9433A', num=None, saddle=True):
    root = empty(name); body = empty('hb', (0, 0, 1.62), root); H_ = {'root': root, 'body': body}; c = mat('horse' + col, col, .5, var=.12, vscale=1.5, coat=.25); m = mat('mane' + mane, mane, .8, var=.15, bump=.3, bscale=12); hf = mat('hoof', '#2A211C', .5); wh = mat('blaze', '#F4EDE0', .6)
    g = Geo(); g.ball((0, .05, 0), (.50, 1.05, .52), c, 24, 16); g.ball((0, .78, .06), (.52, .58, .56), c, 22, 14); g.ball((0, -.62, .02), (.47, .52, .55), c, 22, 14)
    if saddle: g.ball((0, 0, .40), (.45, .52, .20), mat('silk' + silks, silks, .8, var=.08), 20, 10); g.ball((0, .02, .53), (.26, .36, .12), mat('saddle', '#4A2C1B', .5, coat=.3), 18, 10); [g.ball((sx * .49, 0, .10), (.05, .42, .36), mat('silk' + silks, silks), 16, 10) for sx in (-1, 1)]; g.tube((0, -.1, -.52), (0, .1, -.52), .1, .1, mat('girth', '#EFE7D6', .7), 8)
    obj(g.done('hbody'), parent=body)
    if num: 
        for sx in (-1, 1): text3d(str(num), (sx * .545, 0, .12), .42, mat('txt', '#FFFFFF', .6), rot=(pi / 2, 0, sx * pi / 2), parent=body)
    nk = empty('hn', (0, -.85, .25), body); H_['neck'] = nk; g = Geo(); g.tube((0, .10, -.15), (0, -.55, .85), .40, .24, c, 20); g.ball((0, -.58, .92), (.27, .32, .29), c, 20, 14); g.tube((0, -.66, .92), (0, -1.12, .62), .22, .17, c, 18); g.ball((0, -1.14, .60), (.19, .21, .18), mat('muzz' + col, col, .6, col2='#5A3A2A'), 16, 12)
    if blaze: g.ball((0, -.90, .86), (.07, .30, .16), wh, 12, 8)
    for sx in (-1, 1): g.tube((sx * .13, -.47, 1.12), (sx * .17, -.45, 1.42), .085, .02, c, 10); g.ball((sx * .09, -1.32, .64), (.035, .03, .04), hf, 8, 6)
    for i in range(9): q = i / 8; g.ball((0, .26 - .62 * q, .10 + 1.05 * q), (.10, .17, .19), m, 10, 8)
    g.ball((0, -.62, 1.20), (.11, .20, .12), m, 10, 8); br = mat('bridle', '#3A2418', .5); g.tube((-.24, -.92, .76), (.24, -.92, .76), .03, .03, br, 6); obj(g.done('hhead'), parent=nk); H_['eyes'] = []
    for sx in (-1, 1): e = Geo(); e.ball((0, 0, 0), (.10, .12, .14), mat('eye', '#FFFFFF', .15), 14, 10); eo = obj(e.done('he'), (sx * .205, -.74, 1.02), parent=nk); p = Geo(); p.ball((0, 0, 0), (.045, .055, .06), mat('pupil', '#120F0E', .1), 10, 8); po = obj(p.done('hp'), (sx * .07, -.065, 0), parent=eo); H_['eyes'].append((eo, po, sx))
    mo = Geo(); mo.ball((0, 0, 0), (.12, .10, .045), mat('mouth', '#4A1418'), 12, 8); mo.box((0, -.06, .022), (.15, .05, .035), wh, bev=.01); H_['mouth'] = obj(mo.done('hm'), (0, -1.22, .45), parent=nk)
    H_['legs'] = []
    for sx, y, fr in ((-1, -.72, 1), (1, -.72, 1), (-1, .85, 0), (1, .85, 0)):
        up = empty('lu', (sx * .27, y, -.28), body); g = Geo(); g.tube((0, 0, .14), (0, 0, -.60), .20 if fr else .24, .105, c, 14); g.ball((0, 0, -.60), .115, c, 10, 8); obj(g.done('lu'), parent=up); lo = empty('ll', (0, 0, -.60), up); g = Geo(); g.tube((0, 0, 0), (0, 0, -.56), .10, .075, c, 12); g.tube((0, 0, -.40), (0, 0, -.58), .09, .10, wh if (sx > 0) == bool(fr) else c, 12); g.tube((0, -.02, -.56), (0, -.04, -.73), .10, .135, hf, 14); obj(g.done('ll'), parent=lo); H_['legs'].append((up, lo, sx, fr))
    tl = empty('ht', (0, 1.28, .28), body); g = Geo(); [g.ball((0, .10 + .10 * i, -.02 - .02 * i * i), (.10 + .012 * i, .15, .16), m, 10, 8) for i in range(7)]; obj(g.done('tail'), parent=tl); H_['tail'] = tl; return H_
def stand(Q, t, ph=0, look=(0, 0), nod=0):
    Q['body'].location.z = 1.62 + .012 * math.sin(t * 2 + ph); Q['body'].rotation_euler = (0, 0, 0); Q['neck'].rotation_euler = (.05 * math.sin(t * 1.1 + ph) + nod, 0, .08 * math.sin(t * .7 + ph)); Q['tail'].rotation_euler = (0, .25 * math.sin(t * 2.3 + ph), 0)
    for up, lo, sx, fr in Q['legs']: up.rotation_euler = lo.rotation_euler = (0, 0, 0)
    eyes(Q, look)
def eyes(Q, look=(0, 0), cross=0):
    for e, p, sx in Q['eyes']: p.location = (sx * .065 + look[0] * .03 , -.075 + cross * -.03, look[1] * .05)
def gallop(Q, t, ph=0, jump=0, pitch=0, look=(0, 0), hz=2.3):
    """jump: 0..1 height of the leap (legs tuck)"""
    w = (t + ph) * 2 * pi * hz; s = math.sin; j = min(1, jump * 1.3); Q['body'].location.z = 1.62 + .13 * s(w) * (1 - j) + 1.25 * jump; Q['body'].rotation_euler = (.09 * s(w + 1.2) * (1 - j) + pitch, 0, 0); Q['neck'].rotation_euler = (.16 * s(w + .4) * (1 - j) + .15, 0, 0); Q['tail'].rotation_euler = (.65 + .25 * s(w), .15 * s(w * .5), 0)
    for k, (up, lo, sx, fr) in enumerate(Q['legs']):
        a = w + (0 if fr else 2.5) + (.45 if sx > 0 else 0); g = .85 * s(a); b = max(0, math.cos(a)) * 1.25; tu, tl = (-.95, 1.7) if fr else (.95, -.15); up.rotation_euler = (lerp(g, tu, j), 0, 0); lo.rotation_euler = (lerp(b if fr else b * .9, tl, j), 0, 0)
    eyes(Q, look)
def jcap(P, col):
    g = Geo(); m = mat('jc' + col, col, .5, var=.05, coat=.3); g.ball((0, .02, .70), (.56, .53, .56), m, 28, 16, cut=pi * .52); g.ball((0, -.50, .73), (.32, .26, .035), m, 18, 6); g.ball((0, .02, 1.26), (.08, .08, .06), mat('blaze', '#F4EDE0'), 10, 6); obj(g.done('jcap'), parent=P['neck'])
def rider(Q, name, silk='#D9433A', capc='#F2C230', trousers='#F4EDE0'):
    P = person(name, silk, trousers, None, (0, .06, .02), 0); jcap(P, capc); P['root'].parent = Q['body']; P['root'].scale = (.95,) * 3; return P
def ride(P, t, ph=0, mood='happy', look=(0, 0)):
    rest(P, 'idle', t, ph, mood, look); w = (t + ph) * 2 * pi * 2.3; P['hip'].location.z = .62 + .06 * math.sin(w + .8); P['hip'].rotation_euler = (.55 + .08 * math.sin(w), 0, 0); P['neck'].rotation_euler = (-.45, 0, 0)
    for k, s in (('L', 1), ('R', -1)): P['leg' + k].rotation_euler = (-.55, s * 1.0, 0); P['arm' + k].rotation_euler = (-1.15 + .15 * math.sin(w), s * .15, 0); P['fore' + k].rotation_euler = (-.4, 0, 0)
def slump(P, t, ph=0, k=1, amp=1.0, hz=2.3):
    """k 0..1: from riding to out cold on the horse's neck"""
    w = (t + ph) * 2 * pi * hz; f = amp; ride(P, t, ph, 'calm'); P['hip'].location.z = lerp(.62, .50, k) + .07 * math.sin(w + .8) * f; P['hip'].rotation_euler = (lerp(.55, 1.10, k) + .07 * math.sin(w) * f, .06 * math.sin(w * .5) * f * k, (float(os.environ.get('HZ', -.5)) + .08 * math.sin(w * .5 + 1) * f) * k); P['hip'].location.x = float(os.environ.get('HX', -.3)) * k; P['neck'].rotation_euler = (lerp(-.45, float(os.environ.get('NX', -1.0)), k) + .12 * math.sin(w + 1.4) * f * k, (float(os.environ.get('NY', .3)) + .14 * math.sin(w * .5 + .6) * f) * k, float(os.environ.get('NZ', -.55)) * k)   # hangs beside the neck on the camera side, face visible
    for q, s in (('L', 1), ('R', -1)): P['arm' + q].rotation_euler = (lerp(-1.15, -1.0 + .45 * math.sin(w + s) * f, k), s * (.22 + .12 * math.sin(w * .5) * f * k), 0); P['fore' + q].rotation_euler = (lerp(-.4, .25 * math.sin(w + 2 + s) * f - .1, k), 0, 0)
    face(P, 'calm', (0, -.4), .93 * k, (.45, .4, .10))
