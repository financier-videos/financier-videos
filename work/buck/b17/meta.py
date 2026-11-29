"""BK-17 description + qcspec (same conversion as work/buck/b10/meta.py)."""
import json, re
d = "work/buck/b17"; k = "bk17"
title = "Black Friday's $13 Billion Reaches the Moon 5 Times"
body = ("Would you spend it or ride it to the Moon?\n"
        "Adobe Analytics: Americans spent more than $13 billion online on Black Friday 2026 (Nov 27), up more than 11% from last year. "
        "In $1 bills laid end to end (6.14 inches each), that's about 1.26 million miles - around the Earth about 50 times, "
        "or from Earth to the Moon more than 5 times (there and back about 2.6 times).\n"
        "Math (lower bound $13B): 13B x 6.14 in = 79.82B in = 1,259,786 mi; Earth equator 24,901 mi (50.6x); "
        "average Earth-Moon distance 238,855 mi (5.27x; round trip 2.64x). The coffee machine is a joke.")
src = ("Adobe Analytics Black Friday 2026 results as reported by Retail Dive (Nov 2026); Adobe Digital Insights 2026 holiday forecast (Sept 28, 2026, $12.9B Black Friday forecast); "
       "Bureau of Engraving and Printing (note length 6.14 in); NASA (average Earth-Moon distance 238,855 mi).")
foot = ("\nFootage: Pixabay (padrinan, matlevesque, NickiAnimations, ChristianBodhi, bellergy, Vitsuyaa, BeezeeStock), Coverr (via Pixabay)."
        "\nNot financial advice. For education and entertainment.\nBuck is our original character.")
tags = "#blackfriday #moneyfacts #shorts"
open(f"{d}/{k}_desc.txt", "w").write(f"{body}\n\nSources: {src}{foot}\n\n{tags}\n")
sp = json.load(open(f"{d}/{k}.json")); sc = []
KM = {"counter": "stat", "scale": "chart", "kinetic": "sticker"}
for i, (_, t) in enumerate(sp["lines"]):
    main = next((x for x in sp["shots"] if x.get("line") == i and not x.get("_auto")), {"kind": "host"})
    vis = str(main.get("bg", "")).endswith(".mp4") and main["kind"] in ("host", "kinetic")
    kk = "broll" if vis else KM.get(main["kind"], "broll"); tx = re.sub(r"\[[^\]]*\]\s*", "", t).strip()
    sc.append({"text": tx, kk: f"{k}-{i}"} if kk != "broll" else {"text": tx, "shots": [{"broll": main.get("bg")}]})
sc.append({"text": ""})
bench = ["EpTFo_wkNwA physical scale 3.3M", "siIMLJRNM0c how long until broke 3.7M", "BK-16 own height scale ($275B -> space)"]
json.dump({"format": "short", "look": "fx", "scenes": sc, "benchmarks": bench, "title": title, "visual_hook": sp.get("visual_hook"),
           "source_titles": []}, open(f"{d}/{k}_qcspec.json", "w"), indent=1)
print("ok")
