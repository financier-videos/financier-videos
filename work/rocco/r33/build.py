import json, subprocess, sys
A="/home/user/financier-videos/assets/"
ST=A+'toon2d/rocco_rooftop.jpg'; SL=A+'toon2d/bf_street_night.jpg'
lines=[
 ["S","[urgent] [fast] Unpaid toll, six ninety-nine! Pay now!"],
 ["R","[confused] Which road?"],
 ["S","[hesitant] ...Highway nine."],
 ["R","[deadpan] I ride a bike. On the sidewalk."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="slick",bg=SL,bright=1.1,r_peek=True,s="sly",r="sideeye"),
 S(line=1,**{"from":0},kind="cu_r",bg=ST,blur=1,r="sideeye"),
 S(line=2,**{"from":0},kind="slick",bg=SL,bright=1.1,s="panic"),
 S(line=3,**{"from":0},kind="cu_r",bg=ST,blur=1,r="smug"),
 S(line=3,**{"from":0.55},kind="slick",bg=SL,bright=1.1,s="angry")]
spec={"speed":1.1,"id":"RC-33","title":"Toll Scammer Texted a Guy With No Car","tail":2.2,"pause_before":{"3":0.5},"grade":"cool",
 "hot":["TOLL","ROAD","BIKE","SIDEWALK"],
 "lines":lines,
 "sfx":[{"line":0,"word":"Pay","name":"ding","gain":0.25},{"line":3,"word":"sidewalk","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer alert (Jan 2025) 'Got a text about unpaid tolls? It's probably a scam': don't click links in unexpected toll texts; check your account on the toll agency's real website or phone number. Report at ReportFraud.ftc.gov. Dramatization: the texter is fictional.",
 "shots":shots}
json.dump(spec,open("rc33.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc33.json"]).returncode)
