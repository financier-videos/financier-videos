# EP-02b (QAYTA YASALGAN, 2026-12-12) — "His 85 Sq Ft Room Was a Mess. Then We Built Up"
Sabab: birinchi EP-02 dup_check da FAIL (4 ta yozuv, vaqt to'ri, 28 s, ranglar EP-01 bilan bir xil). Xona va hisob-kitob o'sha (pastdagi jadval), ko'rinish butunlay boshqa:
- Ochilish: tepadan reja ko'rinishi, tartibsiz OLDIN holati (polda matras, qutilar, kiyim ilgichi, deraza oldida stol) + eshikda odam; "HE GETS 85 SQ FT" / "BED ON THE FLOOR. BOXES EVERYWHERE." / "TIME TO BUILD UP".
- Ranglar: terrakota choyshab va stul, yong'oq rang yog'och, och pol, to'q ko'k gilam, olive/osmon/qum/olxo'ri kiyimlar, fon to'q binafsha (EP-01: yashil, och yog'och, to'q yashil fon).
- Ritm: 5 qadam (EP-01: 9), 30.0 s, yozuvlar pastki uchdan birda, chapga tekislangan, "STEP n OF 5"; hisoblagich yo'q.
- Kamera: tepadan reja, g'arbdan, sharqdan past burchak, eshikdan ko'z balandligida; oxirida odam yangi stolda o'tiradi.
- Oxiri: OLDIN | KEYIN yonma-yon (bir xil kamera) + "101 CU FT OF STORAGE" + "WOULD YOU LIVE HERE?" (EP-01: "WHAT WOULD YOU FIT").
- Ovoz: o'z sfx to'plami (pluck notalari + yengil ritm), EP-01/02 dagi chime/thud yo'q.
Fayl: `interiors/interiors_ep02b_85sqft_before_after.mp4`. Skriptlar: `engine/interiors/build_ep02b.py` (bpy 5.3.1 headless Workbench), `post_ep02b.py`.
Sarlavha: `His 85 Sq Ft Room Was a Mess. Then We Built Up`
Tavsif: `His 85 sq ft (7.9 m²) room: a mattress on the floor, boxes everywhere, a desk blocking the window. Building up gives a loft bed, stairs made of drawers, a ceiling-high closet and a desk under the bed: 101 cu ft of storage and 67% of the floor free. Would you live here? 3D visualisation, for ideas only. #smallroom #loftbed #roomdesign #shorts`

---
# INTERYER EP-02 — "85 Sq Ft Room: Every Step Is a Drawer" (7.9 m², 2.4 × 3.3 × 2.7 m) — skill: small-space-architect

Brief (odatiy holat): bitta talaba/o'smir; uxlash, ish stoli, kiyim. Eshik janub devorda (x 1.5–2.3), deraza shimol devorda (x 1.05–1.70, tokcha 0.9).
Yechimlar (12 tadan): 2 loft karavot · 3 zina-tortma · 7 shipgacha shkaf · 8 surma eshik · 12 bitta buyum, ikki ish (zina = saqlash).

| # | Buyum | Joyi (JG burchakdan, m) | O'lchami (m) |
|---|---|---|---|
| 1 | Loft karkas, taxta ustki sathi 1.60 | x 0–1.0, y 1.25–3.3 | 1.0 × 2.05; tagi 1.42 bo'sh |
| 2 | Matras (twin 0.965×1.905) + to'siq (matras ustidan 0.30) | karkas ustida | usti 1.78; shipgacha 0.92 |
| 3 | Zina: 5 pog'ona, ko'tarilish 0.267, chuqurlik 0.25, eni 0.5; har pog'ona tortma | x 0–0.5, y 0–1.25 | sharqqa ochiladi 0.36 |
| 4 | Shkaf, surma eshik, ikki qavat ilgich | x 1.75–2.4, y 1.9–3.3 | 0.65 × 1.4 × 2.7 |
| 5 | Stol (loft tagida, g'arbiy devor) | x 0–0.55, y 1.7–3.25 | balandligi 0.77 |
| 6 | Tortma bloki (3 ta) | x 0–0.5, y 2.8–3.25 | 0.74 baland |
| 7 | Stul | loft tagida, x 0.55–1.0 | — |
| 8 | Devor javonlari (stol ustida) | g'arbiy devor, z 1.08 va 1.33 | chuq. 0.22 |
| 9 | Gilam, o'simlik | — | — |

## Tekshiruv (arifmetika)
- Eshik yoyi x 1.5–2.3, y 0–0.8 — bo'sh (shkaf y ≥ 1.9, zina x ≤ 0.5) ✔. Asosiy yo'l: eshikdan xona o'rtasiga 1.25–1.4 m ✔.
- Loft bilan shkaf orasi (y 1.9–3.3): 1.75 − 1.0 = 0.75 m — ikkinchi darajali yo'lak (stol va shkafga), 0.6–0.75 me'yorida; shkaf eshigi surma → oldida joy kerak emas ✔.
- Stulni tortish: stol qirrasi 0.55 + 0.75 = 1.30 < 1.75 ✔.
- Loft tagi 1.42 m — o'tirib ishlash uchun (≥ 1.4) ✔, tik turish uchun EMAS. Matras ustidan shipgacha 0.92 m (≥ 0.9) ✔. To'siq matrasdan 0.30 ✔. Ship 2.7 ≥ 2.6 ✔.
- Zina: 6 ko'tarilish × 0.267 = 1.60 ✔; qadam chuqurligi 0.25 — tik zina (kema zinasi turi), tutqich kerak; eni 0.5 (0.4–0.6) ✔. Zinaga sharqdan chiqiladi (x 0.5–1.5 bo'sh).
- Deraza x 1.05–1.70: loft (x ≤ 1.0) va shkaf (x ≥ 1.75) to'smaydi ✔.
- Pol: zina 0.63 + shkaf 0.91 + stol 0.85 + stul 0.19 + o'simlik 0.06 = 2.64 m² → band 33%, bo'sh 67%.
- Saqlash (taxmin, sof): zina 0.4 m³ (14 cu ft) + shkaf 2.2 (78) + stol tortmalari 0.14 (5) + javonlar 0.11 (4) ≈ 2.86 m³ ≈ 101 cu ft.
- Qurilish: loft va javonlar devor konstruksiyasiga mahkamlanadi; yuk ko'taruvchi qism va mahkamlash — mutaxassis va mahalliy me'yor hal qiladi.

## Video — `interiors/interiors_ep02_85sqft_loft.mp4` (28.0 s, 1080×1920, ovozsiz + sfx)
0–1.1 s HOOK: zina yaqin planda, 5 tortma ketma-ket otilib chiqadi ("EVERY STEP IS A DRAWER") → 1.2–2 s butun xona, mebel uchib ketadi ("85 SQ FT").
2–21 s 9 qadam (loft → matras+to'siq → zina → shkaf → stol → tortmalar → stul → javon → gilam); hisoblagich 0 → 101 cu ft.
21–26 s ichkarida yurish; 26–28 s savol "WHAT WOULD YOU FIT IN 85 SQ FT?" va 1-kadrga qaytish.
Tekshiruv: hook_check luma 0.52, harakat 0.096 (chegarada WARN); opening_check EP-01 ga o'xshashlik 0.41 PASS. Kadrlar: `docs/looks_samples/interiors_ep02_2026-12-12.jpg`. Skriptlar: `engine/interiors/build_ep02.py`, `post_ep02.py`.
Sarlavha: `85 Sq Ft Room: Every Step Is a Drawer` · Tavsif: `An 85 sq ft (7.9 m²) room: loft bed, stairs made of drawers, a ceiling-high wardrobe and a desk under the bed. 101 cu ft of storage and 67% of the floor still free. What would you fit in here? 3D visualisation, for ideas only. #smallroom #loftbed #roomdesign #shorts`

## VO TAYYOR (2026-12-12 09:30 Toshkent, vazifa sessiyasi A; night_order BUYURTMA 16 §1) — `interiors/interiors_ep02_85sqft_loft_vo.mp4`
KANAL DOIMIY OVOZI: ElevenLabs **George `JBFqnCBsd6RMkjVDRZzb`**, eleven_multilingual_v2 (stability 0.55, similarity 0.75, style 0.15, speed 0.95) — EP-01 VO bilan bir xil; tinch, iliq, tez emas.
7 ibora kadrga moslab: 0.10 xona, 2.20 zina-tortma, 3.65 karavot tepaga, 8.60 shkaf, 11.60 stol, 19.40 "100 cu ft … two thirds free" (67% kartasi 23.5 s da), 26.20 savol. sfx −6 dB ostida; −14.0 LUFS, peak −0.8 dBFS; 28.0 s; voice_check 0.96 (ASR "drawer"→"draw" deb eshitdi; raqamlar 85 / 100 / 2/3 to'g'ri).
YUKLANMAGAN (BUYURTMA 16 §3): bu eski EP-02 (4qLpgdpXTFs private, o'rniga EP-02b chiqdi). Fayl — ovoz standartining namunasi; chat ko'rib tasdiqlaydi.

## GPU (Cycles) VERSIYA (2026-12-12 10:20 Toshkent, vazifa sessiyasi; BUYURTMA 16 §2) — `interiors/interiors_ep02_85sqft_loft_gpu.mp4`
`engine/interiors/cycles_ep02.py`: build_ep02 sahnasi o'zgarishsiz (kamera, animatsiya, bake()), materiallar Principled BSDF (MAT ranglari), quyosh shimoldan + deraza area-yorug'ligi + yuqori-old yumshoq disk, LED = emissiya (631-kadrdan), dunyo: kamera uchun to'q ko'k fon, yorug'lik uchun iliq osmon; AgX Medium High Contrast; 64 spp + OptiX denoise. Keyin post_ep02.py (yozuv + sfx). 28.0 s, 840 kadr, sfx-only −18.2 LUFS (CPU versiyadagi kabi, VO yo'q). 6 kadr: docs/looks_samples/interiors_ep02_gpu_2026-12-12.jpg.
Runpod: RTX 4090 Secure ($0.89/soat), ~1.2 s/kadr, render 17 daq; jami sarf ≈ $0.44 (balans $5.66), pod o'chirildi. ESLATMA: Blender 5.3 GPU uchun host drayveri ≥580 kerak (deploy'da allowedCudaVersions 13.x); 570 drayverli hostda pip bpy jimgina CPU'ga tushdi, bitta Community host cuInit xatosi berdi. Ishlagan buyruq: `DEVICE=OPTIX /venv/bin/python cycles_ep02.py frames 1 840 /w/fr 100 64` (bpy==5.3.1, python 3.13).
YUKLANMAGAN — chat ko'rib tasdiqlaydi (BUYURTMA 16 §3).
