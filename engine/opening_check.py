#!/usr/bin/env python3
"""Opening sameness check: does this video's first second look like the openings of our previous videos?

Why (2026-12-11, Studio + frame sheet): eight Financier videos in a row opened with the SAME picture - dark title
block on top, stock clip behind, the same smiling Buck in the same spot. Views 8-1,108, none passed the feed test.
hook_check (brightness/motion) passed all of them, so it could not see the template.

Usage: python3 -I engine/opening_check.py NEW.mp4 PREV1.mp4 [PREV2.mp4 ...] [--sheet out.jpg]
Compares frames at 0.05 s and 0.8 s. For each pair it measures the share of the frame where both videos have the
same OVERLAY layout: an edge map (text blocks, mascot outline) compared cell by cell on a 9x16 grid.
sim >= 0.60 with any of the previous videos = FAIL (same template), 0.45-0.60 = WARN.
Thresholds calibrated on our own files (2026-12-11): templated Financier openings 0.45-0.69, templated Rocco 0.54-0.70,
Financier vs Rocco (really different) 0.31-0.34.
Exit 0 PASS/WARN, 1 FAIL, 2 unreadable.
"""
import sys, subprocess, io, json
try:
    import numpy as np
    from PIL import Image, ImageFilter
except Exception as e:
    print("SKIP", e); sys.exit(2)
def frame(v, t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", v, "-frames:v", "1", "-vf", "scale=180:320", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGB") if p.stdout else None
def sig(im):
    g = np.asarray(im.convert("L").filter(ImageFilter.FIND_EDGES), float) / 255
    g = g[2:-2, 2:-2]
    H, W = g.shape; ch, cw = H // 16, W // 9
    cells = g[:ch * 16, :cw * 9].reshape(16, ch, 9, cw).mean(axis=(1, 3))        # edge density per cell
    rgb = np.asarray(im, float)[2:-2, 2:-2] / 255
    sat = (rgb.max(2) - rgb.min(2))[:ch * 16, :cw * 9].reshape(16, ch, 9, cw).mean(axis=(1, 3))
    lum = rgb.mean(2)[:ch * 16, :cw * 9].reshape(16, ch, 9, cw).mean(axis=(1, 3))
    return cells, sat, lum
def sim(a, b):
    ea, sa, la = a; eb, sb, lb = b
    strong = (ea > np.percentile(ea, 60)) | (eb > np.percentile(eb, 60))          # where overlays/shapes are
    both = (ea > np.percentile(ea, 60)) & (eb > np.percentile(eb, 60))
    layout = both.sum() / max(1, strong.sum())                                    # same shapes in the same cells
    tone = 1 - np.abs(la - lb)[strong].mean() * 2
    return float(0.75 * layout + 0.25 * max(0, tone))
def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--sheet" in sys.argv: a = [x for x in a if x != sys.argv[sys.argv.index("--sheet") + 1]]
    if len(a) < 2: print(__doc__); sys.exit(2)
    T = (0.05, 0.8); fr = {v: [frame(v, t) for t in T] for v in a}
    if any(f is None for v in a for f in fr[v]): print("SKIP: unreadable"); sys.exit(2)
    S = {v: [sig(f) for f in fr[v]] for v in a}
    res = {p: round(max(sim(S[a[0]][k], S[p][k]) for k in range(len(T))), 2) for p in a[1:]}
    worst = max(res.values())
    if "--sheet" in sys.argv:
        out = sys.argv[sys.argv.index("--sheet") + 1]; im = Image.new("RGB", (180 * len(a), 320))
        for i, v in enumerate(a): im.paste(fr[v][0], (i * 180, 0))
        im.save(out, quality=85)
    print(json.dumps(res))
    st = "FAIL" if worst >= 0.60 else ("WARN" if worst >= 0.45 else "PASS")
    print(f"{st}: opening similarity to previous videos max {worst:.2f}" + (" - same template; change the first shot (no fixed title block, mascot in a different place/pose/size, different first picture type)" if st != "PASS" else ""))
    sys.exit(1 if st == "FAIL" else 0)
main()
