#!/usr/bin/env python3
"""Certified Idiots episode renderer: stills + VO -> 1080x1920 Short.
Usage: python3 -I render_ep.py spec.json
spec: {"frames_dir","vo","sil","script","shots":[[start_phrase, img, fx]], "case", "score", "title", "board":[[name,score]], "out"}
fx: in | out | left | right | up | sepia
"""
import json, sys, math, re, subprocess, os, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H, FPS = 1080, 1920, 30
FONTS = "/home/claude/financier-videos/assets/fonts/"
F_CAP = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", 96)
F_TAG = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", 40)
F_STAMP = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 120)
F_BIG = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", 150)
F_ROW = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", 58)
F_HALL = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 104)

spec = json.load(open(sys.argv[1]))
YEL, RED, WHITE = (255, 214, 10), (235, 40, 40), (255, 255, 255)

# ---------- alignment: words -> times using speech segments between silences
sil = [float(x) for x in open(spec["sil"]).read().split()]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", spec["vo"]]).decode())
# sil holds silence (start, end) pairs in order; speech = gaps between them
pairs_s = [(sil[k], sil[k + 1] if k + 1 < len(sil) else dur) for k in range(0, len(sil), 2)]
segs = []
prev = 0.0
for a, b in pairs_s:
    if a - prev > 0.05:
        segs.append((prev, a))
    prev = b
if dur - prev > 0.05:
    segs.append((prev, dur))
script = spec["script"]
words = re.findall(r"\S+", script)
chars = [len(re.sub(r"[^\w]", "", w)) + 1.5 for w in words]
total_c = sum(chars)
total_t = sum(b - a for a, b in segs)
# map cumulative char fraction to speech-time, then to clock time
def speech_to_clock(st):
    acc = 0
    for a, b in segs:
        if st <= acc + (b - a):
            return a + (st - acc)
        acc += b - a
    return segs[-1][1]
# phrase-level DP per chunk; optional anchors {"phrase start": seconds} split the problem
def align(kidx, csegs, out):
    phr = []
    cur = []
    for k in kidx:
        cur.append(k)
        if re.search(r"[.,:?!]$", words[k]):
            phr.append(cur); cur = []
    if cur:
        phr.append(cur)
    pc = [sum(chars[k] for k in p) for p in phr]
    ctot = sum(pc); ttot = sum(b2 - a2 for a2, b2 in csegs)
    rate = ttot / ctot
    sd = [b2 - a2 for a2, b2 in csegs]
    P, S = len(phr), len(csegs)
    INF = 1e18
    best = [[INF] * (S + 1) for _ in range(P + 1)]
    back = [[None] * (S + 1) for _ in range(P + 1)]
    best[0][0] = 0
    for i in range(P + 1):
        for j in range(S + 1):
            if best[i][j] >= INF:
                continue
            for aa in range(1, 5):
                for bb in range(1, 5):
                    if i + aa > P or j + bb > S:
                        continue
                    exp = sum(pc[i:i + aa]) * rate
                    got = sum(sd[j:j + bb])
                    cost = best[i][j] + (exp - got) ** 2 / max(0.3, exp) + 0.15 * (aa - 1) + 0.4 * (bb - 1)
                    if cost < best[i + aa][j + bb]:
                        best[i + aa][j + bb] = cost
                        back[i + aa][j + bb] = (i, j)
    if best[P][S] >= INF:  # fallback: proportional
        pairs = [(0, P, 0, S)]
    else:
        i, j = P, S
        pairs = []
        while (i, j) != (0, 0):
            pi, pj = back[i][j]
            pairs.append((pi, i, pj, j))
            i, j = pi, pj
        pairs.reverse()
    for pi, pe, sj, se in pairs:
        ks = [k for p in phr[pi:pe] for k in p]
        cs = [chars[k] for k in ks]
        gsegs = csegs[sj:se]
        gt = sum(b2 - a2 for a2, b2 in gsegs)
        def clock(x):
            acc2 = 0
            for a2, b2 in gsegs:
                if x <= acc2 + (b2 - a2):
                    return a2 + (x - acc2)
                acc2 += b2 - a2
            return gsegs[-1][1]
        acc = 0
        tc = sum(cs)
        for k, c in zip(ks, cs):
            s0 = clock(acc / tc * gt); acc += c; e0 = clock(acc / tc * gt)
            out[k] = [s0, e0, words[k]]

