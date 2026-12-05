import json
A="/home/user/financier-videos/assets/toon2d/"
SET={'P':A+'hallway_package.jpg','S':A+'bf_street_night.jpg','R':A+'rocco_rooftop.jpg'}
lines=[
 ["S","[urgent] [fast] Fraud department! Your account is hacked. Move all your money to a safe account. Now!"],
 ["P","[worried] Oh no! Which safe account?"],
 ["S","[sly] Mine. I mean... the bank's."],
 ["P","[sweetly] Okay! Hold on. I'll just ask the bank first."],
 ["S","[confused] Wait... I am the bank."],
 ["P","[innocent] Then you won't mind. I'm calling the number on my bank statement."],
 ["S","[nervous] No no no. That line is... very busy."],
 ["P","[happy] It picked up! They say real banks never tell you to move your money to protect it."],
 ["S","[panic] Wrong number!"],
 ["P","[cheerful] They want to talk to you. Hello? Fraud department!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="CALLER: \"BANK FRAUD DEPT\"",s="sly",p="shock",msg="\"MOVE YOUR MONEY. NOW!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="sly",r="sideeye",msg="\"TO A SAFE ACCOUNT\"",msg_at=0.1))
shots.insert(5,S(line=2,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="sideeye"))
shots.insert(9,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
shots.sort(key=lambda s:(s["line"],s["from"]))
spec={"topline":[{"t":"POV: THE BANK SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-28","title":"The 'Safe Account' Bank Scam Backfires","tail":2.2,"grade":"cool",
 "hot":["SAFE","ACCOUNT","BANK","STATEMENT","FRAUD","MONEY"],
 "lines":lines,
 "sfx":[{"line":0,"word":"hacked","name":"impact","gain":0.3},{"line":2,"word":"Mine","name":"ding","gain":0.25},{"line":4,"word":"Wait","name":"scratch","gain":0.3},{"line":6,"frac":0.5,"name":"wahwah","gain":0.35},{"line":7,"frac":0.1,"name":"ding","gain":0.25},{"line":8,"frac":0.0,"name":"boing","gain":0.3}],
 "sources":"FTC consumer alert 'Never move your money to protect it. That's a scam' (Mar 2024); FTC 'Got a call about fraud activity on your bank account? It could be a scammer' (Jun 2024): call your bank at the number on your statement, never the number the caller gives",
 "benchmarks":[],
 "shots":shots}
json.dump(spec,open("rc28.json","w"),indent=1)
