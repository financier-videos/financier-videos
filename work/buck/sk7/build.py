import json
# SK-7 skit #7 (SK-4/SK-6 winner format: two voices, eager "helper", absurd escalation, one sourced fact, dry tag).
# Facts: NY Fed Household Debt and Credit Report Q3 2026 (Nov 10, 2026): credit card balances $1.29T (record).
#        Fed G.19 (Nov 6, 2026): credit card rate, accounts assessed interest, Q3 2026 = 22.36% (preliminary).
# Our math: $600 at 22.36% APR, fixed $25/month -> 33 payments, $802.70 total, $202.70 interest; last payment Sep 2029.
G = "/tmp/fin/bg/sk7/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("I put $600 of gifts on my card.", "[proud] I put six hundred dollars of gifts on my card!", [(G+"giftbox.mp4", 2), (G+"gifts.mp4", 0)],
    mascot={"mood": "happy", "pos": "corner"}, head="MY $600 GIFTS COST $803", sfx=["impact@0.0"])
add("Ho ho ho! Just pay the minimum. $25!", "[jolly] Ho ho ho! Just pay the minimum. Twenty-five bucks!", [(G+"laptop.mp4", 0)], voice="guest", stat="$25 MINIMUM", sfx=["cash@0.5"])
add("And the other $575?", "[suspicious] And the other five seventy-five?", [(G+"bills.mp4", 1)],
    mascot={"mood": "confused", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("It stays with me. I charge rent!", "[delighted] It stays with me. I charge rent!", [(G+"card.mp4", 0)], voice="guest", stat="$575 STAYS", sfx=["boing@0.2"])
add("Rent. On my socks.", "[deadpan] Rent. On my socks.", [(G+"tree.mp4", 2)], mascot={"mood": "sideeye", "pos": "corner"})
add("22% a year! Every year!", "[sing-song] Twenty-two percent a year! Every year!", [(G+"clock.mp4", 0)], voice="guest", stat="22% APR")
add("So when are the gifts paid off?", "[nervous] So when are the gifts paid off.", [(G+"snail.mp4", 1)], mascot={"mood": "confused", "pos": "corner"})
add("33 months! $803 total!", "[cheerful] Thirty-three months! Eight hundred and three dollars total!", [(G+"calendar.mp4", 0), (G+"clock.mp4", 3)],
    voice="guest", stat="33 MONTHS · $803", sfx=["wahwah@1.0"])
add("Real number: Americans owe $1.29 trillion on credit cards. Cards that charge interest average 22%.",
    "[stunned] Real number: Americans owe one point two nine trillion dollars on credit cards. And cards that charge interest average twenty-two percent.",
    [(G+"piggy.mp4", 0), (G+"bills.mp4", 4), (G+"snowhouse.mp4", 0), (G+"card.mp4", 5), (G+"mailbox.mp4", 1), (G+"laptop.mp4", 5), (G+"clock.mp4", 6)],
    stat="$1.29 TRILLION", show_source=True, mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("Want a gift for yourself? Only $25 a month!", "[eagerly] Want a gift for yourself? Only twenty-five a month!", [(G+"giftbox.mp4", 6), (G+"mailbox.mp4", 6)], voice="guest")
add("Merry Christmas... 2029.", "[pause] [deadpan] Merry Christmas... twenty twenty-nine.", [(G+"fireworks.mp4", 2)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "warm", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: NY Fed Household Debt Report Q3 2026; Fed G.19 (Nov 2026)",
        "sources": "NY Fed Household Debt and Credit Report, Q3 2026 (Nov 10, 2026): credit card balances $1.29T. Federal Reserve G.19 (Nov 6, 2026): average rate on credit card accounts assessed interest, Q3 2026, 22.36% (preliminary). Our math: $600 at 22.36% APR with a fixed $25/month payment = 33 payments, about $803 total. The dialogue is a comedy skit.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "TX3LPaxmHKxFdv7VOQHJ", "label": "Credit card (Liam, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}}},
        "benchmarks": ["gRIFoc9Holk - own winner SK-4 (667/5.3h, own_winners): exact price + twist title, hidden fee, two voices",
                       "Ay5tJcVRfuo - own winner cancel_sub: clingy helper, absurd escalation, dry tag",
                       "SK-7 changes vs SK-5/SK-6: the helper is the credit card itself (Santa-like cheer), cost grows with TIME (33 months) not add-ons, tag jumps to Christmas 2029"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk7.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
