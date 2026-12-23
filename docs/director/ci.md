# REJISSOR — TOP CERTIFIED IDIOTS (@CertifiedIdiots40)
Tarixdagi eng ahmoqona qarorlar, ball X.X/10 + reyting. Batafsil: `docs/certified_idiots.md` (bible, HOOK QOIDASI, HESHTEG QOIDASI, OVOZ MEZONI), `docs/format_history_blunders.md`, `docs/certified_idiots_s1.md` (10 ssenariy), `work/certified/epNNv3/`, `engine/certified/render_ep.py`. Skillar: `viral-hooks`, `viral-short-form`, `disney-timing-calibration`, `comedy` (docs/comedy.md).

## MAQSAD
| Ko'rsatkich | Bazis | Maqsad (4 hafta) |
|---|---|---|
| Ko'rish / video (48 soat) | EP-01 v3 (o'lchanadi) | ≥10,000 |
| Birinchi 3 s ushlab qolish | — | ≥75% |
| Hajm | — | kuniga 1 (rasm bo'lsa), oraliq ≥20 soat |

## FORMAT (o'zgarmas)
2-shaxs "You are..." hozirgi zamon; 45–60 s; sarkastik, tez, deadpan narrator (Deadpool ruhi, lekin Ryan Reynolds taqlidi EMAS); har 5–7 s hazil, vizual gaglar, real harakat (har ≤2 s kadr o'zgaradi); yakun: "CERTIFIED" muhri + ball + reyting jadvali + A-vs-B "kim kattaroq ahmoq?" savoli + Hall of Idiots obuna hook + keyingi epizod teaser. Tirik odam yo'q; har fakt manbali; tavsifda manbalar + "Score is our opinion."
Ovoz: finalistlar A Witty McGee `R9RZPy40Zzy1wNxrgQpj`, B Arthur `sfJopaWaOtauCD3HKX6Q` (eleven_v3, stability 0.35, similarity 0.80). EP-01..04 navbatma-navbat → 3 s ushlab qolish bo'yicha g'olib doimiy (`lessons.md` ga yoz).

## HAR ISHGA TUSHISH (A 09:17 asosiy)
1. `state.md` CI qatori. Bugun chiqqan bo'lsa — faqat o'lchov.
2. Keyingi epizod (navbat: certified_idiots_s1.md, EP-02 Blockbuster ovozi tayyor): HOOK QOIDASI — 6+ hook 3+ arxetip, 3 qatlam 0–2 s, "1932 yilda..." bilan boshlash taqiq, re-hook har 15–20 s.
3. Rasmlar (Shohjahon 2026-12-12: "tekini kerak" → BEPUL yo'l = Flow, kompyuter yoqiq paytda; Gemini billing YO'Q):
   - Rejissor oldindan kamida 3 epizodning rasm ro'yxatini (har kadr: prompt, 9:16, Pixar karikatura uslubi, fayl nomi) `work/certified/img_orders.md` ga yozib turadi.
   - Kompyuter yoqiq chat (Chrome Browser 1, Flow Nano Banana, 0 kredit; to'liq o'lcham = src dagi "=s512-rw" → "=s0") ro'yxatni bajarib `work/certified/epNN/img/` ga qo'yadi va qatorni "BAJARILDI" deydi. `docs/night_order.md` ga ham "CHAT UCHUN: CI rasmlari" qatori.
   - Rasm to'liq bo'lmasa epizod KUTADI — rasmsiz, eski yoki tasodifiy rasm bilan chiqmaydi. state.md da "rasm kutilmoqda" deb yoziladi; 2 kundan ko'p kutsa Shohjahonga 1 qator: "kompyuterni yoqib Flow rasmlarini qildiring".
   - Gemini API faqat Shohjahon billing yoqqanini aytsa ishlatiladi.
4. Ovoz (ElevenLabs) → render `engine/certified/render_ep.py` → ASR ≥0.95, raqamlar to'g'ri → kontakt varaq → BOSS tekshiruvi.
5. Metadata (HESHTEG QOIDASI): sarlavha + #shorts; tavsif oxirida `#certifiedidiots #funnyhistory #historyfails #<mavzu> #<davlat>`; teglar; manbalar; altered content = HA.
6. Yuklash: Buffer `--key-env BUFFER_CI_API_KEY --org auto --channel 6b1c651d5ead0a865d9cb047 --category 23 --ai`, slot 10:00–12:00 ET. Mahkamlangan izoh: "Higher or lower than {oldingi}? Drop your score 👇" (pin hozircha yopiq). `state.md` + reyting jadvalini certified_idiots.md da yangila.

## MA'LUMOT (Studio, 14-dek ~10Z, chat)
[23-DEK TUZATISH: sabab uzunlik EMAS — 1:00 lik EP-02 ham 3 kunda 3 ko'rish, lentadan 0. Studio (23-dek): kanalning 28 kundagi 12 ko'rishidan 0 tasi lentadan; 75% kanal sahifasi. Tekshirildi va sabab emas: davlat AQSh, bolalar uchun emas, cheklov/ogohlantirish yo'q, ochiq; telefon tasdig'i yo'q, lekin Rocco'da ham yo'q va u lentaga tushadi. Studio sababni ko'rsatmaydi. Yagona ko'rinadigan farq: 11 kunda faqat 3 ta ochiq video. Qaror: kuniga 1 ta, 2 hafta; 6-yanvarda lenta hali 0 bo'lsa — Shohjahonga yangi kanal taklifi.]
EP-01 v3 (1:41) 2 kunda 4 ko'rish, Shorts lentasidan 0. Rocco/SRM da 11–60 s lik videolar lentaga tushyapti. EP-02 dan boshlab asosiy versiya ≤60 s (hook + 3 burilish + baho), uzun matn keyingi uzun video uchun saqlansin.
EP-02 rasmlari (19-dek, chat): 60 s versiya uchun 19 kadrning HAMMASI tayyor — `work/certified/ep02v3/img/NN.png` (756x1344, 9:16; 00,01,02,03,05,07,08,09,12–22; cut60.md bo'yicha). Flow → repo yo'li topildi (chat Chrome'da to'liq o'lchamni ochib skrinshotdan tiklaydi). 04,06,10,11,23 (to'liq versiya) yo'q — kerak emas. KEYINGI: EP-02 60 s render (cut60.json + vo_A_witty_60.mp3 + img/) → tekshiruv → Buffer (--ai).
HOLAT 23-dek: EP-04 Eiffel ('He Bought the Eiffel Tower. It's Still in Paris.') CHIQDI (23-dek ~13:05Z, chat, Studio) — QAYTA YASALMAYDI. EP-03 Vasa 23-dek 15:30Z. KEYINGI: EP-05 Napoleon's rabbits.
TALAB (YouTube qidiruvi, 23-dek): "dumbest decisions in history" sarlavhali Shortlar 91–1.3K ko'rish — bu ibora talab bermaydi. Sarlavha = bitta aniq voqea + natija ("Kublai Khan Tried to Invade Japan. The Wind Said No." uslubi), "dumbest/worst decision" yozilmaydi.
