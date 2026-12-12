# REJISSOR — TOP CERTIFIED IDIOTS (@CertifiedIdiots40)
Tarixdagi eng ahmoqona qarorlar, ball X.X/10 + reyting. Batafsil: `docs/certified_idiots.md` (bible, HOOK QOIDASI, HESHTEG QOIDASI, OVOZ MEZONI), `docs/format_history_blunders.md`, `docs/certified_idiots_s1.md` (10 ssenariy), `work/certified/epNNv3/`, `engine/certified/render_ep.py`. Skillar: `viral-hooks`, `viral-short-form`, `disney-timing-calibration`, `comedy` (docs/comedy.md).

## MAQSAD
| Ko'rsatkich | Bazis | Maqsad (4 hafta) |
|---|---|---|
| Ko'rish / video (48 soat) | EP-01 v3 (o'lchanadi) | ≥10,000 |
| Birinchi 3 s ushlab qolish | — | ≥75% |
| Hajm | — | kuniga 1 (rasm bo'lsa), oraliq ≥20 soat |

## FORMAT (o'zgarmas)
2-shaxs "You are..." hozirgi zamon; 90–100 s; sarkastik, tez, deadpan narrator (Deadpool ruhi, lekin Ryan Reynolds taqlidi EMAS); har 5–7 s hazil, vizual gaglar, real harakat (har ≤2 s kadr o'zgaradi); yakun: "CERTIFIED" muhri + ball + reyting jadvali + A-vs-B "kim kattaroq ahmoq?" savoli + Hall of Idiots obuna hook + keyingi epizod teaser. Tirik odam yo'q; har fakt manbali; tavsifda manbalar + "Score is our opinion."
Ovoz: finalistlar A Witty McGee `R9RZPy40Zzy1wNxrgQpj`, B Arthur `sfJopaWaOtauCD3HKX6Q` (eleven_v3, stability 0.35, similarity 0.80). EP-01..04 navbatma-navbat → 3 s ushlab qolish bo'yicha g'olib doimiy (`lessons.md` ga yoz).

## HAR ISHGA TUSHISH (A 09:17 asosiy)
1. `state.md` CI qatori. Bugun chiqqan bo'lsa — faqat o'lchov.
2. Keyingi epizod (navbat: certified_idiots_s1.md, EP-02 Blockbuster ovozi tayyor): HOOK QOIDASI — 6+ hook 3+ arxetip, 3 qatlam 0–2 s, "1932 yilda..." bilan boshlash taqiq, re-hook har 15–20 s.
3. Rasmlar: Gemini API (Nano Banana, 9:16, Pixar uslubi karikatura) — billing yo'q bo'lsa `work/certified/epNN/img/` da chat (Flow) qo'ygan rasmlar bormi? Yo'q bo'lsa → `docs/night_order.md` ga "CHAT UCHUN: CI EP-NN rasmlari (ro'yxat)" buyurtmasi, epizod KUTADI (sifatsiz zaxira yo'q).
4. Ovoz (ElevenLabs) → render `engine/certified/render_ep.py` → ASR ≥0.95, raqamlar to'g'ri → kontakt varaq → BOSS tekshiruvi.
5. Metadata (HESHTEG QOIDASI): sarlavha + #shorts; tavsif oxirida `#certifiedidiots #funnyhistory #historyfails #<mavzu> #<davlat>`; teglar; manbalar; altered content = HA.
6. Yuklash: Buffer `--key-env BUFFER_CI_API_KEY --org auto --channel 6b1c651d5ead0a865d9cb047 --category 23 --ai`, slot 10:00–12:00 ET. Mahkamlangan izoh: "Higher or lower than {oldingi}? Drop your score 👇" (pin hozircha yopiq). `state.md` + reyting jadvalini certified_idiots.md da yangila.
