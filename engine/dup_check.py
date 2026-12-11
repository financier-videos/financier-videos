#!/usr/bin/env python3
"""dup_check.py — yuklashdan oldin TAKROR tekshiruvi (BUYURTMA 20, 2026-12-12).
Shohjahon: "kanallardagi videolarni o'zing birma-bir ko'rib keyin joyla, bir xil video bo'lib qolmasin".

Ishlatish (repo ildizidan):
  python3 -I engine/dup_check.py --channel rocco|srm --topic <kalit> --title "<sarlavha>" \
      [--text <spec.json|ssenariy.txt>] [--mp4 <yangi.mp4>] [--queue docs/rocco_week_2026-12-12.md]
Tekshiradi:
  1. topic — docs/channel_catalog.md da shu kanalda bor bo'lsa FAIL.
  2. sarlavha — katalogdagi sarlavhalar bilan so'z o'xshashligi ≥0.50 FAIL, ≥0.35 WARN.
  3. matn — work/rocco/*/*.json (yoki docs/interiors_ep*.md) dagi eski ssenariylar bilan ≥0.45 FAIL, ≥0.30 WARN.
  4. kadr — yangi mp4 dan 12 kadr (dHash); kanalning eski mp4 lari bilan: bitta eski videoga ≥4 kadr juda yaqin (≤8 bit) FAIL, ≥2 WARN.
     Ko'rib chiqish uchun <mp4>_review.jpg (12 kadrli varaq) yoziladi — uni Read bilan KO'Z BILAN ko'rish SHART.
  5. navbat — --queue faylidagi "(topic: X)" kalitlari o'zaro takrorlansa yoki katalogda bo'lsa FAIL.
Chiqish: JSON + rc 0 PASS, 1 FAIL, 2 faqat WARN. FAIL — video chiqmaydi, mavzu/kadr almashtiriladi.
"""
import argparse, glob, json, os, re, subprocess, sys, tempfile

STOP = set("the a an and or of to in on for with your you my his her its is it this that was be by at from as are i me we he she they them their our but not no yes did does do what how why who than then just one only into out up so if new pov shorts scam scammer fake backfire penny rocco grandpa grandma guy wrong had".split())

def words(s):
    s = s.lower().replace("’", "'")
    out = []
    for w in re.findall(r"[a-z0-9$]+", s):
        if w in STOP or len(w) < 2:
            continue
        for suf in ("ing", "ed", "es", "s"):
            if len(w) > 4 and w.endswith(suf):
                w = w[: -len(suf)]
                break
        out.append(w)
    return out

def sim(a, b):
    A, B = set(words(a)), set(words(b))
    if not A or not B:
        return 0.0
    return len(A & B) / min(len(A), len(B)) if min(len(A), len(B)) >= 4 else len(A & B) / len(A | B)

def catalog(channel):
    rows = []
    for line in open("docs/channel_catalog.md", encoding="utf-8"):
        p = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(p) >= 4 and p[0] == channel:
            rows.append({"topic": p[1], "title": p[2], "state": p[3]})
    return rows

def old_texts(channel):
    out = []
    if channel == "rocco":
        for f in glob.glob("work/rocco/*/*.json"):
            if f.endswith(("_rendered.json", "_qc.json", "vidiq_drafts.json")):
                continue
            try:
                d = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            lines = d.get("lines") if isinstance(d, dict) else None
            if lines:
                t = " ".join(re.sub(r"\[[^\]]*\]", " ", l[-1] if isinstance(l, list) else str(l)) for l in lines)
                out.append((f, t))
    else:
        for f in glob.glob("docs/interiors_ep*.md"):
            out.append((f, srm_core(open(f, encoding="utf-8").read())))
    return out

