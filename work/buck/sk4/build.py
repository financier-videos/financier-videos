import json
# SK-4 skit #4 (cancel_sub/SK-2/SK-3 winner format: two voices, clingy service, absurd escalation, one sourced fact, dry tag).
# Fact: FTC Rule on Unfair or Deceptive Fees (16 CFR Part 464), effective May 12, 2025 - hotels/short-term lodging and live-event
# tickets must show the TOTAL price (all mandatory fees, e.g. resort fees) up front; fees are not banned or capped.
# FTC FAQ example: $199 nightly rate + mandatory $39 daily resort fee -> the $39 must be in the advertised total. Skit dialogue is fictional.
G = "/tmp/fin/bg/sk4/"
def sh(*clips):
    return [{"broll": G + c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("My hotel charged me $39 a night for the pool. It's December.",
    "[outraged] My hotel charged me thirty-nine dollars a night for the pool. It's December.", [("pool.mp4", 0), ("snow.mp4", 2)],
    mascot={"mood": "shocked", "pos": "corner"}, head="$39 POOL FEE. IN DECEMBER.", sfx=["impact@0.0"])
add("Welcome! Your room is $199.", "[warmly] Welcome! Your room is one ninety-nine.", [("lobby.mp4", 6)], voice="guest")
add("Great. Just the room.", "[relieved] Great. Just the room.", [("room.mp4", 4)], mascot={"mood": "happy", "pos": "corner"})
add("Plus our resort fee! $39 a night!", "[delighted] Plus our resort fee! Thirty-nine dollars a night!", [("card.mp4", 0), ("calc.mp4", 2)],
    voice="guest", stat="+$39", sfx=["cash@0.6"])
add("Resort? Your lobby has one vending machine.", "[confused] Resort? Your lobby has one vending machine.", [("elevator.mp4", 2)],
    mascot={"mood": "confused", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("It includes the pool!", "[proudly] It includes the pool!", [("pool.mp4", 6)], voice="guest", sfx=["boing@0.2"])
add("The pool is frozen.", "[deadpan] The pool is frozen.", [("snow.mp4", 6)], mascot={"mood": "sideeye", "pos": "corner"})
add("It also includes towels! Towels are $10.", "[sweetly] It also includes towels! Towels are ten dollars.", [("room2.mp4", 3)],
    voice="guest", stat="+$10", sfx=["wahwah@0.9"])
add("Real rule: since May 2025, the FTC says hotels must show the total price, mandatory fees included, up front.",
    "[sighs] Real rule: since May twenty twenty-five, the F T C says hotels must show the total price, mandatory fees included, up front.",
    [("suitcase.mp4", 0), ("calc.mp4", 5)], stat="TOTAL PRICE FIRST", show_source=True,
    mascot={"mood": "sad", "pos": "corner", "act": "sigh", "act_at": 0.0})
add("Enjoy your swim!", "[cheerful] Enjoy your swim!", [("winter.mp4", 2)], voice="guest")
add("I'll bring a shovel.", "[pause] [deadpan] I'll bring a shovel.", [("snow.mp4", 9)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "warm", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: FTC Rule on Unfair or Deceptive Fees (in effect May 12, 2025)",
        "sources": "FTC Rule on Unfair or Deceptive Fees, 16 CFR Part 464, effective May 12, 2025: hotels/short-term lodging and live-event tickets must show the total price including all mandatory fees (e.g. resort fees) up front; it does not ban or cap fees. FTC FAQ example: $199 nightly rate + $39 mandatory resort fee. Skit dialogue is fictional.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "hpp4J3VqNfWAUOO0d1Us", "label": "Hotel (Bella, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.05}}},
        "benchmarks": ["Ay5tJcVRfuo - own winner cancel_sub (421/24h while channel cold): two voices, clingy service, absurd escalation, dry tag",
                       "SK-2 _CX7XVfgIsQ - same format, gym; SK-3 coffee/overdraft (3-dek)"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk4.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
