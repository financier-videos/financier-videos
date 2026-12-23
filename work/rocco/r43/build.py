import json, subprocess, sys
A="/home/user/financier-videos/assets/"
PR=A+'toon3d/penny_room3d.jpg'; SC=A+'toon3d/slick_callcenter3d.jpg'; IR=A+'toon3d/interrogation3d.jpg'
lines=[
 ["P","[worried] [reading aloud] \"Your flight is canceled! Call now and pay two hundred dollars for a new ticket!\""],
 ["R","[calm] Call him, Penny. On speaker."],
 ["S","[sly] [fast] Airline support! Two hundred dollars, right now!"],
 ["P","[sweet] Thank you for calling Penny. Please hold."],
 ["S","[confused] What? No! You are calling ME!"],
 ["P","[sweet] For a refund, press one. To give up, press two."],
 ["S","[nervous] ...I pressed one."],
 ["P","[sweet] Great! Pressing one costs two hundred dollars."],
 ["S","[angry] That's a scam!"],
 ["R","[deadpan] You would know."],
 ["S","[groans] ...Can I still press two?"],
 ["R","[calm] Flight canceled? Check the airline's own app or website. Never the number in a text."]]
S=lambda **k:k
P=lambda l,f,p,**k:S(line=l,**{"from":f},kind="cu_p",bg=PR,bright=1.05,p=p,r="sideeye",**k)
L=lambda l,f,s,**k:S(line=l,**{"from":f},kind="slick",bg=SC,bright=1.15,s=s,**k)
R=lambda l,f,r,**k:S(line=l,**{"from":f},kind="cu_r",bg=IR,bright=1.2,blur=1,r=r,**k)
shots=[P(0,0,"shock"),L(0,0.35,"sly",msg="\"NEW TICKET: $200!\""),P(0,0.68,"nervous"),
 R(1,0,"smug"),L(2,0,"sly"),P(3,0,"happy"),L(4,0,"angry"),P(5,0,"happy"),R(5,0.55,"happy"),L(6,0,"panic"),
 P(7,0,"happy"),L(7,0.6,"panic"),L(8,0,"panic"),R(9,0,"smug"),L(10,0,"panic"),R(11,0,"happy"),P(11,0.4,"happy"),R(11,0.7,"smug")]
spec={"speed":1.08,"id":"RC-43","title":"Fake Airline Wanted $200. Penny Put Him on Hold","tail":1.6,"pause_before":{"6":0.25,"9":0.35,"11":0.35},"grade":"cool",
 "hot":["CANCELED","$200","TICKET","HOLD","REFUND","SCAM","APP","NEVER"],
 "lines":lines,
 "sfx":[{"line":0,"word":"ticket!\"","name":"ding","gain":0.25},{"line":7,"word":"dollars.","name":"boing","gain":0.3},{"line":10,"word":"two?","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer alert 'Scammers impersonate airline customer service representatives' (consumer.ftc.gov, July 2024): contact the airline only through its official app, website, chat or phone number; passenger rights at FlightRights.gov. Read through search results (the host is blocked in this cloud session), not opened directly. Dramatization: the caller is fictional, no real airline is named.",
 "benchmarks":["aNW-wjbMJb0 - roles swap: the victim takes over the scammer's own script and he panics. YANGI: victim becomes the call center (hold menu, fee)","KhOQCpReSGI - short dry replies ('You would know.')","Studio 19-dek: 'Penny Plays Dumb' 60% stayed"],
 "hypothesis":"New opening rule test #4 (Penny reads the threat at 0.0 s). Holiday flights 24 Dec - 2 Jan = the message is topical; everyone has suffered a phone menu, so the joke needs no scam knowledge; Penny leads (best stayed format 60%). New joke mechanic vs RC-40..42 (reading the card / age / alibi): the scammer is put through a call-center menu and charged his own $200.",
 "prediction":"stayed >= 50%, views 48h >= 935 (median RC-36..39)",
 "hooks":["\"Your flight is canceled! Pay $200!\" (threat, chosen: exact message people receive)","Penny Put a Scammer on Hold (result)","He Called an Airline Scam a Scam (irony)","$200 to Press One (number)","Would you call this number? (question)","Your flight isn't canceled. This text is. (contrarian)"],
 "shots":shots}
json.dump(spec,open("rc43.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc43.json"]).returncode)
