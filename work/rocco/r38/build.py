import json, subprocess, sys
A="/home/user/financier-videos/assets/"
RO='/home/user/financier-videos/work/rocco/r38/rocco_office_dark.jpg'; SH=A+'toon/slick_hideout.jpg'
lines=[
 ["S","[urgent] [fast] Power company! Pay two hundred now, or your lights go out!"],
 ["R","[deadpan] Deal. Cut it twice."],
 ["S","[confused] ...Sir, you'll be in the dark."],
 ["R","[deadpan] I've been in the dark since 1998."],
 ["S","[desperate] ...Then pay for candles?"],
 ["R","[deadpan] I'd check my real bill. Oh. No bill."]]
S=lambda **k:k
DIM=1.0
shots=[
 S(line=0,**{"from":0},kind="slick",bg=SH,bright=1.05,r_peek=True,s="sly",r="sideeye"),
 S(line=0,**{"from":0.36},kind="cu_r",bg=RO,blur=1,r="sideeye"),
 S(line=0,**{"from":0.68},kind="slick",bg=SH,bright=1.05,s="sly"),
 S(line=1,**{"from":0},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=2,**{"from":0},kind="slick",bg=SH,bright=1.05,s="panic"),
 S(line=2,**{"from":0.4},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=2,**{"from":0.72},kind="slick",bg=SH,bright=1.05,s="panic"),
 S(line=3,**{"from":0},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=3,**{"from":0.45},kind="slick",bg=SH,bright=1.05,s="panic"),
 S(line=3,**{"from":0.75},kind="cu_r",bg=RO,blur=1,r="happy"),
 S(line=4,**{"from":0},kind="slick",bg=SH,bright=1.05,s="angry"),
 S(line=4,**{"from":0.45},kind="cu_r",bg=RO,blur=1,r="sideeye"),
 S(line=4,**{"from":0.8},kind="slick",bg=SH,bright=1.05,s="sly"),
 S(line=5,**{"from":0},kind="cu_r",bg=RO,blur=1,r="happy"),
 S(line=5,**{"from":0.5},kind="slick",bg=SH,bright=1.05,s="panic"),
 S(line=5,**{"from":0.72},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=5,**{"from":0.9},kind="slick",bg=SH,bright=1.05,s="panic")]
spec={"speed":1.1,"id":"RC-38","title":"Fake Power Company Wanted $200. Rocco Has No Power","tail":1.8,"pause_before":{"3":0.25,"5":0.35},"grade":"warm",
 "hot":["$200","LIGHTS","TWICE","DARK","1998","CANDLES","BILL"],
 "lines":lines,
 "sfx":[{"line":0,"word":"out","name":"ding","gain":0.25},{"line":3,"word":"1998","name":"boing","gain":0.3},{"line":5,"word":"bill","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer advice 'Scammers Pretend To Be Your Utility Company': callers threaten to cut your power, gas or water within the hour unless you pay right away, often by gift card, payment app, wire or crypto. Hang up and call the number on your real bill. Report at ReportFraud.ftc.gov. Dramatization: the caller is fictional.",
 "benchmarks":["Df2KuhziOWZ — @tema.na.lyam 2-character scheme dialogue, 6,919 likes (knowledge_base H)","Dgam0SoontE — @reelztema character + hidden scheme (knowledge_base F)"],
 "hypothesis":"Utility-shutoff threats peak in winter (cold, holiday bills) and hit every household; the 'threat aimed at someone who has nothing to lose' twist is RC-33's winning shape (guy with no car) on a new topic; exact sum + deadline in frame 0 band; <=15 s, 1 twist.",
 "prediction":"views >= Rocco last-5 median, stayed ~70% (~15 s)",
 "shots":shots}
json.dump(spec,open("rc38.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc38.json"]).returncode)
