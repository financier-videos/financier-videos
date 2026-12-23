import json
s=' '.join(l.strip() for l in open('/home/claude/financier-videos/work/certified/ep05/script45.txt') if l.strip())
D='/home/claude/financier-videos/work/certified/ep05/'
spec={"frames_dir":D+"img","vo":"/tmp/ep05/vo.wav","sil":"/tmp/ep05/sil.txt","words_json":"/tmp/ep05/words.json","case":"CASE #005","score":"7.6","title":"THE RABBITS","out":"/tmp/ep05/ep05_rabbits_45.mp4",
"hook_text":"RABBITS BEAT\nNAPOLEON","hook_end":2.6,"hook_y":130,
"keywords":["europe","rabbits","napoleon","hundreds","thousand","three","tame","hungry","you","lunch","delivery","split","maneuver","retreats","generals","idiot","lost"],
"board":[["THE VASA","9.2"],["BLOCKBUSTER","9.0"],["THE EMU WAR","8.9"],["EIFFEL TOWER","8.4"],["THE RABBITS","7.6"]],
"script":s,
"shots":[["He beat half","00.png","in"],["Then hundreds of","01.png","punch"],["It's eighteen","02.png","in"],["You just won.","03.png","in"],["Time to celebrate","03.png","right"],["Your chief of","04.png","in"],["Some say three","05.png","up"],["Small problem.","04.png","punch"],["Tame ones.","12.png","in"],["The cages open.","05.png","in"],["They don't run","06.png","in"],["They run at","00.png","punch"],["They think you're","12.png","punch"],["Your coachmen crack","11.png","in"],["The rabbits split","07.png","in"],["That's a military","07.png","out"],["By rabbits.","01.png","punch"],["They climb into","08.png","in"],["The Emperor of","13.png","in"],["That's how one","09.png","in"],["Certified.","09.png","stamp"],["Bigger idiot:","10.png","in"],["or the man","10.png","board"]]}
json.dump(spec,open(D+'spec.json','w'),indent=0)