def _pidx(p):
    toks = re.findall(r"\S+", p)
    for k in range(len(words) - len(toks) + 1):
        if [x.lower() for x in words[k:k + len(toks)]] == [x.lower() for x in toks]:
            return k
    raise SystemExit("anchor not found: " + p)
anchors = sorted((_pidx(p), t) for p, t in spec.get("anchors", {}).items())
bounds = [(0, 0.0)] + anchors + [(len(words), dur + 1)]
wt = [None] * len(words)
for (k0, t0_), (k1, t1_) in zip(bounds[:-1], bounds[1:]):
    cs_ = [(max(a2, t0_), min(b2, t1_)) for a2, b2 in segs if b2 > t0_ + 0.02 and a2 < t1_ - 0.02]
    align(list(range(k0, k1)), cs_, wt)
# exact word times from ElevenLabs /with-timestamps (spec "words_json") override the estimate
if spec.get("words_json"):
    _ew = json.load(open(spec["words_json"]))["words"]
    if len(_ew) == len(words):
        wt = [[w["start"], w["end"], words[k]] for k, w in enumerate(_ew)]
    else:
        print("WARN words_json count", len(_ew), "!= script words", len(words), "- using estimate")
# snap sentence ends to nearest silence start
sil_starts = [segs[k][1] for k in range(len(segs))]
sil_ends = [segs[k][0] for k in range(len(segs))]

# ---------- shots
def phrase_index(p):
    toks = re.findall(r"\S+", p)
    for k in range(len(words) - len(toks) + 1):
        if [x.lower() for x in words[k:k + len(toks)]] == [x.lower() for x in toks]:
            return k
    raise SystemExit("phrase not found: " + p)
shots = []
for ph, img, fx in spec["shots"]:
    k = phrase_index(ph)
    st = wt[k][0]
    # snap cut to closest silence end before the word (speech segment start)
    cand = min(sil_ends, key=lambda x: abs(x - st))
    if abs(cand - st) < 0.6:
        st = cand
    shots.append([max(0, st - 0.08), img, fx])
shots[0][0] = 0.0
END = dur + 0.6
for n in range(len(shots)):
    shots[n].append(shots[n + 1][0] if n + 1 < len(shots) else END)
# split long shots into two sub-shots (punch-in) to keep ~1.5 s rhythm
final = []
for st, img, fx, en in shots:
    if en - st > 2.6 and fx not in ("board", "stamp", "punch"):
        mid = st + (en - st) / 2
        final.append([st, img, fx, mid, 0])
        final.append([mid, img, fx, en, 1])
    else:
        final.append([st, img, fx, en, 0])

# ---------- images
cache = {}
def load(img, sepia=False):
    key = (img, sepia)
    if key not in cache:
        im = Image.open(os.path.join(spec["frames_dir"], img)).convert("RGB")
        s = max(W * 1.18 / im.width, H * 1.18 / im.height)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        if sepia:
            g = ImageOps.grayscale(im)
            im = ImageOps.colorize(g, (40, 26, 12), (245, 225, 190))
            noise = Image.effect_noise(im.size, 28).convert("RGB")
            im = Image.blend(im, noise, 0.06)
        cache[key] = im
    return cache[key]

