#!/usr/bin/env python3
"""Voice check: transcribe a finished video (offline Whisper via sherpa-onnx) and compare with the spec's spoken text.
Catches garbled / skipped / repeated TTS takes that loudness and duration checks miss.

  pip install --break-system-packages sherpa-onnx soundfile numpy
  curl -sSfL -o /tmp/w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
  mkdir -p /tmp/asr && tar xf /tmp/w.tar.bz2 -C /tmp/asr
  python3 -I engine/voice_check.py video.mp4 spec.json [--model /tmp/asr/sherpa-onnx-whisper-base.en] [--min 0.86]

Numbers are ignored on both sides (Whisper writes "$4.99", the script says "four ninety-nine"), so a wrong NUMBER is not
caught here - read the transcript line that is printed. Exit 0 = pass, 1 = below --min or words missing, 2 = could not run.
"""
import sys, json, re, subprocess, tempfile, os, difflib, argparse

NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
           "eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion trillion "
           "percent dollar dollars cents cent point oh half and a".split())


FILLERS = {"ooh", "oh", "shh", "sh", "uh", "um", "aww", "aw", "mm", "hm", "hmm", "psst", "ah", "pfft", "huh"}


def norm(t):
    t = t.lower().replace("-", " ").replace("’", "'")
    w = re.findall(r"[a-z']+|\d[\d,.]*", t)
    w = [x.strip("'") for x in w if not x[0].isdigit() and x.strip("'") not in NUMW and x.strip("'")]
    w = [x for x in w if x not in FILLERS]  # 2026-11-22: ASR drops interjections ("ooh", "shh", "aww", "mm-hm")
    out, run = [], False  # 2026-11-21: "F T C" / "Q R" spelled for TTS == "FTC" / "QR" from ASR -> join runs of single letters
    for x in w:
        single = len(x) == 1 and (x not in ("a", "i") or run)  # inside a spelled run "a" is a letter (F-L-A-G)
        if single and run: out[-1] += x
        else: out.append(x)
        run = single or (run and single)
    return out


UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                     "fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}
SCALE = {"hundred": 100, "thousand": 1000, "million": 10**6, "billion": 10**9, "trillion": 10**12}


def _fmt(v):
    v = round(v, 2)
    return str(int(v)) if v == int(v) else f"{v:g}"


def spec_numbers(text):
    """2026-12-09 C: numbers the script SAYS (words or digits), each with accepted spellings.
    'four ninety-nine' -> {'4.99','499','4','99'}; 'thirty six percent' -> {'36'}; '$1.6B' -> {'1.6'}."""
    t = text.lower().replace("-", " ").replace(",", "")
    toks = re.findall(r"\d+(?:\.\d+)?|[a-z']+", t); out, i = [], 0
    while i < len(toks):
        w = toks[i]
        if w[0].isdigit():
            out.append({_fmt(float(w))}); i += 1; continue
        if w in UNITS or w in TENS:
            groups, cur, total = [], 0, 0
            while i < len(toks) and (toks[i] in UNITS or toks[i] in TENS or toks[i] in SCALE or (toks[i] == "and" and cur)):
                x = toks[i]
                if x in SCALE:
                    if SCALE[x] == 100: cur = (cur or 1) * 100
                    else: total += (cur or 1) * SCALE[x]; cur = 0
                elif x in TENS or x in UNITS:
                    v = TENS.get(x, UNITS.get(x))
                    if cur and (cur % 100 == 0 or (x in TENS and cur >= 20 and cur % 10 != 0) or (x in TENS and cur < 20) or (cur >= 20 and cur % 10 == 0 and x in TENS)):
                        if cur % 100 == 0 and cur: cur += v
                        else: groups.append(cur); cur = v
                    elif cur >= 20 and cur % 10 == 0 and x in UNITS and v < 10: cur += v
                    elif cur: groups.append(cur); cur = v
                    else: cur = v
                i += 1
            if i < len(toks) and toks[i] == "point":  # 'one point six'
                j = i + 1; dec = ""
                while j < len(toks) and toks[j] in UNITS and UNITS[toks[j]] < 10: dec += str(UNITS[toks[j]]); j += 1
                if dec: cur = float(f"{cur}.{dec}"); i = j
            groups.append(total + cur)
            alts = {_fmt(g) for g in groups} | {_fmt(sum(groups))}
            if len(groups) == 2:  # 'four ninety-nine' = $4.99 or 499
                alts |= {f"{int(groups[0])}.{int(groups[1]):02d}", f"{int(groups[0])}{int(groups[1]):02d}"}
            out.append(alts); continue
        i += 1
    return out


