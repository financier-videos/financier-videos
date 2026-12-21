import json, subprocess, sys
A="/home/user/financier-videos/assets/"
PK=A+'toon2d/penny_kitchen.jpg'; SG=A+'toon2d/slick_giftboxes.jpg'; RS=A+'toon2d/rocco_study.jpg'
lines=[
 ["P","[confused] [reading aloud] \"Amazon alert! Someone bought a nine hundred ninety-nine dollar laptop on your account. Call this number now!\""],
 ["P","[worried] But I don't own a laptop. I'm a piggy bank!"],
 ["S","[sly] [fast] Amazon security, ma'am! To cancel the order, I just need a gift card."],
 ["R","[deadpan] Since when does a store cancel orders with gift cards?"],
 ["S","[nervous] ...It's a new policy. Very new. Since this morning."],
 ["P","[excited] Ooh! I have one gift card!"],
 ["S","[excited] [fast] Perfect! Read me the numbers!"],
 ["P","[sweet] It says... \"Happy birthday, Penny. Love, Grandma.\""],
 ["S","[frustrated] The numbers on the BACK!"],
 ["P","[innocent] The back says... \"Never give this to strangers.\""],
 ["S","[groans] I hate the holidays."],
 ["R","[calm] Real stores never ask for gift cards. Hang up, and check your orders in the app yourself."]]
S=lambda **k:k
M=[{"t":"Amazon alert!","at":0,"col":[230,60,60],"size":84},{"t":"$999 laptop\nbought on your\naccount","at":0.25,"size":80},{"t":"CALL NOW","at":0.7,"col":[230,60,60],"size":90}]
shots=[
 S(line=0,**{"from":0},kind="phone",bg=PK,bright=1.05,msgs=M,sender="Amazon?",p="nervous",rocco=True,r="sideeye"),
 S(line=0,**{"from":0.45},kind="cu_p",bg=PK,bright=1.05,p="nervous",r="sideeye"),
 S(line=0,**{"from":0.75},kind="phone",bg=PK,bright=1.05,msgs=M,sender="Amazon?",p="shock",cont=True),
 S(line=1,**{"from":0},kind="cu_p",bg=PK,bright=1.05,p="shock",r="sideeye"),
 S(line=2,**{"from":0},kind="slick",bg=SG,bright=1.05,s="sly"),
 S(line=2,**{"from":0.55},kind="cu_p",bg=PK,bright=1.05,p="happy",r="sideeye"),
 S(line=3,**{"from":0},kind="cu_r",bg=RS,blur=1,r="sideeye"),
 S(line=4,**{"from":0},kind="slick",bg=SG,bright=1.05,s="panic"),
 S(line=4,**{"from":0.5},kind="cu_r",bg=RS,blur=1,r="smug"),
 S(line=5,**{"from":0},kind="cu_p",bg=PK,bright=1.05,p="happy",r="shocked"),
 S(line=6,**{"from":0},kind="slick",bg=SG,bright=1.05,s="sly"),
 S(line=7,**{"from":0},kind="cu_p",bg=PK,bright=1.05,p="happy",r="smug"),
 S(line=7,**{"from":0.5},kind="slick",bg=SG,bright=1.05,s="panic"),
 S(line=8,**{"from":0},kind="slick",bg=SG,bright=1.05,s="angry"),
 S(line=9,**{"from":0},kind="cu_p",bg=PK,bright=1.05,p="happy",r="smug"),
 S(line=9,**{"from":0.6},kind="cu_r",bg=RS,blur=1,r="happy"),
 S(line=10,**{"from":0},kind="slick",bg=SG,bright=1.05,s="panic"),
 S(line=11,**{"from":0},kind="cu_r",bg=RS,blur=1,r="smug"),
 S(line=11,**{"from":0.45},kind="cu_p",bg=PK,bright=1.05,p="happy",r="happy"),
 S(line=11,**{"from":0.7},kind="cu_r",bg=RS,blur=1,r="happy")]
spec={"speed":1.08,"id":"RC-40","title":"$999 Amazon Text Wanted a Gift Card. Penny Read the Back","tail":1.6,"pause_before":{"3":0.2,"7":0.3,"11":0.35},"grade":"cool",
 "hot":["AMAZON","$999","LAPTOP","GIFT","CARD","BACK","STRANGERS","NEVER"],
 "lines":lines,
 "sfx":[{"line":0,"word":"now!","name":"ding","gain":0.25},{"line":7,"word":"Grandma.","name":"boing","gain":0.3},{"line":10,"word":"holidays.","name":"wahwah","gain":0.35}],
 "sources":"FTC consumer alert on Amazon impersonation scams (2023-2025): scammers text, email or call about a fake suspicious purchase or account problem and ask you to call a number, then ask for gift cards, payment apps or remote access. Amazon says it will never ask you to pay with gift cards or call to ask for payment. Check orders only in the app or the website you type yourself; report at ReportFraud.ftc.gov. Dramatization: the caller is fictional.",
 "benchmarks":["Studio 19-dek: 'Penny Plays Dumb With a Scammer' 60% stayed, 'Hi Mom' 56% (character + common scam)","Df2KuhziOWZ - @tema.na.lyam 2-character scheme dialogue (knowledge_base H)"],
 "hypothesis":"New opening rule test #1 (rocco.md MA'LUMOT 19-dek): Penny reads the scam text aloud to camera at 0.0 s while the same text pops on her phone; Amazon impersonation is the most reported business impersonation (FTC), so the widest audience recognises the message; Penny-plays-dumb is our best-stayed format (60%); 30-40 s with a twist every ~5 s (gift card -> 'read the numbers' -> wrong side -> 'never give to strangers').",
 "prediction":"stayed (Продолжили смотреть) >= 50% (RC-36..39 old opening 11-29%), views >= Rocco last-5 median",
 "shots":shots}
json.dump(spec,open("rc40.json","w"),indent=1)
sys.exit(subprocess.run([sys.executable,"-I","/home/user/financier-videos/engine/rocco_precheck.py","rc40.json"]).returncode)
