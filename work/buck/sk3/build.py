import json
# SK-3 skit #3 (cancel_sub/SK-2 winner format). Fact: CFPB "Data Point: Checking account overdraft" (July 2014):
# median debit-card transaction that triggers an overdraft fee is $24; typical overdraft fee $34; most repaid within 3 days.
G = "/tmp/fin/bg/sk3/"; B = "/tmp/fin/bg/bank/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("My $5 coffee cost me $39.", "[outraged] My five-dollar coffee cost me thirty-nine dollars.", [(G+"latte.mp4", 0)],
    mascot={"mood": "shocked", "pos": "corner"}, head="MY $5 COFFEE COST $39", sfx=["impact@0.0"])
add("Hello! Your balance was $4.95.", "[polite] Hello! Your balance was four ninety-five.", [(G+"notif.mp4", 0)], voice="guest")
add("So... you declined it?", "[hopeful] So... you declined it?", [(G+"barista.mp4", 0)], mascot={"mood": "confused", "pos": "corner"})
add("Oh no! We approved it. Then charged you $34.", "[cheerful] Oh no! We approved it. Then charged you thirty-four.", [(B+"pay_terminal.mp4", 0), (G+"cup.mp4", 2)], voice="guest", stat="+$34", sfx=["cash@0.6"])
add("For five cents?!", "[outraged] For five cents?!", [(G+"shop.mp4", 1)], mascot={"mood": "angry", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("For your convenience!", "[warmly] For your convenience!", [(B+"phone_scroll.mp4", 0)], voice="guest", sfx=["boing@0.2"])
add("Can I return the coffee?", "[pleading] Can I return the coffee?", [(G+"cup.mp4", 4)], mascot={"mood": "sad", "pos": "corner"})
add("You drank it. Want another one?", "[sweetly] You drank it. Want another one?", [(G+"barista.mp4", 4)], voice="guest", sfx=["wahwah@0.8"])
add("A real CFPB study: the typical overdraft fee was $34, often on a purchase of $24 or less.",
    "[sighs] A real C F P B study: the typical overdraft fee was thirty-four dollars, often on a purchase of twenty-four or less.",
    [(B+"wallet_empty.mp4", 0), (B+"cash_count.mp4", 2)], stat="$34 FEE", show_source=True,
    mascot={"mood": "sad", "pos": "corner", "act": "sigh", "act_at": 0.0})
add("Enjoy your $39 coffee!", "[cheerful] Enjoy your thirty-nine dollar coffee!", [(G+"latte.mp4", 4)], voice="guest")
add("It wasn't even a large.", "[pause] [deadpan] It wasn't even a large.", [(G+"cup.mp4", 6)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "cool", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: CFPB, Data Point: Checking Account Overdraft (2014)",
        "sources": "CFPB 'Data Point: Checking account overdraft' (July 2014): median debit card transaction that leads to an overdraft fee is $24; typical overdraft fee $34; most repaid within 3 days. Skit dialogue is fictional.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "onwK4e9ZLuTAKqWW03F9", "label": "Bank (Daniel, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.05}}},
        "benchmarks": ["Ay5tJcVRfuo - own winner cancel_sub (421/24h while channel cold): two voices, clingy service, absurd escalation, dry tag",
                       "SK-2 _CX7XVfgIsQ - same format, gym"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk3.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