def frame_bg(t, sh):
    st, img, fx, en, part = sh
    p = (t - st) / max(0.01, en - st)
    p = 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, p)))
    im = load(img, fx == "sepia")
    z0, z1 = (1.0, 1.10)
    if fx in ("out",):
        z0, z1 = 1.10, 1.0
    if part == 1:  # punch-in second half
        z0, z1 = z0 + 0.12, z1 + 0.12
    z = z0 + (z1 - z0) * p
    if fx == "punch":
        a = min(1, (t - st) / 0.3)
        z = 1.30 - 0.22 * (1 - (1 - a) ** 3) + 0.04 * p
    cw, ch = im.width / (1.18 * z) * 1.0, im.height / (1.18 * z)
    cw, ch = W * im.width / (W * 1.18) / z, H * im.height / (H * 1.18) / z
    cx, cy = im.width / 2, im.height / 2
    pan = (im.width - cw) / 2 * 0.8
    if fx == "left":
        cx += pan * (0.5 - p)
    elif fx == "right":
        cx -= pan * (0.5 - p)
    elif fx == "up":
        cy += (im.height - ch) / 2 * 0.8 * (0.5 - p)
    if part == 1:
        cy -= ch * 0.06
    if fx == "punch" and t - st < 0.25:
        k = (0.25 - (t - st)) / 0.25
        cx += math.sin(t * 90) * 18 * k
        cy += math.cos(t * 77) * 14 * k
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return im.resize((W, H), Image.BILINEAR, box=box)

# ---------- captions
groups = []
cur = []
for k, (s, e, w) in enumerate(wt):
    cur.append(k)
    endp = re.search(r"[.,:?!…]$", w) or w.endswith("...")
    if len(cur) == 3 or endp or (len(cur) == 2 and len(re.sub(r'\W', '', words[cur[0]] + words[cur[1]])) > 13):
        groups.append(cur)
        cur = []
if cur:
    groups.append(cur)
KEY = set(spec.get("keywords", []))

def cap_word(w):
    return re.sub(r"[,.:;!?]+$", "", w).upper().replace("...", "…")

