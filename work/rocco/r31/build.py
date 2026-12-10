import json, subprocess
A="/home/user/financier-videos/assets/"
SET={'P':A+'toon2d/penny_xmas.jpg','S':A+'toon2d/slick_refunds.jpg','R':A+'toon/rocco_office.jpg'}
lines=[
 ["S","[excited] [fast] Good news! I can get back the five hundred dollars you lost. Just pay a ninety-nine dollar fee first!"],
 ["P","[delighted] Ooh! The money from the fake puppy website!"],
 ["S","[sly] That one. Your name is on a special list."],
 ["P","[sweetly] A list of people who already got scammed. How thoughtful."],
 ["S","[smug] Exactly. Now, the fee. Gift cards are fine."],
 ["P","[innocent] Real helpers never charge a fee to get your money back. The FTC said so."],
 ["S","[confused] Wait... I'm a different kind of helper."],
 ["P","[happy] The kind who buys victim lists. Reported at ReportFraud dot FTC dot gov!"],
 ["S","[panic] You reported me? I was on your side!"],
 ["P","[cheerful] And I'm on the side that keeps my ninety-nine dollars. Happy holidays!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="CALL FROM: \"REFUND RECOVERY\"",s="sly",p="shock",msg="\"PAY $99 TO GET YOUR $500 BACK!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="sly",r="sideeye",msg="\"FEE FIRST!\"",msg_at=0.1))
shots.insert(5,S(line=2,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="sideeye"))
shots.insert(9,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
shots.sort(key=lambda s:(s["line"],s["from"]))
for s in shots:
    if s["line"]==2 and s["kind"]=="slick": s.update(msg="\"VICTIM LIST\"",msg_at=0.3)
    if s["line"]==8 and s["kind"]=="slick": s.update(msg="\"I'M ON YOUR SIDE!\"",msg_at=0.3)
spec={"topline":[{"t":"POV: THE 'GET YOUR MONEY BACK' SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-31","title":"The 'Get Your Money Back' Scam Backfires","tail":2.2,"grade":"warm",
 "hot":["FEE","BACK","LIST","FTC","REPORTED","SCAMMED","GIFT","CARDS"],
 "lines":lines,
 "sfx":[{"line":0,"word":"fee","name":"impact","gain":0.3},{"line":2,"word":"list","name":"ding","gain":0.25},{"line":6,"word":"Wait","name":"scratch","gain":0.3},{"line":6,"frac":0.6,"name":"wahwah","gain":0.35},{"line":7,"word":"Reported","name":"ding","gain":0.25},{"line":8,"frac":0.0,"name":"boing","gain":0.3}],
 "sources":"FTC consumer alert (Aug 2026), 'Have you lost money? Scam watch: scammers who say they can help' and FTC 'Refund and Recovery Scams': scammers buy lists of people who already lost money and call pretending to be a government agency, law firm or consumer group; they ask for an upfront 'fee'. Government agencies and legitimate organizations never ask for money to help you get a refund. Report at ReportFraud.ftc.gov. Dramatization: the puppy-site loss and the caller are fictional.",
 "benchmarks":[
  "lFYpbLSIqa4 — Rocco own winner 'Hi Mom' text-scam explainer (24-noy, 1,213; results_2026-11-29): scammer's exact line as frame-0 hook",
  "gRIFoc9Holk — studio own winner SK-4 two-voice skit (4-dek, 667/5.3 h): twist title + deadpan second voice"],
 "shots":shots}
json.dump(spec,open("rc31.json","w"),indent=1)
