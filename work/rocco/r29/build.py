import json
A="/home/user/financier-videos/assets/toon2d/"
SET={'P':A+'porch_boxes.jpg','S':A+'slick_van.jpg','R':A+'rocco_study.jpg'}
lines=[
 ["S","[urgent] [fast] Your package is stuck! Pay a one ninety-nine redelivery fee. Tap my link. Now!"],
 ["P","[worried] My package! The one from Grandma?"],
 ["S","[sly] The... big one. With a bow."],
 ["P","[sweetly] Okay! I'll just check the tracking on the store's website."],
 ["S","[confused] Wait... no. Use my link. It's faster."],
 ["P","[innocent] The store says it's already on my porch."],
 ["S","[nervous] That's... a different porch."],
 ["P","[happy] Also, the post office never texts you to pay for redelivery. Reported!"],
 ["S","[panic] You reported me. Rude!"],
 ["P","[cheerful] Fake delivery texts are the most reported text scam. Bye-bye!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="TEXT FROM: \"PARCEL DEPT\"",s="sly",p="shock",msg="\"PAY $1.99 OR LOSE IT!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="sly",r="sideeye",msg="\"TAP MY LINK\"",msg_at=0.1))
shots.insert(5,S(line=2,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="sideeye"))
shots.insert(9,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
shots.sort(key=lambda s:(s["line"],s["from"]))
for s in shots:
    if s["line"]==8 and s["kind"]=="slick": s.update(msg="\"RUDE!\"",msg_at=0.3)
spec={"topline":[{"t":"POV: THE DELIVERY TEXT SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-29","title":"The Fake Delivery Text Scam Backfires","tail":2.2,"grade":"warm",
 "hot":["PACKAGE","LINK","FEE","TRACKING","PORCH","REPORTED","REDELIVERY"],
 "lines":lines,
 "sfx":[{"line":0,"word":"stuck","name":"impact","gain":0.3},{"line":2,"word":"bow","name":"ding","gain":0.25},{"line":4,"word":"Wait","name":"scratch","gain":0.3},{"line":6,"frac":0.5,"name":"wahwah","gain":0.35},{"line":7,"word":"Reported","name":"ding","gain":0.25},{"line":8,"frac":0.0,"name":"boing","gain":0.3}],
 "sources":"FTC press release (Apr 2025): fake package delivery texts were the most-reported text scam of 2024; text scam losses $470M. FTC consumer alert (Dec 2023) 'Fake shipping notification emails and text messages': don't click unexpected delivery links; check tracking through the retailer or carrier site you go to yourself. FTC/USPS guidance: USPS does not contact you to demand a fee to redeliver a package.",
 "benchmarks":[
  "lFYpbLSIqa4 — Rocco own winner 'Hi Mom' text-scam explainer (24-noy, 1,213; results_2026-11-29): scammer's exact line as frame-0 hook",
  "gRIFoc9Holk — studio own winner SK-4 two-voice skit (4-dek, 667/5.3 h): twist title + deadpan second voice"],
 "shots":shots}
json.dump(spec,open("rc29.json","w"),indent=1)