def heard_numbers(text):
    t = text.replace(",", "")
    nums = set()
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*([kmb](?:illion)?|thousand|million|billion|trillion)?\b", t.lower()):
        v = float(m.group(1)); nums.add(_fmt(v))
        sc = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9, "trillion": 1e12}.get(m.group(2) or "", 0)
        if sc: nums.add(_fmt(v * sc))
    for alts in spec_numbers(re.sub(r"\d+(?:\.\d+)?", " ", t)):  # ASR sometimes writes 'seven' as a word
        nums |= alts
    return nums


def load_spec(path):
    """2026-11-29: Rocco/Buck rc_render specs keep the dialogue in "lines": [[speaker, text], ...] instead of "scenes"."""
    sp = json.load(open(path))
    if "scenes" not in sp and sp.get("lines"):
        sp["scenes"] = [{"say": l[1]} for l in sp["lines"]]
    return sp


def spoken(spec):
    out = []
    for s in spec["scenes"]:
        b = s.get("buck"); line = re.sub(r"\[[^\]]*\]", " ", s.get("say", s.get("text", "")))  # eleven_v3 emotion tags are not spoken
        m = (s.get("mascot") or {}).get("say")
        parts = ([line, b] if s.get("buck_after") else [b, line])
        out += [p for p in parts if p]
    return " ".join(out)


