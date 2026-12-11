# INTERYER EP-01 — "108 sq ft Bedroom That Fits Everything" (10 m², 2.5 × 4.0 × 2.6 m) — skill: small-space-architect

Brief (tanlangan odatiy holat): bitta o'smir/talaba; uxlash, o'qish/ish, kiyim, kitob. Eshik janub devorda (chap), deraza shimol devorda.
Yechimlar (12 tadan 5 tasi): 1 platforma-karavot tortmalari bilan · 7 shipgacha shkaf, ikki qavat ilgich · 8 shkafda surma eshik · 9 karavot ustida osma javonlar · 10 bosh tomonda tokcha-devor.

```json
{"room": {"w": 2.5, "l": 4.0, "h": 2.6, "units": "m", "origin": "SW corner, x east, y north, z up"},
 "openings": [{"type": "door", "wall": "S", "x": 0.1, "width": 0.8, "swing": "in-left"},
              {"type": "window", "wall": "N", "x": 1.15, "width": 1.2, "sill": 0.9, "height": 1.4}],
 "objects": [
  {"id": "bed_base", "kind": "platform_bed", "pos": [0.0, 1.6, 0.0], "size": [0.97, 2.03, 0.42], "material": "oak", "opens": "3 drawers to the east, 0.60 pull-out", "step": 1},
  {"id": "mattress", "kind": "mattress_twin_xl", "pos": [0.0, 1.6, 0.42], "size": [0.97, 2.03, 0.20], "material": "white", "step": 2},
  {"id": "head_niche", "kind": "niche_wall", "pos": [0.0, 3.63, 0.0], "size": [0.97, 0.37, 2.6], "material": "oak", "opens": "open niches + 2 doors", "step": 3},
  {"id": "wardrobe", "kind": "wardrobe_sliding", "pos": [1.85, 0.0, 0.0], "size": [0.65, 1.6, 2.6], "material": "matte white", "opens": "2 sliding doors, double hanging 1.0 + 2.0 m", "step": 4},
  {"id": "desk", "kind": "desk_top", "pos": [0.97, 3.4, 0.74], "size": [1.53, 0.60, 0.03], "material": "oak", "step": 5},
  {"id": "desk_drawers", "kind": "drawer_unit", "pos": [2.1, 3.4, 0.0], "size": [0.40, 0.60, 0.74], "material": "matte white", "opens": "3 drawers south, 0.50 pull-out", "step": 6},
  {"id": "chair", "kind": "desk_chair", "pos": [1.35, 2.75, 0.0], "size": [0.50, 0.50, 0.85], "material": "accent", "step": 7},
  {"id": "bridge_cabs", "kind": "wall_cabinets", "pos": [0.0, 1.6, 1.62], "size": [0.30, 2.03, 0.98], "material": "matte white", "opens": "lift-up doors", "step": 8},
  {"id": "wall_shelves", "kind": "shelves", "pos": [2.25, 1.75, 1.3], "size": [0.25, 1.5, 0.9], "material": "oak", "step": 9}],
 "lights": [{"kind": "led_strip", "at": "under bridge_cabs", "cct": 3000}, {"kind": "led_strip", "at": "under desk shelf / head_niche", "cct": 3000}, {"kind": "ceiling", "at": "center", "cct": 3000}],
 "palette": {"walls": "#F4F1EA", "wood": "#C9A77A", "accent": "#5E8C7B", "floor": "#B58A5A"},
 "checks": {"main_path_min": 1.28, "floor_free_pct": 61}}
```

## Tekshiruv (arifmetika)
- Eshik yoyi: x 0.1–0.9, y 0–0.8 — bo'sh (shkaf x ≥ 1.85) ✔. Eshikdan o'tish: shkaf old yuzi (1.85) − g'arbiy devor = 1.85 m ✔.
- Karavot yonidagi yo'lak: 2.5 − 0.97 = 1.53 m; devor javoni (0.25) hisobga olinsa 1.28 m ✔. Karavot tortmasi 0.60 → 0.60 + 0.45 = 1.05 ≤ 1.28 ✔.
- Shkaf (y 0–1.6) va karavot (y 1.6 dan): surma eshik, oldida 1.85 m ✔.
- Stul: tortib chiqarish 0.75 → stul zonasi y 2.65–3.4, x 1.35–1.85. Stul surilganda ham karavot yonidan o'tish bo'sh; stul ichkarida turganda yo'lak 1.28–1.53 m ✔. Eng tor doimiy joy = karavot va devor javoni orasi 1.28 m (`main_path_min`).
- Karavot ustidagi javonlar tagi z = 1.62; matras usti 0.62 → o'tirish balandligi 1.00 m ✔ (≥ 0.9). Javon chuqurligi 0.30 — bosh tegmaydi (o'tirganda devordan 0.3+).
- Deraza x 1.15–2.35, tokcha 0.9; stol usti 0.77 — deraza ochiladi ✔; yorug'lik stolga tushadi ✔.
- Pol: mebel izi = karavot 1.97 + tokcha-devor 0.36 + shkaf 1.04 + tortma 0.24 + stul 0.25 = 3.86 m² (stol usti osma) → band 38.6% ; ko'rinadigan pol ≈ 61% ✔ (skript bilan tekshirildi: ustma-ust tushish yo'q, eshik yoyi bo'sh).
- Saqlash hajmi (taxmin): shkaf 2.7 + tokcha-devor 0.9 + osma javonlar 0.6 + karavot tortmalari 0.45 + stol tortmalari 0.18 ≈ 4.8 m³.
- Qurilish: osma javonlar va shkaf devor konstruksiyasiga mahkamlanadi; platforma karkasi har 0.5–0.6 m da tayanch.

