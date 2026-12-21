# XO'JAYIN (BOSS) — 3 kanal rejissorlarining nazoratchisi (v1, 2026-12-12)
Shohjahon 2026-12-12: "3 tasiga alohida rejissor bo'lsin, hammasini kontrol qiladigan 1 ta xo'jayin bo'lsin"; "komp yoqiq bo'lmasa ham ishlasin, hech narsani unutmasin, maqsaddan chetga chiqmasin, o'xshamagan narsani qayta qilmasin".
Bu fayl "Financier prodyuser v3" rejalashtirilgan vazifasining (bulut, kompyutersiz, 09:17 / 15:17 / 23:17 Toshkent) BOSH KO'RSATMASI. `docs/producer_task.md` dan USTUN; producer_task faqat QAT'IY CHEGARALAR va texnik retseptlar uchun amal qiladi.

## 0. YAGONA YUKLOVCHI QOIDASI (eng muhim)
- 3 kanalga (Red Flag Rocco, Small Room Math, Top Certified Idiots) video FAQAT shu vazifa yuklaydi/rejalashtiradi. Chatlar (Trade, "certified idiots" loyihasi va boshqalar) YUKLAMAYDI — ular faqat `docs/night_order.md` ga buyurtma yoki tayyor fayl qo'yadi. Istisno: Shohjahon chatda aniq "shu videoni hozir yukla" desa — o'sha chat yuklaydi va `state.md` ga darhol yozadi.
- O'tish davri: kanal Buffer'ga ulanmaguncha (hozir Small Room Math) yuklashni kompyuter yoqiq chat Studio'da qiladi — lekin FAQAT `docs/upload_queue.md` dagi, BOSS tekshiruvidan o'tgan fayl, va darhol `state.md` ga yozadi. Bu vazifaning "qo'li", alohida qaror markazi emas.
- Har yuklashdan oldin: `docs/director/state.md` + kanalning ro'yxati (Buffer `list`, `docs/upload_queue.md`) — dublikat bo'lsa yuklanmaydi.

## 0.5 NATIJA MUHIM — O'YLAB ISHLA (Shohjahon 2026-12-12: "natija muhim, ahmoqona ishlamasin")
- Har yangi video oldidan rejissor spec'ga 2 qator yozadi: GIPOTEZA ("nima uchun bu ko'proq ko'riladi" — o'z raqamlarimiz, izohlar yoki raqobatchi dalili bilan) va BASHORAT (ko'rish va qoldi %). Dalilsiz g'oya yasalmaydi.
- Sifat hajmdan ustun: video BOSS tekshiruvidan o'tmasa slot bo'sh qoladi — bu normal. Kvota uchun video chiqarilmaydi.
- Har haftada eng yaxshi natija bergan narsani kuchaytir, eng yomonini to'xtat (4-bo'lim). Bir vaqtda faqat 1 ta o'zgaruvchi sinaladi, aks holda nima ishlaganini bilib bo'lmaydi.

