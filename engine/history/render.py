#!/usr/bin/env python3
"""History shorts renderer: painted stills that MOVE (puppet warps, swirling water, bobbing people, camera, particles) + narration + sfx + soft music.
usage: python3 -I render.py spec.json out.mp4 [--stills t1,t2,.. dir] [--range a b]
spec: {img_dir, vo, words (json {"words":[{word,start,end}]}), label:[text, start, end], hot:[words], shots:[{at:"first words", img, cam:[z0,x0,y0,z1,x1,y1], anim:[...], fx:[...], sfx:[[name,dt,gain]..], shake:amp}], tail}
All positions are 0..1 of the picture. anim kinds: bob (c,r,dx,dy,hz,ph), rot (c,r,deg,hz,ph), swirl (c,r,w), ripple (box,amp,hz), slide (c,r,dx,dy,t0,t1), pulse (c,r,k,hz)
fx kinds: spray, dust, snow, rain, bubbles, sparks, steam, confetti, lines, flash, dark"""
import json, sys, os, re, math, subprocess, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
ROOT = "/home/claude/financier-videos/"
sp = json.load(open(sys.argv[1])); out = sys.argv[2]; FPS = sp.get("fps", 30)
FONT = ROOT + "assets/fonts/" + sp.get("font", "LilitaOne-Regular.ttf")
WT = json.load(open(sp["words"]))["words"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
vdur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sp["vo"]]))
END = sp.get("end") or vdur + sp.get("tail", 0.35); NF = int(END * FPS)
def find(ph, k0):
    toks = [norm(x) for x in ph.split()]
    for k in range(k0, len(WT) - len(toks) + 1):
        if [norm(w["word"]) for w in WT[k:k + len(toks)]] == toks: return k
    raise SystemExit("phrase not found: " + ph)
SH = []; k0 = 0
for s in sp["shots"]:
    if "t0" in s: SH.append(dict(s)); continue
    k = find(s["at"], k0); k0 = k; SH.append(dict(s, t0=max(0, WT[k]["start"] - 0.06 + s.get("dt", 0))))
SH[0]["t0"] = 0.0
for a, b in zip(SH[:-1], SH[1:]): a["t1"] = b["t0"]
SH[-1]["t1"] = END
if sp.get("frames"):   # cut on whole frames, or the first frame of a new shot is drawn with the old shot's zoom
    for a in SH: a["t0"] = round(a["t0"] * FPS) / FPS; a["t1"] = round(a["t1"] * FPS) / FPS
    SH[-1]["t1"] = END
IM = {}
def img(n):
    if n not in IM:
        a = cv2.imread(os.path.join(sp["img_dir"], n)); h, w = a.shape[:2]
        s = max(W * 1.25 / w, H * 1.25 / h); a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)
        b = cv2.GaussianBlur(a, (0, 0), 1.6); IM[n] = cv2.addWeighted(a, 1.45, b, -0.45, 0)
    return IM[n]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def ease(p): p = min(1, max(0, p)); return p * p * (3 - 2 * p)
# ---------- 3D frame sequence (spec "frames": dir of 00000.jpg.. at fps); missing frames are filled by optical flow inside a shot
SQ = {}
def seq_raw(i):
    if i not in SQ:
        if len(SQ) > 24: SQ.clear()
        SQ[i] = cv2.imread(f"{sp['frames']}/{i:05d}.jpg") if i >= 0 else None
    return SQ[i]
def grade(im):
    g = sp.get("grade", {}); x = im.astype(np.float32) / 255; c = g.get("contrast", 1.15); x = np.clip((x - .5) * c + .5 + g.get("lift", .03), 0, 1); x = x * (1 - g.get("s", .35)) + (x * x * (3 - 2 * x)) * g.get("s", .35)
    l = x @ np.array([.114, .587, .299], np.float32); x = l[..., None] + (x - l[..., None]) * g.get("sat", 1.2); x = np.clip(x, 0, 1); b = cv2.GaussianBlur(np.clip(x - .72, 0, 1), (0, 0), 9); x = 1 - (1 - x) * (1 - b * g.get("bloom", .7)); return (np.clip(x, 0, 1) * 255).astype(np.uint8)
