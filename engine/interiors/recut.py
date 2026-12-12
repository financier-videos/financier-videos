#!/usr/bin/env python3
"""Re-cut a finished Small Room Math video without re-rendering: action-first cold open, then the rest sped up to fit <= 30 s.
Why (Studio 2026-12-12): EP-02b opened on a still messy room for 2.5 s and 81% swiped away; EP-03..06 were built the same way and ran 37-54 s.
Usage: python3 engine/interiors/recut.py SRC.mp4 OUT.mp4 "a-b@speed,a-b@speed,..."   (source seconds; first segment = cold open at 1.0)
"""
import sys, subprocess, os
src, dst, spec = sys.argv[1], sys.argv[2], sys.argv[3]
segs = []
for p in spec.split(','):
    r, s = p.split('@'); a, b = r.split('-'); segs.append((float(a), float(b), float(s)))
fc = []; n = len(segs)
for i, (a, b, s) in enumerate(segs):
    fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{s},fps=30[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={min(s,2.0)}" + (f",atempo={s/2.0}" if s > 2.0 else "") + f",aresample=48000[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
tmp = dst + ".tmp.mp4"
rc = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp]).returncode
if rc == 0: os.rename(tmp, dst)
print("rc", rc, "len", round(sum((b - a) / s for a, b, s in segs), 1), "s")
