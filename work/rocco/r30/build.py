import json, subprocess
A="/home/user/financier-videos/assets/toon2d/"
SET={'P':A+'penny_kitchen.jpg','S':A+'slick_techdesk.jpg','R':A+'penny_attic.jpg'}
lines=[
 ["S","[serious] [fast] Federal agent! Your phone number was used in a crime. Pay a two thousand dollar fine in gift cards. Today!"],
 ["P","[gasp] A crime? I only text my cat sitter!"],
 ["S","[sly] Exactly what a criminal would say."],
 ["P","[sweetly] Okay, Agent! I'll hang up and call your office. I'll look up the number myself."],
 ["S","[confused] Wait... no. Stay on my line. It's... more official."],
 ["P","[innocent] The real office says there's no Agent Fox."],
 ["S","[nervous] I'm undercover. Very... under."],
 ["P","[happy] Also, real agents never ask for gift cards. Reported!"],
 ["S","[panic] You reported a federal agent? Rude!"],
 ["P","[cheerful] Fake agent scams took over one point six billion dollars. Bye-bye!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="CALL FROM: \"FEDERAL AGENT\"",s="sly",p="shock",msg="\"PAY $2,000 IN GIFT CARDS!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="angry",r="sideeye",msg="\"OR GET ARRESTED\"",msg_at=0.1))
shots.insert(5,S(line=2,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="sideeye"))
shots.insert(9,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
shots.sort(key=lambda s:(s["line"],s["from"]))
for s in shots:
    if s["line"]==6 and s["kind"]=="slick": s.update(msg="\"UNDERCOVER\"",msg_at=0.3)
    if s["line"]==8 and s["kind"]=="slick": s.update(msg="\"RUDE!\"",msg_at=0.3)
spec={"topline":[{"t":"POV: THE FAKE AGENT SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-30","title":"The Fake Federal Agent Scam Backfires","tail":2.2,"grade":"cool",
 "hot":["AGENT","CRIME","GIFT","CARDS","OFFICE","NUMBER","REPORTED","FINE"],
 "lines":lines,
 "sfx":[{"line":0,"word":"crime","name":"impact","gain":0.3},{"line":2,"word":"criminal","name":"ding","gain":0.25},{"line":4,"word":"Wait","name":"scratch","gain":0.3},{"line":6,"frac":0.5,"name":"wahwah","gain":0.35},{"line":7,"word":"Reported","name":"ding","gain":0.25},{"line":8,"frac":0.0,"name":"boing","gain":0.3}],
 "sources":"FBI IC3 PSA I-091726-PSA (Sep 17, 2026): Jan 2025-Jul 2026 nearly 61,000 complaints of law enforcement / government impersonation scams, losses over $1.6 billion; law enforcement will not call and demand payment. FTC (consumer.ftc.gov, gift card scams): no real government agency asks you to pay with gift cards; hang up and contact the agency using a number you look up yourself.",
 "benchmarks":[
  "lFYpbLSIqa4 — Rocco own winner 'Hi Mom' text-scam explainer (24-noy, 1,213; results_2026-11-29): scammer's exact line as frame-0 hook",
  "gRIFoc9Holk — studio own winner SK-4 two-voice skit (4-dek, 667/5.3 h): twist title + deadpan second voice"],
 "shots":shots}
json.dump(spec,open("rc30.json","w"),indent=1)
