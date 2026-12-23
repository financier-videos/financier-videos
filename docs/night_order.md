# CHAT UCHUN: CI rasmlari (2026-12-13 00:45, vazifa/CI rejissori) — HOLAT: OCHIQ (kompyuter yoqiq chat)
EP-02 v3 Blockbuster uchun 24 kadr ro'yxati: work/certified/img_orders.md (uslub va qahramon tavsifi ichida). Flow (Browser 1, Nano Banana, 0 kredit, '=s0' to'liq o'lcham) → work/certified/ep02v3/img/ci_ep02_NN.png, qatorni BAJARILDI qiling. Rasm bo'lmaguncha EP-02 chiqmaydi.

# BUYURTMA 26 — XO'JAYIN + 3 REJISSOR TIZIMI (2026-12-13 00:20, Shohjahon: "3 tasiga alohida rejissor, hammasini kontrol qiladigan 1 xo'jayin; komp yoqiq bo'lmasa ham ishlasin; o'xshamaganini qayta qilmasin; natija muhim") — HOLAT: KUCHDA, DOIMIY. 19–25 ni BEKOR QILMAYDI, ular bilan parallel
1. Vazifa har ishga tushishda `docs/director/BOSS.md` bo'yicha ishlaydi (producer_task.md v5 ham shunga yo'naltiradi). Kanal rejissorlari: docs/director/rocco.md, srm.md, ci.md.
2. Vazifa — 3 kanalning YAGONA yuklovchisi (Buffer). Chatlar faqat buyurtma/queue beradi; SRM Buffer'ga ulanmaguncha Studio'da faqat upload_queue.md dagi, BOSS tekshiruvidan o'tgan fayl yuklanadi va state.md ga yoziladi.
3. Har videodan oldin 10 savollik tekshiruv + docs/director/dont_do.md; o'lchov natijasi lessons.md / dont_do.md ga.
4. Certified Idiots endi shu vazifada (producer_task v4 dagi "vazifa tegmaydi" bekor).

