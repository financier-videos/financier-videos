# BUYURTMA 5 (2026-12-11 20:35Z / 12-dek 01:35 Toshkent) — CERTIFIED IDIOTS OVOZLARI — HOLAT: OCHIQ
Shohjahon (2026-12-11): "ovoz matnlarini repoga docs/night_order.md ga buyurtma qilib yoz: har epizod uchun matn, ovoz tavsifi va fayl nomi. Ovozni Code sessiyasi yasab, repoga qo'yadi."
Kim bajaradi: ElevenLabs kaliti bor Code/vazifa sessiyasi (Default muhit). Kanal: "Top Certified Idiots" (@CertifiedIdiots40), inglizcha.
SHOSHILINCH: EP-01 birinchi. U 12-dek 10:00 ET (15:00Z) ga rejalashtirilgan — ovoz `media` da **12-dek 11:00Z dan kechikmasin** (render + yuklashga vaqt kerak). Qolganlari shoshilinch emas.

## Ovoz tavsifi (hamma epizodlar uchun BIR XIL ovoz)
- Erkak, amerikacha ingliz, 30–45 yosh, chuqur va iliq. Uslub: sovuqqon, masxaraomuz hikoyachi ("deadpan sarcastic documentary narrator"), go'yo do'stiga bema'ni voqeani aytayotgandek. Baqirmaydi, reklama ohangi yo'q.
- Temp: ~155–165 so'z/daqiqa. Har gapdan keyin qisqa pauza. "Spoiler:", "Certified.", "Round two." kabi zarbalardan OLDIN 0.4–0.6 s pauza, zarba so'zi past va quruq.
- Savol ohangi faqat oxirgi "Who's the bigger idiot..." gapida. "Comments." — bitta quruq so'z.
- Raqamlar matnda so'z bilan yozilgan — o'zgartirma. Matnni O'ZGARTIRMA (faktlar manbali).
- ElevenLabs: model eleven_multilingual_v2 (yoki v3 bo'lsa v3), stability ~0.40, similarity ~0.80, style ~0.35, speaker boost on. Ovozni tanlab, voice_id ni shu faylga yoz va hamma epizodda shuni ishlat.
- Format: mp3 44.1 kHz 128 kbps. Iloji bo'lsa `/with-timestamps` endpoint bilan — so'z vaqtlari JSON ni ham saqla (render subtitrlarni aniqroq qo'yadi).

## Fayllar
- Ovoz: `work/certified/voice/<nom>.mp3`; vaqtlar: `work/certified/voice/<nom>.timestamps.json`.
- QC: davomiylikni yoz; 70–95 s oralig'ida bo'lsin; kesilgan so'z yo'q (oxirgi so'z "Subscribe" yoki "Netflix" va h.k. eshitilsin).
- Tugagach: push, HOLAT ni "BAJARILDI <vaqt>" qil, pastga NATIJA (voice_id, har fayl davomiyligi) yoz, docs/changes.md ga qator.
- EP-07 (Capone) va EP-09 (Pig War) matnlari hali qayta yozilmagan — ularni HOZIR qilma.

### EP-01 Emu War — 8.9 (v2, ~85 s)
Fayl: `work/certified/voice/ep01_emu_war.mp3`
```
In nineteen thirty-two, Australia declared war. On birds. Spoiler: the birds won.
Meet the enemy. The emu. Six feet tall, fifty kilos, and zero respect for you.
Twenty thousand of them march into the wheat fields of Western Australia. The farmers say: we know what to do. Send machine guns.
So the army sends Major Meredith. Two machine guns. Ten thousand bullets. The plan: line up, aim, home by lunch.
Day one. The emus see the guns... and split up. In every direction. Like they read the manual.
Two days later, the perfect ambush. A thousand birds walk right up to the gun. Fire! Twelve birds down. Then the gun jams.
New plan: put the gun on a truck. Emus run fifty kilometres an hour. The truck does not. Neither does the aim.
After one week, the army retreats. The newspapers call it the Emu War. A politician asks if the emus get medals.
And then? The government sends him back. Round two. Final score: about ten bullets per bird.
The Major's report: these birds could face machine guns like tanks. He wasn't mocking them. He was jealous.
The emus? Still there. Undefeated.
Certified. Eight point nine.
Who's the bigger idiot: the Major who brought machine guns to a bird fight, or the government that sent him back for a rematch? Comments.
The Hall of Idiots has nine empty seats. Subscribe. Next case: the company that laughed at Netflix.
```

### EP-02 Blockbuster — 9.0 (v2)
Fayl: `work/certified/voice/ep02_blockbuster.mp3`
```
In the year 2000, two guys offered to sell their company for fifty million dollars. The buyer laughed. Spoiler: the buyer was the joke.
Meet Blockbuster. Nine thousand stores. Late fees. That smell of popcorn and carpet.
The two guys run a tiny startup. They mail DVDs. In red envelopes. By post. Like a grandma sending socks.
The offer: buy us. Fifty million.
Blockbuster's answer: niche business. The dot-com hype? Completely overblown. Meeting over. Here's the door.
So the guys go home. And add streaming. Then their own shows. Then the whole planet.
Blockbuster closes stores. Nine thousand. A thousand. A hundred. One.
One last store. In Bend, Oregon. It's basically a museum now. With a gift shop.
And the red envelope company? Worth over a hundred fifty billion dollars. It's called Netflix.
Certified. Nine point zero. New number one.
Who's the bigger idiot: the boss who laughed, or the board that agreed with him? Comments.
The Hall of Idiots has eight empty seats. Subscribe. Next case: a king who built the deadliest warship on Earth, and it killed exactly zero enemies.
```

### EP-03 Vasa — 9.2 (v2)
Fayl: `work/certified/voice/ep03_vasa.mp3`
```
In 1628, Sweden built the most powerful warship in the world. It made it about one kilometer. Spoiler: the direction was down.
Meet the king. Gustav Adolf. At war, and impatient. He wants something terrifying.
Sixty-four bronze cannons. Two gun decks. Gold statues everywhere. Basically a floating palace with anger issues.
The builders have a plan. The king keeps changing it. Bigger. Heavier. And faster, please.
Before launch, they test it. Thirty sailors run from side to side across the deck. The ship rocks so hard they stop the test. Verdict: launch it anyway.
August 10th. Crowds on the shore. Cannon salute. A light breeze. Not a storm. A breeze.
The ship leans. Water pours in through the open gun ports. The open ones. On a warship.
Thirty people never come home. The enemy didn't fire a single shot.
Certified. Nine point two. New number one.
Who's the bigger idiot: the king who kept changing the plans, or the builders who saw the test and said nothing? Comments.
Seven empty seats in the Hall of Idiots. Subscribe. Next case: a man who bought the Eiffel Tower. And paid a bribe to do it.
```

### EP-04 Eiffel Tower — 8.4 (v2)
Fayl: `work/certified/voice/ep04_eiffel.mp3`
```
In 1925, a man bought the Eiffel Tower. He even paid a bribe to get the deal. Spoiler: the Tower is still there.
Meet the buyer. A scrap metal dealer, new in Paris, desperate to be taken seriously.
A letter from the government: secret meeting. At one of the fanciest hotels in Paris. Very official. Very fancy. Very fake.
A deputy director leans in. The Tower is rusting. It costs a fortune. The city wants to sell it. For scrap. Top secret.
Then he sighs. Government jobs pay so badly.
Our buyer gets the hint. Twenty thousand dollars. Plus fifty thousand for the deal. Seventy thousand total.
The official takes the cash. And vanishes. Like a magician. A magician with your money.
There is no deputy director. No sale. No scrap.
And the buyer? Too embarrassed to tell the police. So the con man came back and tried it again.
Certified. Eight point four.
Who's the bigger idiot: the buyer who paid a bribe, or the buyer who was too proud to report it? Wait. Same guy. Comments.
Six empty seats. Subscribe. Next case: Napoleon conquered Europe. Rabbits conquered Napoleon.
```

### EP-05 Napoleon's rabbits — 7.6 (v2)
Fayl: `work/certified/voice/ep05_napoleon_rabbits.mp3`
```
Napoleon beat half of Europe. Then he got chased off a field. By bunnies. Spoiler: the bunnies didn't even try hard.
July 1807. Peace with Russia. Time to party.
His chief of staff plans the perfect afternoon: fancy lunch, champagne, and a rabbit hunt.
He orders rabbits. Hundreds of them. Some say three thousand.
Small problem. He bought tame rabbits. From farmers. Hungry ones.
The cages open. The rabbits see a man in a big hat. They don't run away. They run at him. They think he's lunch delivery.
The officers swing riding whips. The rabbits split into two groups and go around both sides. Military tactics. From rabbits.
Some jump into the Emperor's carriage. The Emperor of the French… retreats.
That's the story, according to the memoirs of one of his own generals.
Certified. Seven point six. Mostly for the guy who bought the rabbits.
Who's the bigger idiot: the general who ordered tame rabbits, or the Emperor who lost to them? Comments.
Five empty seats. Subscribe. Next case: the company that invented the digital camera. And hid it in a drawer.
```

### EP-06 Kodak — 9.4 (v2)
Fayl: `work/certified/voice/ep06_kodak.mp3`
```
In 1975, Kodak invented the digital camera. Then put it back in a drawer. Spoiler: the drawer won.
Meet Kodak. King of film. Every photo on Earth means film, chemicals, prints. And money. So much money.
A young engineer walks in with a strange box. Eight pounds. Black and white. Zero point zero one megapixels. A potato would take better pictures.
Each photo takes twenty-three seconds to save. On a cassette tape. And you watch it on a TV.
The bosses look at it. The verdict: nobody will ever want to look at their pictures on a television.
Nobody. Ever. On a screen.
Then everyone makes digital cameras. Then phones. Then billions of people look at their pictures on a screen. Every day. Including the bosses.
2012. Kodak files for bankruptcy. The camera that could have saved it was born in its own building.
Certified. Nine point four. New number one.
Who's the bigger idiot: the bosses who hid the camera, or the company that didn't fire them? Comments.
Four empty seats. Subscribe. Next case: the gangster nobody could catch. Until the tax office did.
```

### EP-08 Mars Climate Orbiter — 8.6 (v2)
Fayl: `work/certified/voice/ep08_mars_orbiter.mp3`
```
NASA flew a spacecraft to Mars for nine months. Then lost it. Because of inches. Spoiler: the metric system wins again.
Meet the Mars Climate Orbiter. Price: a hundred twenty-five million dollars. Job: check the weather on Mars.
Two teams. One sends thruster numbers in pounds of force. The other expects newtons. Metric.
Nobody checks. Nobody asks. Everybody assumes. Three words that destroy spaceships.
One pound of force is about four and a half newtons. So every small correction is wrong. Again. And again.
The probe drifts lower. And lower.
September 23rd, 1999. The plan: pass about two hundred twenty kilometers above Mars.
Later estimates: maybe fifty-seven.
The orbiter goes behind the planet. And never calls home again. Some say it is still out there. Converting units.
Certified. Eight point six.
Who's the bigger idiot: the team that used pounds, or the team that never checked? Team metric or team imperial? Comments.
Two empty seats. Subscribe. Next case: two empires almost went to war. Over a pig.
```

### EP-10 Timothy Dexter — 2.1 (v2, burilishli final)
Fayl: `work/certified/voice/ep10_dexter.mp3`
```
Every business idea this man had was terrible. He got rich anyway. Spoiler: he's the luckiest idiot in history.
Massachusetts, after the American Revolution. He buys a pile of paper money everyone says is worthless.
Then the government decides to honor it. Boom. Rich.
Now the legends begin. He ships bed warmers. To the Caribbean. One of the hottest places on Earth. The story goes, they sold anyway.
He ships coal. To Newcastle. A coal-mining town. The story goes, it arrived during a miners' strike. Sold.
He writes a book. Twenty-four pages. Spelling all wrong. Zero punctuation. People complain.
So the next edition adds a page of punctuation marks. And tells readers to sprinkle them wherever they like.
Then he fakes his own funeral. Just to see who cries.
Certified. Two point one. The lowest score on the board. Because how do you call a man an idiot when he keeps winning?
Who's the bigger idiot: Dexter, or everyone who laughed at him and stayed poor? Comments.
The Hall of Idiots is full. Season two is coming. Subscribe.
```

