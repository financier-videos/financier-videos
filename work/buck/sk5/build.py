import json
# SK-5 skit #5 (cancel_sub/SK-2..4 winner format: two voices, clingy "helper", absurd escalation, one sourced fact, dry tag).
# Fact: Adobe Digital Economy Index, Dec 1, 2026 (news.adobe.com/news/2026/12/us-cyber-monday-hits-record):
# Cyber Monday 2026 US online spend $15.6B (+9.5% YoY); buy now pay later on Cyber Monday $1.10B (+6.0% YoY). Dialogue is fictional.
G = "/tmp/fin/bg/sk5/"; B = "/tmp/fin/bg/bank/"
def sh(*clips):
    return [{"broll": c, "at": round(i * 1.4, 1), "start": s} for i, (c, s) in enumerate(clips)]
S = []
def add(text, say, clips, voice=None, mascot=None, **kw):
    d = {"text": text, "say": say, "shots": sh(*clips)}
    if voice: d["voice"] = voice
    if mascot: d["mascot"] = mascot
    d.update(kw); S.append(d)
add("I bought a $400 TV for $100.", "[excited] I bought a four hundred dollar TV for a hundred bucks!", [(B+"tv_remote.mp4", 0), (B+"online_card.mp4", 1)],
    mascot={"mood": "happy", "pos": "corner"}, head="$400 TV FOR $100... FOR NOW", sfx=["impact@0.0"])
add("4 easy payments! Just $100 today!", "[upbeat] Four easy payments! Just a hundred today!", [(B+"laptop_phone.mp4", 0)], voice="guest", stat="$100 TODAY", sfx=["cash@0.5"])
add("And the other $300?", "[suspicious] And the other three hundred?", [(B+"online_card.mp4", 4)],
    mascot={"mood": "confused", "pos": "corner", "act": "doubletake", "act_at": 0.0})
add("That's a problem for future you!", "[delighted] That's a problem for future you!", [(B+"phone_scroll.mp4", 0)], voice="guest", sfx=["boing@0.2"])
add("Future me sounds rich. Add the speakers.", "[smug] Future me sounds rich. Add the speakers.", [(B+"tv_remote.mp4", 5)],
    mascot={"mood": "happy", "pos": "corner"})
add("4 easy payments!", "[sing-song] Four easy payments!", [(G+"cart.mp4", 2)], voice="guest", stat="PLAN #2")
add("And a fridge.", "[casually] And a fridge.", [(G+"fridge.mp4", 0)], mascot={"mood": "happy", "pos": "corner"})
add("4 payments! 4 payments! 4 payments!", "[rapid] Four payments! Four payments! Four payments!", [(G+"boxes.mp4", 0), (G+"impulse.mp4", 2)],
    voice="guest", stat="6 PLANS", sfx=["wahwah@1.0"])
add("Real number: this Cyber Monday, Americans spent $1.1 billion on 'buy now, pay later' plans. In one day.",
    "[stunned] Real number: this Cyber Monday, Americans spent one point one billion dollars on buy-now-pay-later plans. In one day.",
    [(G+"city.mp4", 0), (G+"laptop.mp4", 2)], stat="$1.1B IN 1 DAY", show_source=True,
    mascot={"mood": "shocked", "pos": "corner", "act": "jawdrop", "act_at": 0.2})
add("Payment due! And in two weeks! And in two weeks!", "[cheerful] Payment due! And in two weeks! And in two weeks!", [(B+"laptop_phone.mp4", 4)], voice="guest")
add("I need a plan for my plans.", "[pause] [deadpan] I need a payment plan for my payment plans.", [(G+"piggy.mp4", 3)],
    mascot={"mood": "sideeye", "pos": "corner", "act": "deadpan", "act_at": 0.4})
spec = {"format": "short", "sfx": True, "look": "fullbleed", "grade": "cool", "captions": "words", "headline": "hook",
        "auto_shots": 1.8, "auto_pool": "scene", "structure": "comedy_skit",
        "source": "Source: Adobe Digital Economy Index, Cyber Monday 2026 (Dec 1, 2026)",
        "sources": "Adobe, 'U.S. Cyber Monday hits record' (Dec 1, 2026): Cyber Monday 2026 online spend $15.6B (+9.5% YoY); buy now pay later spend on Cyber Monday $1.10B (+6.0% YoY). Skit dialogue is fictional.",
        "buck_voice": {"variant": "D", "model": "eleven_v3", "settings": {"speed": 1.1}},
        "voices": {"guest": {"voice_id": "TX3LPaxmHKxFdv7VOQHJ", "label": "Checkout button (Liam, ElevenLabs premade)", "model": "eleven_v3", "settings": {"speed": 1.08}}},
        "benchmarks": ["Ay5tJcVRfuo - own winner cancel_sub (421/24h while channel cold): two voices, clingy service, absurd escalation, dry tag",
                       "xpSVELloBYc - lifemem micro-skit 'app price vs real price' (163K, competitor_watch 2026-11-27): advertised price vs real price, one punch",
                       "SK-4 gRIFoc9Holk / SK-3 QKCXVaXBtpM - same skit series; SK-5 changes: helper is a checkout button, escalation is stacking purchases (not fees), Buck is the willing victim"],
        "source_titles": [], "scenes": S}
json.dump(spec, open("sk5.json", "w"), indent=1)
print(len(S), "scenes,", sum(len(s["say"].split()) for s in S), "words")
