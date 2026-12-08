#!/usr/bin/env python3
"""rocco_precheck.py - run the cheap spec checks BEFORE rc_render (2026-12-08 C, backlog: RC-29 lost a render + ~500
ElevenLabs chars because script_check line2 only failed after rendering).

usage: python3 -I engine/rocco_precheck.py NEW_SPEC.json [--n 4]
Picks the last N previous Rocco episode specs automatically (work/rocco/r<NN>/rc<NN>.json, numbers below NEW's),
then runs engine/script_check.py and engine/bg_reuse_check.py against them. Exit 1 if either FAILs -> fix the spec,
do not render. Call it at the end of each episode's build.py (after json.dump) or by hand.
"""
import glob, os, re, subprocess, sys

def num(p):
    m = re.search(r"rc(\d+)\.json$", p)
    return int(m.group(1)) if m else -1

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 4
    if not args:
        print(__doc__); return 2
    new = os.path.abspath(args[0]); me = num(new)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prev = sorted((p for p in glob.glob(os.path.join(root, "work/rocco/r*/rc*.json")) if 0 <= num(p) < (me if me >= 0 else 10**6)), key=num)[-n:]
    if not prev:
        print("PRECHECK: no previous specs found"); return 2
    print("PRECHECK prev:", ", ".join(os.path.basename(p) for p in prev))
    rc = 0
    for tool in ("script_check.py", "bg_reuse_check.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(root, "engine", tool), new, *prev])
        print(f"PRECHECK {tool}: {'PASS' if r.returncode == 0 else 'FAIL'}")
        rc |= (r.returncode != 0)
    print("PRECHECK:", "FAIL - fix spec before rc_render" if rc else "PASS")
    return 1 if rc else 0

if __name__ == "__main__":
    sys.exit(main())
