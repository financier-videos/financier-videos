import json, subprocess
A="/home/user/financier-videos/assets/"
SET={'P':A+'toon/penny_livingroom.jpg','S':A+'toon2d/slick_giftboxes.jpg','R':A+'toon/slick_hideout.jpg'}
lines=[
 ["S","[excited] [fast] Donate fifty dollars to the Kids' Toy Fund! Only through my link. Tonight only!"],
 ["P","[gasps] Toys for kids? Count me in!"],
 ["S","[smug] Great. Tap the link. Hurry."],
 ["P","[sweetly] Sure! I'll just give on the charity's own website."],
 ["S","[nervous] No! The website doesn't... know me."],
 ["P","[deadpan] The FTC says if giving through you is the only way, it's a scam."],
 ["S","[sigh] Fine. The Toy Fund closes forever."],
 ["P","[cheerful] The real one is open all year. Fifty dollars, donated!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="TEXT FROM: \"KIDS' TOY FUND\"",s="sly",p="shock",msg="\"DONATE $50. ONLY THROUGH MY LINK!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="sly",r="sideeye",msg="\"TONIGHT ONLY!\"",msg_at=0.1))
shots.insert(5,S(line=2,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="sideeye"))
shots.insert(9,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
shots.sort(key=lambda s:(s["line"],s["from"]))
for s in shots:
    if s["line"]==4 and s["kind"]=="slick": s.update(msg="\"USE MY LINK!\"",msg_at=0.2)
spec={"topline":[{"t":"POV: THE FAKE CHARITY TEXT BACKFIRES","at":0}],"speed":1.1,"id":"RC-32","title":"The Fake Toy Drive Text Scam Backfires","tail":2.0,"grade":"cool",
 "hot":["DONATE","LINK","CHARITY","WEBSITE","FTC","SCAM","TOY"],
 "lines":lines,
 "sfx":[{"line":0,"word":"link","name":"impact","gain":0.3},{"line":2,"word":"Hurry","name":"ding","gain":0.25},{"line":4,"word":"No","name":"scratch","gain":0.3},{"line":4,"frac":0.7,"name":"wahwah","gain":0.35},{"line":5,"word":"scam","name":"ding","gain":0.25},{"line":6,"frac":0.0,"name":"boing","gain":0.3}],
 "sources":"FTC consumer alert (Nov 2026) 'How to avoid charity scams when donating on Giving Tuesday' and FTC 'Give to charity, not a scam': if someone says giving through them is the only option, it's a scam; donate through the charity's official website rather than an unexpected donation request (texts out of the blue are a red flag); never pay by gift card, wire or crypto. Report at ReportFraud.ftc.gov. Dramatization: the 'Kids' Toy Fund' and the texter are fictional.",
 "benchmarks":[
  "lFYpbLSIqa4 — Rocco own winner 'Hi Mom' text-scam explainer (24-noy, 1,213; results_2026-11-29): scammer's exact line as frame-0 hook",
  "gRIFoc9Holk — studio own winner SK-4 two-voice skit (4-dek, 667/5.3 h): twist title + deadpan second voice"],
 "shots":shots}
json.dump(spec,open("rc32.json","w"),indent=1)