# BUYURTMA 23 — Certified Idiots EP-02 v3 OVOZ (2026-12-12 14:25Z, YouTube 3-kanal vazifasidan) — HOLAT: BAJARILDI 2026-12-12 18:40Z (vazifa sessiyasi C). 19–22 ni BEKOR QILMAYDI, BUYURTMA 22 dan KEYIN, parallel. Taxminan 2.6K belgi
Sabab: Shohjahon asosiy chatda Certified Idiots'ni YouTube 3-kanal vazifasiga qo'shishni aytdi. EP-01 "certified idiots" loyihasida davom etyapti (unga tegilmaydi); EP-02 shu yerda tayyorlanadi.
1. `work/certified/ep02v3/script_v3.txt` ni BUYURTMA 22 dagi ikkala ovoz bilan, o'sha sozlamalarda (`eleven_v3`, stability 0.35, similarity 0.80) ovozlashtiring. Matnni o'zgartirmang.
2. Fayllar: `work/certified/ep02v3/vo_A_witty.mp3`, `work/certified/ep02v3/vo_B_arthur.mp3` (+ `.timestamps.json` imkon bo'lsa).
3. Uzunlik 80–100 s; ASR ≥0.93 (engine/voice_check.py). Natijani NATIJA (23) qilib shu yerga yozing.
4. Video yig'ilmaydi va yuklanmaydi: kadrlar (Flow) va Studio'ga yuklash brauzerli sessiyada qilinadi.

## NATIJA (23) — 2026-12-12 18:40Z
- eleven_v3 /with-timestamps, stability 0.35, similarity 0.80, matn o'zgartirilmadi. Fayllar: work/certified/ep02v3/vo_A_witty.mp3 (+.timestamps.json), vo_B_arthur.mp3 (+.timestamps.json).
- Uzunlik: A 97.2 s (speed 1.0); B speed 1.0 da 108.9 s edi → speed 1.08 bilan qayta 95.6 s (atempo kerak bo'lmadi).
- ASR (voice_check, whisper base.en): A 0.981 (rc 1 — faqat ASR yopishtirishi: "niche business, the dot-com" → "nichebusinessthe.com", "then" → "than"; ovozda so'zlar bor), B 0.995 (rc 0; "niche" → "Neesh"). Raqamlar ikkalasida to'g'ri eshitildi: $50 million, 2000, 9,000, 1,000/100/1, $150 billion, 3,000, 9.0 out of 10 ('50000000000' ogohlantirishi — skript tomoni parse artefakti).
- LUFS (xom VO): A −18.1, B −16.3 — miksda −14 ga keltirilsin.
- Video yig'ilmadi va yuklanmadi (4-band). Tanlov — chat.

---

# BUYURTMA 22 (avval 18 edi) — Certified Idiots EP-01 v3 TO'LIQ OVOZ (2026-12-12 10:55Z) — HOLAT: BAJARILDI 2026-12-12 14:25Z (vazifa sessiyasi). 19–21 ni BEKOR QILMAYDI, ular bilan PARALLEL bajarilsin. Taxminan 4K belgi, 5 daqiqalik ish
Tanlov (chat sessiyasi, BUYURTMA 17 sinovidan): 2 finalist, A/B uchun.
- A: Witty McGee R9RZPy40Zzy1wNxrgQpj ("Snarky & Warm Podcast Host"): uslubga eng mos, eng tez.
- B: Arthur sfJopaWaOtauCD3HKX6Q ("Casual Conversational American", library #1).
Vazifa:
1. `work/certified/ep01v3/script_v3.txt` ni har ikkala ovoz bilan `eleven_v3` da ovozlashtiring (matnni o'zgartirmang). stability 0.35, similarity 0.80.
2. Fayllar: `work/certified/ep01v3/vo_A_witty.mp3`, `work/certified/ep01v3/vo_B_arthur.mp3`. `/with-timestamps` ishlasa, `.timestamps.json` ham saqlansin (so'z vaqtlari).
3. Uzunlik 80–100 s bo'lsin. 100 s dan oshsa, speed 1.08 bilan qayta yarating. ASR (engine/voice_check.py) ≥0.93 bo'lsin.
4. Natijani shu yerga NATIJA (22) qilib yozing. Ovozlarni o'chirmang: qolgan 7 ta 'CI test' ovozi slotlardan o'chirilishi mumkin.
## NATIJA (22) — 2026-12-12 14:25Z
- eleven_v3 /with-timestamps, stability 0.35, similarity 0.80, matn o'zgartirilmadi. Fayllar: work/certified/ep01v3/vo_A_witty.mp3 (+.timestamps.json), vo_B_arthur.mp3 (+.timestamps.json).
- Uzunlik: speed 1.0 da A 113.9 s, B 100.5 s; speed 1.08 bilan qayta — A 102.4 s, B 102.0 s (v3 speed'ni deyarli e'tiborsiz qoldiradi). 100 s dan oshgani uchun ffmpeg atempo (A ×1.029, B ×1.025) bilan 99.5 s ga keltirildi; timestamps shu koeffitsientga bo'lib moslandi (json'da tempo_factor_applied).
- ASR (voice_check, whisper base.en): A 0.983, B 0.988, rc 0; raqamlar hammasi to'g'ri eshitildi (1932, 20,000, 10,000, 50 km, 12, 9,860, 986, 10, 8.9). B "Quote:" so'zini tashlab ketgan.
- LUFS (xom VO, normallashtirilmagan): A −18.8, B −15.3 — miksda −14 ga keltirilsin.
- Ovozlar o'chirilmadi; 'CI test' slotlariga tegilmadi. Tanlov — chat.

---

# BUYURTMA 21 — YUKLASH VA O'LCHOV vidIQ O'RNIGA TO'G'RIDAN-TO'G'RI BRAUZERDA (YouTube Studio) (2026-12-12 07:20 Toshkent; Shohjahon: "Vidiq o'rniga to'g'ridan-to'g'ri brauzer ishlat, muammo qilma") — HOLAT: KUCHDA, 3 kanalga
1. YouTube'ga yuklash, rejalashtirish, sarlavha/tavsif/ko'rinishni o'zgartirish va statistika (ko'rish, "qoldi %") — FAQAT Shohjahonning Chrome'idagi YouTube Studio orqali. vidIQ video_upload / social_post_* / update_video / statistika YouTube uchun ISHLATILMAYDI. (Eski "POST FAQAT vidIQ ORQALI" bandi va producer_task v4 dagi vidIQ bandlari shu bilan bekor.)
2. Studio akkauntlari (Chrome akkaunt menyusi -> Сменить аккаунт): Red Flag Rocco = velox.int.logistics, Small Room Math = financier4241, Certified Idiots — o'z chati. Ish tugagach Studio'ni topilgan kanalga qaytaring. Parol so'ralsa — to'xtang, Shohjahonga ayting.
3. Fayl hajmi: brauzerga bir yuklashda ≤3.8 MB. Yuklashdan oldin: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -b:v <kbps> -pass 1/2 -c:a aac -b:a 64k` bilan ≤3.6 MB (30 s ≈ 880 kbps; 15 s ≈ 1800 kbps), so'ng 12 kadrni ko'z bilan qayta ko'ring (yozuvlar o'qiladimi). Asl fayl repoda qoladi.
4. "Для детей" (auditoriya) savoli — Shohjahonniki. Kanal darajasida bir marta belgilanmaguncha Studio yuklash oynasi shu savolda to'xtaydi: unga Claude javob BERMAYDI. Belgilangach — kanal standarti ishlaydi.
5. Ko'rinishni o'zgartirish video sahifasida "для детей" javobsiz bo'lsa saqlanmaydi — kontent ro'yxatidagi "Доступ" menyusidan qiling (2026-12-12 da ishladi).
6. Avtomatik ishlar (A/B/C): brauzerga yetolmasa — video yasaladi, BUYURTMA 20 tekshiruvidan o'tadi, ≤3.6 MB nusxa `queue/` ga, sarlavha/tavsif/teglar/vaqt `docs/upload_queue.md` ga yoziladi; yuklashni brauzerli sessiya (3-kanal ipi) Studio'da oldindan rejalashtiradi (bir necha kunini birdan). vidIQ'ga qaytilmaydi.
7. Qolgan hammasi o'zgarmaydi: BUYURTMA 19 jadvali, BUYURTMA 20 takror tekshiruvi, rocco.md xavfsizlik qoidalari.

# BUYURTMA 20 — HAR VIDEO YUKLASHDAN OLDIN KO'RILADI VA TAKROR TEKSHIRILADI (2026-12-12 03:30 Toshkent; Shohjahon: "kanallardagi videolarni o'zing birma-bir ko'rib keyin joyla, ahmoqlik qilma, bir xil video bo'lib qolmasin") — HOLAT: KUCHDA, BUYURTMA 19 ga qo'shiladi
Rocco va Small Room Math. vidIQ `social_post_draft_create` / `publish` dan OLDIN, har video uchun (rejalashtirilgan, hali chiqmagan postlar uchun ham — slotdan ≥60 daq oldin):
1. AVTOMATIK: `python3 -I engine/dup_check.py --channel rocco|srm --topic <kalit> --title "<sarlavha>" --text <spec> --mp4 <video>` (+ interyerda `--caps engine/interiors/post_epNN.py`). FAIL = yuklanmaydi; mavzu/sarlavha/kadr almashtiriladi. WARN = changes.md da sababi.
   Tekshiradi: mavzu kaliti `docs/channel_catalog.md` da bormi; sarlavha va ssenariy eski videolarga o'xshashmi; 12 kadr kanalning eski mp4 lariga yaqinmi; interyerda ekran yozuvlari (≥3 bir xil = FAIL) va sahna vaqt to'ri (aynan bir xil = FAIL).
2. KO'Z BILAN: skript yozgan `<video>_review.jpg` (12 kadr) ni Read bilan ochib ko'r va voice_check eshitgan matnni to'liq o'qi. changes.md qatorida "KO'RILDI:" — ekranda nima bor va kanaldagi oxirgi 3 videodan nimasi bilan farq qiladi (mavzu, hazil usuli, joy/fon, ranglar, ochilish kadri). Farq aytib bo'lmasa — yuklanmaydi.
3. ROCCO: hazil mexanikasi oxirgi 3 Rocco videosidan boshqa (masalan "bu mening o'zimniki" yoki "men allaqachon ..." kulgisi ketma-ket ikki marta yo'q). Navbat: `docs/rocco_week_2026-12-12.md` v2 (eski v1 dagi 6 ta mavzu kanalda bor edi — almashtirildi).
4. SMALL ROOM MATH: har epizodda yangi xona VA yangi ko'rinish: ekran yozuvlari, sahna ritmi, karavot/shkaf/kiyim/stul ranglari, kamera burchagi oldingi epizoddan boshqa. EP-03 dan majburiy.
5. Yuklangandan keyin `docs/channel_catalog.md` ga 1 qator (kanal | topic | sarlavha | holat). Katalogsiz keyingi tekshiruv ishlamaydi.
6. EP-02: eski versiya (4qLpgdpXTFs) dup_check FAIL edi. QAROR (2026-12-12 04:20 Toshkent; Shohjahon: "o'zing hal qil, bir xil video bo'lmasin"): QAYTA YASALDI — EP-02b `interiors/interiors_ep02b_85sqft_before_after.mp4` (30 s), dup_check WARN (faqat xona jadvali matni 0.40), kadrlar ko'rildi. BAJARILDI (2026-12-12 04:10 Toshkent, koordinator ruxsati bilan): Chrome Studio Small Room Math ga o'tkazildi, eski 4qLpgdpXTFs 'Ограниченный' (rejasiz, o'chirilmagan) qilindi; EP-02b vidIQ baea1542 orqali chiqarildi -> YouTube suJ1JnDH-Yw, Studio da 12-dek 21:00 ga rejalashtirilgani ko'rildi; Studio yana Red Flag Rocco ga qaytarildi. ESLATMA: Studio 'для детей' savoli bu videolarda javobsiz — sahifadagi tahrir saqlanmaydi; ro'yxatdagi Доступ menyusi orqali o'zgartirish ishlaydi. Auditoriya javobini Shohjahon o'zi belgilaydi.

# BUYURTMA 19 — ROCCO VA SMALL ROOM MATH KUNIGA 1 TA + RAQOBATCHI QO'LLANMASI (2026-12-12 03:25 Toshkent; Shohjahon "Ikkalasiga ham ha" — kunlik yuklashga ruxsat; 3-kanal ipi)
Qo'llanma: `docs/playbook_2026-12-12.md` (raqobatchilar, raqamlar, shablonlar). Shohjahon: "Man nima xohlashim emas, odamlarga nima yoqishi muhim" — har qaror tomoshabin dalili bilan. BUYURTMA 14 ning Rocco "haftasiga 2" qismini BEKOR qiladi; qolgani kuchda.
1. ROCCO — KUNIGA 1 TA (B ishi, ~15:17 Toshkent; oldingi Rocco videosidan ≥20 soat; bir kunda 2 ta EMAS). Shakl oilasi o'sha: "firibgar yozadi → Rocco/Penny anqovlik qiladi → FIRIBGAR YUTQAZADI". 7 kunlik navbat:
   - A "oq tasma meme" 10–15 s (3 ta): kadrning tepa ~25% oq, qora qalin 2 qator (firibgarning aniq gapi yoki natija) + 1–2 emoji; pastda Rocco/Penny yuzi; loop.
   - B hozirgi shakl 25–30 s (2 ta): 0-kadr = firibgar jumlasi (visual_hook.md).
   - C "Penny/keksa odam firibgarni aldaydi" ~20 s (2 ta).
   Navbat: A, B, A, C, B, A, C. Tayyor ssenariylar: `docs/rocco_week_2026-12-12.md` (1-kundan boshlab shu tartibda). Sarlavhada natija: "Scammer Gets Scammed by…", "…and It Backfired", aniq summa/narsa; ≤50 belgi. rocco.md xavfsizlik qoidalari va qc_gate o'zgarmaydi.
2. SMALL ROOM MATH — kuniga 1 ta, render tayyor bo'lsa (oraliq ≥24 soat; tayyor bo'lmasa o'tkazib yuboriladi, ikkitasi birga chiqmaydi). EP-03 dan: 0-kadr = tartibsiz "OLDIN" holati + odam siluetlari + muammo ("3 kids, 1 tiny room"); sarlavha odam/hikoya bilan ("He Was Tired of His Tiny Room, So…"); uzunlik navbat bilan 30 s va 55–60 s; oxirida OLDIN/KEYIN. Chat (Trade) tasdiqlashi kuchda.
3. Did qoidalari sinovga: "musiqa yo'q" — har shaklda 1 ta musiqali variant (YouTube Audio Library, toza litsenziya); ovoz A/B. G'olib — "qoldi %" bo'yicha.
4. O'lchov: har video 48 soatda Studio "qoldi %" + ko'rish → docs/results.md. 2026-12-19 da yakun: g'olib shakl qoladi, qolganlari to'xtaydi.
5. Certified Idiots — bu buyurtma tegmaydi (o'z loyihasi).

# BUYURTMA 17 — Certified Idiots: JONLI amerikalik ovoz sinovi (2026-12-12, eng ustuvor) — HOLAT: BAJARILDI 2026-12-11 22:15Z (vazifa sessiyasi)

Shohjahon EP-01 ovozini rad etdi: "AI ekanligi bilinmasin, haqiqiy odamdek, hazilkash amerikalik, amerikaliklarga yoqimli ovoz".
Brian + eleven_multilingual_v2 endi ISHLATILMAYDI.

## Vazifa (ElevenLabs API, ELEVENLABS_API_KEY)
1. Model: `eleven_v3` (audio teglar bilan). Agar v3 mavjud bo'lmasa, `eleven_multilingual_v2`, lekin natijada aytib o'tilsin.
2. Nomzod ovozlar:
   - Standart: Chris (iP95p4xoKVk53GoZ742B), Will (bIHbv24MWmeRgasZH58o), Roger (CwhRBWXzGAHq8TQ4Fs17), Eric (cjVigY5qzO86Huf0OWal), Liam (TX3LPaxmHKxFdv7VOQHJ).
   - Voice Library: `GET /v1/shared-voices?search=<q>&language=en&accent=american&sort=usage_character_count_1y&page_size=10`,
     q = "comedian", "funny storyteller", "conversational american", "podcast host".
     Erkak, conversational/narrative, yuqori foydalanishli 4 tasini tanlab, `POST /v1/voices/add/{public_owner_id}/{voice_id}` bilan qo'shing.
3. Har bir ovoz uchun bir xil SINOV matni (v3 teglar bilan), stability 0.3–0.4 ("Creative"/"Natural"):

[casual] Okay. So. In nineteen thirty-two, Australia declared war... [pause] on birds. [chuckles] Not a metaphor. Actual birds. Emus.
[deadpan] The army showed up with two machine guns and ten thousand bullets. [beat] The emus showed up with... legs.
[laughs] And — spoiler alert — the birds won.
[sarcastic] Give it up for Major Meredith, everybody. Certified Idiot. Eight point nine out of ten.

4. Fayllar: `work/certified/voice_test/<nom>_<voice_id>.mp3` + `work/certified/voice_test/README.md` (har ovoz: nomi, id, manba, model, davomiyligi, qisqa izoh).
5. Agar 1 ta sinov ovozi ham yaratilmasa, sababi natijaga yozilsin. Hech narsa jim o'tkazib yuborilmasin.
6. Boshqa Certified Idiots ovozlarini HALI qayta qilmang: Shohjahon ovozni tanlagach, BUYURTMA 18 keladi.

## NATIJA (17) — 2026-12-11 22:15Z
- Model eleven_v3 MAVJUD va ishlatildi (stability 0.35, similarity 0.80). 9/9 sinov yaratildi: `work/certified/voice_test/` + README.md (id, manba, davomiylik 24.5–32.9 s, ASR 0.93–1.00, LUFS).
- Standart: Chris, Will, Roger, Eric, Liam. Library (qo'shildi, 'CI test <ism>'): Arthur sfJopaWaOtauCD3HKX6Q (Casual Conversational American, 160M belgi/yil), Mike vDchjyOZZytffNeZXfZK (Podcast Host), Matt Q1QcmfZPmFDVUWmzASdy (Dramatic Radio Podcast Host), Witty McGee R9RZPy40Zzy1wNxrgQpj (Snarky & Warm Podcast Host). 'comedian' qidiruvi 0 natija; 'funny storyteller' — faqat keksa personaj ovozi, olinmadi.
- Ovoz slotlari 15/30; kredit ~57K→~61K/131K. Boshqa CI ovozlari qayta qilinmadi — BUYURTMA 18 kutilmoqda (Shohjahon tanlaydi).

## QO'SHIMCHA (2026-12-12 03:20 Tashkent, Shohjahon tasdiqlagan): uslub = Deadpool RUHIDA
- Ovoz kinoyali, tez, deadpan bo'lishi va tomoshabinga to'g'ridan-to'g'ri gapirishi (fourth wall) kerak. Iloji boricha tabiiy, robotga o'xshamasin.
- Ryan Reynolds ovozini klonlamang va imitatsiya qilmang. Library'dan "Ryan/Deadpool" nomli ovozlarni olmang.
- Library qidiruvi uchun qo'shimcha so'rovlar: "sarcastic", "deadpan", "witty narrator", "comedic narrator". Tavsifida shu so'zlar bor erkak ovozlar ustun.
- 7-band: sinov matnidan keyin eng mos 4 ovoz bilan (2 ta library sarcastic/comedic + Chris + Will) TO'LIQ EP-01 v3 matnini ovozlashtiring:
  `work/certified/ep01v3/script_v3.txt` (v3 teglari bilan).
  Fayllar: `work/certified/ep01v3/vo_<nom>.mp3`. Imkon bo'lsa `/with-timestamps` + `.timestamps.json` ham bo'lsin. v3 qo'llamasa, faqat mp3 yetadi.
  stability 0.3 ("Creative"). Uzunlik 80–100 s bo'lsin. 100 s dan uzun chiqsa, speed 1.08 bilan qayta yarating.
- Yakuniy tanlovni chat sessiyasi qiladi.
- YANGILANISH (Shohjahon: "men nima xohlashim emas, odamlarga nima yoqishi muhim"): mezon = amerikalik tomoshabin. ElevenLabs ma'lumotiga ko'ra eng ommabop stok ovozlar (Brian, Adam, Liam) Shorts'da "AI ovozi" deb tanilgan. Shuning uchun ular CHIQARILADI (Liam ro'yxatdan olinsin).
  Afzallik: haqiqiy odamga o'xshagan, suhbatdosh, o'rta tembrli, kinoyali library ovozlari (OverSimplified kabi inson-narrator uslubi). Library'dan 4 o'rniga 5 ovoz olinsin.


---

# BUYURTMA 16 (2026-12-11 20:35Z / 12-dek 01:35 Toshkent) — CERTIFIED IDIOTS OVOZLARI — HOLAT: BAJARILDI 2026-12-11 21:45Z (12-dek 02:45 Toshkent)
Shohjahon (2026-12-11): "ovoz matnlarini repoga docs/night_order.md ga buyurtma qilib yoz: har epizod uchun matn, ovoz tavsifi va fayl nomi. Ovozni Code sessiyasi yasab, repoga qo'yadi."
Kim bajaradi (producer_task v4: "chatlar yozgan yangi buyurtma ustun" — 12-dek 04:17Z yoki 10:17Z yurishida): ElevenLabs kaliti bor Code/vazifa sessiyasi (Default muhit). Kanal: "Top Certified Idiots" (@CertifiedIdiots40), inglizcha.
SHOSHILINCH: EP-01 birinchi. U 12-dek 10:00 ET (15:00Z) ga rejalashtirilgan — ovoz `media` da **12-dek 11:00Z dan kechikmasin** (render + yuklashga vaqt kerak). Qolganlari shoshilinch emas.

## Ovoz tavsifi (hamma epizodlar uchun BIR XIL ovoz)
- Erkak, amerikacha ingliz, 30–45 yosh, chuqur va iliq. Uslub: sovuqqon, masxaraomuz hikoyachi ("deadpan sarcastic documentary narrator"), go'yo do'stiga bema'ni voqeani aytayotgandek. Baqirmaydi, reklama ohangi yo'q.
- Temp: ~155–165 so'z/daqiqa. Har gapdan keyin qisqa pauza. "Spoiler:", "Certified.", "Round two." kabi zarbalardan OLDIN 0.4–0.6 s pauza, zarba so'zi past va quruq.
- Savol ohangi faqat oxirgi "Who's the bigger idiot..." gapida. "Comments." — bitta quruq so'z.
- Raqamlar matnda so'z bilan yozilgan — o'zgartirma. Matnni O'ZGARTIRMA (faktlar manbali).
- ElevenLabs: model eleven_multilingual_v2 (yoki v3 bo'lsa v3), stability ~0.40, similarity ~0.80, style ~0.35, speaker boost on. Ovozni tanlab, voice_id ni shu faylga yoz va hamma epizodda shuni ishlat.
- Format: mp3 44.1 kHz 128 kbps. Iloji bo'lsa `/with-timestamps` endpoint bilan — so'z vaqtlari JSON ni ham saqla (render subtitrlarni aniqroq qo'yadi).

## Qo'shimcha tekshiruv (faqat hisobot, hech narsa o'zgartirma)
- Buffer (Certified Idiots'ning O'Z akkaunti, kalit env BUFFER_CI_API_KEY): `python3 -I engine/buffer_post.py channels --key-env BUFFER_CI_API_KEY --org auto` → kanallar (nomi, servis, id) va organization id. @CertifiedIdiots40 YouTube ko'rinishi kerak. `--org auto` xato bersa, Buffer GraphQL'da account→organizations so'rovini to'g'rilab, id ni yoz. Rocco kaliti (BUFFER_API_KEY) ga TEGMA.
- Gemini: env `Gemini_API_Key` (yoki GEMINI_API_KEY), host generativelanguage.googleapis.com ochildi (2026-12-11 21:00Z). Modellar ro'yxati + bitta 9:16 rasm sinovi ("a smug cartoon emu wearing a WWI army helmet saluting, 3D animated film style, vertical 9:16, no text") → `work/certified/test/gemini_test.png`. Xato bo'lsa — aniq matnini yoz.
- Natijalarni NATIJA (16) ga yoz.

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


## NATIJA (16) — vazifa sessiyasi, 2026-12-11 21:20–21:45Z
- Ovoz: **Brian** `nPczCjzI2devNBz1zQrb` (premade; erkak, amerikacha, o'rta yosh, chuqur) — hamma epizodda shu. eleven_multilingual_v2, stability 0.40, similarity 0.80, style 0.35, speaker boost; mp3 44.1 kHz 128 kbps, `/with-timestamps` → `<nom>.timestamps.json` (so'z vaqtlari `words` + xom `alignment`). Matn o'zgartirilmagan.
- Davomiylik (oxirgi so'z timestamps'da bor — kesilmagan): EP-01 93.9 s (speed 1.1; 1.0 da 101.9 s edi), EP-02 72.0 s, EP-03 73.0 s, EP-04 71.7 s, EP-06 70.0 s (speed 1.1); EP-05 76.7 s, EP-08 72.9 s, EP-10 72.2 s (speed 1.0; 1.1 da 66–68 s edi).
- Balandlik xom ovozda ≈ −24 LUFS — render/mux'da −14 LUFS ga ko'tarilsin. ElevenLabs qoldig'i ≈ 66K / 131K belgi.
- Buffer CI: org `6b1c648efb7c609491309750` ("My organization"; `--org auto` ishladi), kanal `6b1c651d5ead0a865d9cb047` "Top Certified Idiots" (youtube).
- Gemini: modellar ro'yxati 200 (70 model; rasm: gemini-2.5-flash-image, gemini-3-pro-image(-preview), gemini-3.1-flash-image(-preview), gemini-3.1-flash-lite-image). Rasm sinovi YIQILDI: 429 "generate_content_free_tier_requests, limit: 0" (gemini-3.1-flash-image va 2.5-flash-image) — Free tier'da rasm modeli kvotasi 0; billing yoqilishi kerak. gemini_test.png yo'q.
- EP-07, EP-09 qilinmadi (buyurtma bo'yicha).

# BUYURTMA 4 (2026-11-21 03:30) — HOLAT: BAJARILDI 2026-11-21 10:05 Toshkent
Shohjahon (03:28): "hali joylanmagan hamma videolarni boshqattan YANGI BUCK bilan qilib chiqasan; boshqa chatda yangi Buck yasalyapti."
SHART (boshlash): yangi Buck kutubxonasi repoda paydo bo'lsa — `media` da assets/buck3d_*.tar ga yangi commit (yangi fayl, masalan buck3d_v3.tar, yoki buck3d_v2.tar almashtirilgan; `git log -1 --format=%ci -- assets/` 2026-11-21 03:30 dan keyin) YOKI shu faylda Shohjahon/chat "BUCK TAYYOR" deb yozgan bo'lsa. Shart bajarilmagan bo'lsa — bu buyruqni o'tkazib yubor (odatdagi rejim), keyingi ishga tushishda yana tekshir.
1. Dvigatel yangi kutubxonani olishini ta'minla: yangi nom bo'lsa engine/make_video.py BUCK3D_LIBS ro'yxatining boshiga qo'sh (talk kutubxonasi bo'lsa — u ham). Qisqa sinov render: natija JSON "buck3d" yangi versiyani ko'rsatsin; 4–6 kadrni Read bilan ko'r (Buck kadrdan chiqmaydi, raqam/subtitrni yopmaydi, lab-qimirlash).
2. HALI CHIQMAGAN postlarni (getScheduledPosts bilan tekshir — chiqib bo'lganlariga TEGMA) chiqish vaqti bo'yicha tartibda qayta render qil. Holat 03:30 dagi ro'yxat (Metricool id: YT / IG):
   - 21-noy 10:00 ET twenty_secrets — 435060150 / 435716081 — spec work/remake_2026-11-20/r3_twenty_secrets.json
   - 21-noy 13:00 ET giftcard_myth — 435060242 / 435716104 — r4_giftcard_myth.json
   - 21-noy 16:00 ET gate_story — 435060376 / 435716122 — r5_gate_story.json
   - 21-noy 19:00 ET subscriptions — 435035715 / 435716142 — work/2026-11-20b/s01_subscriptions.json
   - 22-noy 10:00 ET airport_cap — 436158013 / 436158099 — work/2026-11-22/s1_airport.json (xarita: work/pilot_map/map_insert.py --from 36 --to 34 --label "" --title "JFK · LGA · NEWARK" --secs 5 --theme ocean → /tmp/fin/broll/nyc_map.mp4)
   - 22-noy 13:00 ET bf_vs_cm — 436158072 / 436158149 — work/2026-11-22/s2_bfcm.json
   - (20-noy 19:00 ET costco_case 435052219 / 435716038 — bu buyruq vaqtida allaqachon chiqqan bo'lishi mumkin; chiqmagan bo'lsa — r2.)
   Har spec'ga yangi qoida bo'yicha "bg" (producer_task 3a, engine/pixabay_bg.py) qo'sh; spec'dagi /tmp b-roll yo'llari yo'q bo'lsa — qayta yasab/yuklab ol yoki o'sha sahnadan "broll" ni olib tashla. Matn, raqam va ovoz O'ZGARMAYDI (TTS kesh bo'lmasa — qayta generatsiya, voice_check ≥0.86).
3. QC: −14 LUFS, check.py --platform shorts 0 FAIL, blackdetect 0, fayl ≤90 MB, 6–8 kadr.
4. Yangi nom bilan push (masalan <eski_nom>_b2.mp4; eskisini o'chir), raw URL 200 bo'lgach Metricool updateScheduledPost — YT va IG postlari, VAQT, sarlavha va matn o'zgarmaydi (faqat media; matnga "Footage: Pixabay (...)" qo'shish mumkin). Javobdagi yangi id larni shu yerga yoz.
5. Slotgacha 60 daqiqadan kam qolgan post — tegma (eski versiya chiqadi), NATIJA ga yoz.
6. O'zbekcha Reellar (finansist424) allaqachon chiqqan — qayta qo'yilmaydi. Bundan keyingi barcha videolar faqat yangi Buck bilan.
7. HOLAT ni "BAJARILDI <vaqt>" qil, NATIJA yoz, Shohjahonga xabar (PushNotification): nechta video yangilandi, qaysilari ulgurmadi.

## BUCK TAYYOR (chat, 2026-11-21 10:55 Toshkent)
Yangi Buck kutubxonasi `media` da: `assets/buck3d_v3.tar` (226 kadr: 12 kayfiyat x 15 + flip 11 / bonk 23 / dodge 12) va `assets/buck3d_v3_talk.tar` (540 kadr: har kayfiyat uchun _t1/_t2/_t3). 800 px WebP, oyoq chizig'i 0.86 (v2 bilan bir xil).
- Dvigatel allaqachon yangilangan (engine/make_video.py: BUCK3D_LIBS boshida "v3", talk `buck3d_v3_talk.tar`, b3_feet v3 = 0.86). Chatda tekshirildi: buck3d_ready() -> ver "v3", talk True; mascot3d_patch happy/smug/shocked/point/dizzy + talk 1-3 to'g'ri chiqdi. To'liq video render (ovoz bilan) chatda sinalmagan — 1-banddagi qisqa sinovni baribir qil.
- Yangi Buck KENGROQ: o'ng qo'lida (kadrda chapda) skipetr, "happy" da chap qo'li tepada. "corner" holatda skipetr yoki qo'l sarlavha/raqamni yopmasligini kadrlarda tekshir; yopsa mascot "pos" ni almashtir yoki o'sha sahnada boshqa kayfiyat ol.
- "shocked", "dodge", "bonk" da monokl zanjirida osilib turadi (ataylab). "flip" o'rta kadrlarida Buck kadr tepasidan qisman chiqadi (v2 dagidek).
- Ma'lum zaifliklar: kadrlar CPU da 24 namuna bilan chizilgan (GPU qayta render keyin); gapirish variantlari faqat og'iz sohasini almashtirib yig'ilgan.
- Model va rig fayllari faqat maxfiy repoda (buck-private/rig_v1). Bu repoga QO'YILMAYDI.

## NATIJA (4) — vazifa sessiyasi, 2026-11-21 09:35–10:05 Toshkent
- Dvigatel o'zgartirilmadi (chat allaqachon v3 ni BUCK3D_LIBS boshiga qo'ygan). Natija JSON "buck3d": "v3", talk bor. 1-render (twenty_secrets) kadrlari Read bilan ko'rildi: corner Buck skipetri sarlavha/raqamni yopmaydi, Buck kadrdan chiqmaydi.
- 6/6 chiqmagan post qayta render qilindi (Buck v3 + Pixabay "bg"; matn/raqam/sarlavha/vaqt o'zgarmadi; tavsifga "Footage: Pixabay (...)" qo'shildi). TTS kesh yo'q edi → qayta generatsiya, voice_check hammasi ≥0.86. QC: −14.0..−14.2 LUFS, shorts 0 FAIL, blackdetect 0, fayl 43–52 MB.
  | video | slot ET | yangi fayl | voice | YT id | IG id |
  |---|---|---|---|---|---|
  | twenty_secrets | 21-noy 10:00 | 2026-11-21_twenty_secrets_b3.mp4 | 0.908 | 436377479 | 436377496 |
  | giftcard_myth | 21-noy 13:00 | 2026-11-21_giftcard_myth_b3.mp4 | 0.973 | 436378496 | 436378508 |
  | gate_story | 21-noy 16:00 | 2026-11-21_gate_story_b3.mp4 | 0.993 | 436378556 | 436378566 |
  | subscriptions | 21-noy 19:00 | 2026-11-20_subscriptions_b3.mp4 | 0.886 | 436383121 | 436383138 |
  | airport_cap | 22-noy 10:00 | 2026-11-22_airport_cap_b3.mp4 | 0.945 | 436383180 | 436383197 |
  | bf_vs_cm | 22-noy 13:00 | 2026-11-22_bf_vs_cm_b3.mp4 | 0.983 | 436383257 | 436383285 |
- Ulgurmaganlar: yo'q (eng yaqin slot 21-noy 10:00 ET edi — ~10 soat qolgan). costco_case 20-noy 19:00 ET da chiqib bo'lgan (getScheduledPosts da yo'q) — tegilmadi.
- Fonlar: twenty — padrinan, asabovebelowloa, Dimitri_K; giftcard — tommyvideo, xBriantcx, JawadAliKhan; gate — Coverr-Free-Footage, wserrano, Martin_Grabo; subscriptions — Coverr-Free-Footage, QuinceCreative; airport va bfcm — avvalgi kliplar (o'sha mualliflar).
- Shu ishda yangi 2 Short (22-noy 16:00/19:00 ET) ham faqat v3 bilan yasaldi; o'zbekcha 2 Reel (finansist424) — v3.

# BUYURTMA 3 (2026-11-20 21:15) — HOLAT: BAJARILDI 2026-11-20 20:50 Toshkent
Shohjahon (20:30): "hozir tashla namunani" — O'ZBEKCHA NAMUNA. Soatga qaramay BIRINCHI bajariladi; qisqa ish (bitta render), keyin odatdagi rejim davom etadi.
1. ElevenLabs 200 ekanini tekshir.
2. `work/uz_test/giftcard_uz.json` ni render qil → `work/uz_test/giftcard_uz.mp4` (spec tayyor: o'zbekcha matn, "buck_voice": {"variant":"D","model":"eleven_v3"}; vizual chat sessiyasida sinalgan). Matn va raqamlarni o'zgartirma.
3. Xato bo'lsa tartib bilan sinab ko'r va har birini NATIJA ga yoz: (a) eleven_v3 /with-timestamps bermasa — dvigatelda vaqt belgisiz yo'l bormi (bo'lmasa subtitrni jumla uzunligiga teng taqsimlash bilan chiqadigan kichik tuzatish kirit); (b) v3 da "speed"/"style" sozlamasi rad etilsa — settings ni olib tashla; (c) v3 umuman ishlamasa — TO'XTA: Kokoro yoki boshqa ovoz bilan chiqarma, sababini yoz.
4. Tekshir: kadrlar (har 3 s), uzunlik ≤45 s, −14 LUFS atrofida, check.py --platform reels. voice_check o'zbekcha uchun ISHLAMAYDI — o'tkazib yubor.
5. mp4 ni push qil (work/uz_test/ ichida qoladi — repo ildiziga emas, YouTube'ga QO'YILMAYDI, Instagram'ga ham QO'YILMAYDI). Shohjahonga xabar (SendUserMessage bo'lsa, fayl bilan — SendUserFile): "O'zbekcha namuna tayyor — talaffuzni eshitib baholang" + raw URL: https://raw.githubusercontent.com/financier-videos/financier-videos/media/work/uz_test/giftcard_uz.mp4
6. Shu fayl HOLAT ni "BAJARILDI <vaqt>" qil va NATIJA ni yoz (model, uzunlik, so'z vaqt belgilari ishladimi, lab-qimirlash bor-yo'qligi, eshitishda sezilgan narsa bo'lsa — yo'q, sen eshita olmaysan: faqat texnik natija).

## NATIJA (3)
Sessiya 2026-11-20 20:34–20:50 Toshkent (rejalashtirilgan vazifa). ElevenLabs 200.
- Model: eleven_v3, Buck D (Wisecracker), "settings": {"speed": 1.0} QABUL QILINDI (rad etilmadi). Natija JSON: buck_voice "elevenlabs:Buck D (Wisecracker)/eleven_v3", buck3d v2, cinema true.
- /with-timestamps v3 da ISHLAYDI (alignment qaytadi) — subtitrlar so'zma-so'z (kadrlarda tasdiqlandi).
- XATO TOPILDI VA TUZATILDI: v3 "previous_text"/"next_text" ni rad etadi (400 unsupported_model) — dvigatelning qayta urinishi faqat settings'ni olib tashlardi, shuning uchun har jumla yiqilardi. engine/make_video.py el_speak: model eleven_v3 bo'lsa prev/next yuborilmaydi (inglizcha multilingual_v2 ga ta'sir yo'q).
- Uzunlik 38.4 s (≤45). Sahnalar: 6.5/3.7/9.0/3.5/6.8/5.2/3.8 s; buzuq take belgisi yo'q (11–15 belgi/s).
- Ovoz: −14.0 LUFS, true peak −2.2 dBTP, stereo. blackdetect: 0. check.py --platform reels: 13 tekshiruv, 0 FAIL (faqat "subtitles none" WARN).
- Kadrlar (har 3 s): vs → "?" maket → $0 ochiladi; Buck drop_in, 43% / $244 / $27 MLRD stat, bonk; o'zbekcha matn sig'adi, Buck raqam/subtitrni yopmaydi.
- Lab-qimirlash: talk kutubxonasi yuklandi (90 ta *_t1_* kadr) → og'iz nutq energiyasiga moslashadi (texnik jihatdan yoqiq; eshitib/ko'rib baholash Shohjahonda).
- voice_check o'tkazilmadi (o'zbekcha uchun ishlamaydi). Talaffuzni men eshita olmayman.
- Fayl: work/uz_test/giftcard_uz.mp4 (31 MB). YouTube/Instagram'ga QO'YILMADI.

# [arxiv] BUYURTMA 2 (2026-11-20 07:25) — BAJARILDI 2026-11-20 08:05
Shohjahon (07:15 va 07:22 Toshkent): "videolarni boshqattan yasa"; "bugun qo'yiladigan videolarni ham ko'rib chiq, eng zo'ri qilib tayyorlab joylashtir; grafika, video va ovoz eng yaxshi holatda bo'lsin". Sabab: tungi 5 video bir xil fonda va bir xil skeletda chiqqan. Bu buyurtma soatga qaramay BIRINCHI bajariladi. `docs/producer_task.md` QAT'IY CHEGARALARI va XILMA-XILLIK QOIDASI amal qiladi.

## 1. Render (spec'lar tayyor, chat sessiyasida zaxira ovoz bilan sinovdan o'tgan: `work/remake_2026-11-20/`)
Tartib — chiqish vaqti bo'yicha (eng yaqin slot birinchi):
| # | Spec | Yangi fayl | Sarlavha (≤50) | Format / theme | Almashtiriladigan Metricool posti (slot ET) |
|---|---|---|---|---|---|
| 1 | r6_trillion61.json | 2026-11-20_trillion61_v2.mp4 | (o'zgarmaydi) | raqam hikoyasi / royal | 434764903 (11-20 10:00) |
| 2 | r1_fee_guess.json | 2026-11-20_fee_guess.mp4 | Guess What a 1% Fee Costs You | taxmin o'yini / ember | 435015671 (11-20 13:00) |
| 3 | r7_turkeyflights.json | 2026-11-20_turkeyflights_v2.mp4 | (o'zgarmaydi) | vs / ocean | 434764979 (11-20 16:00) |
| 4 | r2_costco_case.json | 2026-11-20_costco_case.mp4 | The $4.99 Chicken Mystery | detektiv / noir | 435015740 (11-20 19:00) |
| 5 | r3_twenty_secrets.json | 2026-11-21_twenty_secrets.mp4 | 3 Secrets Hiding on a $20 Bill | sanoq / royal | 435023630 (11-21 10:00) |
| 6 | r4_giftcard_myth.json | 2026-11-21_giftcard_myth.mp4 | Gift Cards Feel Like Free Money | afsona vs haqiqat / mint | 435023666 (11-21 13:00) |
| 7 | r5_gate_story.json | 2026-11-21_gate_story.mp4 | Sorry, No Seat. Is That Legal? | "sen shu yerdasan" hikoyasi / ocean | 435023719 (11-21 16:00) |
- r6 b-roll: `mkdir -p /tmp/fin/broll && cp work/t1_61/*_seg.mp4 /tmp/fin/broll/`.
- 5-qator (royal) 1-qator bilan bir xil theme — ular ketma-ket emas, lekin xohlasang r3 ni "noir"/"vault" ga almashtirma: r2 noir. Qoldir.
- Fakt va raqamlarni o'zgartirma (manbalar `docs/script_bank.md`). Texnik tuzatish mumkin (vaqtlar, sfx, speed).
- SIFAT NAZORATI har videoga (producer_task A-h) + QO'SHIMCHA: (a) har 2 s dan kadr ol — qora siluet Buck yo'q, sticker/Buck/stat bir-birini yopmaydi, subtitr manba qatoriga tegmaydi (tegsa o'sha sahnada "show_source" ni qo'shni sahnaga ko'chir); (b) OVOZ: har jumlani tekshir — "timings" dagi sahna uzunligi so'z soniga mos kelmasa (≈0.33 s/so'z dan 40% ko'p) bu buzuq TTS take: keshdan o'chirib qayta render; mean −20..−12 dB, max ≤ −1 dB, 2 kanal; (c) ≤40 s (oshsa speed 1.15); (d) "buck_voice" faqat elevenlabs, "cinema": true, "buck3d": "v2". O'tmagan video CHIQARILMAYDI — eski post o'z holicha qoladi.

## 2. Joylash — YANGI POST EMAS, mavjud postni yangilash
Har video uchun: push (raw URL 200) → Metricool updateScheduledPost bilan o'sha post id sida media ni yangi raw URL ga, sarlavha/tavsifni yangisiga almashtir (vaqt o'zgarmaydi) → getScheduledPosts bilan media haqiqatan yangilanganini tekshir. updateScheduledPost ishlamasa yoki media yangilanmasa: YANGI post yaratma (bitta slotda ikki video bo'lib qoladi) — eski post qoladi, NATIJA ga "almashtirilmadi" deb yoz va Shohjahonga xabarda ayt (u Metricool'da o'zi almashtiradi yoki eski postni o'chiradi).
Tavsif: 1-qator izoh savoli (r1 "Did you guess it?", r2 "What did YOU leave with last time?", r3 "Which one did you already know?", r4 "How much is hiding in yours?", r5 "Cash or seat?"), keyin "Sources:" to'liq nom+sana, "Not financial advice. For education and entertainment.", "Buck is our original character.", 3 hashtag.

## 3. Yakun
Eski 2026-11-20_{fee64k,costco,copier,giftcards,overbooking,trillion61,turkeyflights}.mp4 fayllarini Metricool yangilangani tasdiqlangandan KEYIN o'chir. Playbook 9-bo'lim (format/emotsiya/theme/ochilish bilan), script_bank, growth_log (1 yozuv: yangi videolar eskisidan nimasi bilan farq qiladi) ni yangila. Shu fayl HOLAT ni "BAJARILDI <vaqt>" qil, NATIJA ni to'ldir. Shohjahonga ≤6 qator xabar.

## NATIJA
Sessiya 2026-11-20 07:25–08:05 Toshkent. ElevenLabs 200 (Buck D). 7/7 render QC dan o'tdi (elevenlabs, buck3d v2, cinema, stereo, mean −18.3..−18.6 dB, max ≤ −1.4 dB, ≤40 s) va 7/7 Metricool posti updateScheduledPost bilan almashtirildi (yangi media fayli, vaqt o'zgarmadi; getScheduledPosts bilan tasdiqlandi; yangi post yaratilmadi). Eski 7 mp4 o'chirildi.
| # | Fayl | Davomiylik | Yangi Metricool id | Izoh |
|---|---|---|---|---|
| 1 | 2026-11-20_trillion61_v2.mp4 | 36.9 s | 435051986 | 1-render 40.9 s + buzuq take ("$16.6 billion", 7.6 belgi/s) → say so'z bilan, tempo 1.08, max_pause 0.45 |
| 2 | 2026-11-20_fee_guess.mp4 | 34.1 s | 435052161 | chart yorlig'i subtitrga yaqin (o'qiladi) |
| 3 | 2026-11-20_turkeyflights_v2.mp4 | 35.7 s | 435052137 | "Ow. Worth it." 1.9 s — pauzali luqma, tabiiy |
| 4 | 2026-11-20_costco_case.mp4 | 33.9 s | 435052219 | stat "$40M" — ovozda "$30 to $40 million" |
| 5 | 2026-11-21_twenty_secrets.mp4 | 33.4 s | 435060150 | — |
| 6 | 2026-11-21_giftcard_myth.mp4 | 28.8 s | 435060242 | — |
| 7 | 2026-11-21_gate_story.mp4 | 29.2 s | 435060376 | 180/185 o'rindiq — illyustratsiya (tavsifda aytildi) |


## 1-BUYURTMA NATIJASI (arxiv, 2026-11-20 tun)
Sessiya 2026-11-20 06:40–07:45 Toshkent. ElevenLabs 200 (Buck D). Lip-sync kutubxonasi repoda bor edi (assets/buck3d_v2_talk.tar) — barcha videolarda ishlatildi; "buck3d": "v2", "cinema": true; qora siluet yo'q; mean −18.1..−18.7 dB, stereo. Costco narxi WebSearch: 2026 manbalarida $4.99 — n2 qoldi.
- n1 2026-11-20_fee64k.mp4 — 29.0 s — 2026-11-20 13:00 ET — Metricool 435015671 — lip-sync bor.
- n2 2026-11-20_costco.mp4 — 34.6 s — 2026-11-20 19:00 ET — Metricool 435015740 — lip-sync bor.
- n3 2026-11-20_copier.mp4 — 37.1 s (1-render 40.2 s: buzuq TTS take keshdan o'chirildi, qayta render) — 2026-11-21 10:00 ET — Metricool 435023630 — lip-sync bor.
- n4 2026-11-20_giftcards.mp4 — 27.3 s (1-render 31.8 s: oxirgi jumla buzuq take, qayta render) — 2026-11-21 13:00 ET — Metricool 435023666 — lip-sync bor.
- n5 2026-11-20_overbooking.mp4 — 26.1 s — 2026-11-21 16:00 ET — Metricool 435023719 — lip-sync bor. Kichik kamchilik: 3-sahnada 3 qatorli subtitr manba qatoriga tegadi (o'qiladi).
- 6-band: trillion61 (39.7 s) va turkeyflights (35.0 s) v2 + lip-sync bilan qayta render qilinib, xuddi shu fayl nomlari bilan repoda almashtirildi. QAYTA POST QILINMADI. DIQQAT: Metricool videoni o'z serveriga ko'chirgan, shuning uchun 434764903 / 434764979 postlari eski versiyani chiqaradi (yangilash uchun Metricool'da media almashtirish kerak).

## BUYURTMA 5 — TREND: GTA 6 (chat Trade, 2026-11-21 14:56 UTC) — HOLAT: OCHIQ, muddat 2026-11-23 15:00 UTC (48 soat; kech qolsa bekor)
Nega: hozir YouTube'dagi eng katta mavzu (docs/trend_radar.md, SKAN 20:00). O'yin kadri, logotip, personaj rasmi, musiqa ISHLATILMAYDI — faqat o'z animatsiya, raqam grafikasi.
YANGILANDI: tayyor ssenariylar docs/script_bank.md T-01…T-05 (yangi tuzilmalar, sahnama-sahna tasvir rejasi) — pastdagi 1–5 o'rniga O'SHALARNI ishlat.
FINANCIER (keyingi bo'sh slotlar, sprint chelagi "trend", kuniga ≤2, ketma-ket emas):
 1. MIKRO 8–12 s: "$3.79 Billion in ONE Day" — birinchi kun savdosi, bitta taqqos (GTA V 2013: $800M).
 2. 25–30 s: "GTA 6 Made More in a Day Than…" — $3.79B vs GTA V $800M; 32.5M nusxa oldindan; "bu savdo bahosi, foyda emas" jumlasi shart.
 3. 25–30 s: "32.5 Million Copies Before Launch" — oldindan sotuv rekordi + 13 yillik kutish (GTA V 2013 → 2026).
 Manba satri: "Source: Take-Two Interactive press release, Nov 20, 2026". Byudjet/foyda mish-mishlari YO'Q. Sarlavhada raqam.
ROCCO (Buffer, vidIQ Rocco profili):
 4. "GTA 6 on PC? It's a Trap" — qizil bayroq: PC/mobil versiya yo'q; himoya qadami: faqat rasmiy konsol do'koni.
 5. "Free GTA 6 Key = Stolen Account" — bepul kalit/keygen; himoya: hech narsa yuklamaslik, 2 bosqichli himoya. Manba: McAfee, NordVPN ogohlantirishlari (2026-11). Hujum usuli ko'rsatilmaydi.
O'lchov: results.md da "trend" belgisi, 72 soatda odatdagi Shortlar bilan solishtiruv.

## BUYURTMA 6 — KO'RINISH XILMA-XILLIGI (chat Trade, 2026-11-21 15:29 UTC) — HOLAT: OCHIQ, ENG YUQORI USTUVORLIK (yangi video yasashdan OLDIN)
Shohjahon 20:26: "videolar yana bir xil: yozuvlar, grafikalar, lavhalar, stillar". To'liq qoida va dalil: docs/looks.md, docs/looks_evidence_2026-11-21.jpg.
1. Dvigatelga `spec["look"]` qo'sh (Rocco "style" kabi tarmoq): birinchi navbatda 3 ta — **paper, fullbleed, split**; keyin chalk, receipt, neon. Har biri docs/looks.md jadvalidagi 6 o'qning hammasini o'zgartiradi. Shriftlar faqat ochiq litsenziyali (OFL) — assets/fonts ga.
2. engine/look_check.py ni qc_gate ga qadam qilib ula (yangi video vs oxirgi 4): ≥0.70 = FAIL.
3. Hali CHIQMAGAN navbatdagi videolar (2026-11-22 va keyingilari): slotgacha ≥60 daqiqa bo'lsa yangi look bilan QAYTA RENDER (ovoz qayta yozilmaydi — faqat tasvir), Metricool'da almashtir. Ketma-ket 3 ta bir xil look bo'lmasin.
4. Har look uchun 1 kadrlik kontakt-varaqni docs/looks_samples/ ga qo'y va changes.md ga yoz — chat (Trade) ko'rib tekshiradi.
5a. MAVZUGA MOS LAVHA: producer_task "g" (yangi) — har Shortda ≥40% sahna aytilayotgan gapga mos Pixabay lavhasi, to'liq ekran, yorqin; qc_gate ga "broll ulushi" tekshiruvi. Qayta renderda ham qo'lla.
5b. SSENARIY v2: docs/script_rules.md; engine/script_check.py ni qc_gate ga ula; dvigatelga uzun Short (45–85 s) va 'har sahnaga o'z tasviri' uchun kerakli sahna turlari (hisoblagich, tasma/taxlam, yil taymlayni). 5c. Har video yozuvida 'Skillar:' qatori bo'lmasa qc_gate FAIL.
5d. KADR TEMPI VA IKKI OVOZ (docs/lessons_winners_2026-11-21.md): dvigatelga sahna ichida "shots" (har ≤2 s yangi tasvir), 1–3 so'zli sinxron subtitr rejimi, doimiy sarlavhasiz rejim, ikkinchi ovoz (spec "voices"); qc_gate: kadr soni (30 s ≥15, 60 s ≥30). Tayyor ssenariylar: script_bank V-01…V-05 va T-01…T-05 — ERTANGI 8 slotga shulardan (aralashma script_rules v2.1).
5. Qila olmagan qismingni "QILINMADI: sababi" deb shu yerga yoz — jim qoldirma.
JARAYON (vazifa sessiyasi, 2026-11-21 16:25 UTC): 2-band BAJARILDI — qc_gate 10-qadam `--prev <oxirgi 4>` (look_check, ≥0.70 FAIL). Rocco uchun alohida look (case-file, v6.12) — r01 Financier'ga nisbatan 0.51–0.64. QILINMADI hali: 1-band (paper/fullbleed/split) va 3-band (navbatdagilarni qayta render) — sabab: shu sessiyada navbatdagi 8 video ko'rigi, airport_cap qayta render va Rocco birinchi videosi bajarildi; keyingi ishga tushishda improvement_backlog 1-band sifatida birinchi navbatda.

## BUYURTMA 7 — HAMMASINI YANGI USULGA O'TKAZISH (chat Trade, 2026-11-21 16:29 UTC) — HOLAT: OCHIQ, BUYURTMA 6 bilan birga ENG YUQORI
Shohjahon 21:27: "hamma narsani yangi ishlaydiganiga almashtir, videolarni boshqatdan yasab chiqsin, portlatadigan videolar bo'lishi kerak".
1. Bugundan ESKI SHABLONDA yangi video YASALMAYDI. Har yangi video: script_rules v2.1 + looks.md + lavha ≥40% + kadr har ≤2 s + subtitr 1–3 so'z; post oldidan qc_gate (look_check, script_check) PASS.
2. Dvigatel (BUYURTMA 6: 1, 5a, 5b, 5d) — BIRINCHI ISH. Minimal to'plam, shu tartibda: (a) "shots" — sahna ichida har ≤2 s yangi tasvir; (b) 1–3 so'zli sinxron subtitr + doimiy sarlavhasiz rejim; (c) look "fullbleed" (lavha yorqin, qoraytirish ≤25%); (d) look "paper" va "split"; (e) ikkinchi ovoz. (a)+(b)+(c) tayyor bo'lishi bilan videolar chiqa boshlaydi — qolganini kutma.
3. NAVBATDAGI 8 MAVZU (Metricool 8198538; eski shablon): 436448923/436378508 gift cards (21-noy 23:00 — ulgurilmaydi, eski ko'rinishda chiqadi: taqqoslash uchun asos), 436378556/436378566 no seat (22-noy 02:00), 436383121/436383138 subscriptions (05:00), 436729765/436729817 airport (20:00), 436383257/436383285 BF vs CM (23:00), 436389660/436389672 cart (23-noy 02:00), 436389711/436389720 pink/blue (05:00), 436535579 fees (20:00).
   Har biri script_bank R-01…R-08 bo'yicha QAYTADAN yasaladi (yangi matn → ovoz qayta yoziladi) va Metricool'da media almashtiriladi. Yangi versiya slotdan ≥30 daqiqa oldin tayyor bo'lmasa — post O'CHIRILMAYDI, keyingi bo'sh slotga SURILADI (eski ko'rinish chiqmasin). Chiqib bo'lgan eski videolar o'chirilmaydi.
4. Yangi videolar: script_bank T-01…T-05 (GTA 6, muddat 23-noy 15:00 UTC) va V-01…V-05 — kuniga 8 slot (sprint_10d.md), aralashma script_rules v2.1.
5. Birinchi 3 ta yangi video chiqishi bilan: har biridan 10 kadrlik kontakt-varaq docs/looks_samples/ ga + changes.md ga qator — chat (Trade) eski 8 tasi bilan yonma-yon tekshiradi va Shohjahonga ko'rsatadi.
6. Ulgurmagan har band: "QILINMADI: sababi, qachon" — shu yerga.

### BUYURTMA 7 ga TUZATISH — NAVBAT TARTIBI (chat Trade, 2026-11-21 16:31 UTC; Shohjahon 21:30: "hozir trenddagi mavzularni birinchi qilish foydaliroq emasmi?") — USTUN
TREND BIRINCHI. Tartib: (1) trend videolari — umri 48 soat; (2) sanaga bog'liq (Black Friday R-05 — 27-noyabrgacha); (3) yangi doimiy formatlar V-01…V-05; (4) eski mavzularni qayta yasash R-01…R-08 (ular eskirmaydi — kutishi mumkin).
- Eng yaqin slotlar (22-noy 02:00 va 05:00 Toshkent): T-02 (mikro "$43,866 Every Second" — eng tez yasaladi) va T-01 ("How Big Is $3.79 Billion in ONE Day?"). Shu slotlardagi eski postlar (no seat, subscriptions) keyinga SURILADI.
- 22-noy kun davomida: T-03 (Financier), T-04 va T-05 (Rocco, Buffer). Hammasi 23-noy 15:00 UTC gacha; kech qolgani bekor.
- Dvigatelning yangi imkoniyati (shots/subtitr/fullbleed) trend slotiga ulgurmasa: trend videosi baribir chiqadi — mavjud dvigatelda, lekin yangi ssenariy, ≥40% yorqin to'liq ekranli lavha (bg_bright bilan) va script_check PASS bilan. Trendni kutib o'tkazib yuborma.
- DOIMIY QOIDA: har ishga tushishda avval trend_radar ning oxirgi skani; trend videosi bor bo'lsa — o'sha kunning BIRINCHI slotlari unga.

### BUYURTMA 7 ga QO'SHIMCHA — ROCCO BUGUN (chat Trade, 2026-11-21 16:33 UTC; Shohjahon 21:32: "Rocco'ning ham videosini bugunning o'zida tayyorla")
- r01 (brushing) tayyor va Buffer'da 21-noy 17:00 ET — chat ko'rib chiqdi: look_check PASS (Financier'ga 0.55–0.64), lavha 5/10, −14 LUFS tekshiruvi qc da. O'zgartirish shart emas.
- BUGUNGI ishga tushishda (23:17 Toshkent) Financier T-02/T-01 bilan BIR QATORDA: Rocco T-04 "GTA 6 on PC? It's a Trap" (script_bank) — render, QC, Buffer'ga 22-noy eng yaqin bo'sh slotga (r01 dan kamida 3 soat keyin). T-05 (mikro) — 22-noy kun davomida.
- Rocco uchun ham: har ≤2 s yangi kadr (10 sahna/34 s kam — keyingisida ≥17 kadr), subtitr 1–3 so'z, 1-kadrda to'liq hook yozuvi.

### !!! ROCCO r01 — ESKI HOLATDA CHIQMAYDI (chat Trade, 2026-11-21 16:34 UTC; Shohjahon 21:33: "yana eski holatdami? sen bilan ko'rib chiqdik-ku") — yuqoridagi "r01 o'zgartirish shart emas" BEKOR
BUGUNGI 23:17 ishga tushishda ENG BIRINCHI ISH (Financier trendidan ham oldin, chunki post 03:00 Toshkentda chiqadi):
1. Buffer postini ushla: `python3 -I engine/buffer_post.py delete 6b01befd142c957519268046` (yoki keyinga sur) — r01 eski ko'rinishda CHIQMASIN.
2. r01 ni YANGI qoidada qayta yasa (mavzu va faktlar o'sha: brushing, FTC 2026-08): tuzilma client_dialogue yoki why_story (voqea o'rtasidan: "A box lands on your porch. Your name. You ordered nothing."), javob/himoya qadami oxirida; ≥17 kadr / 34 s (har ≤2 s yangi tasvir); subtitr 1–3 so'z sinxron; 1-kadrda to'liq hook yozuvi; pastdagi doimiy "CASE FILE" yorlig'i HAR kadrda turmasin (faqat bo'lim almashganda 1.5 s); lavha ≥50% to'liq ekran, 4 yo'ldan kamida 3 tasi (to'g'ridan-to'g'ri: quti/eshik; masshtab: saralash markazi dron; metafora: qarmoq/tuzoq; his: tungi ko'cha).
3. qc_gate + look_check + script_check PASS → Buffer'ga 22-noy eng yaqin slot. Ulgurmasa — post yo'q, sababi shu yerga.
4. Keyin T-04 (GTA 6 PC tuzog'i) — o'sha qoidada.

### JARAYON (vazifa sessiyasi, 2026-11-21 23:20 Toshkent) — ROCCO r01
- 1-band BAJARILDI: Buffer'dagi r01 posti (id 6b01d6af8bd84d5966080972 — eski 6b01befd… o'rnida qayta qo'yilgan, 21-noy 22:00 UTC) O'CHIRILDI. Buffer'da rejalashtirilgan post yo'q. Video fayl repoda qoladi.
- TUZATISH (23:35 Toshkent): o'chirilgan 6b01d6af… posti aslida parallel kod sessiyasining (branch claude/lucid-volta-x5cic0) YANGI r01 v2 posti edi (qc PASS). XATO tuzatildi: r01 v2 mp4 `media` ga qo'yildi va Buffer'ga qayta rejalashtirildi — id 6b01e0a50247969092f278c1, 2026-11-21 22:00 UTC, sarlavha "A Box You Never Ordered? It's a Scam Sign", matn work/rocco/r01_v2/desc.txt. Eski r01 (6b01befd…) o'sha sessiya tomonidan o'chirilgan.
- DIQQAT boshqa sessiyalarga: claude/lucid-volta-x5cic0 dagi ish (dvigatel v6.14, T-02, T-01 spec, T-04 spec) hali `media` ga birlashtirilmagan.
- QILINMADI (vazifa sessiyasi, 23:50 Toshkent): T-01 (19:00 ET slot) va Rocco T-04 — sabab: kod sessiyasi (claude/lucid-volta-x5cic0) ularni dvigatel v6.14 da yasamoqda (t01_how_big.json, t04.json bor); takror yasash slot to'qnashuviga olib keladi. Keyingi ishga tushishda: 19:00 ET slot hali bo'sh bo'lsa va o'sha branchda T-01 mp4 bo'lmasa — shu sessiya yasaydi.

### JARAYON (kod sessiyasi 01MWGZtb7, 2026-11-21 22:15–00:00 Toshkent) — START_HERE navbati
- 1. ROCCO r01: eski post 6b01befd… o'chirildi; r01 v2 (why_story, fullbleed, 44 s, 25 kesim) qc_gate PASS → Buffer (hozir 6b01e0a5…, 21-noy 22:00 UTC; vazifa sessiyasi tasodifan o'chirib qayta qo'ygan).
- 2. TREND: T-02 → Metricool 22-noy 02:00 Toshkent (YT 436903322, IG 436903474). Eski no seat / subscriptions 24-noy 02:00/05:00 ga SURILDI. T-01 → 22-noy 05:00 (YT 436928897, IG 436929041). T-04 (Rocco) → Buffer 6b01e461…, 22-noy 15:00 UTC.
- 3. DVIGATEL v6.14: (a) shots + auto_shots, (b) 1–3 so'zli subtitr + headline hook, (c) look fullbleed — TAYYOR. QILINMADI: (d) paper, split; (e) ikkinchi ovoz ("voices") — sabab: shu sessiya trend videolariga ketdi; keyingi kod sessiyasida birinchi navbatda. Neon look ham yo'q (T-02 fullbleed bilan chiqdi).
- QILINMADI: T-03, T-05 (trend, muddat 23-noy 15:00 UTC), V-01…V-05, C-01/C-02, R-05 (BF, 27-noyabrgacha), R-01…R-08 — sabab: vaqt; 22-noy 20:00 (airport) va 23:00 (BF vs CM) eski shablondagi postlar hali surilmagan — keyingi sessiya slotdan ≥30 daq oldin yangi versiya qo'ysin yoki sursin.
- DIQQAT: kod sessiyasi videolari `claude/lucid-volta-x5cic0` branchida (raw URL shu branchdan); media ga merge Shohjahon ruxsati bilan.

## KO'RIK №1 — yangi videolar (chat Trade, 2026-11-21 19:49 UTC) — kod va vazifa sessiyalari uchun TUZATISHLAR
Rasm: docs/looks_samples/review_2026-11-22_new_vs_old.jpg. O'lchov (look_check --matrix; kesim = ffmpeg scene>0.22):
| Video | look | yorqinlik | eski 3 taga o'xshashlik | qattiq kesim |
|---|---|---|---|---|
| gta_per_second (13.7 s) | fullbleed | 0.31 | 0.47–0.58 | 7 (1.7 s/kesim) ✔ |
| gta_how_big (51.9 s) | vault+words | 0.18 | 0.61–0.69 (chegarada) | 11 (4.3 s) |
| gta_timeline (26.3 s) | paper | 0.69 | 0.30–0.43 | 5 (4.4 s) |
| airport_r04 (26.5 s) | split | 0.40 | 0.17–0.26 ✔ | 5 (4.4 s) |
| cart_r06 (27.8 s) | paper | 0.69 | 0.32–0.43 | 3 (6.9 s) |
YAXSHI: uch xil yangi ko'rinish haqiqatan farq qiladi (eski 8 tasi o'zaro 0.77–0.91 edi); subtitr 1–3 so'z; lavhalar ko'rinadi; Rocco r01v2/T-04 — har sahnada boshqa lavha.
TUZATILSIN (ustuvorlik tartibida):
1. PAPER TAKRORI: gta_timeline ↔ cart_r06 = 0.93 (deyarli bir xil), oralarida atigi 2 post. look_check --prev ga navbatdagi (hali chiqmagan) videolar ham kirsin; paper uchun kamida 3 variant (qog'oz rangi: krem / gazeta kulrang / ko'k chizmali daftar; foto joyi: tepa / chap ustun / to'liq kenglik) — yoki cart_r06 boshqa lookka o'tkazilsin (slot 23-noy 02:00 Toshkent).
2. PAPER BO'SH: kadrning ~55% i bo'sh krem; foto kichik (kenglikning 80%, balandlikning 18%). Foto balandligi ≥35%, raqam va subtitr orasida bo'shliq qolmasin, Buck ≥1/4 kadr. Bitta sahnada foto TO'LIQ sahifa bo'lsin.
3. KADR TEMPI HALI SEKIN (per_second dan tashqari): 4.3–6.9 s/kesim; me'yor ≤2 s. Kamera siljishi kesim hisoblanmaydi — boshqa lavha/boshqa plan kerak. 27 s video = ≥14 xil tasvir.
4. gta_how_big hali qorong'i (0.18) va eski shablonga 0.69 gacha o'xshash — scale_ladder pog'onalari (Oy, XKS, taxlam) to'liq ekranli yorqin lavha/grafika bo'lsin, vault emas. Keyingi narvon videosida.
5. gta_per_second: "$3.79B" 8 kadrdan 4 tasida — raqam bir marta, qolganida yangi tasvir.
6. NAVBATDA HALI ESKI SHABLON (Metricool): BF vs CM 436383257/436383285 (22-noy 23:00 — ENG YAQIN, R-05), pink/blue 436389711/436389720 (23-noy 05:00, R-07), fees 436535579 (23-noy 20:00, R-08), no seat 436864779/436864859 (24-noy 02:00, R-02), subscriptions 436864890/436865045 (24-noy 05:00, R-03). Slotdan ≥30 daq oldin almashtir yoki sur.
7. Hali yo'q: ikkinchi ovoz bilan birorta video (C-01, C-02, V-02, R-02, R-05, R-07), komediya harakatlari (doubletake/jawdrop/…) ishlatilgan video, V-01 (buck tarixi).
INSTAGRAM @redfrocco: T-04 Reel CHIQDI (ikkinchi urinish; birinchisida konteyner 20 s da so'ralgan — kamida 45 s kut): https://www.instagram.com/reel/DgBBJi1HK90/ . Rocco Reel'lari endi vidiq_instagram_publish_reel bilan, platformAccountId 29264618826539059, isAiGenerated true. r01v2 — yuzli klip almashtirilgach.

### JARAYON №2 (kod sessiyasi 01MWGZtb7, 2026-11-22 00:15–02:00 Toshkent) — KO'RIK №1 javobi
- 1 PAPER TAKRORI: R-06 fullbleed ga o'tdi; paper 3 variant (cream/news/grid): T-03 news, R-08 grid. 2 PAPER BO'SH: foto kattaroq, har kesimda katta foto ↔ karta, Buck kattaroq. 3 KADR TEMPI: dvigatel v6.15 — avtomatik kesim boshqa klipga o'tadi; qc_gate 11 endi ffmpeg scene>0.22 bilan o'lchaydi; navbatdagi hamma video 1.5–1.9 s/kesim. 4 gta_how_big: vault → split (yorqinroq). 5 per_second: QILINMADI (chiqib bo'lgan slotga yaqin; 8 kesim / 13.7 s me'yorda). 6 ESKI SHABLON: hammasi almashtirildi (Metricool id: changes.md 02:00 qatori). 7 Ikkinchi ovoz: R-02, R-03, R-05, R-07 da (ElevenLabs premade Jessica); komediya harakatlari (doubletake/jawdrop/sigh/deadpan/shrug) hamma yangi videolarda.
- r01v2: yuzli klip (qutini ochayotgan odam) olib tashlandi → rocco_2026-11-22_r01v2b_brushing.mp4, Buffer 6b01ff74… (Instagram Reel uchun ham shu faylni ishlating).
- QILINMADI: V-01…V-05, C-01, C-02 (slot ham yo'q, 24-noy 05:00 dan keyingi bo'sh slotlar uchun) — sabab: vaqt navbatni v6.15 da qayta yasashga ketdi; keyingi sessiya v6.15 bilan (look navbatini look_check --prev bilan tekshirib).

### ROCCO v2 — JARAYON (kod sessiyasi, 2026-11-22 02:10 Toshkent)
- rocco_voice_test.mp4 (repo ildizi) — Shohjahon tanlaydi: Rocco A/B/C/D, Penny E/F. Tanlanguncha yangi Rocco videosi CHIQMAYDI.
- Buffer: eski uslubdagi 3 Rocco posti ushlandi (r01v2b, T-04b, T-05). Instagram @redfrocco dagi eski T-04 Reel — arxivlash Shohjahon qarori (tegilmadi).
- Keyingi: Penny va Slick sprite'lari (rocco_sprites.py uslubida), dvigatelga "style": "rocco2" (yorug' fon, Lilita One, Rocco ≥1/3 kadr, suhbat), keyin RC-04 / RC-02.


## BUYURTMA 8 — LAVHA VA MAKET (2026-11-22, chat → kod; ustuvor)

Shohjahon: ovoz yaxshilandi, lekin grafika buzildi (subs_r03: yarim ekran bo'sh panel, aloqasiz xira lavha, mitti Buck).

1. `docs/footage_bank.md` + `engine/footage_bank.json` — ko'rib tanlangan 30 lavha. Bundan buyon lavha faqat bankdan yoki
   bankka qo'shilgandan keyin (prevyu ko'rilgan) olinadi. `/tmp/fin/bg/r2/river.mp4` va boshqa xira/aloqasiz kliplar ishlatilmaydi.
2. Maket qoidasi (o'sha fayl, "bo'sh panel TAQIQ"): lavha butun ekran, raqam sariq kartochkada, Buck ≥ 1/4 kadr.
   `split` ko'rinishidagi bo'sh chiziqli panel olib tashlansin; qc_gate'ga "bir rangli bo'sh maydon > 15%" = FAIL qo'shilsin.
3. Qayta render: `2026-11-24_subs_r03` (jadval faylda tayyor). Navbatdagi boshqa videolar (R-04…R-08, T-03) shu qoida bilan
   tekshirilsin; bo'sh panel yoki aloqasiz lavha bo'lsa — chiqishidan oldin qayta render, bo'lmasa o'sha video ushlab turiladi.
4. Tavsif oxiriga `Footage: Pexels — <mualliflar>`.
5. Hisobotda har video uchun 10 kadrlik varaq (`docs/looks_samples/`) — chat ko'rib tasdiqlaydi.


## KO'RIK №2 — rocco_rc04b_free_gta_pc.mp4 (2026-11-22, chat; 24 kadr bo'yicha, ovoz eshitilmagan)

Yaxshi: yorug', 3 personaj, suhbat, hazil har 3–4 s, 26 kesim, split hook, Slick yutqazadi, himoya qadami bor. Eski uslubdan ancha yuqori.
CHIQISHDAN OLDIN TUZATILSIN (4 ta qo'shimcha lavha zaif, qolgani tegilmaydi):
1. "SHADY LINK" (qorong'i ko'k xira barmoq) → `phone_scroll` (bank), qizil doira ekrandagi havola ustida.
2. "PS5 + XBOX ONLY" (ko'k shisha bino — mavzuga aloqasiz) → `gamepad_hands` (bank; logo ko'rinsa kesib olinadi).
3. "INSTALLING…?" (yashil chiziq) → `laptop_phone`; "steals your passwords" so'zida `typing_keys`.
4. "OFFICIAL STORE ONLY" (savdo markazi olomoni, xira, do'kon yozuvlari ko'rinadi) → o'z multfilm "do'kon kartasi" buyumi yoki `online_card`; yakuniy kartada ham mall o'rniga yorug' xona.
5. Rocco bir necha kadrda burchakda mitti (~1/5) — gapirayotganda ≥ 1/3 kadr.
6. Ekrandagi 'PLAYSTATION 5 / XBOX SERIES' — faqat matn (logo emas) qolsin; manba satri qo'shilsin (Take-Two press-relizi, 2026-11-20).
Tuzatilgach 10 kadrlik varaq → chat tasdiqlaydi → Buffer.


## KO'RIK №3 — b8 qayta renderlar (2026-11-22, chat; 16 kadrdan)

`2026-11-24_subs_r03_b8.mp4` — QABUL (bo'sh panel yo'q, lavhalar gapga mos, sariq kartochka, har kadrda Buck). Mayda tuzatishlar, keyingi videolarga ham:
1. Buck ~1/5 kadr va butun video bir joyda, bir o'lchamda — qoida ≥1/4; har 2–3 sahnada joy/o'lcham/harakat almashsin (reaksiyada 1/3).
2. "$13,320 / 10 YEARS" kartochkasi pult lavhasi ustida qolib ketgan — kartochka faqat o'z gapida tursin, mehmon replikasida olinadi.
3. Manba satri Buck boshi ustiga tushyapti — pastga, plashkaga.
4. Chetlardagi qorong'i vinyetka kuchli — 50% ga kamaytirilsin (kadr yorug' ko'rinsin).
5. Raqam sanab chiqish (count-up) — gap tugaguncha yakuniy songa yetib, kamida 0.8 s tursin (kadrda "$686", "$211" oraliq son ko'rinib qoldi).

`2026-11-22_gta_how_big_b8.mp4` — HALI ZAIF, shu holida boshqalarga namuna emas:
1. Buck 16 kadrdan 5 tasida — har sahnada bo'lsin (≥1/4).
2. Kartochkalar kadr chetiga tiralgan ("≈413 KM", "1.5× MOON", "3,800 T") — kenglik ≤ 80% kadr, chetdan ≥ 60 px.
3. Yo'l+osmon lavhasi 3 marta takror — "bills end to end" uchun `cash_count`/`cash_stacks`, balandlik uchun osmon 1 marta.
4. Koinot sahnalari qora — `earth_night` (quyoshli), `moon_big`; ustma-ust qorong'ilatish olinadi.
5. Ustunli diagramma xira osmon ustida — yorug' tekis lavha (`cash_desk`) ustida, ustunlar kattaroq.
Rocco: `rc04c.json` bor, video hali yo'q — render qilingach varaq bilan.

### JARAYON (vazifa sessiyasi, 2026-11-22 09:21–10:35 Toshkent, A ishi)
- START_HERE navbati 4 (yangi formatlar): V-02 (tangalar) → 23-noy 07:00 ET (YT 437269586 / IG 437269599), V-03 (kupyuralar) → 23-noy 13:00 ET (YT 437285216 / IG 437285230). Ikkalasi qc_gate PASS, v6.16, footage_bank.
- QILINMADI: V-01, V-04, V-05 (Rocco), C-01, C-02 — sabab: vaqt; V-04 manbasi (federalreserve.gov) muhitda ochilmaydi; C-01/C-02 raqamlari 23-noy fees/24-noy subs postlari bilan takrorlanadi → 25-noydan keyin. Rocco: KO'RIK №2/№3 va rc04c — kod sessiyasiniki, tegilmadi. finansist424 (UZ) — qilinmadi (vaqt).
- 10 kadrlik varaqlar: work/2026-11-23v/v02_qc_sheet.png, v03_qc_sheet.png.

### JARAYON №3 (kod sessiyasi 01MWGZtb7, 2026-11-22 03:00–11:30 Toshkent) — KO'RIK №2, BUYURTMA 8, KO'RIK №3 javobi
- KO'RIK №2 (RC-04): 1–6 bandlar bajarildi → `rocco_rc04c_free_gta_pc.mp4`, qc PASS, varaq `docs/looks_samples/rc04c_10frames.jpg`. Shohjahon oldindan ruxsat bergani uchun chat tasdig'ini kutmasdan Buffer'da RC-04b o'rniga qo'yildi (6b0252e3…, 22-noy 14:30 UTC). Chat varaqni ko'rib e'tiroz bildirsa — slotgacha almashtiriladi.
- BUYURTMA 8: 1) bank ishlatildi (muhitga videos.pexels.com qo'shildi; 32 klip /tmp/fin/bg/bank). 2) split'dagi bo'sh panel olib tashlandi; qc_gate 14_empty_panel (engine/empty_check.py). 3) navbat qayta render — natijalar changes.md 11:30 qatorida; fees_r08, subs_r03 jarayonda. 4) tavsiflarda `Footage: Pexels — …`. 5) har video uchun qc varag'i `work/2026-11-22*/…_b8_qc_sheet.png`.
- KO'RIK №3: Buck har sahnada/o'lcham-joy almashadi, kartochka ≤80%, vinyetka 50%, manba plashkada, count-up ushlab turiladi — dvigatelda.
- XATO: how_big 22-noy 05:00 da eski split holatda chiqib ketdi (worker qayta ishga tushdi). Yangi versiya `2026-11-22_gta_how_big_b8.mp4` repoda, lekin T-02 ga juda o'xshash (0.89) — qayta chiqarilmaydi.
- Bank eslatmalari (engine/footage_bank.json "note"): cash_desk tepasi bo'sh devor; cash_stacks 3–6 s qorong'i; coins_fall toza oq fon.

### JARAYON (vazifa sessiyasi, 2026-11-22 15:19–16:05 Toshkent, B ishi)
- S-13 → 23-noy 21:00 ET (YT 437456019 / IG 437456058), qc PASS, varaq work/2026-11-22t/s13_qc_sheet.png.
- R-01: KOORDINATSIYA №3 bo'yicha vazifa sessiyasiniki edi, lekin kod sessiyasi 18:40 da 2026-11-25_drawer_r01.mp4 ni yasagan — vazifa nusxasi chiqarilmadi (dublikat yo'q). Kod sessiyasi: R-01 ni Metricool'ga o'zingiz qo'ying (hali rejalashtirilmagan).
- QILINMADI (vaqt/limit): trend radari skani, raqobatchi kunlik tahlili, 3–4 yangi skill, finansist424 UZ Reel, graphify update — keyingi ishga tushishda.


## BUYURTMA 9 — ROCCO 3D MULTFILM (2026-11-22, chat → kod)
To'liq matn: `docs/rocco_3d_cast.md`. Qisqasi: buck-private/rocco_cast_v1 dagi rig qilingan Rocco/Penny/Slick'dan GPU'da sprite kutubxonasi → rc_render `style: rocco3d` → RC-04 birinchi 3D epizod → varaq chatga.

### JARAYON (vazifa sessiyasi, 2026-11-23 09:20–09:40 Toshkent, A ishi)
- ElevenLabs 200 (38,040 / 131,000 belgi ishlatilgan). Metricool getScheduledPosts: 22-noy 13:00 ET BF vs CM (437309502/437309531) ERROR "account limit"; PENDING 12 post (23-noy 07:00 nickel, 13:00 $10 bill; 24-noy 07:00 bank fees, 10:00 $100 print, 13:00 buck 1748; 25-noy 07:00 subscription, 10:00 junk drawer — YT+IG). S-13 (23-noy 21:00 ET, 437456019) ro'yxatda yo'q.
- Limit: Metricool Free — 20 chiqqan post/kalendar oy, 1-dekabrda yangilanadi → yuqoridagi 12 post ham ERROR bo'lishi kutiladi.
- QILINMADI: yangi Financier Short (A ishi) — sabab: chiqarish yo'li yo'q; Shohjahon qarori (Metricool tarifi yoki vidIQ orqali YouTube) kelgach keyingi ishga tushishda. Trend: yangi kuchli mavzu yo'q (Black Friday 27-noy, Cyber Monday 30-noy — Adobe prognozi allaqachon bankda).

## BUYURTMA 10 — YOUTUBE vidIQ ORQALI (Shohjahon 2026-11-23 ~09:45 Toshkent: "vidIQ orqali chiqarishga ruxsat beraman") — HOLAT: OCHIQ
Sabab: Metricool Free limiti (20 chiqqan post/oy) tugagan, 1-dekabrgacha Metricool orqali hech narsa chiqmaydi. Financier YouTube endi vidIQ (vidiq_social_post_*; kanal UC3URYtuy-f6c1fTNhesFkGA, canPublish true) orqali.
Metricool'dagi 7 ta PENDING YT posti vidIQ qoralamasiga ko'chirildi (o'sha video — Metricool static URL'dan vidiq_video_upload; o'sha sarlavha, matn, teglar, vaqt; public):
| slot ET | video | vidIQ postId | publicationId |
|---|---|---|---|
| 23-noy 07:00 | A Nickel Costs 13.78 Cents | af1640a1-721c-43da-bd58-41d0e822885c | 5dff7d62-8172-4f28-a77b-6aaaffb019cc (1-urinish FAILED: uploadLimitExceeded) |
| 23-noy 13:00 | The $10 Bill Dies First | d6ad3635-85c5-421b-8873-266b5bc4c432 (rev 2ed44b4a) | d358b6aa-2f38-4cb4-94ec-c29f3aa8ea74 |
| 24-noy 07:00 | Bank Charged Me $4.86 | 945db7c1-aa71-4b9c-ae7c-f6dece740f5b (rev a4d7050a) | f429ef7b-77fb-415e-b028-cfb7c1f6bf2e |
| 24-noy 10:00 | 11.3 Cents to Print a $100 | f075a22f-0d5d-43a1-8865-ea4ae41eac0e (rev 1c453622) | aa719985-fdd6-455e-bb9b-b762e00a97e0 |
| 24-noy 13:00 | 1748: Why Dollar Is a Buck | 5d2ea26c-315b-4f37-bb38-5f796363fc17 (rev 7cbc1955) | b1c7e693-9c7b-4cf7-bb91-708226ed577b |
| 25-noy 07:00 | Cancel a $21 Subscription | 1869da50-fb52-4b27-a1ae-cb5df2197fe8 (rev 17eb49f5) | 7d743d2a-8c46-4b7a-8291-68bfc2cda246 |
| 25-noy 10:00 | $27 Billion in Junk Drawers | b32ab8ad-3c8c-4a16-8542-085e3b46e644 (rev 374c1770) | 342a17a7-2e52-4944-bb9d-d19ddf2cff27 |
MUAMMO: 1-publish "YouTube's daily upload limit for this channel was reached (uploadLimitExceeded)" — YouTube API kunlik yuklash limiti (taxminan Tinch okeani vaqti yarim tunida, ~08:00 UTC yangilanadi). Rejalashtirilgan video ham YUKLANGAN paytda limitni sarflaydi.
KEYINGI ISHGA TUSHISHDA (≥08:00 UTC): vidiq_social_post_publish — avval nickel (postId af1640a1…, publicationIds [5dff7d62…], 07:00 ET slot o'tib ketgan bo'lsa draft_update bilan eng yaqin bo'sh vaqtga), keyin 23-noy 13:00, so'ng qolganlari vaqt tartibida; har biridan keyin vidiq_social_post_status. Limitga yana ursa — to'xta, qolganini keyingi kunga. Kuniga ko'pi bilan ~3–4 yuklash deb reja qil.
INSTAGRAM financier424: vidiq_social_post IG uchun AI belgisi yo'q → IG Reel'lar vidiq_instagram_publish_reel (isAiGenerated true) bilan slot vaqtida qo'lda chiqariladi (Metricool IG postlari ham ERROR bo'ladi).
Metricool'dagi eski 12 PENDING post o'chirilmadi (oy limiti tufayli baribir ERROR bo'ladi, 1-dekabrdan oldingi sanalar).
- 2026-11-23 ~09:55 Toshkent, Shohjahon: "Metricool'dagi hammasini vidIQ ga o'tkazib, vidIQ da ishla bundan keyin". 7 ta YT qoralamasi + 7 ta IG captioni (Metricool'dagi IG matnlari) `work/vidiq_migration/queue_2026-11-23.json` da — har ishga tushishda shu navbatni bajar va yt_status/ig_status ni yangilab push qil. producer_task, run_checklist, START_HERE, instagram.md ga "POST FAQAT vidIQ ORQALI" qo'shildi. Metricool'dagi eski PENDING postlar o'chirilmadi (oy limiti tufayli ERROR bo'ladi; Metricool MCP'da o'chirish vositasi yo'q).

- 2026-11-23 10:20 UTC (vazifa): nickel YT 3-urinish yana uploadLimitExceeded. SABAB ANIQLANDI: vidiq_social_post_list — 23-noy 01:17–01:18 UTC da Financier kanaliga vidIQ orqali 10 ta video ketma-ket yuklangan (9 completed, 1 failed "final penny"); YouTube limiti shu yuklashlar bilan to'lgan va oyna 24 soatlik bo'lsa ~24-noy 01:20 UTC (06:20 Toshkent) da ochiladi. KEYINGI URINISH: ≥24-noy 01:30 UTC, avval nickel, keyin ten_bill; kuniga ko'pi bilan 3–4; bir vaqtda ketma-ket 10 ta YUKLAMA. IG nickel chiqdi: https://www.instagram.com/reel/DgFJuwHAOMh/


## BUYURTMA 10 — VIZUAL HOOK (2026-11-27, chat → kod/vazifa sessiyalari; ustuvor)
To'liq: `docs/visual_hook.md`. Qisqasi:
1. Har yangi spec'da `visual_hook` maydoni (tur A–H, 1-kadr tasviri, voqea vaqti ≤1.0 s, tug'iladigan savol). Usiz render yo'q.
2. Ochilish: 0.0 s dan harakat, yorug' 1-kadr, markazda bitta buyum; sarlavha yuqori uchdan birida, markazni yopadigan qora blok yo'q; Buck/Rocco ≤1.0 s da reaksiya bilan.
3. qc_gate 16-qadam `16_visual_hook` qo'shildi (engine/hook_check.py). FAIL = chiqmaydi.
4. Hali ochilmagan videolar: Rocco P1 #4 (FAIL), RC-25 (FAIL), RC-24, RC-23, RC-01, RC-02; Financier BK-13, BK-14, BK-15 — 7-jadvaldagi hook bilan ochilishi (birinchi 2 s) qayta kesilsin, hook_check PASS, 5 kadrlik varaq docs/looks_samples/ ga.
5. Natija: har video uchun "Viewed vs Swiped Away" foizi docs/results ga; haftasiga 3 juftlik sinov.


## BUYURTMA 11 — ROCCO: 3 XATO VA TUZATISH (2026-12-04, Shohjahon YouTube tahlilini yubordi; chat raqamlar bilan tekshirdi)
Tashxis: tomoshabin oxirigacha ko'radi — muammo sifatda emas, BIRINCHI 2 SONIYADA (Shorts lentasi ko'rishlarning ~93%); eng yaxshi videolar o'rtachadan ~6 baravar ko'p.
Bizning raqamlar (docs/results.md): "Free GTA 6" 1,315 · "Penny Plays Dumb" 1,302 · "Hi Mom" 1,213 — uchalasi ANIQ, taniqli sxema. Qolganlari 0–163 (Scam or Legit #2–#4: 47/44/17, D1: 9, "90% Off… Red Flags": 9).
1. OCHILISH: 1-kadrda firibgarning aniq gapi yoki pul summasi yirik matn bilan (docs/visual_hook.md → ROCCO 2026-12-04 qoidasi). Tanishtiruv, sarlavha kartochkasi, xira fon — yo'q.
2. FORMAT: kuniga 1 ta video, faqat formula: 1 REAL SXEMA + 1 QIZIL BAYROQ + 1 ODDIY HIMOYA QADAMI (rasmiy manbadan). Sxema sarlavhada va 1-kadrda aynan nomlanadi.
   TO'XTATILADI: umumiy ruknlar — "Scam or Legit?" (P1), D1 tan olish, "N red flags" ro'yxatlari, aniq sxemasi yo'q har qanday video. Navbatda turganlari olib tashlansin (o'chirilmaydi — draftda qoladi).
3. DAVOM: "Penny Plays Dumb" — yagona izoh yig'gan video (4 izoh). Part davomlari yasaladi, LEKIN: har qism o'zining ANIQ sxemasi bilan (1-kadrda firibgar gapi), oxirida savol: "What will he say next?".
   OGOHLANTIRISH (chat): Part 2 (RC-23) 15 ta, Part 3 (RC-25) 0 ko'rish olgan — ular qotgan kadr bilan ochilgan (hook_check FAIL/WARN), RC-25 da dublikat yuklash ham bo'lgan. Shuning uchun keyingi qism = SINOV:
   yangi ochilish bilan 48 soatda < 100 ko'rish bo'lsa, davom to'xtatiladi va formula (2-band) bilan mustaqil videolarga qaytiladi.
4. O'lchov: har Rocco videosi uchun 24/48 soatlik ko'rish + "Viewed vs Swiped Away" docs/results ga; 7 kundan keyin chat xulosa qiladi.


## BUYURTMA 12 — FINANCIER: STUDIO TASHXISI (2026-12-10, chat → kod/vazifa; ENG USTUVOR)
To'liq: `docs/analysis_2026-12-10_studio.md`. Eng yaxshi videoda ham lentada 43% o'tkazib yuboradi, o'rtacha 54% ko'riladi, ulashish 0 → ~1,000 da to'xtaydi.
1. Financier Short ≤ 22 s, ≤ 50 so'z (qc: Financier uchun dur > 25 s = FAIL). 2. Burilish/natija 0.0–1.5 s da, keyin izoh, oxiri = boshi (loop).
3. Har videoda `visual_hook` to'liq (docs/visual_hook.md). 4. Kuniga 1 ta. 5. O'lchov: "qoldi %" ≥65, "o'rtacha ko'rilgan %" ≥80 — chat Studio'dan o'qib results.md ga yozadi.
6. Navbatdagi 35+ s videolar (SK-11…) shu qoidaga qisqartirilsin yoki chiqarilmasin.


## BUYURTMA 13 — SHABLON OCHILISH TAQIQ (2026-12-11, chat → kod/vazifa; BARCHASIDAN USTUN)
To'liq: `docs/analysis_2026-12-11_openings.md`; kadrlar `docs/looks_samples/opening_template_2026-12-11.jpg`.
8 ta Financier videosi bir xil ochiladi (sarlavha bloki + stok fon + bir xil Buck) → SK-11: 13 ko'rish, 67% o'tkazib yuborgan. Rocco ochilishlari ham o'zaro o'xshash (0.54–0.70).
Dvigatel: (1) birinchi 2 s da sarlavha bloki yo'q; (2) Buck/Rocco har videoda boshqa joy/plan/harakatda; (3) 1-kadr = sahna (personaj + buyum + harakat), stok fon emas; (4) 5 videoda ochilish turi takrorlanmaydi.
Gate: qc_gate `19_opening_sameness` (engine/opening_check.py) ≥ 0.60 = FAIL. Shu o'tmaguncha yangi video yuklanmaydi — kun bo'sh qolsa, bo'sh qoladi.


## BUYURTMA 14 — YO'NALISH O'ZGARDI (2026-12-12 00:00, Shohjahon ruxsati: "o'zing bilganingdek qil"; BUYURTMA 12–13 ning "kuniga 1 ta" qismini BEKOR qiladi)
Sabab: 4 kanal, 5 format, birortasi lenta sinovidan o'tmagan (Financier 30 videodan eng yaxshisi 1,108; 28 kunda +4 obunachi).
1. FINANCIER: kundalik chiqarish TO'XTADI. Stok fon + Buck + fakt formatida yangi video yasalmaydi va yuklanmaydi. Navbatdagi rejalashtirilgan postlar chiqmasin. Kanal o'chirilmaydi.
2. ROCCO: haftasiga 2 ta, FAQAT "firibgar yozadi → Rocco anqovlik qiladi" shakli; 1-kadr = firibgarning aniq jumlasi (docs/visual_hook.md); qc 19_opening_sameness o'tishi shart. Boshqa Rocco formatlari to'xtaydi.
3. TOP CERTIFIED IDIOTS: muzlatildi (pullik generator kerak; qaror yo'q).
4. ASOSIY SINOV — INTERYER (kichkina xonalar): 5 ta video, Blender'da, chat (Trade) yasaydi; spets `docs/interiors_ep01.md`, format `docs/format_interiors.md`, skill `docs/skills/small-space-architect.md`. Kod/vazifa sessiyasidan kerak: tayyor mp4 ga ovoz (ElevenLabs, VO matni spetsda) — chat faylni `interiors/` ga qo'yadi va shu yerga yozadi.
5. O'lchov: har video Studio "qoldi %". 5 videodan keyin ≥ 65% bo'lmasa format yopiladi.
6. Yangi qoida/gate yozilmaydi — faqat video va o'lchov.
- 2026-12-12 01:50 chat: INTERYER EP-01 tayyor — `interiors/interiors_ep01_108sqft_bedroom.mp4` (ovozsiz, sfx bilan). Kerak: VO qo'shish (docs/interiors_ep01.md). Kanal ochilmaguncha yuklanmaydi.


## BUYURTMA 15 — FINANCIER KANALI ENDI "SMALL ROOM MATH" (2026-12-12 02:30, Shohjahon qarori; chat Studio'da bajardi)
- Kanal UC3URYtuy-f6c1fTNhesFkGA: nomi **Small Room Math**, psevdonim **@SmallRoomMath**, tavsif interyer mavzusida. (Nom/psevdonim 14 kunda 2 marta o'zgaradi — tegmang.)
- Eski 49 ta Short + 1 ta uzun video YOPIQ (private) qilindi — o'chirilmagan. Qayta ochmang.
- Bu kanalga endi FAQAT interyer videolari yuklanadi. Buck/moliya videolari bu kanalga yuklanmaydi (Financier navbati bekor).
- EP-01 yuklash (VO qo'shilgach): fayl `interiors/interiors_ep01_108sqft_bedroom.mp4`.
  Sarlavha: `This 108 Sq Ft Bedroom Fits Everything`
  Tavsif: `A 108 sq ft (10 m²) bedroom: bed with drawers, ceiling-high wardrobe, desk, 170 cu ft of storage — and 61% of the floor still free. What would you fit in here? 3D visualisation, for ideas only. #smallroom #tinybedroom #roomdesign`
- Profil rasmi va banner: `interiors/brand/` (Shohjahon o'zi yuklaydi — brauzer fayl yuklay olmaydi).
- Instagram financier424/finansist424: hozircha tegilmagan.
- 2026-12-12 03:20 chat: Small Room Math — EP-01 CHIQDI (ovozsiz, sfx bilan): https://www.youtube.com/watch?v=-JxU41f9kpc ; profil rasmi va banner Studio'da qo'yildi. Bu videoni qayta yuklamang. Keyingi epizodlarga VO kerak.


## BUYURTMA 16 — INTERYERGA BARCHA RESURS (2026-12-12 05:40, Shohjahon: "hamma resurslardan foydalan"; chat → kod/vazifa sessiyasi, Default muhit) — HOLAT: BAJARILDI 2026-12-12 10:20 Toshkent (vazifa A): §1 interiors_ep02_85sqft_loft_vo.mp4 (George), §2 interiors_ep02_85sqft_loft_gpu.mp4 (Cycles, Runpod ≈$0.44); tafsilot docs/interiors_ep02.md. Chat tasdig'i kutilmoqda
Chat (Trade) CPU'da Workbench bilan yasayapti: yorug'lik soxta, ovoz yo'q. Sizda GPU va ElevenLabs bor — shuni qo'shing:
1. OVOZ (ElevenLabs): EP-02 `interiors/interiors_ep02_85sqft_loft.mp4` uchun VO — tinch, iliq, tez emas; matn (≤ 50 so'z): "This room is eighty-five square feet. Every step is a drawer. The bed goes up. A wardrobe to the ceiling. A desk under the bed. One hundred cubic feet of storage, and two thirds of the floor is still free. What would you fit in here?" Sfx ustiga, sfx −6 dB. Natija: `interiors/interiors_ep02_85sqft_loft_vo.mp4`. Kanal uchun bitta doimiy ovoz tanlang va voice_id ni docs/interiors_ep02.md ga yozing.
2. GPU RENDER (Runpod): `engine/interiors/build_ep02.py` sahnasini Cycles bilan (haqiqiy yorug'lik: derazadan kun nuri, "lights on"da LED tasmalar emissiya, yumshoq soya; 1080×1920, 30 fps, 840 kadr; kamera va animatsiya o'zgarmaydi — `bake()` shu skriptda). Workbench/vertex-rang qismini o'chirib, materiallarga Principled BSDF bering (ranglar MAT lug'atida). Keyin `engine/interiors/post_ep02.py` bilan yozuv+sfx. Natija: `interiors/interiors_ep02_85sqft_loft_gpu.mp4` + 6 kadrli varaq docs/looks_samples/ ga.
3. YUKLAMANG: EP-02 (CPU versiya) 12-dek 21:00 Toshkentga rejalashtirilgan. GPU/VO versiyalar — EP-03 dan boshlab standart bo'ladi; chat ko'rib, tasdiqlaydi.
4. O'lchov chatda: Studio "qoldi %" (EP-01: 35.8%).


## BUYURTMA 24 — REPO TOZALASH (2026-12-13 00:00, Shohjahon: "eski chiqib bo'lgan videolarni o'chirvor"; chat Trade)
- Repo ildizidan yopilgan Financier kanalining 67 ta videosi (buck_*, sana bilan boshlanadiganlar; 3.2 GB) va `work/buck/` (0.7 GB) OLIB TASHLANDI. YouTube'dagi videolarga tegilmadi (ular yopiq holatda turibdi). Git tarixida qolgan — kerak bo'lsa `git show <commit>:<fayl>`.
- Rocco videolari (41 ta, 1.4 GB) QOLDIRILDI: `engine/dup_check.py` yangi videoni shular bilan solishtiradi.
- BUNDAN KEYIN: tayyor video repoga faqat chiqquncha kerak bo'lsa qo'yiladi (queue/ yoki interiors/), chiqqandan keyin 5 tadan ortig'i o'chiriladi; oraliq render fayllari (work/) gitga qo'shilmaydi. Repo 19 GB — pull/push bir necha daqiqa olyapti.


## BUYURTMA 25 — SMALL ROOM MATH: JADVAL O'ZGARDI, EP-03…06 QAYTA ISHLANADI (2026-12-13 00:10, Shohjahon: "bilib to'g'risini qil, asosiysi natija"; chat Trade = rejissor)
DALIL (Studio, 12-dek 23:50): EP-01 1,361 ko'rish, qoldi 49.7%. EP-02b "His 85 Sq Ft Room Was a Mess" 122 ko'rish, qoldi 18.7% (81% ketgan). EP-02b va EP-03…06 bir xil ochiladi: harakatsiz tartibsiz xona 2.5 s + ikki yozuv (harakat 0.04–0.06), uzunligi 53–54 s. Kadrlar: docs/looks_samples/srm_openings_2026-12-12.jpg.
STUDIO'DA BAJARILDI: (1) EP-03 3 Kids (yL5b7pyhkL0), EP-04 Office (HWYdXKrW5OE), EP-05 Dog (kVzQm9cEVMM), EP-06 Nook (q32uJbnb-sg) — rejadan olindi, YOPIQ (o'chirilmagan). (2) "85 Sq Ft Room: Every Step Is a Drawer" (4qLpgdpXTFs) — 13-dek 21:00 Toshkentga rejalashtirildi (sinov: ochilish harakat bilan).
EP-03…06 NI QAYTA ISHLASH (3-kanal ipi): 
- 0.0 s dan HARAKAT: videoning eng yoqimli o'zgarishi birinchi soniyada (karavot devordan tushyapti, it uyasi ochilyapti, parda yopilyapti…), tartibsiz xona emas. hook_check harakat ≥ 0.10.
- Yozuv bitta, ≤ 5 so'z, buyumni yopmaydi. Uzunlik ≤ 30 s.
- To'rttasining ochilishi bir-biridan farq qilsin (opening_check < 0.45) — hozir to'rttasi bitta shablon.
- Yopiq turgan eski yuklamalar o'rniga yangi fayl yuklanadi; eski to'rttasini qayta ochmang.
- Chiqarishdan oldin rejissor ko'rigi (docs/skills/rejissor.md); kuniga 1 ta, 21:00 Toshkent. 4qLpgdpXTFs natijasi (qoldi %) 14-dek ertalab docs/results.md ga yoziladi — ochilish uslubi shunga qarab tanlanadi.
- 2026-12-13 00:40 chat (rejissor): BUYURTMA 25 ga qo'shimcha — kutib o'tirmaslik uchun EP-03…06 ning QAYTA KESILGAN versiyalari tayyor (qayta rendersiz, `engine/interiors/recut.py`): `queue/srm_ep0X_*_cut.mp4`, 26–30 s. Har biri eng yoqimli harakat bilan ochiladi: EP-04 devor karavoti tushadi, EP-05 it karavotga chiqadi, EP-03 shkaf ochiladi (uch rang), EP-06 parda yopilib burchak yonadi; keyin sarlavha 1.5 s, qadamlar ×2.1, kun sahnalari ×1.6. hook_check harakat 0.08–0.21; ochilishlar o'zaro o'xshashligi ≤ 0.42. Kadrlar: docs/looks_samples/srm_recuts_2026-12-13.jpg. Chat shularni Studio'ga yuklab, 14–17-dek 21:00 ga qo'yadi. Asl 53 s fayllarni yuklamang. Yaxshiroq qayta render qilsangiz — almashtiramiz.


## BUYURTMA 27 — CI EP-02 TAYYOR (2026-12-19, chat)
BOSS: `work/certified/ep02v3/ep02_blockbuster_60.mp4` + `upload.md` tayyor va chat tomonidan ko'rib chiqildi (kontakt varaq, stamp, reyting, AI belgisi). Navbatdagi ishga tushishda dup_check + qc dan o'tkazib, CI Buffer'iga (`--ai`) eng yaqin slotga qo'y. state.md CI qatorini yangila. Natijani shu yerga NATIJA (27).
NATIJA (27) 2026-12-19 18:35Z, vazifa C: BOSS 10/10 tuzatishdan keyin — 08.png bo'sh nutq pufagi (18.9–20.9 s) to'ldirildi ('...' → 'NICHE BUSINESS.'), 0–1 kadrdagi kesilgan hook matni olib tashlandi, audio 48 kHz → `ep02_blockbuster_60_v2.mp4`. CI Buffer 6b26cc12425e7504c44ff1a9, 20-dek 15:30Z (10:30 ET), --ai, kat. 23. Keyingi epizodlarda pufakli rasm bo'lsa render_ep.py matnni o'zi qo'ymaydi — rasm ro'yxatida pufak so'ramang yoki matnini spec'ga yozing.

## BUYURTMA 28 — 20-dek ishga tushishlar bo'lmadi (2026-12-21, chat)
Faktlar: vazifa oxirgi marta 19-dek 18:18Z ishladi; 20-dek A/B/C va 21-dek A ishlamadi (triggers last_fired 19-dek). Buffer'da rejalanganlar o'z vaqtida chiqdi (vidIQ 21-dek ~09:45Z: Rocco 38 video/16 obunachi/12,352; SRM 10 video/7 obunachi/9,052). 21-dek dan keyin Rocco va SRM'da Buffer'da RAQAM YO'Q (RC-40, EP-11 yasalmagan).
BOSS, shu ishga tushishda:
1. Rocco RC-40 va SRM EP-11 ni yasab, eng yaqin slotga qo'y (Rocco 21-dek ≥20:55Z, SRM 22-dek ≥17:40Z). Keyin vaqt qolsa RC-41 / EP-12 ham (keyingi kunlar).
2. Ikkalasi ham 19-dek dagi YANGI OCHILISH qoidasiga (rocco.md / srm.md MA'LUMOT 19-dek) amal qilsin — bular sinovning 1-videolari. RC-38/39, EP-09/10 eski qoidada yasalgan, taqqoslash uchun.
3. CI: EP-02 20-dek 15:30Z Buffer holatini tekshir (sent/error) va state.md ga yoz. EP-03 rasmlari Chrome yoqiq paytda chat yasaydi.
4. ZAXIRA QOIDASI (Shohjahon 21-dek: "eplomiyapsan iwini" — kanallar hech qachon bo'sh qolmasin): har ishga tushishda Rocco va SRM uchun Buffer'da KAMIDA 3 kunlik (3 ta) rejalangan video bo'lsin. Kam bo'lsa, shu ishga tushishda yetkazib yasab, keyingi bo'sh slotlarga qo'y (24 soat + 10 daq cheklovi). Shu ishga tushishda: RC-40, RC-41, RC-42 va EP-11, EP-12, EP-13 (vaqt yetmasa — har kanalga kamida 2 tadan, qolganini B/C da).
5. Har ishga tushish oxirida state.md ga "ZAXIRA: Rocco N kun, SRM N kun, CI N kun" qatorini yoz.
Natijani NATIJA (28) qilib yoz.
NATIJA (28) 2026-12-21 11:30Z, vazifa B: 1) SRM EP-11 → Buffer 22-dek 17:45Z, EP-12 → 23-dek 18:00Z (ikkalasi yangi ochilish qoidasida, BOSS CHIQSIN); EP-13 shu ishda yasalmoqda (24-dek). Rocco RC-40/41/42 ssenariy+tasma tayyor (work/rocco/r40..42), lekin ElevenLabs obunasi past_due (401, $24.64 ochiq invoice) — ovoz yasalmaydi, Shohjahonga xabar yuborildi; to'langach birinchi ishga tushishda render. 3) CI EP-02 20-dek 15:30Z SENT. 5) ZAXIRA state.md da.

## BUYURTMA 29 — Rocco yangi BEPUL ovoz bilan qaytdi (2026-12-21, chat)
Shohjahon 21-dek: "Boshqa ovoz top" — ElevenLabs TO'LANMAYDI. Rocco ovozi endi bepul Kokoro: `engine/free_dialogue.py`, rc_render.py uni avtomatik ishlatadi (eski ovoz faqat `FIN_VOICE_ENGINE=eleven`). Model fayllari: `bash engine/setup_env.sh` → /tmp/kokoro. Kredit/pul sarflamaydi.
Chat RC-40/41/42 ni yangi ovozda yasadi (reaksiya kadrlari bilan, add_reactions --max 1.6 allaqachon spec'larda — build.py ni QAYTA ISHGA TUSHIRMA, u reaksiyalarni o'chiradi):
- RC-40 work/rocco/r40/rocco_rc40_fake_amazon_text.mp4 — sarlavha "$999 Amazon Text Wanted a Gift Card. Penny Read the Back", tavsif rc40_desc.txt
- RC-41 work/rocco/r41/rocco_rc41_fake_grandson_call.mp4 — "Fake Grandson Called Rocco for $2,000. Rocco Is 34", rc41_desc.txt
- RC-42 work/rocco/r42/rocco_rc42_fake_jury_duty.mp4 — "$1,500 Jury Duty Fine Call. Rocco Was in That Court", rc42_desc.txt
qc_gate: ovoz (ASR), ovoz balandligi, prosody, sarlavha, pacing, skript — natija har birining *_qc.json da. Qolgan yagona FAIL: 15_competitors — competitor_watch.md jurnali 13-dek (7 kundan eski).
BOSS, shu ishga tushishda:
1. Odatdagi raqobatchi skanini qil (competitor_watch.md "Skan tartibi", Rocco so'rovlari), 2 ta yangi namunani jurnalga yoz, ularni rc40/41/42.json "benchmarks" ga qo'sh, qc_gate ni qayta yurgiz (video qayta yasalmaydi).
2. Videolarni o'zing ko'rib chiq (BOSS tekshiruvi, kontakt varaq), PASS bo'lsa Buffer'ga `--ai`: RC-40 21-dek ≥21:00Z, RC-41 22-dek ≥21:15Z, RC-42 23-dek ≥21:30Z (24 soat + 10 daqiqa oralig'i).
   YANGILANDI 21-dek 22:35Z (chat): 18:17Z ishga tushish foydalanish limiti sababli BAJARILMADI (routine last_run FAILED, USAGE_LIMIT_REACHED) — RC-40 chiqmadi. Keyingi ishga tushishda BUYURTMA 29 BIRINCHI: RC-40 ni eng yaqin slotga (hozirdan ≥15 daqiqa keyin), RC-41 va RC-42 ni undan har biri ≥24 soat 10 daqiqa keyin qo'y.
3. Yangi ovoz sinovi: Studio'da "Продолжили смотреть" va ko'rishlarni RC-36..39 (ElevenLabs) bilan solishtirib rocco.md MA'LUMOT ga yoz. Ovoz sababli keskin tushsa — chatga yoz.
4. Keyingi Rocco videolari: Kokoro his teglarini o'ynamaydi, shuning uchun hazil matnda bo'lsin; savollar qisqa bo'lsin.
5. CI ham ElevenLabs'ga bog'liq — EP-03 ovozi uchun free_dialogue (bitta diktor) ni sinab ko'r, pul sarflama.
Natijani NATIJA (29) qilib yoz.

## BUYURTMA 30 — 22-dek limitdan keyin qolganlar (2026-12-22 08:35Z, chat)
Fakt: 21-dek 18:17Z ishga tushish limit sababli 40 s da to'xtadi; 22-dek 04:18Z ishga tushish 45 daqiqa ishlab limitda to'xtadi (NATIJA yozilmagan). U ishda: RC-41 → Buffer 22-dek 20:00Z, RC-42 → 23-dek 20:15Z (ikkalasi scheduled, PostActionSuccess). RC-40 dup_check FAIL (RC-24 bilan 0.46) bo'lgani uchun matni o'zgartirilgan, lekin render tugamagan; SRM EP-13 /tmp da yasalayotgan edi — yo'qolgan, Buffer'da yo'q.
Chat bajardi: RC-40 BOSS'ning yangi matni (porch fon, 7 qator yangi, sarlavha "Fake $999 Laptop Alert. Penny Read Him Grandma's Note") bilan qayta yasaldi: dup_check WARN 0.38, qc_gate PASS (rocco_rc40_fake_amazon_text_qc.json), kontakt varaq ko'rildi.
BOSS, keyingi ishga tushishda BIRINCHI:
1. RC-40 ni ko'rib chiq va Buffer'ga `--ai`: 24-dek ≥20:25Z (RC-42 dan 24 soat 10 daqiqa keyin), tavsif rc40_desc.txt.
2. SRM EP-13 ni qayta yasab 24-dek slotiga qo'y (EP-12 23-dek 18:00Z dan ≥24 soat 10 daqiqa keyin).
3. Limit xavfi: ishni qisqa qadamlarga bo'l, har tugagan qadamdan keyin darhol commit+push (keyingi ish /tmp da yo'qolgan narsani qayta yasamasin). Avval rejalash (Buffer), keyin yangi video.
4. ZAXIRA qatorini state.md ga yoz. Natija: NATIJA (30).
NATIJA (30) 2026-12-22 11:10Z, vazifa B:
1) RC-40 → Buffer 6b2a55fc706b0a7980855ddf, 24-dek 20:30Z. DIQQAT: chatdagi versiya to'liq dup_check'da FAIL edi (kadrlar 4/12 RC-29 bilan: porch_boxes + rocco_study fonlari). Matn va ovoz o'zgarmadi, fonlar porch3d + rocco_office3d ga almashtirilib qayta render: dup WARN (kadr 1/12, matn 0.38), qc_gate PASS, "$999" alohida ASR'da eshitildi.
2) SRM EP-13 '99 Sq Ft Studio: The Bed Folds Over the Sofa' noldan yasaldi → Buffer 6b2a54a40a319e7d2287c060, 24-dek 18:15Z.
3) Har qadamdan keyin push qilindi. 4) ZAXIRA: Rocco 3, SRM 3, CI 0.
NATIJA (29): RC-41/42 22/23-dek rejada. Ovoz taqqoslashi hali yo'q — Kokoro videolari hali chiqmagan; bazis (RC-36..39 ko'rishlari) results.md 22-dek da. CI EP-03 ovozi sinalmadi (rasm yo'q).

## BUYURTMA 31 — CI EP-03 Vasa tayyor + CI kunlik rejimi (2026-12-22 12:30Z, chat)
Shohjahon 22-dek: "Nega certified idiots da prosmotrla yoq?" Studio (chat, 22-dek 12:05Z): EP-01 4, EP-02 2 ko'rish; Shorts lentasidagi ko'rsatish 0, ko'rishlarning 100% kanal sahifasidan. Sozlamalar to'g'ri (1080x1920, not MFK, cheklov yo'q). Sabab (taxmin): 10 kunda 2 video — YouTube kanalni sinashni boshlamagan.
Chat bajardi: EP-03 Vasa 60 s (work/certified/ep03v3/ep03_vasa_60.mp4, 58.9 s, -14.5 LUFS, 48 kHz, 32 kesim) — 17 kadr Flow'da (bepul), ovoz BEPUL Kokoro am_michael (ElevenLabs to'lanmaydi), ASR 0.94 (farq faqat raqam yozilishi), kontakt varaq ep03_sheet.png ko'rildi. Tavsif desc.txt (manbalar, AI belgisi).
BOSS:
1. EP-03 ni ko'rib chiq (rejissor) va CI Buffer'ga `--ai --category 23`: 23-dek 15:30Z (slot 10–12 ET). Sarlavha: "Sweden's Mightiest Warship Sank in 1 Kilometer #shorts".
2. CI HAJMI: kuniga 1. Ovoz endi bepul Kokoro (engine/free_dialogue.py, bitta diktor 'N' = am_michael, tezlik 1.05) — ElevenLabs kutilmaydi. Rasmlar Flow'da (chat, Chrome yoqiq paytda). Keyingi: EP-04 Eiffel (img_orders.md), 60 s.
3. Natija: NATIJA (31), state.md CI qatori va ZAXIRA.
NATIJA (31) 2026-12-23 10:25Z, vazifa B: EP-03 → CI Buffer 6b2ba0fcd2c51bc38259da03, 23-dek 15:30Z (--ai, kat. 23). DIQQAT: 0–1 kadrda hook matni yana chetdan kesilgan edi (render_ep.py pop effekti, EP-02 dagidek) → ep03_vasa_60_v2.mp4 yuklandi. EP-04 Eiffel rasmlari kerak (Flow, kompyuter yoqiq chat) — usiz CI 24-dekdan bo'sh.
NATIJA (29, davomi) 2026-12-23 11:00Z — CHATGA: birinchi Kokoro videosi RC-41 14.4 soatda 105 ko'rish; shu yoshda RC-33/35/36/37/38 = 437/890/772/547/1,136 (−86% mediandan). Ovoz, ochilish VA uzunlik (17 → 35 s) birga o'zgargan, sabab noma'lum. Studio'da RC-41 "Продолжили смотреть" ni ko'ring. TAKLIF (qaror chat/Shohjahonniki): RC-42 ham past bo'lsa, RC-44 = Kokoro ovozi + 15–18 s — shunda ovoz va uzunlik ajraladi.

