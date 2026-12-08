import json
# SK-8 skit #8 (SK-4/SK-7 winner format: two voices, eager "helper", absurd escalation, one sourced fact, dry tag).
# Facts: Bankrate gift card survey (YouGov, Aug 19-21 2024, 2,373 US adults; pub. Sep 23 2024): 43% have at least one unused
#        gift card/voucher/store credit; average unused value $244 per person (up from $187 in 2023).
#        Federal law (CARD Act 2009 / Regulation E, 12 CFR 1005.20): gift card funds can't expire for at least 5 years;
#        inactivity (dormancy) fees only after 12 months of no use, at most one per month, and must be disclosed.
G = "/tmp/fin/bg/sk8/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("Grandma gave me a $50 gift card!", "[excited] Grandma gave me a fifty-dollar gift card!", [(G+"greeting.mp4", 0), (G+"grandma.mp4", 1)],
    mascot={"mood": "happy", "pos": "corner"}, head="MY $50 GIFT CARD SAID 'SAVE ME'", sfx=["impact@0.0"])
add("Don't spend me yet! Save me for something special!", "[gushing] Don't spend me yet! Save me for something special!", [(G+"stocking.mp4", 1)], voice="guest", stat="SAVE ME!", sfx=["shimmer@0.3"])
add("Pizza?", "[hopeful] Pizza?", [(G+"pizza.mp4", 0)], mascot={"mood": "happy", "pos": "corner"})
add("Not special enough!", "[gasps] Not special enough!", [(G+"pizza.mp4", 4)], voice="guest", sfx=["boing@0.1"])
add("Shopping bags, then!", "[hopeful] Shopping bags, then!", [(G+"bags.mp4", 1)], mascot={"mood": "confused", "pos": "corner"})
add("Ew! Keep me in the drawer!", "[dramatic] Ew! Keep me in the drawer!", [(G+"envelope.mp4", 2)], voice="guest", stat="DRAWER: DAY 1")
add("One year later.", "[deadpan] One year later.", [(G+"calendar.mp4", 1), (G+"hourglass.mp4", 2)], mascot={"mood": "sideeye", "pos": "corner"}, stat="12 MONTHS")
add("Good news! Now I'm allowed a fee. Every month!", "[cheerfully] Good news! Now I'm allowed a fee. Every month!", [(G+"melt.mp4", 0), (G+"coins.mp4", 2)],
    voice="guest", stat="INACTIVITY FEE", sfx=["wahwah@0.8"])
add("You're shrinking?!", "[shocked] You're shrinking?!", [(G+"melt.mp4", 5)], mascot={"mood": "shocked", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("Relax! I can't expire for five years. I just get smaller.", "[soothing] Relax! I can't expire for five years. I just get... smaller.", [(G+"hourglass.mp4", 6), (G+"snow.mp4", 0)],
    voice="guest", stat="5 YEARS · FEDERAL LAW")
add("Real number: 43% of Americans have an unused gift card. Average: $244 each.",
    "[stunned] Real number: forty-three percent of Americans have an unused gift card. Average: two hundred forty-four dollars each.",
    [(G+"coins.mp4", 0), (G+"envelope.mp4", 5), (G+"stocking.mp4", 6), (G+"grandma.mp4", 6), (G+"bags.mp4", 5), (G+"snow.mp4", 6)],
    stat="$244 IN A DRAWER", show_source=True, mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("Pizza. Today.", "[firmly] Pizza. Today.", [(G+"pizza.mp4", 7)], mascot={"mood": "smug", "pos": "corner"}, sfx=["cash@0.3"])
add("Grandma sent another one.", "[pause] [deadpan] Grandma sent another one.", [(G+"greeting.mp4", 4)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "cool", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: Bankrate gift card survey (Sep 2024); CARD Act / Reg E",
        "sources": "Bankrate gift card survey, conducted by YouGov Aug 19-21, 2024 (2,373 U.S. adults), published Sep 23, 2024: 43% of Americans have at least one unused gift card, voucher or store credit; average unused value $244. Federal law (Credit CARD Act of 2009; CFPB Regulation E, 12 CFR 1005.20): gift card money can't expire for at least 5 years, and inactivity fees are allowed only after 12 months of no use, at most one per month, and only if disclosed. The dialogue is a comedy skit.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "FGY2WhTYpPnrIDTdsKH5", "label": "Gift card (Laura, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact price + twist title, hidden fee, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: clingy helper, absurd escalation, dry tag",
                       "SK-8 changes vs SK-6/SK-7: helper is a gift card that refuses to be spent (reverse of every earlier helper, which pushed spending); female guest voice (Laura) instead of Liam; cost grows by doing NOTHING; tag repeats the setup (new card) so the loop restarts"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk8.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
