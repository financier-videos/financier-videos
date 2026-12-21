import json, subprocess, sys
A="/home/user/financier-videos/assets/"
RH=A+'toon2d/hallway_package.jpg'; SR=A+'toon2d/slick_refunds.jpg'; PL=A+'toon/penny_livingroom.jpg'
lines=[
 ["R","[reading] [to camera] \"You missed jury duty. Pay a fifteen hundred dollar fine today, or you'll be arrested!\""],
 ["R","[curious] Interesting. Which day did I miss?"],
 ["S","[stern] [fast] Tuesday! Courthouse! You were not there!"],
 ["R","[deadpan] Tuesday I was in that courthouse. Testifying."],
 ["S","[nervous] ...Testifying? Against who?"],
 ["R","[smug] A fox who sells fake fines."],
 ["S","[panic] That's... a very common animal!"],
 ["P","[excited] Rocco! Can I pay my fine with stickers?"],
 ["S","[sighs] [fast] Lady, gift cards only. The judge loves gift cards."],
 ["R","[deadpan] Judges don't take gift cards. Or phone calls."],
 ["R","[calm] Courts never call to demand a fine. Hang up, and call the court clerk at the number on the court's website."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="cu_r",bg=RH,blur=1,r="sideeye",act="jawdrop",act_at=0.1),
 S(line=0,**{"from":0.35},kind="slick",bg=SR,bright=1.05,s="sly",r_peek=True,r="sideeye",msg="\"PAY $1,500 TODAY!\""),
 S(line=0,**{"from":0.7},kind="cu_r",bg=RH,blur=1,r="sideeye"),
 S(line=1,**{"from":0},kind="cu_r",bg=RH,blur=1,r="happy"),
 S(line=2,**{"from":0},kind="slick",bg=SR,bright=1.05,s="angry"),
 S(line=3,**{"from":0},kind="cu_r",bg=RH,blur=1,r="smug"),
 S(line=3,**{"from":0.6},kind="slick",bg=SR,bright=1.05,s="panic"),
 S(line=4,**{"from":0},kind="slick",bg=SR,bright=1.05,s="panic"),
 S(line=5,**{"from":0},kind="cu_r",bg=RH,blur=1,r="smug"),
 S(line=6,**{"from":0},kind="slick",bg=SR,bright=1.05,s="panic"),
 S(line=7,**{"from":0},kind="cu_p",bg=PL,bright=1.05,p="happy",r="sideeye"),
 S(line=8,**{"from":0},kind="slick",bg=SR,bright=1.05,s="sly"),
 S(line=8,**{"from":0.55},kind="cu_p",bg=PL,bright=1.05,p="hope",r="sideeye"),
 S(line=9,**{"from":0},kind="cu_r",bg=RH,blur=1,r="smug"),
 S(line=9,**{"from":0.6},kind="slick",bg=SR,bright=1.05,s="angry"),
 S(line=10,**{"from":0},kind="cu_r",bg=RH,blur=1,r="happy"),
 S(line=10,**{"from":0.45},kind="cu_p",bg=PL,bright=1.05,p="happy",r="happy"),
 S(line=10,**{"from":0.7},kind="cu_r",bg=RH,blur=1,r="smug")]
spec={"speed":1.08,"id":"RC-42","title":"Fake Court Said Rocco Missed Jury Duty. He Was There","tail":1.6,"pause_before":{"3":0.3,"5":0.3,"10":0.35},"grade":"gold",
 "hot":["JURY","DUTY","$1,500","ARRESTED","TUESDAY","TESTIFYING","FOX","GIFT","CARDS","NEVER"],
 "lines":lines,
 "sfx":[{"line":0,"word":"arrested!\"","name":"ding","gain":0.25},{"line":3,"word":"Testifying.","name":"boing","gain":0.3},{"line":6,"word":"animal!","name":"wahwah","gain":0.35}],
 "sources":"U.S. Courts 'Juror Scams' (uscourts.gov) and FTC consumer advice: callers pretend to be court officers or police, say you missed jury duty and must pay a fine now (gift cards, payment apps, crypto) or be arrested. Federal courts do not call, text or email to demand payment or ask for personal information. Hang up and call the clerk of court using the number on the court's official website. Report at ReportFraud.ftc.gov. Dramatization: the caller is fictional.",
 "benchmarks":["Studio 19-dek: GTA 'Free Cheese' 62%, 'Penny Plays Dumb' 60% (Rocco outsmarts + Penny comic beat)","knowledge_base F: character + hidden scheme + red flag"],
 "hypothesis":"New opening rule test #3: Rocco reads the threat aloud at 0.0 s (jawdrop) + quote band; jury-duty scam calls are nationwide and new for the channel; the reversal (he WAS in court, testifying against a fox) is a status-inversion joke like our best 'detective' episodes; the protection step (courts never call for fines, call the clerk) closes it.",
 "prediction":"stayed >= 50%, views >= Rocco last-5 median",
 "shots":shots}
json.dump(spec,open("rc42.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc42.json"]).returncode)