## BUYURTMA 32 — Rocco va SRM qisqa versiyalari (2026-12-23 14:45Z, chat) — 1–2-band BAJARILDI
ROZILIK: HA (Shohjahon, chat, 23-dek 15:38Z, faqat shu 4 video). 1–2-bandlar BAJARILDI 23-dek ~16:15Z chat orqali, Buffer oynasida: post id, slot, sarlavha, tavsif, AI belgisi o'zgarmadi, faqat fayl almashdi (qayta ochib tekshirildi: RC-42 14.53 s, RC-40 13.80 s, RC-43 14.37 s, EP-14 17.40 s). VAZIFA SESSIYASI QAYTA ALMASHTIRMASIN, yangi post ochmasin va hech birini delete qilmasin. (3-band kuchda.)
1. Rocco: rejadagi uzun videolar o'rniga qisqasini o'sha slotga qo'y (avval yangisini draft/schedule tekshir, keyin eskisini delete; 1 post/24 soat limitini hisobga ol; --ai; sarlavha va tavsif o'zgarmaydi):
   - RC-42 6b29ffde57f52dcb11fbff00 (23-dek 20:15Z) → work/rocco/r42s/rocco_rc42_short.mp4, tavsif r42/rc42_desc.txt
   - RC-40 6b2a55fc706b0a7980855ddf (24-dek 20:30Z) → work/rocco/r40s/rocco_rc40_short.mp4, tavsif r40/rc40_desc.txt
   - RC-43 6b2ba9a1b205fc5c2e3abc6c (25-dek 20:45Z) → work/rocco/r43s/rocco_rc43_short.mp4, tavsif r43/rc43_desc.txt
   dup_check (chat, 14:28Z): uchalasi faqat O'ZINING uzun asl nusxasiga o'xshagani uchun FAIL (r42/r40/r43, ular chiqmaydi); boshqa eski videolarga kadr va matn FAIL yo'q, faqat RC-43 sarlavhasi WARN 0.40. Bu FAIL almashtirishga to'siq emas. LEKIN bitta mavzuning uzun va qisqasi ikkalasi chiqmasin.
2. SRM: EP-14 6b2ba83817fd51e0afd2f8c0 (25-dek 18:30Z) → queue/srm_ep14_floorbed_90sqft_short.mp4 (17.4 s). EP-12/EP-13 26 s lik o'zgarmaydi — taqqoslash uchun.
3. Yangi videolar: Rocco 14–20 s, SRM 15–18 s (rocco.md / srm.md MA'LUMOT 23-dek). RC-44 va EP-15 shu qoidada.
4. CI: EP-04 Eiffel chiqqan — qayta yasalmasin. EP-05 matni va rasm buyurtmasi: work/certified/ep05/script45.txt, img_orders.md. Rasmlar tayyor bo'lgach render.
Kutilayotgan natija (48 soat): Rocco 550–1,200 ko'rish; pastroq bo'lsa sabab ovoz deb ko'riladi va keyingi sinov — ovoz.