def srm_core(s):
    # interyer spetsida faqat sarlavha, tavsif va VO qatorlari solishtiriladi (arifmetika jadvali hamma epizodda bir xil shaklda)
    keep = [l for l in s.splitlines() if l.startswith("# ") or re.search(r"Sarlavha|Tavsif|VO", l)]
    return " ".join(keep)

def read_text(path):
    s = open(path, encoding="utf-8").read()
    if re.search(r"interiors_ep\d+\.md$", path):
        return srm_core(s)
    if path.endswith(".json"):
        try:
            d = json.loads(s)
            if isinstance(d, dict) and d.get("lines"):
                return " ".join(re.sub(r"\[[^\]]*\]", " ", l[-1]) for l in d["lines"])
        except Exception:
            pass
    return s

def frames(mp4, n=12, size=(9, 8)):
    from PIL import Image
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]).decode().strip() or 0)
    tmp = tempfile.mkdtemp()
    imgs = []
    for i in range(n):
        t = dur * (i + 0.5) / n
        o = os.path.join(tmp, f"f{i:02d}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=270:-2", o])
        if os.path.exists(o):
            imgs.append(Image.open(o).convert("RGB"))
    hashes = []
    for im in imgs:
        g = im.convert("L").resize(size)
        px = list(g.get_flattened_data()) if hasattr(g, 'get_flattened_data') else list(g.getdata())
        w = size[0]
        bits = 0
        for r in range(size[1]):
            for c in range(w - 1):
                bits = (bits << 1) | (px[r * w + c] > px[r * w + c + 1])
        hashes.append(bits)
    return imgs, hashes, dur

def sheet(imgs, out):
    from PIL import Image
    if not imgs:
        return
    w, h = imgs[0].size
    cols = 6
    rows = (len(imgs) + cols - 1) // cols
    S = Image.new("RGB", (w * cols, h * rows), "white")
    for i, im in enumerate(imgs):
        S.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    S.save(out, quality=85)