def seq(sh, t):
    i = min(NF - 1, int(round(t * FPS))); a, z = int(round(sh.get("s0", sh["t0"]) * FPS)), int(round(sh.get("s1", sh["t1"]) * FPS)); im = seq_raw(i)
    if im is None:
        p = next((k for k in range(i - 1, a - 1, -1) if seq_raw(k) is not None), None); n = next((k for k in range(i + 1, z) if seq_raw(k) is not None), None)
        if p is None and n is None: return np.full((H, W, 3), 90, np.uint8)
        if p is None or n is None: im = seq_raw(n if p is None else p)
        else:
            A, B = seq_raw(p), seq_raw(n); u = (i - p) / (n - p); ga, gb = cv2.cvtColor(A, 6), cv2.cvtColor(B, 6); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f = dis.calc(ga, gb, None); b = dis.calc(gb, ga, None); h, w = ga.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
            wa = cv2.remap(A, X - f[..., 0] * u, Y - f[..., 1] * u, 1, borderMode=cv2.BORDER_REPLICATE); wb = cv2.remap(B, X - b[..., 0] * (1 - u), Y - b[..., 1] * (1 - u), 1, borderMode=cv2.BORDER_REPLICATE); im = cv2.addWeighted(wa, 1 - u, wb, u, 0)
    if "zoom" in sh:   # punch-in: [z0, cx0, cy0, z1, cx1, cy1]
        z0, x0, y0, z1, x1, y1 = sh["zoom"]; q = ease((t - sh["t0"]) / (sh["t1"] - sh["t0"])) * .6 + .4 * (t - sh["t0"]) / (sh["t1"] - sh["t0"]); h, w = im.shape[:2]; zz = z0 + (z1 - z0) * q; cw, ch = w / zz, h / zz; cx = min(w - cw / 2, max(cw / 2, (x0 + (x1 - x0) * q) * w)); cy = min(h - ch / 2, max(ch / 2, (y0 + (y1 - y0) * q) * h))
        im = grade(im); return cv2.addWeighted(*(lambda b: (b, 1.4, cv2.GaussianBlur(b, (0, 0), 2.0), -.4, 0))(cv2.warpAffine(im, np.float32([[W / cw, 0, -(cx - cw / 2) * W / cw], [0, H / ch, -(cy - ch / 2) * H / ch]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)))
    im = cv2.resize(grade(im), (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -.35, 0)
def frame(sh, t):
    if "frames" in sp: return seq(sh, t)
    a = img(sh["img"]); ih, iw = a.shape[:2]; lt = t - sh["t0"]; D = max(0.05, sh["t1"] - sh["t0"]); p = lt / D
    z0, x0, y0, z1, x1, y1 = sh.get("cam", [1.0, .5, .5, 1.12, .5, .5]); q = ease(p) if sh.get("ease", 1) else p
    z = z0 * (z1 / z0) ** q; cx, cy = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
    if lt < 0.20 and not sh.get("soft"): z *= 1 + 0.07 * (1 - lt / 0.20) ** 2        # punch on the cut
    base = min(iw / W, ih / H); vw, vh = W * base / z, H * base / z
    X0 = min(max(cx * iw - vw / 2, 0), iw - vw); Y0 = min(max(cy * ih - vh / 2, 0), ih - vh)
    sk = sh.get("shake", 0)
    if sk: X0 += sk * math.sin(t * 61) * (1 - 0.5 * p); Y0 += sk * math.cos(t * 53) * (1 - 0.5 * p); X0 = min(max(X0, 0), iw - vw); Y0 = min(max(Y0, 0), ih - vh)
    mx = X0 + XX * (vw / W); my = Y0 + YY * (vh / H)
    par = sh.get("par", 10) * math.sin((p - .5) * math.pi)                          # cheap depth: the bottom (near) moves more than the top
    mx = mx + par * ((my / ih) - 0.45)
    for an in sh.get("anim", []):
        k = an["a"]; tt = t + an.get("ph", 0)
        if k == "ripple":
            bx = an["box"]; m = np.clip((my / ih - bx[1]) / .04, 0, 1) * np.clip((bx[3] - my / ih) / .04, 0, 1) * np.clip((mx / iw - bx[0]) / .04, 0, 1) * np.clip((bx[2] - mx / iw) / .04, 0, 1)
            am = an.get("amp", 5); hz = an.get("hz", .7)
            mx = mx + m * am * np.sin(my * .035 + tt * hz * 6.283); my = my + m * am * .6 * np.sin(mx * .028 - tt * hz * 6.283); continue
        ccx, ccy = an["c"][0] * iw, an["c"][1] * ih; rx, ry = an["r"][0] * iw, an["r"][1] * ih
        dx, dy = mx - ccx, my - ccy; d2 = (dx / rx) ** 2 + (dy / ry) ** 2
        if k == "swirl":
            m = np.clip(1 - d2, 0, 1); m = m * m * (3 - 2 * m); th = an.get("w", -40) * math.pi / 180 * (math.sin(tt * an.get("hz", .16) * 6.283)) * m if an.get("osc") else an.get("w", -40) * math.pi / 180 * lt * m
            ex, ey = dx / rx, dy / ry; c, s_ = np.cos(th), np.sin(th); mx = ccx + (ex * c - ey * s_) * rx; my = ccy + (ex * s_ + ey * c) * ry; continue
        m = np.exp(-(d2 ** an.get("pow", 2)) * 1.1)
        if k == "bob":
            f = math.sin(tt * an.get("hz", 2) * 6.283); g = abs(f) if an.get("hop") else f
            mx = mx - m * an.get("dx", 0) * f; my = my + m * an.get("dy", 8) * g
        elif k == "rot":
            th = an.get("deg", 3) * math.pi / 180 * math.sin(tt * an.get("hz", 1.5) * 6.283) * m; px, py = an.get("piv", an["c"]); px *= iw; py *= ih
            ex, ey = mx - px, my - py; c, s_ = np.cos(th), np.sin(th); mx = px + ex * c - ey * s_; my = py + ex * s_ + ey * c
        elif k == "slide":
            f = ease((lt - an.get("t0", 0)) / max(.05, an.get("t1", D) - an.get("t0", 0))); mx = mx - m * an.get("dx", 0) * f; my = my - m * an.get("dy", 0) * f
        elif k == "pulse":
            f = 1 + an.get("k", .06) * math.sin(tt * an.get("hz", 2) * 6.283); mx = mx + (ccx + dx / f - mx) * m; my = my + (ccy + dy / f - my) * m
    fr = cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    for fx in sh.get("fx", []): fr = effect(fr, fx if isinstance(fx, dict) else {"k": fx}, lt, t)
    return fr
RN = np.random.default_rng(7); PR = RN.random((400, 6))
def dots(fr, pts, col, alpha):
    ov = fr.copy()
    for x, y, r in pts: cv2.circle(ov, (int(x * 8), int(y * 8)), max(1, int(r * 8)), col, -1, cv2.LINE_AA, 3)
    return cv2.addWeighted(ov, alpha, fr, 1 - alpha, 0)
def effect(fr, f, lt, t):
    k = f["k"]; n = f.get("n", 60); cx, cy = f.get("c", [.5, .5]); cx *= W; cy *= H
    if k == "flash": a = max(0, 1 - lt / .16) * .75; return cv2.addWeighted(fr, 1 - a, np.full_like(fr, 255), a, 0)
    if k == "dark": a = f.get("v", .45); return (fr * (1 - a)).astype(np.uint8)
    if k == "blink":  # lights going on/off
        on = int(lt * f.get("hz", 4)) % 2; return fr if on else (fr * .28).astype(np.uint8)
    if k == "lines":
        ov = fr.copy(); r = np.random.default_rng(int(t * 15))
        for _ in range(26):
            th = r.random() * 6.283; r0 = 700 + r.random() * 260; c, s = math.cos(th), math.sin(th)
            p0 = (cx + c * r0, cy + s * r0 * 1.35); w = .012 + r.random() * .016; r1 = 2200
            cv2.fillPoly(ov, [np.int32([p0, (cx + math.cos(th - w) * r1, cy + math.sin(th - w) * r1), (cx + math.cos(th + w) * r1, cy + math.sin(th + w) * r1)])], (250, 252, 255), cv2.LINE_AA)
        return cv2.addWeighted(ov, .55, fr, .45, 0)
    if k in ("spray", "sparks", "confetti"):
        ov = fr.copy()
        for i in range(n):
            a, b, c, d, e, g = PR[i]; life = .7 + b * .8; u = ((lt + a * life) % life) if not f.get("once") else lt - a * .1
            if u < 0 or u > life: continue
            ang = -math.pi / 2 + (c - .5) * f.get("spread", 2.4); v = (500 + d * 900) * f.get("v", 1)
            x = cx + math.cos(ang) * v * u + (e - .5) * f.get("w", 200); y = cy + math.sin(ang) * v * u + 1100 * u * u; r = (3 + g * 9) * (1 - u / life * .5)
            col = (250, 248, 240) if k == "spray" else (60, 190, 255) if k == "sparks" else [(60, 60, 230), (70, 200, 250), (120, 190, 90), (230, 150, 60)][i % 4]
            cv2.circle(ov, (int(x), int(y)), max(1, int(r)), col, -1, cv2.LINE_AA)
        return cv2.addWeighted(ov, .85, fr, .15, 0)
    pts = []
    for i in range(n):
        a, b, c, d, e, g = PR[i]
        if k == "snow": pts.append(((a * W + 40 * math.sin(t * 1.3 + b * 6) + t * 30) % W, (b * H + t * (90 + c * 160)) % H, 2 + d * 5))
        elif k == "dust": pts.append(((a * W + t * (20 + c * 50)) % W, (b * H - t * (10 + d * 35)) % H, 1.5 + e * 3.5))
        elif k == "bubbles": pts.append(((a * W + 14 * math.sin(t * 3 + b * 6)), (b * H - t * (120 + c * 240)) % H, 3 + d * 10))
    if k == "steam":
        ov = np.zeros((H // 4, W // 4), np.float32)
        for i in range(n):
            a, b, c, d, e, g = PR[i]; life = 1.6 + b; u = (t + a * life) % life; x = cx + (c - .5) * f.get("w", 120) + (d - .5) * 160 * u; y = cy - u * (140 + e * 200)
            cv2.circle(ov, (int(x / 4), int(y / 4)), int((14 + 50 * u) / 4) + 1, float(.35 * (1 - u / life)), -1)
        ov = cv2.resize(cv2.GaussianBlur(ov, (0, 0), 6), (W, H))[..., None]; return (fr * (1 - ov) + 245 * ov).astype(np.uint8)
    if k == "rain":
        ov = fr.copy()
        for i in range(n * 2):
            a, b, c = PR[i % 400][:3]; x = (a * W * 1.2 - t * 260) % (W * 1.2); y = (b * H + t * (1700 + c * 700)) % H; cv2.line(ov, (int(x), int(y)), (int(x - 9), int(y + 46)), (235, 230, 225), 2, cv2.LINE_AA)
        return cv2.addWeighted(ov, .45, fr, .55, 0)
    return dots(fr, pts, (250, 252, 255) if k != "dust" else (190, 225, 245), .75 if k == "snow" else .4)
# ---------- captions: 1-3 words, hot word yellow, small pop
HOT = {norm(x) for x in sp.get("hot", [])}; G = []; cur = []
for k, w in enumerate(WT):
    cur.append(k); L = sum(len(WT[j]["word"]) for j in cur)
    if len(cur) == 3 or L > 13 or re.search(r"[.,:?!…]$", w["word"]): G.append(cur); cur = []
if cur: G.append(cur)
CC = {}
def cap_img(g):
    key = tuple(g)
    if key in CC: return CC[key]
    ws = [re.sub(r"[.,:;!]+$", "", sp.get("spell", {}).get(norm(WT[k]["word"]), WT[k]["word"])).upper() for k in g]; size = 104; f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    while sum(d.textlength(w, font=f) for w in ws) + d.textlength(" ", font=f) * (len(ws) - 1) > 745: size -= 4; f = ImageFont.truetype(FONT, size)
    spc = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in ws) + spc * (len(ws) - 1); im = Image.new("RGBA", (int(tw) + 80, size + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
    for w, k in zip(ws, g):
        hot = norm(WT[k]["word"]) in HOT; d.text((x + 4, 46), w, font=f, fill=(0, 0, 0, 120), stroke_width=15, stroke_fill=(0, 0, 0, 120)); d.text((x, 38), w, font=f, fill=(255, 214, 40) if hot else (255, 255, 255), stroke_width=13, stroke_fill=(28, 22, 20)); x += d.textlength(w, font=f) + spc
    CC[key] = np.array(im); return CC[key]
def paste(fr, im, cx, cy, s=1.0, al=1.0):
    if s != 1: im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
    h, w = im.shape[:2]; x = int(cx - w / 2); y = int(cy - h / 2); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    q = im[y0 - y:y1 - y, x0 - x:x1 - x]; a = q[..., 3:4].astype(np.float32) / 255 * al; fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - a) + q[..., 2::-1].astype(np.float32) * a).astype(np.uint8)
def label_img(s):
    f = ImageFont.truetype(FONT, 62); d = ImageDraw.Draw(Image.new("RGBA", (8, 8))); L = s.split("\n"); w = max(d.textlength(x, font=f) for x in L); im = Image.new("RGBA", (int(w) + 70, 84 * len(L) + 34), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, im.width - 5, im.height - 5), 26, fill=(250, 240, 214, 255), outline=(28, 22, 20, 255), width=7)
    for i, x in enumerate(L): d.text((im.width / 2, 26 + 84 * i), x, font=f, fill=(28, 22, 20), anchor="ma")
    return np.array(im)
LB = [(label_img(a), b, c) for a, b, c in sp.get("labels", [])]
def full(i):
    t = i / FPS; sh = next(s for s in SH if s["t0"] <= t < s["t1"]) if t < SH[-1]["t1"] else SH[-1]; fr = frame(sh, t)
    g = next((g for j, g in enumerate(G) if WT[g[0]]["start"] - .03 <= t < (WT[G[j + 1][0]]["start"] - .03 if j + 1 < len(G) and WT[G[j + 1][0]]["start"] - WT[g[-1]]["end"] < .5 else WT[g[-1]]["end"] + .25)), None)
    cut = max((s["t0"] for s in SH if s["t0"] <= t), default=0)
    if g and cut > WT[g[0]]["start"] and WT[g[-1]]["end"] - .06 <= cut: g = None   # words said before the cut do not hang over it
    if g and not sp.get("hang"):
        nx = next((s["t0"] for s in SH if s["t0"] > t), 1e9)
        if WT[g[0]]["start"] > nx - .10: g = None   # words of the next shot wait for the cut
    if g:
        u = (t - WT[g[0]]["start"] + .03) / .12; s = .82 + .22 * min(1, u) - (.04 * min(1, max(0, u - 1))); paste(fr, cap_img(g), W / 2, H * sh.get("cap_y", sp.get("cap_y", .775)), s)
    for im, a, b in LB:
        if a <= t < b: u = min(1, (t - a) / .18); paste(fr, im, W / 2, H * sp.get("label_y", .16), .7 + .3 * u, min(1, (b - t) / .15))
    return fr
# ---------- sound
SR = 48000
def mus(n):
    """soft comic pizzicato + bass, original, quiet"""
    y = np.zeros(n, np.float32); bpm = sp.get("bpm", 104); b = 60 / bpm; root = sp.get("root", 57); prog = sp.get("prog", [0, 0, 5, 7, 0, 3, 5, 7]); mode = [0, 3, 7, 10, 12]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def pl(f, d, g):
        q = np.arange(int(SR * d)) / SR; return (np.sin(6.283 * f * q) + .45 * np.sin(12.566 * f * q) * np.exp(-q * 9) + .2 * np.sin(18.85 * f * q) * np.exp(-q * 16)) * np.exp(-q * 7.5) * np.minimum(1, q * 400) * g
    i = 0; tt = 0.0; pat = [0, 2, 1, 2, 3, 2, 1, 2]
    while tt < n / SR:
        bar = (i // 8) % len(prog); r = root + prog[bar]
        if i % 2 == 0 or i % 8 in (3, 7): s = pl(hz(r + 12 + mode[pat[i % 8]]), .5, .5); a = int(tt * SR); m = min(len(s), n - a); y[a:a + m] += s[:m]
        if i % 4 == 0: s = pl(hz(r - 12), .7, .9); a = int(tt * SR); m = min(len(s), n - a); y[a:a + m] += s[:m]
        i += 1; tt += b / 2
    return y / (np.abs(y).max() + 1e-6)
def sound(path):
    sys.path.insert(0, ROOT + "engine"); import make_video as mv
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sp["vo"], "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout; v = np.frombuffer(raw, np.float32); n = int(END * SR); y = np.zeros(n, np.float32); y[:min(n, len(v))] = v[:n]
    env = np.convolve(np.abs(y), np.ones(9600) / 9600, "same"); duck = 1 - .55 * np.clip(env / .06, 0, 1); y = y + mus(n) * duck * sp.get("music", .085); rng = np.random.default_rng(5)
    def noise(d, lo, hi, shape):
        m = int(SR * d); s = np.fft.rfft(rng.standard_normal(m)); fq = np.fft.rfftfreq(m, 1 / SR); s[(fq < lo) | (fq > hi)] = 0; s = np.fft.irfft(s, m); s /= np.abs(s).max(); return (s * shape(np.arange(m) / m)).astype(np.float32)
    X = {"splash": lambda: noise(.9, 300, 6000, lambda u: np.minimum(1, u * 14) * np.exp(-u * 4.5)), "water": lambda: noise(2.4, 120, 1500, lambda u: np.sin(np.pi * u) ** .7), "rumble": lambda: noise(1.6, 25, 130, lambda u: np.sin(np.pi * u)), "crowd": lambda: noise(1.6, 350, 1800, lambda u: np.sin(np.pi * u) ** .8),
         "boom": lambda: noise(1.4, 20, 900, lambda u: np.minimum(1, u * 60) * np.exp(-u * 5)), "drip": lambda: (lambda q: (np.sin(6.283 * (900 + 900 * q * 8) * q) * np.exp(-q * 45)).astype(np.float32))(np.arange(int(SR * .15)) / SR), "hoof": lambda: np.concatenate([noise(.09, 200, 1600, lambda u: np.exp(-u * 8)), np.zeros(4200, np.float32)] * 6), "knock": lambda: np.concatenate([noise(.08, 120, 900, lambda u: np.exp(-u * 8)), np.zeros(5200, np.float32)] * 3), "wind": lambda: noise(2.6, 200, 900, lambda u: np.sin(np.pi * u))}
    for sh in SH:
        L = sh.get("sfx", [["whoosh", 0, .16]])
        for nm, dt, g in L:
            if nm in X: s = X[nm]()
            else:
                fn = getattr(mv, "sfx_" + nm)
                try: s = fn(SR, rng)
                except TypeError: s = fn(SR, rng, .6)
                if s.ndim > 1: s = s.mean(1)
                s = s / (np.abs(s).max() + 1e-6)
            a = int((sh["t0"] + dt) * SR); m = min(len(s), n - a)
            if m > 0 and a >= 0: y[a:a + m] += s[:m] * g
    y[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR)); y = np.tanh(y * 1.05) * .92
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
if "--stills" in sys.argv:
    j = sys.argv.index("--stills"); d = sys.argv[j + 2]; os.makedirs(d, exist_ok=True)
    for t in sys.argv[j + 1].split(","): cv2.imwrite(f"{d}/{float(t):05.2f}.jpg", full(int(float(t) * FPS)))
    sys.exit()
if "--times" in sys.argv: print(json.dumps([[s["at"], s["img"], round(s["t0"], 2), round(s["t1"] - s["t0"], 2)] for s in SH])); sys.exit()
wavp = out + ".wav"; sound(wavp)
if len(sys.argv) > 4 and sys.argv[3] == "--range": a, b = int(sys.argv[4]), min(NF, int(sys.argv[5]))
else: a, b = 0, NF
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", str(a / FPS), "-i", wavp, "-t", str((b - a) / FPS), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(a, b): enc.stdin.write(full(i).tobytes())
enc.stdin.close(); print(json.dumps({"rc": enc.wait(), "sec": round((b - a) / FPS, 2), "shots": len(SH)}))
