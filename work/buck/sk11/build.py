import json
# SK-11 (BUYURTMA 12: <=22 s, <=50 words, payoff in frame 1, loop). Two voices: Buck + his WALLET (Charlie, new guest voice).
# Fact: NRF holiday forecast (Oct 15, 2026): Nov-Dec 2026 retail sales (ex auto dealers, gas stations, restaurants) +4.2% to $1.013 trillion.
# Our math: $1.013T / 61 days = $16.6B/day = $192,190/second; $50 / $192,190 = 0.00026 s = about a quarter of a millisecond.
G = "/tmp/fin/bg/sk11/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.3, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("$192,000. Gone. Every second.", "[panicked] One hundred ninety-two thousand dollars. Gone. Every second.",
    [(G+"moneyrain.mp4", 2.5), (G+"counter.mp4", 3)], mascot={"mood": "shocked", "pos": "corner"}, head="$192,000 EVERY SECOND", sfx=["impact@0.0"])
add("Relax. That's all of America shopping.", "[bored] Relax. That's all of America shopping.",
    [(G+"lucerne.mp4", 7.5)], voice="guest", sfx=["whoosh@0.1"])
add("Oh. Phew.", "[relieved] Oh. Phew.", [(G+"counter.mp4", 7)], mascot={"mood": "happy", "pos": "corner", "act": "sigh", "act_at": 0.0})
add("Forecast: over a trillion dollars. In 61 days.", "[fast, dry] Forecast: over a trillion dollars. In sixty-one days.",
    [(G+"stack.mp4", 1), (G+"press.mp4", 1)], voice="guest", stat="$1.013 TRILLION · 61 DAYS", show_source=True, sfx=["cash@0.4"])
add("I only spent fifty bucks.", "[smug] I only spent fifty bucks.", [(G+"counter.mp4", 9)], mascot={"mood": "smug", "pos": "corner"}, sfx=["shimmer@0.1"])
add("America spends that in a quarter of a millisecond.", "[deadpan] America spends that in a quarter of a millisecond.",
    [(G+"hummer.mp4", 3), (G+"watch.mp4", 2)], voice="guest", stat="$50 = 0.00026 SEC", sfx=["boing@1.2"])
add("And while I said that... another", "[shocked] And while I said that... another",
    [(G+"moneyrain.mp4", 6)], mascot={"mood": "shocked", "pos": "corner", "act": "doubletake", "act_at": 0.0}, sfx=["whoosh@0.0"])
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "teal", "captions": "words", "headline": "hook",
        "auto_shots": 1.5, "auto_pool": "scene", "structure": "comedy_skit", "loop": True,
        "visual_hook": {"type": "payoff_first", "frame1": "money bundles raining onto a white floor, Buck shocked in corner, '$192,000 EVERY SECOND' on top",
                        "event_at": 0.6, "question": "who is losing $192,000 a second?"},
        "source": "Source: NRF holiday forecast (Oct 2026)",
        "sources": "National Retail Federation holiday forecast (Oct 15, 2026): November-December 2026 retail sales (excluding auto dealers, gas stations and restaurants) forecast to grow 4.2% to $1.013 trillion. Our math: $1.013 trillion / 61 days / 86,400 seconds = about $192,000 per second; $50 / $192,000 = 0.00026 seconds. The dialogue is a comedy skit.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.12}, "tempo": 1.07, "max_pause": 0.3},
        "voices": {"guest": {"voice_id": "IKne3meq5aSn9XLyUdCD", "label": "Wallet (Charlie, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}, "tempo": 1.07, "max_pause": 0.3}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact number + twist, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: dry helper voice, absurd escalation, dry tag",
                       "SK-11 changes vs SK-9/SK-10: first <=22 s Financier (BUYURTMA 12), payoff number in frame 1 (was setup), guest = Buck's WALLET (new voice Charlie), teal grade (SK-10 warm), unfinished last line loops into the first ('...another' -> 'one hundred ninety-two thousand dollars')"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk11.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["text"].split()) for s in S), "words")
