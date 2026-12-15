import json, subprocess, sys
A="/home/user/financier-videos/assets/"
PK=A+'toon2d/penny_xmas.jpg'; SL=A+'toon2d/slick_techdesk.jpg'
lines=[
 ["S","[cheerful] [fast] Easy job! Like videos, make three hundred a day!"],
 ["P","[excited] Ooh! I'm great at liking!"],
 ["S","[sly] Now deposit fifty dollars for level two."],
 ["P","[confused] Wait. A job pays ME. Not the other way."],
 ["S","[annoyed] [groans] Ugh. Bye!"],
 ["P","[happy] Ooh! I'm liking that too!"]]
S=lambda **k:k
shots=[
 S(line=0,**{"from":0},kind="cu_p",bg=PK,p="hope",r="sideeye"),
 S(line=1,**{"from":0},kind="cu_p",bg=PK,p="happy",r="sideeye"),
 S(line=2,**{"from":0},kind="slick",bg=SL,bright=1.05,s="sly"),
 S(line=3,**{"from":0},kind="cu_p",bg=PK,p="nervous",r="smug"),
 S(line=4,**{"from":0},kind="slick",bg=SL,bright=1.05,s="angry"),
 S(line=5,**{"from":0},kind="cu_p",bg=PK,p="happy",r="happy"),
 S(line=5,**{"from":0.6},kind="slick",bg=SL,bright=1.05,s="panic")]
spec={"speed":1.2,"id":"RC-36","title":"Scammer Offered Penny $300 a Day to Like Videos","tail":1.5,"pause_before":{"4":0.4,"5":0.3},"grade":"warm",
 "hot":["EASY","$300","LIKING","FIFTY","PAYS","TOO"],
 "lines":lines,
 "sfx":[{"line":0,"word":"three","name":"ding","gain":0.25},{"line":3,"word":"pays","name":"boing","gain":0.3},{"line":5,"word":"too","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer alert 'How to spot and avoid task scams' (Aug 2025): a 'job' rates or likes videos or products online, shows fake earnings, then asks you to deposit your own money to unlock the next level or get paid. Never pay to get a job or to get paid. Report at ReportFraud.ftc.gov. Dramatization: the recruiter is fictional.",
 "benchmarks":["Df2KuhziOWZ — @tema.na.lyam 2-character scheme dialogue, 6,919 likes (knowledge_base H)", "Dgam0SoontE — @reelztema character + hidden scheme (knowledge_base F)"],
 "shots":shots}
json.dump(spec,open("rc36.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc36.json"]).returncode)
