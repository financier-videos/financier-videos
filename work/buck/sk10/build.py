import json
# SK-10 skit #10 (SK-4/SK-7/SK-9 winner format: two voices, absurd reveal, one sourced fact, dry tag, loop).
# Fact: Mastercard SpendingPulse 2026 US holiday forecast (Mastercard Economics Institute, Sept 23, 2026):
#       holiday retail sales ex autos & gas, Nov 1 - Dec 24, 2026: +5.5% YoY; 2.8 points of the 5.5% reflect inflation;
#       online +11%, in-store +3.6%. (mastercard.com blocked in this sandbox; figures from search coverage of the release.)
#       Our math: 2.8 / 5.5 = 51% -> "about half". Item price bumps in the dialogue are made-up examples.
G = "/tmp/fin/bg/sk10/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("This Christmas I'm spending 5.5% more. Biggest haul ever!", "[excited] This Christmas I'm spending five point five percent more. Biggest haul ever!",
    [(G+"giftglitter.mp4", 0), (G+"xmasmood.mp4", 1)], mascot={"mood": "happy", "pos": "corner"}, head="I SPENT 5.5% MORE. SAME STUFF.", sfx=["impact@0.0"])
add("Let's see the haul.", "[dry, old man] Let's see the haul.", [(G+"calcroll.mp4", 1)], voice="guest", stat="THE RECEIPT", sfx=["whoosh@0.1"])
add("Toaster! Socks! Candle!", "[proudly] Toaster! Socks! Candle!", [(G+"toaster.mp4", 1), (G+"stockings.mp4", 2)], mascot={"mood": "happy", "pos": "corner"}, sfx=["shimmer@0.2"])
add("Same toaster as last year. Same socks. Same candle.", "[deadpan] Same toaster as last year. Same socks. Same candle.",
    [(G+"candle2.mp4", 1), (G+"stockings.mp4", 5)], voice="guest", stat="SAME · SAME · SAME", sfx=["boing@1.6"])
add("Wait. So where did the extra go?", "[confused] Wait. So where did the extra go.", [(G+"cash.mp4", 3)], mascot={"mood": "confused", "pos": "corner"})
add("Toaster, plus four bucks. Socks, plus a dollar. Paper, plus ninety cents.", "[matter-of-fact] Toaster, plus four bucks. Socks, plus a dollar. Paper, plus ninety cents.",
    [(G+"aisle.mp4", 1), (G+"giftglitter.mp4", 1)], voice="guest", stat="+$4 · +$1 · +$0.90", sfx=["cash@0.5"])
add("I paid extra for PAPER!", "[shouting] I paid extra for paper!", [(G+"giftglitter.mp4", 4)], mascot={"mood": "shocked", "pos": "corner", "act": "doubletake", "act_at": 0.0}, sfx=["whoosh@0.0"])
add("You paid extra for everything. Merry Christmas.", "[dryly] You paid extra for everything. Merry Christmas.", [(G+"tree.mp4", 1)], voice="guest", sfx=["wahwah@1.4"])
add("Real forecast: holiday sales up 5.5%. About half of that is just higher prices.",
    "[stunned] Real forecast: holiday sales up five point five percent. About half of that is just higher prices.",
    [(G+"arcade.mp4", 3), (G+"cart.mp4", 5), (G+"aisle.mp4", 6), (G+"mall2.mp4", 2), (G+"cash.mp4", 3)],
    stat="+5.5% SALES · 2.8 PTS = PRICES", show_source=True, mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("So half my big Christmas is last year's. With a markup.", "[sighs] So half my big Christmas is last year's. With a markup.",
    [(G+"market.mp4", 2)], mascot={"mood": "sideeye", "pos": "corner", "act": "sigh", "act_at": 0.3})
add("Keep me for returns. I'm the only thing that got longer.", "[smug] Keep me for returns. I'm the only thing that got longer.", [(G+"calcroll.mp4", 5)], voice="guest", stat="RECEIPT: +11 INCHES", sfx=["boing@0.8"])
add("Fine. Next year I'm going even bigger.", "[determined] Fine. Next year I'm going even bigger.", [(G+"xmasmood.mp4", 4)], mascot={"mood": "smug", "pos": "corner"}, sfx=["shimmer@0.1"])
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "warm", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: Mastercard SpendingPulse holiday forecast (2026)",
        "sources": "Mastercard Economics Institute, SpendingPulse 2026 U.S. holiday forecast (Sept 23, 2026): holiday retail sales excluding autos and gas, Nov 1 - Dec 24, 2026, forecast +5.5% year over year; 2.8 percentage points of that growth reflect inflation; online +11%, in-store +3.6%. Our math: 2.8 / 5.5 = about half. The dialogue is a comedy skit; item price increases and receipt length are made-up examples.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "pqHfZKP75CvOlQylNhV4", "label": "Receipt (Bill, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.05}}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact price + twist title, hidden fee, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: clingy helper, absurd escalation, dry tag",
                       "SK-10 changes vs SK-8/SK-9: the guest is Buck's own RECEIPT (new: old, dry voice Bill, never used), escalation is a 'same item, new price' audit instead of a cart pile-up; warm grade (SK-9 vivid); fact is about inflation share of spending, not a survey %; the receipt's tag 'the only thing that got longer' is a visual gag; ending 'next year even bigger' restarts the opening brag"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk10.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