## Storyboard (Short, ~28 s, 9 qadam)
0.0–2.0 Hook: bo'sh xonaga kiyim, kitob, quti uyumi tepadan tushadi; yozuv "108 sq ft. Fits everything." → 1 s tayyor xona chaqnaydi → yana bo'sh.
2–22 Har qadam 2–2.5 s (step 1→9), har biri bir marta OCHILADI (tortma, surma eshik, ko'tarma eshik). Burchakda hisoblagich "Storage: 0 → 170 cu ft (4.8 m³)".
22–26 Chiroqlar yonadi (LED), ko'z balandligida sekin yurish.
26–28 Savol: "What would you fit in 108 sq ft?" → birinchi kadrga qaytish.
VO (≤ 55 so'z): "This bedroom is 108 square feet. Watch it swallow everything. Bed — with three drawers under it. A wall of niches behind your head. A wardrobe to the ceiling, double hanging. Desk at the window. Cabinets over the bed. Sixty percent of the floor is still free. What would you fit in here?"

## TAYYOR (2026-12-12, chat Trade) — `interiors/interiors_ep01_108sqft_bedroom.mp4`
28.0 s, 1080×1920, 30 fps, Blender 5.3 Workbench (FLAT + o'zim hisoblagan yorug'lik vertex rangda), ovozsiz: faqat sintez sfx (musiqa yo'q). Kadrlar: `docs/looks_samples/interiors_ep01_2026-12-12.jpg`.
Skriptlar: `engine/interiors/build_ep01.py` (sahna, animatsiya, `seg A B out.mp4` — bo'laklab render; CPU'da ~4 s/kadr), `engine/interiors/post_ep01.py` (yozuvlar, "STORAGE cu ft" hisoblagich, sfx, bitta kodlash).
Tuzilishi: 0–2 s tayyor xona → mebel uchib chiqib ketadi → bo'sh xona; 2–21 s 9 qadam, har biri bir marta ochiladi; 21–26 s ko'z balandligida yurish; 26–28 s savol, 1-kadrga qaytadi (loop).
Storyboarddan farqi: hookda "uyum tushadi" o'rniga "tayyor xona bo'shaydi"; "lights on"da faqat LED tasmalar paydo bo'ladi (Workbench haqiqiy yorug'likni hisoblamaydi).
hook_check: luma 0.42, 1-soniya harakati 0.10 (PASS chegarada), WARN — tepadagi ikki yozuv kartasi.
KOD/VAZIFA UCHUN: (1) VO (matn yuqorida, ≤55 so'z) ElevenLabs bilan — sfx ustiga, sfx −6 dB; (2) yuklash uchun kanal hali YO'Q — Shohjahon ochadi.

## VO TAYYOR (2026-12-11 22:15Z, vazifa sessiyasi) — `interiors/interiors_ep01_108sqft_bedroom_vo.mp4`
ElevenLabs George JBFqnCBsd6RMkjVDRZzb, eleven_multilingual_v2; 9 ibora kadrga moslab joylandi (0.05 hook, 2.6/4.4 karavot, 6.3 tokcha, 9.0 shkaf, 12.0 stol, 17.0 osma shkaf, 22.9 pol, 26.1 savol); sfx −6 dB ostida; −14.3 LUFS, peak −1.3 dBFS; voice_check 1.00. Matndan farq: "Sixty percent" → "Sixty-one percent" (ekrandagi "61%" va tavsif bilan bir xil bo'lsin). EP-01 ovozsiz versiyasi allaqachon chiqqan (-JxU41f9kpc) — bu fayl QAYTA YUKLANMADI.