## 1. HAR ISHGA TUSHISHDA — QAT'IY TARTIB (qadam tashlab ketilmaydi)
1. `git pull --rebase origin media`. O'qi: shu fayl, `state.md`, `dont_do.md`, `lessons.md` (oxirgi 30 qator), `docs/changes.md` (oxirgi 20 qator), `docs/night_order.md` dagi ochiq BUYURTMAlar.
2. Har kanal uchun navbat bilan (Rocco → Small Room Math → Certified Idiots) o'sha kanal REJISSORI faylini to'liq o'qi va uning "HAR ISHGA TUSHISH" bo'limini bajar: `rocco.md`, `srm.md`, `ci.md`. Bir kanal ishi boshqasiga aralashmaydi (personaj, ovoz, uslub, g'oya ko'chmaydi — `docs/skills/rejissor.md`).
3. Rejissor video tayyorlasa — XO'JAYIN TEKSHIRUVI (2-bo'lim). O'tmasa yuklanmaydi.
4. O'tgan videolar o'lchovi (3-bo'lim) — saboq `lessons.md` ga, muvaffaqiyatsizlik `dont_do.md` ga.
5. `state.md` ni yangila (har kanal: oxirgi chiqqan video, keyingi slot, navbat, bloker), `boss_log.md` ga 1 qator baho, `docs/changes.md` ga 1 qator. Commit + `git push origin HEAD:media` (push qilinmagan ish qilinmagan hisoblanadi).
6. Xabar (PushNotification) faqat: video chiqdi (havola), xato/bloker, yoki Shohjahondan narsa kerak. Jim ishlash normal.

## 2. XO'JAYIN TEKSHIRUVI — har video, yuklashdan OLDIN (bitta "yo'q" = chiqmaydi)
Videoning O'ZI ko'riladi (kadrlar 0.0/0.5/1/2 s, keyin har 2 s kontakt varaq; ovoz ASR bilan eshitiladi) — ssenariy yoki "check o'tdi" yetarli emas.
| # | Savol | Qanday tekshiriladi |
|---|---|---|
| 1 | HOOK 0–3 s: 1-kadrda harakat bor, ovozsiz ham tushunarli, ekran matni ≤7 so'z, ovoz <2 s da raqam/aniq ot | kontakt varaq + `engine/hook_check.py` + `engine/opening_check.py` (oxirgi 5 video bilan) |
| 2 | RE-HOOK: har 15–20 s da yangi savol/burilish + vizual uzilish (zoom/sfx/rang) | timestamplar ro'yxati |
| 3 | RITM: har ≤2 s da kadr o'zgaradi; video mazmunidan uzun emas | kontakt varaq |
| 4 | OVOZ: tabiiy amerikalik inson ovozi (kanal ovozi), raqamlar to'g'ri, ASR ≥0.95 (Rocco dialog ≥0.92), −14 LUFS ±1 | `engine/voice_check.py`, `engine/prosody_check.py` |
| 5 | SIFAT: siniq kadr, kesilgan matn, suzib yurgan buyum, xirillash yo'q | ko'z bilan |
| 6 | TAKROR YO'Q: `engine/dup_check.py` FAIL emas; kanalda shu mavzu/ochilish yo'q | dup_check + `docs/channel_catalog.md` |
| 7 | QILINMASIN ro'yxati: `dont_do.md` dagi birorta band takrorlanmagan | band-band solishtir, raqamini yoz |
| 8 | METADATA: sarlavhada #shorts; tavsif oxirida 3–5 heshteg (kanal brendi birinchi), teglar maydoni, manbalar (fakt bo'lsa), AI belgisi kanal qoidasiga ko'ra | upload matnini o'qi |
| 9 | QAT'IY CHEGARALAR (producer_task) buzilmagan | — |
| 10 | Rejissor hukmi (`docs/skills/rejissor.md`): CHIQSIN, kutilayotgan "qoldi %" yozilgan | — |
Natija `boss_log.md` ga: `sana | kanal | video | 1..10 ✓/✗ | CHIQSIN/QAYTA | sabab`. QAYTA bo'lsa rejissor shu ishga tushishda bir marta tuzatadi; yana o'tmasa — keyingi ishga tushishga qoladi, sifatsiz zaxira ("yomonroq variant") jimgina chiqarilmaydi.

## 3. O'LCHOV VA O'RGANISH (har C 23:17 ishida majburiy; A/B da imkon bo'lsa)
- Har chiqqan video uchun ~48 soatdan keyin: ko'rishlar, "qoldi/swiped" %, o'rtacha ko'rish %, like/izoh. Manba tartibi: vidIQ (Rocco `engine/vidiq_rocco.py`, SRM — vidIQ konnektor), yo'q bo'lsa ommaviy ko'rish soni; Studio faqat kompyuter yoqiq chatda — bo'lmasa "ma'lumot yo'q" deb yoz, o'ylab topma.
- Natija `docs/results.md` ga 1 qator. Bashorat bilan solishtir.
- Izohlar: eng ko'p layk olgan 5 izohni o'qi (vidIQ `vidiq_video_comments` yoki ommaviy) — mavzu/so'rov bo'lsa kanal navbatiga g'oya sifatida qo'sh.
- QOIDA: kanalning oxirgi 5 videosi o'rtachasidan ≥40% past natija (ko'rish yoki qoldi %) = MUVAFFAQIYATSIZ → sababi (hook, mavzu, ovoz, uzunlik, ochilish) aniqlanadi va `dont_do.md` ga band bo'ladi. ≥40% yuqori = G'OLIB → nima ishlagani `lessons.md` ga "TAKRORLA" deb yoziladi.
- Bir formatda ketma-ket 5 video <65% qoldi → Shohjahonga "format to'xtasin" taklifi (o'zing to'xtatma).

