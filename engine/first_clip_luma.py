#!/usr/bin/env python3
"""first_clip_luma.py — render OLDIDAN 0-kadr yorqinligi tekshiruvi (backlog 2026-12-07 A).

SK-7 1-renderida qorong'i kamin klipi 0-kadrga tushib qc 16_visual_hook FAIL (luma0 0.19) berdi va
9 daqiqa render yo'qoldi. Bu skript spec'dagi 1-sahnaning birinchi media fayli (shots[0].broll / broll / bg / bg2)
dan "start" soniyasidagi kadrni olib o'rtacha yorqinlikni (0..1) o'lchaydi.

  python3 -I engine/first_clip_luma.py SPEC.json [--min 0.30]
rc 0 = OK, rc 1 = qorong'i (<min) — boshqa klip/start tanla, rc 2 = media topilmadi / o'qib bo'lmadi.
"""
import json, os, subprocess, sys


def first_media(spec):
    sc = (spec.get("scenes") or spec.get("shots") or [{}])[0]
    for sh in sc.get("shots") or []:
        for k in ("broll", "bg", "img", "image"):
            if sh.get(k):
                return sh[k], float(sh.get("start", 0) or 0)
    for k in ("broll", "bg", "bg2", "img", "image"):
        v = sc.get(k)
        if isinstance(v, list) and v:
            v = v[0]
        if isinstance(v, dict):
            v = v.get("file") or v.get("path")
        if isinstance(v, str) and v:
            return v, float(sc.get("start", 0) or 0)
    bg = spec.get("bg")
    if isinstance(bg, list) and bg:
        return (bg[0] if isinstance(bg[0], str) else bg[0].get("file")), 0.0
    return None, 0.0


def mean_luma(path, t):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1",
           "-vf", "scale=64:64,format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    if not raw:
        return None
    return sum(raw) / len(raw) / 255.0


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return 2
    mn = float(a[a.index("--min") + 1]) if "--min" in a else 0.30
    spec_path = a[0]
    spec = json.load(open(spec_path))
    path, t = first_media(spec)
    if path and not os.path.isabs(path) and not os.path.exists(path):
        alt = os.path.join(os.path.dirname(os.path.abspath(spec_path)), path)
        path = alt if os.path.exists(alt) else path
    if not path or not os.path.exists(path):
        print(f"FIRST_CLIP_LUMA: SKIP — 1-sahna media topilmadi ({path})"); return 2
    y = mean_luma(path, t)
    if y is None:
        print(f"FIRST_CLIP_LUMA: SKIP — o'qib bo'lmadi {path}"); return 2
    ok = y >= mn
    print(f"FIRST_CLIP_LUMA: {'PASS' if ok else 'DARK'} luma {y:.2f} (min {mn}) {os.path.basename(path)} @ {t}s")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
