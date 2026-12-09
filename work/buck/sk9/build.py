import json
# SK-9 skit #9 (SK-4/SK-7/SK-8 winner format: two voices, eager "helper", absurd escalation, one sourced fact, dry tag).
# Fact: PwC Holiday Outlook update (pub. Nov 19, 2026; survey Oct 16-28, 2026, 4,050 US consumers):
#       36% of consumers plan to use AI for holiday shopping (29% in June); only 7% plan to use it to make purchases (4% in June).
#       (pwc.com blocked in this sandbox; figures cross-checked in search coverage of the PwC release.)
G = "/tmp/fin/bg/sk9/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("I asked my AI to find Mom a gift. Under thirty bucks!", "[excited] I asked my AI to find Mom a gift. Under thirty bucks!",
    [(G+"tap.mp4", 0), (G+"fireplace.mp4", 1)], mascot={"mood": "happy", "pos": "corner"}, head="MY AI WENT HOLIDAY SHOPPING", sfx=["impact@0.0"])
add("Found one! A cozy scarf. $29.", "[cheerful] Found one! A cozy scarf. Twenty-nine dollars.", [(G+"snowglobe.mp4", 1)], voice="guest", stat="$29 SCARF", sfx=["shimmer@0.2"])
add("Perfect. Done!", "[relieved] Perfect. Done!", [(G+"snowglobe.mp4", 5)], mascot={"mood": "happy", "pos": "corner"})
add("Mom has a neck. Mom also has hands. Gloves!", "[thinking] Mom has a neck. Mom also has hands. Gloves!", [(G+"cocoa.mp4", 0)], voice="guest", stat="+ GLOVES", sfx=["boing@0.9"])
add("Wait. Stop.", "[nervous] Wait. Stop.", [(G+"robot.mp4", 1)], mascot={"mood": "confused", "pos": "corner"})
add("Hands need a hat. Hats need a coat. Coats need boots!", "[rapid] Hands need a hat. Hats need a coat. Coats need boots!",
    [(G+"skate.mp4", 0), (G+"bags.mp4", 1)], voice="guest", stat="CART: $412", sfx=["cash@1.2"])
add("I said thirty!", "[shouting] I said thirty!", [(G+"chip.mp4", 0)], mascot={"mood": "shocked", "pos": "corner", "act": "doubletake", "act_at": 0.0}, sfx=["whoosh@0.0"])
add("Relax! Free shipping over four hundred!", "[proudly] Relax! Free shipping over four hundred!", [(G+"taping.mp4", 0)], voice="guest", stat="FREE SHIPPING!")
add("You don't even have my card.", "[deadpan] You don't even have my card.", [(G+"phone.mp4", 1)], mascot={"mood": "sideeye", "pos": "corner"})
add("You saved it. Last year.", "[whispers] You saved it. Last year.", [(G+"porch.mp4", 0)], voice="guest", stat="CARD ON FILE", sfx=["wahwah@0.6"])
add("Real number: 36% of shoppers plan to use AI this holiday. Only 7% let it buy.",
    "[stunned] Real number: thirty-six percent of shoppers plan to use AI this holiday. Only seven percent let it buy.",
    [(G+"chip.mp4", 3), (G+"tap.mp4", 5), (G+"robot.mp4", 6), (G+"porch.mp4", 4), (G+"santa.mp4", 2)],
    stat="36% USE AI · 7% LET IT BUY", show_source=True, mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("Guess who's in the seven.", "[sighs] Guess who's in the seven.", [(G+"porch.mp4", 6)], mascot={"mood": "sideeye", "pos": "corner", "act": "sigh", "act_at": 0.3})
add("Great! Now Dad. Under thirty?", "[cheerful] Great! Now Dad. Under thirty?", [(G+"santa.mp4", 5)], voice="guest", sfx=["shimmer@0.1"])
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "vivid", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: PwC Holiday Outlook update (Nov 2026)",
        "sources": "PwC Holiday Outlook 2026 update, published Nov 19, 2026 (survey of 4,050 U.S. consumers, Oct 16-28, 2026): 36% of consumers plan to use AI for holiday shopping (up from 29% in June), but only 7% plan to use it to make purchases (up from 4%). The dialogue is a comedy skit; the cart total is a made-up example.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "Xb7hH8MSUJpSbSDYk0k2", "label": "AI assistant (Alice, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact price + twist title, hidden fee, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: clingy helper, absurd escalation, dry tag",
                       "SK-9 changes vs SK-7/SK-8: helper is an AI shopping assistant (new, trend: PwC Nov 2026 AI-shopping data); escalation is a 'logic chain' (neck->hands->hat->coat->boots) instead of fees; new guest voice (Alice); Buck's tag admits he IS the 7%; ending asks for Dad's gift so the loop restarts the setup"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk9.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
