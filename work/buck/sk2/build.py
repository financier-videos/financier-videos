import json
# SK-2 skit #2 (cancel_sub winner format: two voices, absurd escalation, one sourced fact, dry tag).
# Fact: DellaVigna & Malmendier, "Paying Not to Go to the Gym", AER 96(3) 2006: members on >$70/month plans
# attend ~4.3 times/month -> >$17 per expected visit, while a 10-visit pass costs $10/visit.
G = "/tmp/fin/bg/gym/"
def sh(*clips):
    return [{"broll": G + c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("My gym costs me $17. Per visit.", "[outraged] My gym costs me seventeen dollars. Per visit.", [("cash.mp4", 0)],
    mascot={"mood": "shocked", "pos": "corner"}, head="MY GYM: $17 PER VISIT", sfx=["impact@0.0"])
add("Welcome back! It's been... nine days!", "[cheerful] Welcome back! It's been... nine days!", [("alarm.mp4", 0)], voice="guest")
add("I was busy.", "[defensive] I was busy.", [("snow.mp4", 0)], mascot={"mood": "sideeye", "pos": "corner"})
add("Busy doing what?", "[curious, rising] Ooh? Busy doing... WHAT?", [("kettle_forest.mp4", 4)], voice="guest", sfx=["boing@0.2"])
add("Thinking about you.", "[mumbling] Thinking about you.", [("pizza.mp4", 0)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "shrug", "act_at": 0.0})
add("Aww! That'll be $70.", "[delighted] Aww! That'll be seventy dollars.", [("wallet.mp4", 0)], voice="guest", sfx=["cash@0.5"])
add("Seventy a month. Four visits...", "[slowly, doing math] Seventy a month. Four visits...", [("calc3.mp4", 2)],
    mascot={"mood": "confused", "pos": "corner"})
add("That's $17.50 a workout!", "[excited] That's seventeen fifty a workout!", [("cash.mp4", 2)], voice="guest", stat="$17.50")
add("The 10-visit pass is $10 a visit.", "[flat] The ten-visit pass is ten bucks a visit.", [("kettle_forest.mp4", 6)],
    mascot={"mood": "angry", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("Shh. Don't tell the others.", "[whispering] Shh. Don't tell the others.", [("alarm.mp4", 3)], voice="guest", sfx=["wahwah@0.9"])
add("A real study: members paying $70+ a month went about 4 times. Over $17 a visit.",
    "[sighs] A real study: members paying over seventy a month went about four times. Over seventeen a visit.",
    [("wallet.mp4", 3), ("cash.mp4", 4)], stat="$17+/VISIT", show_source=True,
    mascot={"mood": "sad", "pos": "corner", "act": "sigh", "act_at": 0.0})
add("See you in January!", "[cheerful] See you in January!", [("fireworks.mp4", 2)], voice="guest")
add("You'll see my money. Not me.", "[pause] [deadpan] You'll see my money. Not me.", [("snow.mp4", 2), ("wallet.mp4", 6)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "warm", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: DellaVigna & Malmendier, American Economic Review (2006)",
        "sources": "DellaVigna, S. & Malmendier, U. (2006) 'Paying Not to Go to the Gym', American Economic Review 96(3): 694-719 - members choosing a flat monthly fee over $70 attend on average 4.3 times per month, paying over $17 per expected visit though a 10-visit pass cost $10 per visit. Skit dialogue is fictional.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "cgSgspJ2msm6clMCkdW9", "label": "Gym (Jessica, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.05}}},
        "benchmarks": ["Ay5tJcVRfuo - own winner cancel_sub (421/24h while channel cold): two voices, clingy service, absurd escalation, dry tag",
                       "vcPnUMJNdkw - absurd escalation, punch every ~3 s, cold open"],
        "source_titles": [],
        "scenes": S}
json.dump(spec, open("sk2.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
