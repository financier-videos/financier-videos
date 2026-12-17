import json, subprocess, sys
A="/home/user/financier-videos/assets/"
LR=A+'toon/penny_livingroom.jpg'; SL=A+'toon2d/slick_refunds.jpg'
lines=[
 ["S","[cheerful] [fast] Two bedrooms, six hundred a month! Send a deposit today, no viewing!"],
 ["R","[curious] Huh. That's my couch in your photos."],
 ["S","[nervous] ...Send twelve hundred. I'll mail you the keys."],
 ["R","[deadpan] I have keys. I live here."],
 ["S","[desperate] ...Okay. Five hundred?"],
 ["R","[deadpan] Deal. I'll pay myself."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="slick",bg=SL,bright=1.05,r_peek=True,s="sly",r="sideeye"),
 S(line=0,**{"from":0.33},kind="cu_r",bg=LR,blur=1,r="sideeye",_auto=True),
 S(line=0,**{"from":0.67},kind="slick",bg=SL,bright=1.05,s="sly",_auto=True),
 S(line=1,**{"from":0},kind="cu_r",bg=LR,blur=1,r="sideeye"),
 S(line=1,**{"from":0.5},kind="slick",bg=SL,bright=1.05,s="panic",_auto=True),
 S(line=2,**{"from":0},kind="slick",bg=SL,bright=1.05,s="panic"),
 S(line=2,**{"from":0.5},kind="cu_r",bg=LR,blur=1,r="smug",_auto=True),
 S(line=3,**{"from":0},kind="cu_r",bg=LR,blur=1,r="smug"),
 S(line=3,**{"from":0.5},kind="slick",bg=SL,bright=1.05,s="panic",_auto=True),
 S(line=4,**{"from":0},kind="slick",bg=SL,bright=1.05,s="angry"),
 S(line=4,**{"from":0.5},kind="cu_r",bg=LR,blur=1,r="sideeye",_auto=True),
 S(line=5,**{"from":0},kind="cu_r",bg=LR,blur=1,r="happy"),
 S(line=5,**{"from":0.6},kind="slick",bg=SL,bright=1.05,s="panic")]
# reaction cut-ins: add_reactions --max 1.6 added Penny shots; Penny is not in this episode -> replaced by Rocco/Slick (as RC-35)
spec={"speed":1.1,"id":"RC-37","title":"Fake Landlord Asked $600 for Rocco's Own Apartment","tail":1.8,"pause_before":{"4":0.4,"5":0.4},"grade":"warm",
 "hot":["$600","DEPOSIT","COUCH","KEYS","LIVE","MYSELF"],
 "lines":lines,
 "sfx":[{"line":0,"word":"deposit","name":"ding","gain":0.25},{"line":3,"word":"live","name":"boing","gain":0.3},{"line":5,"word":"myself","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer advice 'Rental Listing Scams': scammers copy real listings or invent ones, list a low rent, say you can't see the place, and ask for a deposit or first month's rent up front, often by wire transfer, gift card, payment app or crypto. Never pay before you've seen the place in person and signed a lease. Report at ReportFraud.ftc.gov. Dramatization: the lister is fictional.",
 "benchmarks":["Df2KuhziOWZ — @tema.na.lyam 2-character scheme dialogue, 6,919 likes (knowledge_base H)","Dgam0SoontE — @reelztema character + hidden scheme (knowledge_base F)"],
 "hypothesis":"Rental search is a broad pain point (renters, students, movers in Jan); RC-35 band + exact sum in frame 0 and a <=16 s 1-twist structure (rocco.md: 11-15 s wins). Payoff = scammer listed the victim's own home.",
 "prediction":"views ~ Rocco last-5 median, stayed ~70% (~15 s)",
 "shots":shots}
json.dump(spec,open("rc37.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc37.json"]).returncode)
