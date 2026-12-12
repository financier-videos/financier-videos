# INTERYER EP-06 — "She Asked for a Secret Reading Nook" (6.96 m², 2.4 × 2.9 × 2.6 m, 75 sq ft) — skill: small-space-architect

Nega bu mavzu (tomoshabin dalili): virlo.ai "Room Makeovers & Styling" ro'yxatida eng ko'p ko'rilganlar bola/oila his-tuyg'usi bilan (bolaning xonasi 13.3M, qizining orzu karavoti 3.1M Shorts). Kichik xonaning o'zi emas, "kim uchun" hikoyasi tortadi (lessons.csv 56-saboq).
Brief (odatiy holat): ~9 yoshli bola, bitta twin karavot, kitob o'qish burchagi, uy vazifasi stoli, kiyim, o'yinchoqlar. Eshik janub devorda (x 1.5–2.3, ichkariga ochiladi, ilgagi sharqda), deraza g'arb devorda (y 2.0–2.8, tokcha 0.9).
OLDIN: twin karavot xona o'rtasida, alohida shkaf, komod, stol, kitob javoni, o'yinchoq qutisi, puf, qutilar va kir savat; bola tik turadi.
Sinov o'zgaruvchisi: "orzu" hikoyasi + yorug'lik payoff (pardali burchak, LED yonadi). 12 usuldan: 6 (deraza yonidagi o'tirish/yotish burchagi), 9 (karavot ustidagi ko'prik shkaflar), 7 (shipgacha shkaf, sirpanuvchi eshik), 12 (bitta buyum — ikki ish: kitob javoni = burchak devori; o'tirg'ich = o'yinchoq qutisi). EP-05 dagi tortmali karavot va osma stol takrorlanmasligi uchun karavot "alkov" (uch tomoni yopiq, parda) ko'rinishida, stol devor tokchasi.

| # | Buyum | Joyi (JG burchakdan, m) | O'lchami / izoh |
|---|---|---|---|
| 1 | Alkov karavot, shimol devor bo'ylab, ostida 2 tortma (janubga) | x 0–2.0, y 1.9–2.9 | twin matras 0.965 × 1.905, asos 0.42, matras ustki sathi 0.60; tortmalar 0.5 chuqur, y 0.95 gacha tortiladi |
| 2 | Shipgacha kitob javoni — burchakning sharqiy devori | x 2.0–2.4, y 1.9–2.9 | 0.4 chuqur, javonlar 0.30 oraliqda, ichki tomonda kitob tokchalari |
| 3 | Ko'prik shkaflar karavot ustida + LED tasma, parda relsi | x 0.35–2.0 (deraza ochiq qolishi uchun), y 2.55–2.9, z 1.75–2.6 | 0.35 chuqur; matras ustida o'tirish uchun 1.15 m |
| 4 | Shipgacha shkaf, sirpanuvchi eshiklar | x 1.85–2.4, y 0.9–1.9 | 0.55 chuqur, ikki qator osma (1.0 va 2.0), oldida joy talab qilmaydi |
| 5 | Devor tokcha-stol + pegboard, osma (polga tegmaydi) | g'arb devor x 0–0.5, y 0.95–1.95, h 0.75 | stul orqaga 0.75 tortiladi (x 1.25 gacha) |
| 6 | O'yinchoq qutisi = o'tirg'ich (qopqoqli) | janub devor x 0–1.2, y 0–0.4 | o'tirish 0.45 |
| 7 | Gilam, ayiqcha (running gag), LED (alkov, shkaf ichi) 2700 K | — | — |

## Tekshiruv (arifmetika, `ep06 layout_check.py`)
- Kesishma yo'q, hamma buyum xona ichida.
- Eshik yoyi (markaz x 2.3, y 0, radius 0.8) bo'sh: o'yinchoq qutisi x ≤ 1.2, shkaf y ≥ 0.9.
- Asosiy yo'l eshikdan karavotgacha: stol (x ≤ 0.5) va shkaf (x ≥ 1.85) orasida 1.35 m. Tortmalar to'liq tortilganda (y 0.95) ham o'tish bor.
- Karavot ustida o'tirish: ko'prik shkaf osti 1.75 − matras 0.60 = 1.15 m (≥ 0.9).
- Deraza (g'arb, y 2.0–2.8) alkov ichiga yorug'lik beradi; ko'prik shkaflar shimol devorda, derazani yopmaydi. Deraza ichkariga qiyshayib ochiladi (tilt).
- Pol bo'shligi: xona 6.96 m². OLDIN band: karavot 2.00 + shkaf 0.45 + komod 0.40 + stol 0.50 + javon 0.24 + o'yinchoq qutisi 0.25 + puf 0.36 + stul 0.12 + qutilar 0.32 + kir savat 0.12 = 4.76 m² → bo'sh 32%. KEYIN band: alkov 2.00 + javon 0.40 + shkaf 0.55 + o'tirg'ich 0.48 = 3.43 m² (stol osma) → bo'sh 51%.
- Ko'prik shkaflar va osma stol devor tuzilmasiga mahkamlanadi; LED va rozetkalar — elektrik va mahalliy qoidalar.

## Video rejasi (37.3 s, 1080×1920; har 3 s da yangi qadam, EP-05 ritmidan farqli)
Hook 0–3.5 s: tartibsiz xona + bola + ayiqcha; "75 SQ FT." / "SHE WANTS A NOOK." (6 so'z).
Qadamlar: 1/5 THE BED GOES INTO AN ALCOVE · 2/5 A BOOKCASE MAKES THE WALL · 3/5 CABINETS BRIDGE OVER THE BED · 4/5 THE CLOSET SLIDES: NO DOOR SWING · 5/5 THE TOY BOX IS A SEAT.
Hikoya: 4 PM: HOMEWORK (stol) · 8 PM: THE CURTAIN CLOSES... · ...AND THE NOOK LIGHTS UP (LED, xona iliq va xiraroq) · TEDDY GETS A SHELF TOO.
Oxiri: FLOOR FREE: 32% → 51%, OLDIN/KEYIN + "WHAT WOULD YOU ADD?", birinchi kadrga loop.
Ko'rinish EP-05 dan farqi: kechki iliq yorug'lik payoff, lavanda/olcha/krem ranglari, eshik sharqqa yaqin, deraza burchak ichida.
Sarlavha (dup_check dan oldin): `She Asked for a Secret Reading Nook`
Skriptlar: `engine/interiors/build_ep06.py`, `engine/interiors/post_ep06.py`.
Tavsif: `A 75 sq ft (7 m²) room, and she wanted a secret reading nook. The bed moves into an alcove with drawers underneath, a floor-to-ceiling bookcase becomes the nook's wall, cabinets bridge over the bed with soft lights, the closet slides instead of swinging, and the toy box is a seat: half the floor stays free. What would you add? 3D visualisation, for ideas only. #smallroom #kidsroom #readingnook #tinybedroom #shorts`
