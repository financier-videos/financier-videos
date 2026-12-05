import json
# SK-6 skit #6 (SK-4 winner format: two voices, eager "helper", absurd escalation, one sourced fact, dry tag).
# Fact: BTS (U.S. DOT), 2024 airline financial data (released May 2025): U.S. airlines collected $7.27B in baggage fees in 2024.
# Our math: $7.27B / 366 days = ~$19.9M per day. Fees in the skit ($49 fare, $40 bag each way) are fictional examples.
G = "/tmp/fin/bg/sk6/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("I flew home for the holidays for $49.", "[proud] I flew home for the holidays for forty-nine bucks!", [(G+"takeoff.mp4", 0), (G+"window.mp4", 2)],
    mascot={"mood": "happy", "pos": "corner"}, head="MY BAG PAID $80. I PAID $49.", sfx=["impact@0.0"])
add("Welcome aboard! Ooh. That's a bag.", "[sweetly] Welcome aboard! Ooh. That's a bag.", [(G+"packing.mp4", 0)], voice="guest", stat="A BAG?")
add("It's my clothes.", "[nervous] It's... my clothes.", [(G+"terminal.mp4", 1)],
    mascot={"mood": "confused", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("Your clothes need a ticket! $40!", "[delighted] Your clothes need a ticket! Forty dollars!", [(G+"claim.mp4", 0)], voice="guest", stat="$40", sfx=["cash@0.4"])
add("Fine. They can sit next to me.", "[smug] Fine. They can sit next to me.", [(G+"window.mp4", 6), (G+"terminal.mp4", 3)], mascot={"mood": "happy", "pos": "corner"})
add("Oh no. They fly downstairs.", "[cheerful] Oh no. They fly downstairs.", [(G+"carousel.mp4", 2)], voice="guest", sfx=["boing@0.2"])
add("And the flight back is free.", "[hopeful] And the flight back is free.", [(G+"xmas.mp4", 0)], mascot={"mood": "confused", "pos": "corner"})
add("Another $40! Round trip!", "[sing-song] Another forty! Round trip!", [(G+"claim.mp4", 4)], voice="guest", stat="$80 ROUND TRIP", sfx=["wahwah@0.8"])
add("Real number: in 2024, U.S. airlines collected $7.27 billion in bag fees. That's about $20 million a day.",
    "[stunned] Real number: in twenty twenty-four, U.S. airlines collected seven point two seven billion dollars in bag fees. That's about twenty million dollars a day.",
    [(G+"sky.mp4", 0), (G+"cash.mp4", 1), (G+"carousel.mp4", 5), (G+"takeoff.mp4", 6), (G+"terminal.mp4", 6), (G+"claim.mp4", 8), (G+"cash.mp4", 6)], stat="$7.27B IN BAG FEES", show_source=True,
    mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("Would your bag like a window seat? $30!", "[eagerly] Would your bag like a window seat? Thirty dollars!", [(G+"window.mp4", 9), (G+"xmas.mp4", 2)], voice="guest")
add("Next year, I'm going as the bag.", "[pause] [deadpan] Next year, I'm going as the bag.", [(G+"xmas.mp4", 5)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "teal", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: U.S. DOT Bureau of Transportation Statistics, 2024 airline baggage fees",
        "sources": "BTS (U.S. DOT), 2024 annual airline financial data (May 2025): U.S. airlines collected $7.27B in baggage fees in 2024. Our math: $7.27B / 366 = ~$19.9M per day. Fares and fees in the skit are fictional examples.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "TX3LPaxmHKxFdv7VOQHJ", "label": "Gate agent (Liam, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact price + twist title, hidden travel fee, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: clingy helper, absurd escalation, dry tag",
                       "SK-6 changes vs SK-4/SK-5: travel season (Dec), helper is a gate agent, the object (bag) becomes a passenger, Buck's tag flips the joke onto himself"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk6.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
