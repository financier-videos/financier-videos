import json, subprocess, sys
A="/home/user/financier-videos/assets/toon3d/"
PR=A+'penny_night3d.jpg'; SC=A+'slick_yacht3d.jpg'; RB=A+'street_door3d.jpg'
lines=[
 ["S","[urgent] Your Social Security number is suspended! Send five hundred dollars today!"],
 ["P","[innocent] Suspended? What did it do?"],
 ["S","[nervous] [fast] Crimes! Lots of crimes!"],
 ["P","[puzzled] But it's only nine digits!"],
 ["S","[angry] [fast] Money now, or it goes to jail!"],
 ["P","[sweet] Good. It needs to learn."],
 ["S","[panic] That's not how this works!"],
 ["R","[deadpan] Right. Numbers don't get suspended. Scammers do. Hang up."]]
S=lambda **k:k
P=lambda l,f,p,**k:S(line=l,**{"from":f},kind="cu_p",bg=PR,bright=1.08,p=p,r="sideeye",**k)
L=lambda l,f,s,**k:S(line=l,**{"from":f},kind="slick",bg=SC,bright=1.0,blur=1,s=s,**k)
R=lambda l,f,r,**k:S(line=l,**{"from":f},kind="cu_r",bg=RB,bright=1.05,blur=1,r=r,cam={"z":1.15,"push":0.04,"fy":0.56},**k)
shots=[L(0,0,"sly"),P(0,0.36,"shock"),L(0,0.64,"sly"),P(1,0,"nervous"),L(2,0,"panic"),P(3,0,"shock"),L(4,0,"angry"),P(4,0.62,"shock"),
 P(5,0,"happy"),L(5,0.6,"panic"),L(6,0,"panic"),R(7,0,"smug"),L(7,0.42,"panic"),R(7,0.68,"smug")]
spec={"speed":1.08,"id":"RC-44","title":"Scam Call: Penny's Social Security Number Got Arrested","tail":1.2,"pause_before":{"5":0.2,"7":0.25},"grade":"cool",
 "hot":["SUSPENDED!","SUSPENDED?","CRIMES!","JAIL!","LEARN.","SCAMMERS","UP."],
 "lines":lines,
 "sfx":[{"line":0,"word":"today!","name":"ding","gain":0.25},{"line":5,"word":"learn.","name":"boing","gain":0.3},{"line":7,"word":"up.","name":"wahwah","gain":0.3}],
 "sources":"SSA 'What Are Social Security-Related Scams?' (ssa.gov/scam) and FTC consumer alerts: callers claim your number is suspended or tied to crimes and demand payment; Social Security will never suspend your number or demand immediate payment. Read through search results on 2026-12-24. Dramatization: the caller is fictional.",
 "benchmarks":["aNW-wjbMJb0 - status flip: the victim's calm answer breaks the scammer's script and he panics","KhOQCpReSGI - short dry replies, one unexpected last word"],
 "hypothesis":"HYPOTHESIS: 14-20 s + a threat everyone in the US recognises (Social Security number) + Penny taking the word 'suspended' literally (school suspension) = joke needs no scam knowledge. Our 11-23 s Shorts since 25-nov: 556-1,228 views, 25-59 s: 0-244 (Studio 23-dek). One variable vs RC-42/40/43 short cuts: mouths now move for the real speaker (lip-sync fix 23-dek).",
 "prediction":"views 48h 550-1,200; stayed 40-45%",
 "hooks":["\"Your Social Security number is suspended!\" (threat, chosen: the exact call people get)","Her Number Got Arrested (absurd result)","$500 to un-suspend nine digits (number)","What crime did nine digits commit? (question)","Your number can't be suspended (contrarian)","Penny let it go to jail (story)"],
 "shots":shots}
json.dump(spec,open("rc44.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc44.json"]).returncode)
