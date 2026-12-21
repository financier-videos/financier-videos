#!/usr/bin/env python3
"""Free dialogue voice for Rocco (no ElevenLabs): Kokoro (local onnx) per line, cartoon pitch per character.
Returns the same structure rc_render.dialogue() reads from ElevenLabs text-to-dialogue/with-timestamps:
{"audio_base64", "alignment": {characters, character_start_times_seconds, character_end_times_seconds}, "voice_segments": [...]}
Model files: engine/setup_env.sh downloads them to /tmp/kokoro (env FIN_KOKORO_DIR overrides).
Emotion tags like [sly] cannot be acted by Kokoro: they are kept in the text (skipped for captions) and a few map to speed:
[fast]/[urgent]/[excited]/[panicked] = faster, [deadpan]/[calm]/[sweet] = a little slower.
"""
import os, re, json, base64, subprocess, tempfile, hashlib
import numpy as np, soundfile as sf

KDIR = os.environ.get("FIN_KOKORO_DIR", "/tmp/kokoro")
# speaker -> (kokoro voice or blend, semitones up, base speed)
CAST = {"R": ("am_michael", 5.0, 1.0), "P": ("af_bella", 5.0, 1.05), "S": ("am_puck", 6.0, 1.04),
        "B": ("am_puck", 1.0, 1.0), "J": ("af_heart", 0.0, 1.0)}
FAST = {"fast": 1.07, "urgent": 1.06, "excited": 1.05, "panicked": 1.06, "panic": 1.06, "frustrated": 1.06, "rising": 1.05}
SLOW = {"deadpan": 0.95, "calm": 0.95, "sweet": 0.95, "innocent": 0.96, "groans": 0.93}
SR = 24000
_K = None


def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        m = os.path.join(KDIR, "kokoro-v1.0.onnx")
        if not os.path.exists(m): m = os.path.join(KDIR, "kokoro-v1.0.int8.onnx")
        _K = Kokoro(m, os.path.join(KDIR, "voices-v1.0.bin"))
    return _K


def clean(t):
    t = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", t)).strip()
    return re.sub(r"^(\.\.\.|…)\s*", "", t)  # a leading "..." makes Kokoro mumble


def tags(t):
    return [x.lower().strip() for x in re.findall(r"\[([^\]]*)\]", t)]


def synth(text, voice, speed):
    s, sr = kokoro().create(text.replace('"', ""), voice=voice, speed=float(speed), lang="en-us")
    assert sr == SR
    return np.asarray(s, np.float32)


def trim(y, thr=0.01):
    idx = np.where(np.abs(y) > thr * max(1e-6, np.abs(y).max()))[0]
    return (y[idx[0]:idx[-1] + 1], idx[0], idx[-1] + 1) if len(idx) else (y, 0, len(y))


def pitch(y, semis):
    if not semis: return y
    f = 2 ** (semis / 12.0)
    d = tempfile.mkdtemp(); a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav"); sf.write(a, y, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a, "-af", f"asetrate={int(SR * f)},aresample={SR},atempo={1 / f:.5f}", b], check=True)
    z, _ = sf.read(b, dtype="float32"); return z


def rise(y, tail=0.42, semis=6.0):
    """Questions: Kokoro often ends them flat (prosody_check FLAT_Q). Praat PSOLA: bend the pitch up over the last ~0.42 s
    of voiced speech (0 -> +semis st), timing unchanged."""
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(y.astype(np.float64), SR)
    pit = snd.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f = pit.selected_array["frequency"]; t = pit.xs(); v = f > 0
    if v.sum() < 8: return y
    last = float(t[v].max()); t0 = max(float(t[v].min()), last - tail)
    man = call(snd, "To Manipulation", 0.01, 75, 600)
    tier = call(man, "Extract pitch tier")
    call(tier, "Remove points between", t0, snd.duration)
    for tt, ff in zip(t[v], f[v]):
        if tt >= t0:
            k = (tt - t0) / max(1e-3, last - t0)
            call(tier, "Add point", float(tt), float(ff * 2 ** (semis * min(1.0, k * 2.0) / 12)))
    call([tier, man], "Replace pitch tier")
    out = call(man, "Get resynthesis (overlap-add)")
    z = out.values[0].astype(np.float32)
    return z[:len(y)] if len(z) >= len(y) else np.concatenate([z, np.zeros(len(y) - len(z), np.float32)])


