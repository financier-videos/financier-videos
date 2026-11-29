import json
# BK-17: Adobe Analytics actual Black Friday 2026 (Nov 27): more than $13B online, up 11%+ -> $1 bills end to end.
G = "/tmp/fin/bg/b17/"
bk = lambda m: {"x": 0.82, "y": 0.99, "h": 560, "mood": m}
host = lambda line, frm, mood, bg, st=1.0, prop=None: dict({"kind": "host", "line": line, "from": frm, "buck": {"mood": mood, "h": 1300, "y": 1.04}, "bg": G + bg, "bg_start": st, "dim": 20}, **({"prop": prop} if prop else {}))
lines = [
    ["B", "[excited] [fast] More than thirteen billion dollars. Online. In one day."],
    ["B", "[fast] Black Friday, according to Adobe. Up eleven percent from last year."],
    ["B", "[deadpan] Now turn it into one-dollar bills. Six inches each. Lay them end to end."],
    ["B", "[building suspense] Out of the mall. Out of the country. Around the whole planet."],
    ["B", "[shocked] Around the Earth fifty times!"],
    ["B", "[excited] Or skip the Earth. Aim it at the Moon. You get there five times."],
    ["B", "[whisper] That's to the Moon and back. More than two and a half times."],
    ["B", "[deadpan] Meanwhile, I bought one coffee machine. On sale. Very proud."],
    ["B", "[sly] And every bit of it was one little tap at a time, adding up to..."]]
Y = [255, 205, 60]; GR = [80, 200, 120]; R = [235, 64, 52]; WH = [240, 240, 240]
shots = [
    # 0: hook - bright $1 bills, number already on screen at 0.0 s, Buck reacts
    {"kind": "kinetic", "line": 0, "from": 0, "y": 0.2, "words": [{"t": "$13,000,000,000+", "size": 120, "c": Y, "at": 0.0}], "bg": G + "b17_bills.mp4", "bg_start": 0.5, "dim": 35},
    {"kind": "kinetic", "line": 0, "from": 0.4, "y": 0.2, "words": [{"t": "IN ONE DAY", "size": 140, "c": GR, "at": 0.0}], "bg": G + "b17_cartphone.mp4", "bg_start": 1.0, "dim": 25, "buck": bk("shocked")},
    # 1: what it is
    {"kind": "kinetic", "line": 1, "from": 0, "y": 0.22, "words": [{"t": "BLACK FRIDAY 2026", "size": 110}, {"t": "+11%", "size": 170, "c": GR}], "bg": G + "b17_laptop.mp4", "bg_start": 1.0, "dim": 30},
    host(1, 0.6, "point", "b17_laptop.mp4", 6.0),
    # 2: the bill
    {"kind": "kinetic", "line": 2, "from": 0, "y": 0.22, "words": [{"t": "$1 BILL", "size": 130, "c": Y}, {"t": "6.14 INCHES", "size": 110}], "bg": G + "b17_bills.mp4", "bg_start": 5.0, "dim": 40, "buck": bk("sideeye")},
    {"kind": "kinetic", "line": 2, "from": 0.6, "y": 0.2, "words": [{"t": "END TO END", "size": 130, "c": WH}], "bg": G + "b17_road.mp4", "bg_start": 1.0, "dim": 20},
    # 3: leave the mall -> highway -> planet
    {"kind": "kinetic", "line": 3, "from": 0, "y": 0.2, "words": [{"t": "1,259,786 MILES", "size": 115, "c": Y}], "bg": G + "b17_highway.mp4", "bg_start": 1.0, "dim": 25},
    host(3, 0.55, "proud", "b17_road.mp4", 5.0),
    # 4: Earth x50
    {"kind": "kinetic", "line": 4, "from": 0, "y": 0.2, "words": [{"t": "50 x", "size": 200, "c": Y}, {"t": "AROUND EARTH", "size": 110}], "bg": G + "b17_earth.mp4", "bg_start": 1.0, "dim": 20, "buck": bk("shocked")},
    # 5: Moon x5
    {"kind": "kinetic", "line": 5, "from": 0, "y": 0.2, "words": [{"t": "OR...", "size": 120}], "bg": G + "b17_earthnight.mp4", "bg_start": 2.0, "dim": 20},
    {"kind": "kinetic", "line": 5, "from": 0.4, "y": 0.2, "words": [{"t": "5 x", "size": 200, "c": Y}, {"t": "TO THE MOON", "size": 120}], "bg": G + "b17_moon.mp4", "bg_start": 1.0, "dim": 20, "buck": bk("laugh")},
    # 6: and back
    {"kind": "kinetic", "line": 6, "from": 0, "y": 0.2, "words": [{"t": "THERE & BACK", "size": 120}, {"t": "2.6 x", "size": 180, "c": GR}], "bg": G + "b17_moon.mp4", "bg_start": 6.0, "dim": 25},
    host(6, 0.55, "shocked", "b17_earthnight.mp4", 6.0),
    # 7: toaster joke
    {"kind": "kinetic", "line": 7, "from": 0, "y": 0.2, "words": [{"t": "MEANWHILE ME:", "size": 110}, {"t": "1 COFFEE MACHINE", "size": 110, "c": Y}], "bg": G + "b17_coffee.mp4", "bg_start": 0.5, "dim": 15},
    host(7, 0.55, "smug", "b17_coffee.mp4", 3.0, "VERY PROUD"),
    # 8: loop back to the hook
    {"kind": "kinetic", "line": 8, "from": 0, "y": 0.22, "words": [{"t": "ONE TAP", "size": 150, "c": GR}, {"t": "AT A TIME", "size": 110}], "bg": G + "b17_cartphone.mp4", "bg_start": 4.0, "dim": 20, "buck": bk("sly")},
    {"kind": "kinetic", "line": 8, "from": 0.72, "y": 0.2, "words": [{"t": "$13,000,000,000+", "size": 120, "c": Y, "at": 0.0}], "bg": G + "b17_bills.mp4", "bg_start": 0.5, "dim": 35}]
