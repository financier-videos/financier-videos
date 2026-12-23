STYLE="Pixar-style 3D caricature, vertical 9:16, bright saturated colors, soft cinematic light, expressive exaggerated faces, clean background, no text, no logos, no real people's likeness."
G="a short pompous cartoon 1800s general (fictional caricature, big black bicorne hat, navy coat with gold epaulettes, white gloves, round belly)"
A="a nervous thin cartoon 1800s officer (fictional caricature, long face, curly sideburns, blue coat, clipboard)"
P={
"00":f"{G} sprinting toward the camera across a green meadow in panic, his hat flying off, a huge wave of cute fluffy rabbits chasing right behind him",
"01":f"Close-up of {G}, horrified wide eyes, one fluffy brown rabbit sitting on top of his hat staring at him",
"02":f"{G} standing proud on a hilltop at sunrise, chest out, one boot on a rolled map, tiny cheering soldiers far below",
"03":f"Fancy outdoor celebration lunch in a meadow, a long white table, 1800s officers in blue coats raising glasses, {G} at the head of the table laughing",
"04":f"{A} handing coins to a cheerful farmer beside a towering stack of wooden cages full of fat fluffy tame rabbits",
"05":"Dozens of wooden cages springing open at once in a green meadow, hundreds of fluffy rabbits stepping out, every rabbit staring straight at the camera with big hungry eyes",
"06":f"Hundreds of cute fluffy rabbits hopping happily toward {G}, who stands frozen holding a big lettuce leaf",
"07":"High aerial view of a green meadow, a huge army of fluffy rabbits splitting into two curved columns around a small group of confused 1800s officers in blue coats",
"08":f"{G} squeezed inside an open horse carriage packed full of fluffy rabbits, waving a white handkerchief, rabbits climbing over the wheels",
"09":f"{G} standing stunned in a bright spotlight on a dark stage, looking up as a giant blank rubber stamp comes down from above",
"10":f"Split image with a clean vertical divide: on the left {A} hugging one rabbit guiltily, on the right {G} buried up to his neck in fluffy rabbits",
"11":"Three 1800s coachmen in long brown coats and tall black top hats cracking long carriage whips in the air in a green meadow beside a parked horse carriage, a wave of fluffy rabbits hopping past them completely unbothered",
"12":f"Close-up low angle of one big fluffy rabbit with a tiny napkin tied around its neck, licking its lips, {G} blurry and scared in the background",
"13":f"Back view of a horse carriage racing away down a country road at sunset, {G} looking back terrified, rabbits still holding on to the back of the carriage",
}
def full(k): return P[k]+". "+STYLE
if __name__=="__main__":
    import sys
    for k in (sys.argv[1:] or P): print(k, full(k))