def line_audio(spk, text):
    voice, semis, sp = CAST.get(spk, CAST["R"])
    for t in tags(text):
        for w in t.split():
            sp *= FAST.get(w, 1.0) * SLOW.get(w, 1.0)
    body = clean(text)
    # sentences synthesized one by one so word times can be placed inside each; commas stay inside a sentence
    sents = [s for s in re.findall(r"[^.!?…]+[.!?…]*\"?", body) if s.strip(' ."')] or [body]
    pieces, words = [], []  # words: (word, t0, t1) relative to line start
    t = 0.0
    for si, s in enumerate(sents):
        s = s.strip()
        y = pitch(synth(s, voice, sp), semis); y, _, _ = trim(y)
        if s.rstrip('"').endswith("?"): y = rise(y)
        dur = len(y) / SR
        ws = s.split()
        wt = np.array([max(1, len(re.sub(r"[^A-Za-z0-9']", "", w))) + 1.5 for w in ws], float)  # letters + a little per word
        edges = np.concatenate([[0], np.cumsum(wt) / wt.sum()]) * dur
        for k, w in enumerate(ws): words.append((w, t + edges[k], t + edges[k + 1]))
        pieces.append(y); t += dur
        if si < len(sents) - 1:
            g = 0.28 if s.endswith(("…", "...")) else 0.16
            pieces.append(np.zeros(int(g * SR), np.float32)); t += g
    return np.concatenate(pieces), words


def dialogue(lines, cache):
    key = hashlib.sha1(json.dumps({"lines": lines, "cast": CAST, "v": 5}, sort_keys=True).encode()).hexdigest()[:14]
    f = os.path.join(cache, f"kdlg_{key}.json"); mp3 = f[:-5] + ".mp3"
    if os.path.exists(f) and os.path.exists(mp3): return json.load(open(f)), mp3
    chars, st, en, segs, audio = [], [], [], [], []
    t = 0.0
    for i, (spk, text) in enumerate(lines):
        y, words = line_audio(spk, text)
        a = len(chars)
        tg = "".join(f"[{x}] " for x in tags(text))  # tags kept as zero-length text so words_from() skips them like ElevenLabs
        for c in tg: chars.append(c); st.append(t); en.append(t)
        for k, (w, w0, w1) in enumerate(words):
            n = len(w)
            for j, c in enumerate(w):
                chars.append(c); st.append(t + w0 + (w1 - w0) * j / n); en.append(t + w0 + (w1 - w0) * (j + 1) / n)
            if k < len(words) - 1: chars.append(" "); st.append(t + w1); en.append(t + w1)
        dur = len(y) / SR
        segs.append({"voice_id": CAST.get(spk, CAST["R"])[0], "start_time_seconds": t, "end_time_seconds": t + dur,
                     "character_start_index": a, "character_end_index": len(chars), "dialogue_input_index": i})
        chars.append(" "); st.append(t + dur); en.append(t + dur)
        audio.append(y); t += dur
        gap = 0.12
        audio.append(np.zeros(int(gap * SR), np.float32)); t += gap
    y = np.concatenate(audio); y = 0.89 * y / max(1e-6, np.abs(y).max())
    wav = f[:-5] + ".wav"; sf.write(wav, y, SR)
    # Kokoro is quieter and more dynamic than ElevenLabs dialogue -> even it out so the finished video lands near -14 LUFS
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-13:TP=-1.5:LRA=7",
                    "-b:a", "128k", "-ar", "44100", mp3], check=True)
    d = {"audio_base64": base64.b64encode(open(mp3, "rb").read()).decode(),
         "alignment": {"characters": chars, "character_start_times_seconds": st, "character_end_times_seconds": en},
         "voice_segments": segs, "engine": "kokoro-free", "cast": CAST}
    json.dump(d, open(f, "w")); return d, mp3


if __name__ == "__main__":
    import sys
    spec = json.load(open(sys.argv[1])); d, mp3 = dialogue([tuple(x) for x in spec["lines"]], sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp())
    print(mp3, round(d["voice_segments"][-1]["end_time_seconds"], 2))