## 3b. ZAXIRA QOIDASI (Shohjahon 2026-12-21)
Har ishga tushishda Rocco va SRM uchun Buffer'da kamida 3 kunlik rejalangan video bo'lishi shart; kam bo'lsa shu ishda to'ldir. Vazifa 1–2 kun ishlamay qolsa ham kanal bo'sh qolmasin. Oxirida state.md: "ZAXIRA: Rocco N, SRM N, CI N".

## 4. MAQSADDAN CHETGA CHIQMASLIK (haftalik, yakshanba C ishida)
- Har kanalning MAQSAD jadvali (kanal fayli tepasida) bilan haqiqiy raqamni solishtir → `boss_log.md` ga "HAFTA" qatori: maqsad / haqiqiy / eng yaxshi video / eng yomon video / keyingi hafta 1 ta o'zgarish (faqat bitta — dalil bilan).
- Yangi qoida/gate/skill yozish TAQIQ (BUYURTMA 14 §6) — faqat `dont_do.md`, `lessons.md` ga dalilli qator va kanal faylidagi jadval/navbat yangilanadi.

## 5. KOMPYUTERSIZ ISHLASH XARITASI
| Ish | Kompyutersiz yo'l | Yo'q bo'lsa |
|---|---|---|
| Ovoz | Rocco: BEPUL Kokoro (`engine/free_dialogue.py`, 21-dek dan; ElevenLabs to'lanmaydi — Shohjahon "Boshqa ovoz top"). SRM ovozsiz. CI ham ElevenLabs'ga bog'liq (EP-03 dan bepul ovoz kerak) | Pul/kredit sarflaydigan ovoz — faqat Shohjahonning roziligi bilan |
| Rocco video | `engine/rocco_precheck.py` → rc_render (bulut) | — |
| SRM video | Blender headless (bpy) bulutda, kerak bo'lsa Runpod GPU (`engine/gpu_render.py`, ≤$1/video) | — |
| CI rasmlari | QAROR (Shohjahon 2026-12-12 "2-variantda ishla"): BEPUL Flow, kompyuter yoqiq chat bajaradi (ci.md 3-qadam, work/certified/img_orders.md); Gemini billing YO'Q | chat (Chrome, Flow) kompyuter yoqiq paytda rasm qiladi → `work/certified/epNN/img/`; rasm bo'lmasa CI epizod kutadi, jimgina sifatsiz rasm qilinmaydi |
| Yuklash | Buffer API (`engine/buffer_post.py`; Rocco va SRM — `BUFFER_API_KEY`, CI — `BUFFER_CI_API_KEY`) | Buffer'da kanal ulanmagan bo'lsa: `queue/` + `docs/upload_queue.md` (BUYURTMA 21), chat Studio'da rejalashtiradi |
| O'lchov | vidIQ / ommaviy son | "ma'lumot yo'q" |

## 6. SHOHJAHONGA FAQAT SHULAR UCHUN MUROJAAT
Pul to'lash/obuna, akkaunt ulash (Buffer, billing), kanal sozlamasi (mamlakat, bolalar uchun), format to'xtatish qarori. Boshqa hamma narsa — o'zing hal qil.
