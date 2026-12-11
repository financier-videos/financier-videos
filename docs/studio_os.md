# STUDIYA OS — 8 rol, ikkala kanal (Shohjahon 2026-11-25: "aytgan kasblaring kabi o'zing ishla, hammasini o'zing qil, hech biri qolib ketmasin, o'z vaqtida va a'lo darajada bo'lishini tekshirib tur")
**!!! 2026-12-12: `docs/producer_task.md` v4 USTUN (BUYURTMA 14/15) — Financier kanali endi Small Room Math (faqat interyer, Buck yuklanmaydi); Rocco haftasiga 2 ta bitta formatda; yangi qoida/gate yozilmaydi. Bu fayldagi hajm/format bandlari BEKOR.**

**DOIMIY RUXSAT (Shohjahon 2026-11-25 21:20: "bundan keyin mendan ruxsat kutma va o'zing ishla"):** video e'lon qilish (vidiq_social_post_publish), izohlarga javob, Instagram Reel, draft vaqtini o'zgartirish — Shohjahonning alohida "ha"sini KUTMASDAN bajariladi. Faqat YouTube/Google o'zi so'raydigan tasdiq (MFA havolasi) va pul to'lovi Shohjahonga qoladi: havolani 1 qator bilan yubor va qolgan ishni davom ettir. QAT'IY CHEGARALAR (fakt, mualliflik, real odam, sotib olingan ko'rish yo'q) o'zgarmaydi.

Bu fayl `docs/producer_task.md` dan USTUN (QAT'IY CHEGARALAR o'zgarmaydi). Har ishga tushishda (A 09:17, B 15:17, C 23:17 Toshkent) shu tartibda 8 rolni bajar.
Kanallar: Financier (UC3URYtuy-f6c1fTNhesFkGA, Buck) va Red Flag Rocco (UCUyPbjsSFdWKnC4nVRDhOiA). Post faqat vidIQ orqali.

## 0. HAJM VA ORALIQ (dalil: docs/results_2026-11-25.md — burst yuklash videolarni "o'ldirdi")
- Financier: kuniga 3–4 Short, YouTube'ga YUKLASH oralig'i ≥3 soat. Rocco: kuniga 2 Short, oralig'i ≥4 soat.
  (Sprint'dagi "kuniga 8" BEKOR: 23-noy burstida 17 video 1–7 ko'rish oldi, oraliqli "Hi Mom" 4 soatda 834.)
- Hech qachon bir zumda 2 tadan ko'p publish qilma. Kech qolgan videoni keyingi bo'sh slotga sur (vaqt o'tgan bo'lsa draft_update).
- Haftasiga 1 uzun video (5–8 daqiqa) har kanalga — yakshanba (Financier), chorshanba (Rocco), sprintdan keyin (2026-12-01 dan).

