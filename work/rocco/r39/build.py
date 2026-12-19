import json, subprocess, sys
A="/home/user/financier-videos/assets/"
RO=A+'toon/rocco_office.jpg'; SV=A+'toon2d/slick_van.jpg'
lines=[
 ["S","[urgent] [fast] Debt collector! You owe nine hundred dollars. Pay today, or else!"],
 ["R","[curious] Great. Mail me the paperwork."],
 ["S","[nervous] ...We don't do paper."],
 ["R","[deadpan] Then I don't do nine hundred."],
 ["S","[pleading] [rising] ...Okay, okay! Six hundred?!"],
 ["R","[deadpan] Now my debt's on sale? Send it in writing."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="slick",bg=SV,bright=1.05,r_peek=True,s="sly",r="sideeye"),
 S(line=0,**{"from":0.36},kind="cu_r",bg=RO,blur=1,r="sideeye"),
 S(line=0,**{"from":0.68},kind="slick",bg=SV,bright=1.05,s="angry"),
 S(line=1,**{"from":0},kind="cu_r",bg=RO,blur=1,r="happy"),
 S(line=1,**{"from":0.55},kind="slick",bg=SV,bright=1.05,s="sly"),
 S(line=2,**{"from":0},kind="slick",bg=SV,bright=1.05,s="panic"),
 S(line=2,**{"from":0.5},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=3,**{"from":0},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=3,**{"from":0.45},kind="slick",bg=SV,bright=1.05,s="panic"),
 S(line=3,**{"from":0.75},kind="cu_r",bg=RO,blur=1,r="sideeye"),
 S(line=4,**{"from":0},kind="slick",bg=SV,bright=1.05,s="angry"),
 S(line=4,**{"from":0.5},kind="cu_r",bg=RO,blur=1,r="sideeye"),
 S(line=4,**{"from":0.8},kind="slick",bg=SV,bright=1.05,s="sly"),
 S(line=5,**{"from":0},kind="cu_r",bg=RO,blur=1,r="happy"),
 S(line=5,**{"from":0.45},kind="slick",bg=SV,bright=1.05,s="panic"),
 S(line=5,**{"from":0.7},kind="cu_r",bg=RO,blur=1,r="smug"),
 S(line=5,**{"from":0.9},kind="slick",bg=SV,bright=1.05,s="panic")]
spec={"speed":1.1,"id":"RC-39","title":"Fake Debt Collector Wanted $900. Rocco Wants Paper","tail":1.8,"pause_before":{"3":0.25,"5":0.35},"grade":"warm",
 "hot":["$900","TODAY","PAPERWORK","PAPER","$600","SALE","WRITING"],
 "lines":lines,
 "sfx":[{"line":0,"word":"else","name":"ding","gain":0.25},{"line":3,"word":"hundred","name":"boing","gain":0.3},{"line":5,"word":"writing","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer advice 'Fake and Abusive Debt Collectors': fake collectors pressure you to pay a debt you don't recognize, right away, and won't give details in writing. A real collector must send a written validation notice; ask for it, don't pay or share account info by phone, and dispute debts you don't recognize. Report at ReportFraud.ftc.gov. Dramatization: the caller is fictional.",
 "benchmarks":["Df2KuhziOWZ — @tema.na.lyam 2-character scheme dialogue, 6,919 likes (knowledge_base H)","Dgam0SoontE — @reelztema character + hidden scheme (knowledge_base F)"],
 "hypothesis":"Fake debt-collector calls are year-round and hit adults of every age; the joke is new for the channel (Rocco answers pressure with calm paperwork, the scammer's price drops = 'debt on sale'), and the punchline IS the official protection step (ask in writing), so the advice lands with the laugh; exact sum + deadline in frame-0 band; <=16 s like RC-33/37/38.",
 "prediction":"views >= Rocco last-5 median, stayed ~70% (~16 s)",
 "shots":shots}
json.dump(spec,open("rc39.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc39.json"]).returncode)
