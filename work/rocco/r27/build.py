import json
A="/home/user/financier-videos/assets/"
SET={'P':A+'toon/penny_livingroom.jpg','S':A+'toon/slick_hideout.jpg','R':A+'toon/penny_livingroom.jpg'}
lines=[
 ["S","[sly] [fast] Holiday puppy charity! Donate five hundred dollars... in gift cards. Right now!"],
 ["P","[happy] Puppies? Aww! Gift cards are perfect."],
 ["S","[excited] Great! Read me the codes!"],
 ["P","[sweetly] Oh, not mine. I'm a charity too. Kittens! You send ME five hundred in gift cards first."],
 ["S","[confused] Wait... charities don't ask for gift cards."],
 ["P","[innocent] Exactly. Real ones take a card or a check, on their own website."],
 ["S","[nervous] So... you're not a charity?"],
 ["P","[happy] Neither are you! Kittens say thank you. Codes, please!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.15,hook=None,caller="CALLER: \"PUPPY CHARITY\"",s="sly",p="happy",msg="\"$500 IN GIFT CARDS!\"",msg_at=0.0)
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.15,r_peek=True,s="sly",r="sideeye",msg="\"DONATE IN GIFT CARDS\"",msg_at=0.1))
shots.insert(7,S(line=4,**{"from":0.5},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
spec={"topline":[{"t":"POV: THE CHARITY SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-27","title":"The Gift Card Charity Scam Backfires","tail":2.2,"grade":"warm",
 "hot":["GIFT","CARDS","CODES","KITTENS","WEBSITE","CHARITY"],
 "lines":lines,
 "sfx":[{"line":0,"word":"gift","name":"impact","gain":0.3},{"line":2,"frac":0.0,"name":"ding","gain":0.25},{"line":3,"word":"Kittens","name":"boing","gain":0.3},{"line":4,"word":"Wait","name":"scratch","gain":0.3},{"line":6,"frac":0.5,"name":"wahwah","gain":0.35},{"line":7,"frac":0.3,"name":"ding","gain":0.25}],
 "sources":"FTC consumer alert 'Tis the season for taking scammers' (Dec 2024): only scammers ask you to donate with cash, gift cards, wire transfer or cryptocurrency; FTC 'Donating safely and avoiding scams': donate by credit card or check",
 "shots":shots}
json.dump(spec,open("rc27.json","w"),indent=1)
