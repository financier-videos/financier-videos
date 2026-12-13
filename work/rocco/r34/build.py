import json, subprocess, sys
A="/home/user/financier-videos/assets/"
SET={'S':A+'toon/slick_van.jpg','R':A+'toon/penny_kitchen.jpg'}
lines=[
 ["S","[urgent] [fast] Virus detected! Call this number now, or lose all your files!"],
 ["R","[confused] My laptop? It's a toaster. It only gets crumbs."],
 ["S","[smug] Sir, just let me into your computer."],
 ["R","[innocent] Sure! Let me into YOUR computer first."],
 ["S","[confused] ...That's not how this works."],
 ["R","[calm] Real security warnings never ask you to call a number."],
 ["S","[panicked] Wait, don't close the window!"],
 ["R","[cheerful] Closed. Crumbs are safe."]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.1,r_peek=True,s=["sly","panic","angry"][i%3],r="sideeye"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_r",bg=SET['R'],blur=1,r=["sideeye","smug","happy"][i%3]))
shots[0]=S(line=0,**{"from":0},kind="insert",bg="/home/user/financier-videos/work/rocco/r34/popup_bg.jpg",who="r",rx=0.74,r="shock",circle=[0.5,0.505,0.36],circle_at=0.35,label="RED FLAG")
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.1,r_peek=True,s="sly",r="sideeye",msg="\"CALL NOW!\"",msg_at=0.1))
for s in shots:
    if s["line"]==6 and s["kind"]=="slick": s.update(msg="\"DON'T CLOSE IT!\"",msg_at=0.1)
spec={"speed":1.1,"id":"RC-34","title":"Fake Virus Pop-Up Called the Wrong Guy","tail":2.0,"grade":"cool",
 "hot":["VIRUS","CALL","COMPUTER","TOASTER","WARNINGS","NUMBER","CLOSED"],
 "lines":lines,
 "sfx":[{"line":0,"word":"Virus","name":"impact","gain":0.3},{"line":1,"word":"toaster","name":"boing","gain":0.3},{"line":4,"frac":0.0,"name":"scratch","gain":0.3},{"line":5,"word":"number","name":"ding","gain":0.25},{"line":7,"word":"Closed","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer advice 'How To Spot, Avoid, and Report Tech Support Scams': real security warnings and error messages from tech companies never ask you to call a phone number or click a link; don't call the number in a pop-up and never give remote access to someone who contacts you. Report at ReportFraud.ftc.gov. Dramatization: the pop-up and the caller are fictional.",
 "benchmarks":["Df2KuhziOWZ — @tema.na.lyam 2-character scheme dialogue, 6,919 likes (knowledge_base H)","Dgam0SoontE — @reelztema character + hidden scheme (knowledge_base F)"],
 "shots":shots}
json.dump(spec,open("rc34.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc34.json"]).returncode)
