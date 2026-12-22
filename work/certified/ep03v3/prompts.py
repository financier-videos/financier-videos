STYLE="Pixar-style 3D caricature, vertical 9:16, bright saturated colors, soft cinematic light, expressive exaggerated faces, clean background, no text, no logos, no real people's likeness."
KING="THE KING (fictional caricature 1600s Nordic king, round face, huge curled moustache, plumed hat, blue-gold coat, impatient)"
SB="THE SHIPBUILDER (skinny nervous Dutch-style shipwright, leather apron, blueprint roll)"
AD="THE ADMIRAL (stout old sailor, white beard, pocket watch)"
P={
"00":"A gorgeous ornate 1600s wooden warship with gilded carvings tilting sideways and sinking right next to the dock, crowd in period clothes gasping, flags still waving",
"01":f"Close-up of {KING} mid-shout, red-faced, pointing forward, cape flapping",
"02":f"{KING} pacing in a candle-lit war room, map of the Baltic sea with toy ships on the table, impatient, tapping his boot",
"04":"Rows of shiny bronze cannons being rolled up a ramp into a huge 1600s wooden warship, two stacked gun decks visible, workers sweating",
"05":"Gilded wooden statues of lions and warriors being hoisted onto the stern of a 1600s warship with ropes, glitter sparkles, an absurd amount of gold",
"06":f"{SB} nervously unrolling a blueprint while {KING} scribbles all over it with a giant quill (only scribbles, no readable words)",
"08":f"Thirty sailors running across the deck of a 1600s warship from one side to the other in a line, the ship rocking dramatically, {AD} watching with a pocket watch",
"09":f"{AD} raising one hand to stop, sailors piling up on one side of the deck, the ship tilting, worried faces",
"10":f"{AD} shrugging and waving 'go ahead', the king and the shipbuilder behind him looking at each other",
"11":"Sunny summer day at a 1600s harbor, crowds on the shore with picnic baskets, children on shoulders, festive bunting, a huge ornate warship at the dock",
"12":"Cannons of a 1600s warship firing a celebratory salute, puffs of white smoke, seagulls scattering",
"13":"A tiny gentle breeze drawn as one small cute cloud puffing its cheeks at the huge sails of a 1600s warship",
"14":"A huge ornate 1600s warship leaning slowly sideways in the harbor, crew grabbing ropes, surprised expressions",
"15":"Water pouring like waterfalls into the open square gun ports along the hull of a leaning 1600s warship",
"18":"Enemy sailors far away on another ship looking through telescopes, confused, their cannons untouched, calm sea",
"19":f"{KING} stunned in a spotlight as a giant rubber stamp comes down toward him from above (stamp face blank)",
"20":f"Split image: left {KING} with his crown askew, right {SB} hiding behind his blueprint",
}
def full(k): return P[k]+". "+STYLE
if __name__=="__main__":
    import sys; print(full(sys.argv[1]))
