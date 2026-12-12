# INTERYER EP-03 — "3 Kids, 3 Beds, One Tiny Room" (8.4 m², 2.9 × 2.9 × 2.7 m) — skill: small-space-architect

Brief (odatiy holat): uch bola bitta xonada; uch karavot, dars stoli, kiyim, o'yinchoqlar. Eshik janub devorda (x 1.95–2.75, ichkariga ochiladi), deraza sharq devorda (y 1.05–1.75, tokcha 0.9).
OLDIN: uchta karavot polni to'ldiradi (ikkitasi ramali, biri polda matras), komod deraza oldida, qutilar burchakda, o'yinchoqlar sochilgan; uch bola tik turadi.

| # | Buyum | Joyi (JG burchakdan, m) | O'lchami / izoh |
|---|---|---|---|
| 1 | Ikki qavatli karavot: pastda ko'k, tepada sariq | x 0–0.95, y 0.9–2.9 | past sath 0.42, yuqori sath 1.55, matras 0.15 |
| 2 | Uchinchi karavot burchakdan buriladi (marjon rang) | x 0.95–2.9, y 1.95–2.9 | sath 1.55, tagi 1.39 bo'sh |
| 3 | Uch kishilik stol (marjon karavot tagida) + 3 stul (har bolaga o'z rangi) | stol x 1.0–2.4, y 2.35–2.9 | balandligi 0.72 |
| 4 | 3 tortma ko'k karavot tagida, sharqqa ochiladi | x 0.05–0.89, y 1.40–2.87 | har bolaga bitta |
| 5 | Shipgacha shkaf, ikki eshik | x 0–0.6, y 0–0.9 | 2.7 baland, 3 rangli quti yuqorida va pastda |
| 6 | Deraza oldida o'tirg'ich = o'yinchoq qutisi (3 savat) | x 2.45–2.9, y 0.95–1.85 | o'tirish 0.45 |
| 7 | Har karavot va stolga LED chiroq, gilam, o'simlik, ayiq | — | — |
| 8 | 2 ta zina | ko'k-sariq: x 0.95, y 0.92–1.34; marjon: x 2.5–2.88, y 1.88 | — |

## Tekshiruv (arifmetika)
- Ship 2.7. Sariq matras usti 1.70 → shipgacha 1.00 m (≥ 0.9) ✔; marjon ham 1.70 → 1.00 ✔.
- Ko'k karavotda o'tirish: matras usti 0.57, yuqori sath tagi 1.39 → 0.82 m (bola uchun yetarli, kattaga past).
- Marjon karavot tagi 1.39, stol 0.72 → stol ustida 0.67; o'tirgan bola boshi ~1.1–1.2 < 1.39 ✔. Kattalar uchun bu stol EMAS.
- Eshik yoyi x 1.95–2.75, y 0–0.8 bo'sh (o'tirg'ich y ≥ 0.95, shkaf x ≤ 0.6) ✔.
- Shkaf eshiklari sharqqa 0.43 ochiladi → x 1.03 gacha; bu joy bo'sh ✔.
- Diqqat: o'rta tortma (y 1.89–2.36) to'liq ochilganda 1-stul (x 1.10–1.44, y 1.91–2.25) bilan to'qnashadi — tortmani ochishda stul stol tagiga suriladi.
- Deraza y 1.05–1.75: o'tirg'ich tokchadan past (0.45 < 0.9) ✔, yorug'likni to'smaydi.
- Pol (8.41 m²): shkaf 0.54 + ikki qavatli 1.90 + stol 0.77 + 3 stul 0.27 + o'tirg'ich 0.41 + o'simlik 0.06 ≈ 3.95 → band ~47%, bo'sh ~53% (videoda "31% → 52%", OLDIN: 3 karavot + komod + qutilar ≈ 5.8 m² band).
- Qurilish: yuqori sathlar devor konstruksiyasiga mahkamlanadi, to'siq matrasdan 0.30 baland; yuk ko'taruvchi qism va mahkamlash — mutaxassis va mahalliy me'yor hal qiladi. Ikki qavatli karavotning yuqorisi 6 yoshdan kichik bolaga mo'ljallanmaydi.

## Video — `interiors/interiors_ep03_3kids_90sqft.mp4` (~53 s, 1080×1920)
- 0 s dan ovoz va matn: "3 KIDS. 90 SQ FT." + "ONE ROOM. NO FLOOR LEFT." (izometrik OLDIN, uch bola).
- 3–4 s tartibsizlik uchib ketadi; 6 qadam: ikki qavatli → burchak karavot → uch kishilik stol → tortmalar → shkaf → o'tirg'ich; keyin chiroqlar, "EVERY KID GETS A COLOR" (bolalar stulda o'tiradi), tepadan "FLOOR FREE: 31% → 52%".
- Yozuvlar: yuqori-o'rta qismda, bola ranglaridagi qiyshaygan "stiker"lar (EP-02b: pastki uchdan bir, chapga tekis; EP-01: boshqa). Pastki 20% bo'sh.
- Oxiri: OLDIN | KEYIN (bir xil tepa kamera) + "WHICH BED WOULD YOU PICK?", so'nggi 10 kadr 1-kadrga eriydi (loop).
- Ovoz: o'z sfx to'plami (marimba arpejio fon, pop, taqillatish, whoosh); jimlik 1.2 s dan oshmaydi.
- Ranglar: devor #EEF1EC, qayin #E2C79F, ko'k #3A6EA5, sariq #F2B33D, marjon #E4664F, yalpiz #7FB7A4, fon to'q ko'k #1D2D50.
Skriptlar: `engine/interiors/build_ep03.py` (bpy 5.3.1 headless Workbench, 4 segment parallel), `post_ep03.py`.
Sarlavha: `3 Kids, 3 Beds, One Tiny Room`
Tavsif: `Three kids, one 90 sq ft (8.4 m²) room and no floor left. A bunk bed, a third bed that turns the corner, a desk for three under it, one drawer each, a closet up to the ceiling and a window seat that holds the toys: about half the floor comes back. Which bed would you pick? 3D visualisation, for ideas only. #smallroom #kidsroom #bunkbed #roomdesign #shorts`