board_on = False
def draw_caption(img, t):
    g = None
    for gr in groups:
        if wt[gr[0]][0] - 0.02 <= t < (wt[gr[-1]][1] + 0.12):
            g = gr
    if g is None:
        return
    age = t - wt[g[0]][0]
    sc = 0.86 + 0.14 * min(1, age / 0.12)
    toks = [cap_word(words[k]) for k in g]
    f = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", int(96 * sc))
    widths = [f.getlength(x) for x in toks]
    space = f.getlength(" ")
    total = sum(widths) + space * (len(toks) - 1)
    lines = [list(range(len(toks)))]
    if total > W - 140:
        half = (len(toks) + 1) // 2 if len(toks) > 2 else len(toks) - 1
        if len(toks) - half == 1 and len(toks[-1]) <= 3:
            half = len(toks) - 2
        lines = [list(range(half)), list(range(half, len(toks)))]
    d = ImageDraw.Draw(img)
    y = int(H * (0.80 if board_on else 0.69))
    for ln in lines:
        lw = sum(widths[i] for i in ln) + space * (len(ln) - 1)
        x = (W - lw) / 2
        for i in ln:
            raw = re.sub(r"[^\w']", "", words[g[i]]).lower()
            col = WHITE
            if raw in KEY or re.search(r"\d", raw):
                col = YEL
            if raw in ("certified",):
                col = RED
            d.text((x, y), toks[i], font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
            x += widths[i] + space
        y += int(112 * sc)

def draw_tag(img):
    d = ImageDraw.Draw(img)
    txt = spec["case"]
    tw = F_TAG.getlength(txt)
    d.rounded_rectangle((60, 170, 60 + tw + 44, 236), 18, fill=(200, 25, 25))
    d.text((82, 178), txt, font=F_TAG, fill=WHITE)

def draw_hook(img, t):
    ht = spec.get("hook_text")
    if not ht or t > spec.get("hook_end", 2.8):
        return
    k = min(1, t / 0.18)
    sc = 1.6 - 0.6 * (1 - (1 - k) ** 3)
    base = 104
    fm = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", base)
    longest = max(fm.getlength(l) for l in ht.split("\n"))
    base = min(base, int(base * (W - 160) / longest))
    # 2026-12-23: the pop started wider than the screen (EP-02 and EP-03 frames 0-1 were cropped) -> never exceed W
    wide = max(fm.getlength(l) for l in ht.split("\n")) / 104 * base * sc + 56
    if wide > W - 40: sc *= (W - 40 - 56) / (wide - 56)
    f = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", int(base * sc))
    d = ImageDraw.Draw(img)
    y = spec.get("hook_y", 300)
    for ln in ht.split("\n"):
        tw = f.getlength(ln)
        pad = 28
        d.rounded_rectangle(((W - tw) / 2 - pad, y - 10, (W + tw) / 2 + pad, y + f.size + 22), 20, fill=(255, 212, 40))
        d.text(((W - tw) / 2, y), ln, font=f, fill=(20, 10, 0))
        y += f.size + 46

# ---------- stamp + board
def draw_stamp(img, age):
    k = min(1, age / 0.18)
    s = 2.2 - 1.2 * (1 - (1 - k) ** 3)
    st = Image.new("RGBA", (900, 330), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    d.rounded_rectangle((10, 10, 890, 320), 30, outline=(220, 30, 30, 255), width=16)
    tw = F_STAMP.getlength("CERTIFIED")
    d.text(((900 - tw) / 2, 40), "CERTIFIED", font=F_STAMP, fill=(220, 30, 30, 255))
    f64 = ImageFont.truetype(FONTS + "BlackOpsOne-Regular.ttf", 84)
    tw = f64.getlength("IDIOT")
    d.text(((900 - tw) / 2, 190), "IDIOT", font=f64, fill=(220, 30, 30, 255))
    st = st.resize((int(900 * s), int(330 * s)), Image.BILINEAR).rotate(-9, expand=True, resample=Image.BILINEAR)
    img.paste(st, ((W - st.width) // 2, int(H * 0.25) - st.height // 2), st)
    if age > 0.45:
        k2 = min(1, (age - 0.45) / 0.15)
        r = int(190 * (0.6 + 0.4 * k2))
        cx, cy = W // 2, int(H * 0.60)
        d = ImageDraw.Draw(img)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 180, 30), outline=(120, 70, 0), width=10)
        sc = spec["score"]
        f = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", int(130 * (0.6 + 0.4 * k2)))
        tw = f.getlength(sc)
        d.text((cx - tw / 2, cy - f.size * 0.62), sc, font=f, fill=(40, 20, 0))
        f2 = ImageFont.truetype(FONTS + "ArchivoBlack-Regular.ttf", int(44 * (0.6 + 0.4 * k2)))
        tw = f2.getlength("/ 10")
        d.text((cx - tw / 2, cy + f.size * 0.42), "/ 10", font=f2, fill=(40, 20, 0))

def draw_board(img, age):
    ov = Image.new("RGBA", (W, H), (12, 8, 6, 215))
    img.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(img)
    tw = F_HALL.getlength("HALL OF IDIOTS")
    d.text(((W - tw) / 2, 300), "HALL OF IDIOTS", font=F_HALL, fill=(235, 180, 30), stroke_width=4, stroke_fill=(60, 30, 0))
    y = 500
    for n, (name, sc) in enumerate(spec["board"]):
        appear = n * 0.12
        if age < appear:
            continue
        new = name == spec["title"]
        pulse = 0.5 + 0.5 * math.sin(age * 8) if new else 0
        fill = (90 + int(60 * pulse), 60, 10) if new else (40, 32, 26)
        d.rounded_rectangle((80, y, W - 80, y + 120), 22, fill=fill, outline=(235, 180, 30) if new else (90, 75, 60), width=6 if new else 3)
        d.text((115, y + 26), f"#{n + 1}", font=F_ROW, fill=(235, 180, 30))
        d.text((235, y + 26), name, font=F_ROW, fill=WHITE if name != "???" else (130, 120, 110))
        tw = F_ROW.getlength(sc)
        d.text((W - 115 - tw, y + 26), sc, font=F_ROW, fill=(235, 180, 30) if sc != "?" else (130, 120, 110))
        y += 150

# ---------- render
stamp_t = None
for k, (s, e, w) in enumerate(wt):
    if w.lower().startswith("certified"):
        stamp_t = s
board_start = [sh for sh in final if sh[2] == "board"][0][0]
nframes = int(END * FPS)
os.makedirs("/tmp/ci_frames", exist_ok=True)
proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "/tmp/ci_video.mp4"], stdin=subprocess.PIPE)
cuts = []
last = None
for fi in range(nframes):
    t = fi / FPS
    sh = [x for x in final if x[0] <= t][-1]
    if sh is not last:
        cuts.append(t)
        last = sh
    fx = sh[2]
    board_on = fx == "board"
    if fx == "board":
        img = frame_bg(t, [sh[0], sh[1], "in", sh[3], 0]).filter(ImageFilter.GaussianBlur(14))
        draw_board(img, t - sh[0])
        draw_caption(img, t)
    else:
        img = frame_bg(t, sh)
        if stamp_t is not None and fx == "stamp" and t >= stamp_t - 0.05:
            draw_stamp(img, t - stamp_t + 0.05)
        else:
            draw_caption(img, t)
        draw_hook(img, t)
        if t > spec.get("hook_end", 2.8):
            draw_tag(img)
    # flash on cut
    if cuts and t - cuts[-1] < 0.05 and fi > 0:
        img = ImageEnhance.Brightness(img).enhance(1.12)
    proc.stdin.write(img.tobytes())