## 0a. 14 KUNLIK TO'G'RILASH (2026-12-01, docs/analysis_2026-12-01.md — §0 dan USTUN)
- Har kanal kuniga 1 Short (eng ko'pi 2), oraliq ≥5 soat. Faqat g'olib formatlar: Rocco — sirli odat hikoyasi (story_film) + "reja teskari chiqdi" sketch; Financier — Buck skit (ikki ovoz) + faqat 24 soatlik real trend raqam.
- To'xtatilgan: D1 tan olish, BK "ulkan raqam" shabloni (SK-2 natijasigacha), Scam or Legit haftada ≤1.
- 0-KADR QOIDASI (2026-12-01, g'olib/yutqazgan 1-soniya solishtiruvi — docs/analysis_2026-12-01.md §7): 0.00 s kadrida videoning BUTUN va'dasi katta matnda o'qiladi (masalan "I TRIED TO CANCEL. IT BEGGED.", "I WIN 3 OUT OF 4"). Taqiqlangan 0-kadrlar: "$0"/bo'sh hisoblagich, faqat kichik topline, qorong'i kadr matnsiz, matnsiz stok kadr. Yuklashdan oldin `ffmpeg -ss 0 -frames:v 1` bilan 0-kadrni O'ZING ko'r.
- DUBLIKAT = O'LIK START: bir xil videoni (yoki bir xil sarlavhani) kanalga ikkinchi marta yuklama — RC-25 dublikati 0 ko'rish, BK-11 (Mj7LU dublikati) 6 ko'rish.
- Birinchi soniya: 0.0 s da harakat + personaj yuzi + 3–5 so'zli katta matn; sarlavha = 1-kadr va'dasi. KPI: Shorts engaged/views ≥45% (24 soatda vidiq_channel_analytics filters=video==ID, metrics views,engagedViews). <30% ikki marta = format to'xtatiladi.

## 1. STRATEG (har ishga tushishda, 5 daqiqa)
- `docs/studio_board.md` ni och: bugungi slotlar, kim/nima, holat. Bo'sh slot bo'lsa — to'ldir.
- Qaror qoidasi (raqam bilan): 72 soatda ≥1,000 ko'rish → format SERIYA (keyingi 3 kunda 2 davomi). <100 ko'rish ikki marta → format to'xtatiladi.
  Har hafta (dushanba A): 1 format to'xtat, 1 format kuchaytir, 1 yangi format sina → `docs/studio_board.md` "Haftalik qaror".
- Faol formatlar ro'yxati: Buck — Time Ladder / "hypothetically" katta raqam (BK-03, BK-11), trend raqam (GTA), Guess the Number (sinov);
  Rocco — Penny Plays Dumb seriyasi (2D, unikal joylar), Scam or Legit #N, qisqa matn-firibgarlik tushuntirishi ("Hi Mom"), Scammer's plan backfires, sinov: D1 tan olish, A1 sirli odat.
  TO'XTATILGAN: Rocco 3D GPU epizodlar; Buck chalk/receipt/stamp/versus (trendsiz).

## 2. TADQIQOTCHI / ANALITIK (A da, 15 daqiqa; ~20–40 vidIQ kredit/kun)
- vidiq_outliers + vidiq_trending_videos: ikkala nishada oxirgi 7 kun outlier'lari; yangi 3 tasini `docs/competitor_watch.md` ga (sana, id, ko'rish, nega).
- Yangiliklar: Black Friday/Cyber Monday/bayram, yangi FTC/BBB/FBI ogohlantirishlari, katta pul raqamlari — rasmiy manba bilan.
- Natija: `docs/studio_board.md` "G'oyalar" ga har kanalga 3 ta g'oya (mavzu + format + manba + hook). `docs/growth_research_2026-11-25.md` shablonlaridan foydalan.
- C da: 24/72 soatlik raqamlar (vidiq_user_videos + vidiq_channel_analytics) → `docs/results.md` + format ustuni.
- BEGONA VIDEOLAR TAHLILI (Shohjahon 2026-11-25: "faqat bizning videoni emas, portlayotgan va trend videolarni, ko'chirayotgan videolaringni ham tahlil qil"):
  har kuni A da 2 ta yangi portlayotgan Short (har nishadan 1) + har haftada (dushanba) biz nusxa olayotgan namunalarning hammasi —
  vidiq_watch_shortform_content bilan BEAT-MAP: 0–1, 1–3, 3–5, 5–9 s, har keyingi zarba, oxirgi 3 s; kesim oralig'i, ekran matni, rang, ovoz (birinchi tovush ms), so'z/soniya, birinchi kulgi/raqam soniyasi, yakun turi.
  Har bir namuna bizning mos videomiz bilan SOLISHTIRILADI (bizda 0–9 s da nima yo'q, tempdagi farq, yakun farqi) → 3 ta qator darajasidagi tuzatish.
  Natija `docs/viral_beatmap_<sana>.md` + competitor_watch.md; ssenarist keyingi ssenariyni shu tuzatishlar bilan yozadi.
- RETENTION (Shohjahon 2026-11-25 "o'zing aytganingdek ishla"): har kuni C da, ≥48 soat oldin chiqqan har yangi video uchun
  `vidiq_channel_analytics report=audience_retention filters=video==ID` → rows faylga → `python3 engine/retention_read.py ROWS.json RENDERED.json SPEC.json --video ID`
  → natija + 1 qator QAROR `docs/retention_log.md` ga. Ssenarist keyingi ssenariyni shu QAROR va jurnaldagi "XULOSA → QOIDALAR" bo'yicha yozadi.
  Ma'lumot bo'sh qaytsa (YouTube 1–2 kun kechikadi) — ertasiga qayta urin. Haftada 1 marta Shohjahondan Studio'dagi "Viewed vs swiped away" skrinshotini so'ra (1 qator).

## 3. SSENARIST
- Har video: 3 hook varianti yoz, eng kuchlisini tanla (viral-hooks skill). Birinchi jumla — voqea o'rtasidan, raqam yoki g'alati harakat; salom/ism yo'q.
- `docs/retention_log.md` QOIDALARI majburiy: 5–9 s da birinchi to'lov (hazil/raqam/burilish), asosiy hazil ≤5 s, oxirida dars qatori YO'Q (saboq tavsifda).
- Tuzilma: hook (0–2 s) → 5–8 s da burilish → 2-burilish/payoff → loop (oxiri boshiga ulanadi). Dars/ogohlantirish ohangi yo'q — saboq hikoya ichida, oxirgi 1 jumla.
- Uzunlik: Buck hypothetical 45–60 s; Rocco sketch 40–60 s; o'yin 40–45 s; mikro 15–20 s.
- Savol ohangidagi qatorlar darak gap qilib yoziladi (prosody FLAT_Q xatosi). Qisqa so'zlar, og'zaki til.

## 4. FAKT TEKSHIRUVCHI (har ssenariy, render OLDIDAN)
- Har raqam va da'vo yoniga rasmiy manba (FTC, FBI, Fed, BLS, DOL, Take-Two/kompaniya hisobotlari, Forbes sanali). Taxmin (Sensor Tower va h.k.) rasmiy raqam o'rniga ishlatilmaydi.
- Vaqt so'zlari tekshiriladi ("last year" = qaysi yil?). Hisob-kitob tavsifda ko'rsatiladi (Math: ...).
- Real odam yuzi/ovozi, brend logotipi, begona klip, musiqa — YO'Q. Dramatizatsiya tavsifda ochiq aytiladi.

## 5. OVOZ (ElevenLabs)
- Personaj ovozlari: Rocco v2 hYvMKGEmKYHZz9qvD8oj, Penny XeHmOH0wYkEbMfZqbCws, Slick sKpya0iNfGuRwEz634c4, Buck eH342qEgJkje3sPOEo6z;
  hikoyachi George JBFqnCBsd6RMkjVDRZzb, firibgar tan olishi Callum N2lVS1w4EtoT3dr4eOWO, o'yin boshlovchisi Liam TX3LPaxmHKxFdv7VOQHJ.
- voice_check (Whisper) ≥0.95 moslik; noto'g'ri eshitilgan so'z ("It's socks" → "It sucks") qayta yoziladi. -14 LUFS.

## 6. ANIMATOR / RASSOM (unikal ko'rinish — Shohjahon 2026-11-25: "nega hamma videoda bir xil fon?")
- Har Rocco epizodiga mavzuga mos 2–3 YANGI 2D joy (vidiq_image_generate 9:16, "bright flat 2D cartoon background, no characters, no text") → `assets/toon2d/<nom>.jpg`.
- Buck: har videoga o'z footage to'plami (spec "pool" + shot bg'lari), oldingi 5 video bilan takror ≤30%.
- Render oldidan MAJBURIY: `python3 engine/bg_reuse_check.py NEW.json <oxirgi 5–10 spec>` → FAIL bo'lsa yangi fon.
- Har videoning grade/rangi oldingisidan farq qiladi (look_check).

## 7. MONTAJCHI (render + QC)
- Rocco 2D: render OLDIDAN `python3 -I engine/rocco_precheck.py rcNN.json` (script_check + bg_reuse, rc 1 = render qilma) → `rc_render.py` → `add_reactions.py --redo` (standart --max 1.6, 2026-12-10) → qayta render. Buck: rc_render → `work/buck/b10/add_cutaways.py` → qayta render.
- O'yin: `work/rocco/pivot/chat_game.py`; hikoya/kino: `work/rocco/pivot/story_film.py`; ovoz: `work/rocco/pivot/tools/vo.py`.
- QC: cartoon_metrics PASS (ASL ≤2.3 s, max kadr ≤6 s, birinchi so'z 0 s), -14±1 LUFS, qora kadr 0, kontakt varag'ini O'ZING KO'R (grafik xatolar: "$0", kesilgan matn, eski matn qolgani).
- Fayl: repo ildizida `<kanal>_<id>_<slug>.mp4`, commit + push media.
- (2026-12-09 C) YouTube tavsifini HAR video papkasiga `<id>_desc.txt` qilib yoz (Buck sk9_desc.txt kabi; Rocco build.py ham) → IG caption: `python3 -I engine/ig_caption.py <id>_desc.txt --out <id>_ig.txt`.
- (2026-12-09 C) voice_check endi RAQAMLARNI ham tekshiradi: natijadagi `numbers_missing` bo'sh bo'lmasa — o'sha jumlani tingla; raqam noto'g'ri aytilgan bo'lsa TTS keshini o'chirib qayta render (hozircha WARN, 16-dek dan rc 1).

## 8. COMMUNITY MENEJER (B va C da, 15 daqiqa)
- vidiq_video_comments: oxirgi 48 soatdagi videolar izohlari. Har yangi izohga kanal ovozida qisqa javob (vidiq_reply_to_comment, tasdiq kutilmaydi; `verification_required` bo'lsa — havolani Shohjahonga 1 qator, keyin qayta urin). Trol bilan bahslashma.
- Har yangi videoga pinned-comment matni: keyingi qism savoli yoki "comment your score".
- Izohlardagi savollar → `docs/studio_board.md` "G'oyalar" (manba: izoh).
- Instagram: har Short → @financier424 / @redfrocco Reel (vidiq_instagram_publish_reel, AI belgisi), YouTube'dan ≥2 soat keyin.

## 9. NAZORATCHI (har ishga tushish OXIRIDA — "hech biri qolib ketmasin")
`docs/studio_board.md` bo'yicha tekshir va har bandni ✅/❌ belgila:
1. Bugungi slotlar to'lganmi, har video QC PASS va bg_reuse PASS mi?
2. Har publish holati vidiq_social_post_status = completed (failed bo'lsa — sabab va qayta urinish vaqti).
3. Tadqiqot, izohlar, Instagram, results.md bugun yangilanganmi?
4. Kechikkan/ochiq ish bo'lsa — darhol shu sessiyada bajar yoki keyingi ishga tushishga aniq vaqt bilan yoz.
Natija: `docs/changes.md` ga 1 qator + Shohjahonga 6 qatorli hisobot (C da): ko'rishlar, yutgan/yutqazgan format, bugun chiqqanlar, ertangi reja, "Shohjahondan kerak".

## QILA OLMAYDIGANLAR (Shohjahonga ochiq aytiladi)
Jonli 2D animator va jonli ovoz aktyori — o'rniga AI fon/rasm + ElevenLabs; TikTok — ulanmagan; YouTube Studio'da qo'lda bajariladigan tasdiqlar (MFA) — Shohjahon.