def transcribe(video, model):
    import sherpa_onnx, soundfile as sf, numpy as np
    wav = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-ac", "1", "-ar", "16000", wav], check=True)
    a, sr = sf.read(wav, dtype="float32"); os.remove(wav)
    p = lambda n: os.path.join(model, [f for f in os.listdir(model) if f.endswith(n)][0])
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=p("encoder.int8.onnx"), decoder=p("decoder.int8.onnx"),
                                                     tokens=p("tokens.txt"), language="en", task="transcribe", num_threads=2)
    # split into <= 12 s pieces at the quietest 50 ms near each boundary (Whisper window is 30 s).
    # 2026-12-08: was 24 s — Whisper ended a piece early after a long dramatic pause ("I just get... smaller.") and dropped 12 s of speech (SK-8)
    cuts, pos, n = [0], 0, len(a)
    while n - pos > 12 * sr:
        lo, hi = pos + 8 * sr, pos + 12 * sr; win = sr // 20
        e = [float(np.abs(a[i:i + win]).mean()) for i in range(lo, hi, win)]
        pos = lo + int(np.argmin(e)) * win + win // 2; cuts.append(pos)
    cuts.append(n); txt = []
    for i in range(len(cuts) - 1):
        st = rec.create_stream(); st.accept_waveform(sr, a[cuts[i]:cuts[i + 1]]); rec.decode_stream(st); txt.append(st.result.text.strip())
    return " ".join(txt)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("spec")
    ap.add_argument("--model", default="/tmp/asr/sherpa-onnx-whisper-base.en"); ap.add_argument("--min", type=float, default=0.86)
    ap.add_argument("--rendered", default=None)  # 2026-11-22: with scene timings, a phrase missing from the long transcript is re-checked on its own scene
    a = ap.parse_args()
    try:
        heard = transcribe(a.video, a.model)
    except Exception as e:
        print(json.dumps({"rc": 2, "error": str(e)[:300]})); sys.exit(2)
    exp = norm(spoken(load_spec(a.spec))); got = norm(heard)
    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
    missing, extra = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("delete", "replace"): missing.append(" ".join(exp[i1:i2]))
        if tag in ("insert", "replace"): extra.append(" ".join(got[j1:j2]))
    rechecked, reheard = [], []  # reheard: raw text of re-listened scenes (numbers check uses it too)
    if a.rendered and os.path.exists(a.rendered) and any(len(m.split()) >= 2 for m in missing):
        # 2026-12-09 C: >=2 words (numbers are stripped, so "I said thirty!" became the 2-word miss "i said" and was never re-listened - SK-9)
        # Whisper drops short lines inside long audio (a gruff 2-s line between two narrators); listen to that scene alone
        tim = json.load(open(a.rendered)).get("timings") or []; scs = load_spec(a.spec)["scenes"]
        for m in [m for m in missing if len(m.split()) >= 2]:
            mw = m.split()
            for i, sc in enumerate(scs[:len(tim)]):
                sw = norm(spoken({"scenes": [sc]}))
                if sw and all(w in sw for w in mw):
                    seg = tempfile.mktemp(suffix=".mp4"); t0, d = tim[i]
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t0 - 0.15):.2f}", "-t", f"{d + 0.4:.2f}", "-i", a.video, "-vn", "-c:a", "aac", seg])
                    try: raw = transcribe(seg, a.model); reheard.append(raw); h = norm(raw)
                    finally: os.path.exists(seg) and os.remove(seg)
                    if difflib.SequenceMatcher(None, sw, h, autojunk=False).ratio() >= 0.8:
                        rechecked.append(m); missing.remove(m)
                    break
            else:
                # 2026-12-08: the phrase spans several short scenes ("Pizza. Today." + "Grandma sent another one.") — listen to that span alone
                hit = [i for i, sc in enumerate(scs[:len(tim)]) if (lambda sw: sw and sum(w in mw for w in sw) >= max(1, len(sw) // 2))(norm(spoken({"scenes": [sc]})))]
                if hit and m in missing:
                    i0, i1 = min(hit), max(hit); t0 = tim[i0][0]; t1 = tim[i1][0] + tim[i1][1]
                    sw = norm(spoken({"scenes": scs[i0:i1 + 1]}))
                    seg = tempfile.mktemp(suffix=".mp4")
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t0 - 0.15):.2f}", "-t", f"{t1 - t0 + 0.4:.2f}", "-i", a.video, "-vn", "-c:a", "aac", seg])
                    try: raw = transcribe(seg, a.model); reheard.append(raw); h = norm(raw)
                    finally: os.path.exists(seg) and os.remove(seg)
                    if all(w in h for w in mw) or difflib.SequenceMatcher(None, sw, h, autojunk=False).ratio() >= 0.8:
                        rechecked.append(m); missing.remove(m)
    ratio = round(sm.ratio(), 3); bad = (ratio < a.min and not rechecked) or any(len(m.split()) >= 3 for m in missing)
    # 2026-12-09 C: numbers were ignored entirely; now every spoken number must appear in the transcript (any accepted spelling).
    # WARN only (not rc) until a week of renders shows no false alarms - then make it rc 1. Read "numbers_missing" by eye.
    hn = heard_numbers(" ".join([heard] + reheard)); num_missing = [sorted(alts)[0] for alts in spec_numbers(spoken(load_spec(a.spec))) if not (alts & hn)]
    if num_missing: print(f"WARN numbers not heard: {num_missing}", file=sys.stderr)
    print(json.dumps({"rc": int(bad), "match": ratio, "rechecked_ok": rechecked, "missing": missing, "numbers_missing": num_missing,
                      "unverified_2word": [m for m in missing if len(m.split()) == 2], "extra": extra, "heard": heard}, ensure_ascii=False, indent=1))
    sys.exit(int(bad))


if __name__ == "__main__":
    main()