def old_mp4s(channel, exclude):
    if channel == "rocco":
        pats = ["rocco_*.mp4", "work/rocco/*/*.mp4"]
    else:
        pats = ["interiors/*.mp4"]
    fs = sorted({os.path.realpath(f) for p in pats for f in glob.glob(p)})
    ex = os.path.realpath(exclude) if exclude else None
    # bir xil videoning _vo versiyasi o'zi bilan solishtirilmaydi
    stem = re.sub(r"(_vo|_v\d+|_gpu)?\.mp4$", "", os.path.basename(exclude)) if exclude else None
    return [f for f in fs if f != ex and not (stem and os.path.basename(f).startswith(stem))]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", required=True, choices=["rocco", "srm"])
    ap.add_argument("--topic")
    ap.add_argument("--title")
    ap.add_argument("--text")
    ap.add_argument("--mp4")
    ap.add_argument("--queue")
    ap.add_argument("--caps", help="interyer: engine/interiors/post_epNN.py (ekran yozuvlari va vaqt to'ri)")
    a = ap.parse_args()
    res = {"fail": [], "warn": [], "info": []}
    cat = catalog(a.channel)
    # almashtirilgan (hech qachon public bo'lmagan) qatorlar bilan solishtirilmaydi
    cat = [r for r in cat if not r["state"].lower().startswith("almashtirildi")]
    if a.title:  # o'zi (hali public bo'lmagan, katalogga oldindan yozilgan qatori) bilan solishtirilmaydi
        cat = [r for r in cat if not (r["title"].lower() == a.title.lower() and not r["state"].startswith("public"))]
    if a.topic:
        hit = [r["title"] for r in cat if r["topic"] == a.topic]
        if hit:
            res["fail"].append(f"topic '{a.topic}' kanalda bor: {hit}")
    if a.title:
        best = max(((sim(a.title, r["title"]), r["title"]) for r in cat), default=(0, ""))
        res["info"].append(f"sarlavha eng yaqini {best[0]:.2f}: {best[1]}")
        if best[0] >= 0.50:
            res["fail"].append(f"sarlavha juda o'xshash ({best[0]:.2f}): {best[1]}")
        elif best[0] >= 0.35:
            res["warn"].append(f"sarlavha o'xshash ({best[0]:.2f}): {best[1]}")
    if a.text:
        new = read_text(a.text)
        best = max(((sim(new, t), f) for f, t in old_texts(a.channel) if os.path.realpath(f) != os.path.realpath(a.text)), default=(0, ""))
        res["info"].append(f"matn eng yaqini {best[0]:.2f}: {best[1]}")
        hi, lo = (0.60, 0.40) if a.channel == "srm" else (0.45, 0.30)  # interyer seriyasida shablon so'zlari umumiy
        if best[0] >= hi:
            res["fail"].append(f"ssenariy matni juda o'xshash ({best[0]:.2f}): {best[1]}")
        elif best[0] >= lo:
            res["warn"].append(f"ssenariy matni o'xshash ({best[0]:.2f}): {best[1]}")
    if a.mp4:
        imgs, hs, dur = frames(a.mp4)
        out = re.sub(r"\.mp4$", "", a.mp4) + "_review.jpg"
        sheet(imgs, out)
        res["info"].append(f"KO'RIB CHIQ: {out} ({len(imgs)} kadr, {dur:.1f} s) — Read bilan oching")
        worst = (0, "")
        for f in old_mp4s(a.channel, a.mp4):
            try:
                _, oh, _ = frames(f, n=12)
            except Exception:
                continue
            close = sum(1 for h in hs if any(bin(h ^ o).count("1") <= 8 for o in oh))
            if close > worst[0]:
                worst = (close, f)
        res["info"].append(f"kadr eng yaqini {worst[0]}/12: {os.path.relpath(worst[1]) if worst[1] else '-'}")
        if worst[0] >= 4:
            res["fail"].append(f"kadrlar eski videoga juda yaqin ({worst[0]}/12): {os.path.relpath(worst[1])}")
        elif worst[0] >= 2:
            res["warn"].append(f"{worst[0]}/12 kadr eski videoga yaqin: {os.path.relpath(worst[1])}")
    if a.caps:
        def caps(f):
            return re.findall(r"\((\d+),(\d+),'([^']+)'", open(f, encoding="utf-8").read())
        new = caps(a.caps)
        newtxt = {c[2].upper() for c in new if not re.search(r"\d+%", c[2])}
        grid = [(c[0], c[1]) for c in new]
        for f in sorted(glob.glob("engine/interiors/post_ep*.py")):
            if os.path.realpath(f) == os.path.realpath(a.caps):
                continue
            old = caps(f)
            same = sorted(newtxt & {c[2].upper() for c in old})
            if len(same) >= 3:
                res["fail"].append(f"{len(same)} ta ekran yozuvi {os.path.basename(f)} bilan bir xil: {same}")
            elif same:
                res["warn"].append(f"ekran yozuvi takror ({os.path.basename(f)}): {same}")
            if grid and grid == [(c[0], c[1]) for c in old]:
                res["fail"].append(f"sahna vaqt to'ri {os.path.basename(f)} bilan AYNAN bir xil (montaj ritmi klon)")
    if a.queue:
        qs = re.findall(r"\(topic: *([a-z0-9_]+)\)", open(a.queue, encoding="utf-8").read())
        seen = set()
        for t in qs:
            if t in seen:
                res["fail"].append(f"navbatda topic ikki marta: {t}")
            seen.add(t)
            if any(r["topic"] == t for r in cat):
                res["fail"].append(f"navbatdagi topic kanalda bor: {t}")
        res["info"].append(f"navbat: {len(qs)} topic tekshirildi")
    res["verdict"] = "FAIL" if res["fail"] else ("WARN" if res["warn"] else "PASS")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(1 if res["fail"] else (2 if res["warn"] else 0))

if __name__ == "__main__":
    main()