spec = {"topline": [{"t": "BLACK FRIDAY 2026 · ONLINE · USA", "at": 0}], "id": "BK-17", "title": "Black Friday's $13 Billion Reaches the Moon 5 Times",
        "brand": ["FINANCIER", Y], "tail": 0.6, "speed": 1.2, "amb": "room", "grade": "cool",
        "lines": lines, "pool": ["b17_highway", "b17_earth", "b17_bills", "b17_road", "b17_moon", "b17_laptop"], "hot": ["BILLION", "EARTH", "MOON", "COFFEE", "TAP"], "cap_y": 0.93,
        "sfx": [{"line": 0, "frac": 0.0, "name": "impact", "gain": 0.32}, {"line": 2, "frac": 0.6, "name": "whip", "gain": 0.25},
                {"line": 3, "frac": 0.0, "name": "riser", "gain": 0.25}, {"line": 4, "frac": 0.0, "name": "subboom", "gain": 0.35},
                {"line": 5, "frac": 0.4, "name": "whip", "gain": 0.3}, {"line": 7, "frac": 0.2, "name": "boing", "gain": 0.28}],
        "visual_hook": {"type": "B", "frame1": "bright close-up of real US dollar bills, the number $13,000,000,000+ already on screen at the top third", "event_at": 0.8,
                        "question": "how far does $13 billion go?"},
        "source_titles": [],
        "sources": "Adobe Analytics via Retail Dive (Nov 2026): Black Friday 2026 U.S. online spend topped $13B, up 11%+ YoY. BEP: note length 6.14 in. Our math (lower bound $13B): 13B x 6.14 in = 79.82B in = 1,259,786 mi; Earth equator 24,901 mi -> 50.6 laps; Moon avg 238,855 mi -> 5.27x, round trip 2.64x.",
        "shots": shots}
json.dump(spec, open("bk17.json", "w"), indent=1)
