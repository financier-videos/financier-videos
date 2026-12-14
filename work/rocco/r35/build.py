import json, subprocess, sys
A="/home/user/financier-videos/assets/"
ST=A+'toon2d/rocco_study.jpg'; SL=A+'toon2d/hallway_package.jpg'
lines=[
 ["S","[sweet] [fast] Cute puppy! Just send three hundred dollars for shipping first!"],
 ["R","[curious] Video call first. I want to hear him bark."],
 ["S","[nervous] ...He's shy. And my camera's broken."],
 ["R","[deadpan] Then you bark."],
 ["S","[reluctant] [quietly] ...Woof."],
 ["R","[deadpan] That puppy smokes."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="slick",bg=SL,bright=1.05,r_peek=True,s="sly",r="sideeye"),
 S(line=1,**{"from":0},kind="cu_r",bg=ST,blur=1,r="sideeye"),
 S(line=2,**{"from":0},kind="slick",bg=SL,bright=1.05,s="panic"),
 S(line=3,**{"from":0},kind="cu_r",bg=ST,blur=1,r="smug"),
 S(line=4,**{"from":0},kind="slick",bg=SL,bright=1.05,s="angry"),
 S(line=5,**{"from":0},kind="cu_r",bg=ST,blur=1,r="happy"),
 S(line=5,**{"from":0.6},kind="slick",bg=SL,bright=1.05,s="panic")]
spec={"speed":1.1,"id":"RC-35","title":"Puppy Scammer Had to Bark Himself","tail":2.0,"pause_before":{"4":0.4,"5":0.4},"grade":"warm",
 "hot":["PUPPY","SHIPPING","BARK","WOOF","SMOKES"],
 "lines":lines,
 "sfx":[{"line":0,"word":"shipping","name":"ding","gain":0.25},{"line":4,"word":"Woof","name":"boing","gain":0.3},{"line":5,"word":"smokes","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer alert 'Get a dog or cat — not a scam' (Nov 2021): don't pay up front for a pet you haven't met in person or on a live video call; scammers ask for 'shipping' or other fees by gift card, wire transfer, crypto or payment apps. Report at ReportFraud.ftc.gov. Dramatization: the seller is fictional.",
 "benchmarks":["knowledge_base F/H — character + hidden scheme step-by-step wins; RC-33 white-band meme format"],
 "shots":shots}
json.dump(spec,open("rc35.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc35.json"]).returncode)
