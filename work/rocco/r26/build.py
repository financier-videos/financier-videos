import json
A="/home/user/financier-videos/assets/toon2d/"
SET={'P':A+'penny_xmas.jpg','S':A+'slick_giftboxes.jpg','R':A+'penny_xmas.jpg'}
lines=[
 ["S","[sly] [fast] Join Secret Santa! Send ONE ten-dollar gift, get thirty-six back!"],
 ["P","[happy] Thirty-six? Wow! You go first!"],
 ["S","[confused] Me?"],
 ["P","[sweetly] Great! You send ME thirty-six gifts... and I mail you one. Same deal!"],
 ["S","[nervous] That's not how it... wait a second."],
 ["P","[innocent] Oh, that's exactly how it works. Somebody's always at the bottom."],
 ["S","[furious] I'M the bottom?!"],
 ["P","[happy] Merry Christmas! Gift number one, please!"]]
S=lambda **k:k
shots=[]
for i,(w,t) in enumerate(lines):
    if w=="S":
        shots.append(S(line=i,**{"from":0},kind="slick",bg=SET['S'],bright=1.2,r_peek=True,s=["sly","panic","angry"][i%3],r="smug"))
    else:
        shots.append(S(line=i,**{"from":0},kind="cu_p",bg=SET['P'],blur=1,p=["happy","shock","happy"][i%3],r="sideeye"))
shots[0].update(kind="call",bg=SET['P'],bg2=SET['S'],bright2=1.2,hook=None,caller="CALLER: \"SECRET SANTA CLUB\"",s="sly",p="happy")
shots.insert(1,S(line=0,**{"from":0.55},kind="slick",bg=SET['S'],bright=1.2,r_peek=True,s="sly",r="sideeye",msg="\"SEND 1 GIFT, GET 36!\"",msg_at=0.1))
shots.insert(8,S(line=5,**{"from":0.55},kind="cu_r",bg=SET['R'],blur=1,r="smug"))
spec={"topline":[{"t":"POV: THE SECRET SANTA SCAM BACKFIRES","at":0}],"speed":1.05,"id":"RC-26","title":"The Secret Santa Scam Backfires","tail":2.2,"grade":"warm",
 "hot":["ONE","THIRTY-SIX","FIRST","BOTTOM","CHRISTMAS"],
 "lines":lines,
 "sfx":[{"line":0,"word":"thirty-six","name":"impact","gain":0.3},{"line":2,"frac":0.0,"name":"boing","gain":0.3},{"line":4,"word":"wait","name":"scratch","gain":0.3},{"line":6,"frac":0.5,"name":"wahwah","gain":0.35},{"line":7,"frac":0.3,"name":"ding","gain":0.25}],
 "sources":"FTC and BBB warnings on 'Secret Sister'/'Secret Santa' gift exchanges (pyramid schemes; USPS: illegal chain letters)",
 "shots":shots}
json.dump(spec,open("rc26.json","w"),indent=1)
