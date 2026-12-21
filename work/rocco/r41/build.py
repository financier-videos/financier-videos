import json, subprocess, sys
A="/home/user/financier-videos/assets/"
RR=A+'toon2d/rocco_rooftop.jpg'; ST=A+'toon2d/slick_techdesk.jpg'; PA=A+'toon2d/penny_attic.jpg'
lines=[
 ["R","[puzzled] [to camera] \"Grandpa, it's me! I'm in jail. Send two thousand dollars, and don't tell Mom!\""],
 ["R","[deadpan] I'm thirty-four. I don't have a grandson."],
 ["S","[fake young voice] [fast] Grandpa! It's me! Your favorite grandson!"],
 ["R","[curious] Sure. What's our family code word?"],
 ["S","[nervous] ...Code word? Uh... \"password\"?"],
 ["R","[deadpan] Close. It's \"Slick, put the voice machine down.\""],
 ["S","[panic] How did you... I mean, what machine?!"],
 ["P","[gasps] Rocco! Your grandson sounds exactly like a fox!"],
 ["R","[calm] Because he is a fox."],
 ["S","[pleading] Fine! One thousand? Please, Grandpa?!"],
 ["R","[calm] If family calls in trouble, hang up and call them back on their real number. And pick a family code word today."]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="cu_r",bg=RR,blur=1,r="sideeye",act="doubletake",act_at=0.1),
 S(line=0,**{"from":0.4},kind="slick",bg=ST,bright=1.05,s="sly",r_peek=True,r="sideeye",msg="\"GRANDPA, IT'S ME!\""),
 S(line=0,**{"from":0.7},kind="cu_r",bg=RR,blur=1,r="sideeye"),
 S(line=1,**{"from":0},kind="cu_r",bg=RR,blur=1,r="smug"),
 S(line=2,**{"from":0},kind="slick",bg=ST,bright=1.05,s="sly"),
 S(line=3,**{"from":0},kind="cu_r",bg=RR,blur=1,r="happy"),
 S(line=4,**{"from":0},kind="slick",bg=ST,bright=1.05,s="panic"),
 S(line=5,**{"from":0},kind="cu_r",bg=RR,blur=1,r="smug"),
 S(line=5,**{"from":0.55},kind="slick",bg=ST,bright=1.05,s="panic"),
 S(line=6,**{"from":0},kind="slick",bg=ST,bright=1.05,s="angry"),
 S(line=7,**{"from":0},kind="cu_p",bg=PA,bright=1.05,p="shock",r="sideeye"),
 S(line=8,**{"from":0},kind="cu_r",bg=RR,blur=1,r="smug"),
 S(line=9,**{"from":0},kind="slick",bg=ST,bright=1.05,s="panic"),
 S(line=9,**{"from":0.55},kind="cu_p",bg=PA,bright=1.05,p="nervous",r="sideeye"),
 S(line=10,**{"from":0},kind="cu_r",bg=RR,blur=1,r="happy"),
 S(line=10,**{"from":0.4},kind="cu_p",bg=PA,bright=1.05,p="happy",r="happy"),
 S(line=10,**{"from":0.65},kind="cu_r",bg=RR,blur=1,r="smug")]
spec={"speed":1.08,"id":"RC-41","title":"Fake Grandson Called Rocco for $2,000. Rocco Is 34","tail":1.6,"pause_before":{"5":0.3,"8":0.3,"10":0.35},"grade":"violet",
 "hot":["GRANDPA","JAIL","$2,000","CODE","WORD","MACHINE","FOX","HANG","REAL"],
 "lines":lines,
 "sfx":[{"line":0,"word":"Mom!\"","name":"ding","gain":0.25},{"line":5,"word":"down.\"","name":"boing","gain":0.3},{"line":8,"word":"fox.","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer advice 'Scammers use AI to enhance their family emergency schemes' (2023) and 'Family emergency scams': a caller pretends to be a grandchild in trouble (jail, accident), asks for money fast and secrecy; voices can be cloned with AI from short clips. Hang up and call the person or another family member at a number you know; agree on a family code word. Report at ReportFraud.ftc.gov. Dramatization: the caller is fictional.",
 "benchmarks":["Studio 19-dek: 'Hi Mom' 0:44 56% stayed (family emergency, widest audience)","knowledge_base G: dialogue with an early 2nd question 4x views"],
 "hypothesis":"New opening rule test #2: Rocco says the scammer's exact line to camera at 0.0 s (doubletake) + the quote band; the family-emergency/AI-voice-clone scam is the same family as our 56% 'Hi Mom' and is in the news (FTC AI voice warning); the joke ('I'm 34, no grandson' -> code word -> 'he IS a fox') turns into the real protection step (code word + call back).",
 "prediction":"stayed >= 50%, views >= Rocco last-5 median",
 "shots":shots}
json.dump(spec,open("rc41.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc41.json"]).returncode)