proc.stdin.close()
proc.wait()

# ---------- sfx (synthesized, no music)
sr = 48000
n = int(END * sr)
fxa = np.zeros(n)
rng = np.random.default_rng(1)
def add(sig, t, g):
    i = int(t * sr)
    j = min(n, i + len(sig))
    fxa[i:j] += sig[: j - i] * g
L = int(0.28 * sr)
tt = np.linspace(0, 1, L)
noise = rng.standard_normal(L)
whoosh = np.convolve(noise, np.ones(40) / 40, "same") * np.sin(np.pi * tt) ** 2
for c in cuts[1:]:
    add(whoosh, max(0, c - 0.12), 0.05)
Lp = int(0.3 * sr)
tp = np.arange(Lp) / sr
boom = np.sin(2 * np.pi * 55 * tp) * np.exp(-tp * 11) + rng.standard_normal(Lp) * np.exp(-tp * 60) * 0.4
for sh in final:
    if sh[2] == "punch" and sh[4] == 0:
        add(boom, sh[0], 0.45)
if stamp_t:
    Lt = int(0.35 * sr)
    tt2 = np.arange(Lt) / sr
    thud = np.sin(2 * np.pi * 70 * tt2) * np.exp(-tt2 * 14) + rng.standard_normal(Lt) * np.exp(-tt2 * 40) * 0.5
    add(thud, stamp_t, 0.5)
    Ld = int(0.9 * sr)
    td = np.arange(Ld) / sr
    ding = (np.sin(2 * np.pi * 1318 * td) + 0.5 * np.sin(2 * np.pi * 1976 * td)) * np.exp(-td * 5)
    add(ding, stamp_t + 0.45, 0.12)
with wave.open("/tmp/ci_sfx.wav", "wb") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr)
    wv.writeframes((np.clip(fxa, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/ci_video.mp4", "-i", spec["vo"], "-i", "/tmp/ci_sfx.wav",
                       "-filter_complex", "[1:a]aresample=48000,apad[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                       "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", spec["out"]])
json.dump({"words": wt, "shots": final, "cuts": len(cuts), "dur": END}, open(spec["out"] + ".json", "w"))
print("done", spec["out"], "cuts", len(cuts), "dur", round(END, 2))
