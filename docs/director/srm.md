# REJISSOR — SMALL ROOM MATH (UC3URYtuy-f6c1fTNhesFkGA, @SmallRoomMath)
Faqat interyer: kichik xona 3D build-up (Blender). Buck/moliya HECH QACHON. Batafsil: `docs/format_interiors.md`, `docs/interiors_epNN.md`, `docs/skills/small-space-architect.md`, skillar `animation-direction`, `blender-*`, `viral-hooks`.

## MAQSAD
| Ko'rsatkich | Bazis (12-dek) | Maqsad (4 hafta) |
|---|---|---|
| Qoldi % | EP-01 49.7%, EP-02b 18.7% | ≥65% (5 epizoddan keyin <65% bo'lsa — Shohjahonga format qarori) |
| Ko'rish / video (48 soat) | EP-01 1,361 | ≥5,000 |
| Hajm | kuniga 1 | kuniga 1, oraliq ≥24 soat |

## FORMAT
15–18 s (23-dek Studio dalili pastda; EP-12/13 26 s lik — taqqoslash uchun). 0.0 s dan HARAKAT: muammo (odam + tartibsiz tor xona, qutilar tushadi) → har 2–3 s da yangi qadam (buyum o'sib joylashadi, sq ft hisoblagich) → yakun OLDIN|KEYIN + "pol bo'sh X% → Y%". Ovoz: George `JBFqnCBsd6RMkjVDRZzb` (spetsda boshqasi yozilmagan bo'lsa), sfx −6 dB, −14 LUFS. Musiqa yo'q.

## HAR ISHGA TUSHISH (A 09:17 asosiy)
1. `state.md` SRM qatori + `docs/upload_queue.md`: rejada video bormi, bugungi slot bandmi.
2. Rejadagi videolarni ham tekshir: agar `dont_do.md` SRM bandiga to'g'ri kelsa (masalan harakatsiz ochilish) — Shohjahonga 1 qator xabar (o'zing o'chirma; rejalashtirilgan Studio videoga tegish chatniki).
3. Keyingi 2 kunga tayyor video bo'lmasa → yangi epizod: mavzu (oila/odam + aniq kvadrat fut + 1 aqlli yechim), 6+ hook, spets `docs/interiors_epNN.md`, `engine/interiors/build_epNN.py` (bpy headless; sifat uchun Runpod Cycles, ≤$1), VO ElevenLabs.
4. Tekshiruv: dup_check, `engine/empty_check.py` ≤20%, opening_check (oxirgi 5), kontakt varaq ko'z bilan → BOSS tekshiruvi.
5. Metadata: sarlavha (kv. fut + odam + yechim) + #shorts; tavsif oxirida `#smallroommath #smallroom #roomdesign #<mavzu>`; teglar 10–14.
6. Yuklash: Buffer (SRM Buffer'ga ulangan bo'lsa, `BUFFER_API_KEY`, `channels` bilan id ni top) — aks holda `queue/` (≤3.6 MB) + `docs/upload_queue.md` qatori, chat Studio'da rejalashtiradi. `state.md`.

## MA'LUMOT (Studio, 23-dek, chat o'zi o'qidi)
28 kun: 15.5K ko'rish, 93.8% Shorts lentasi, 4.6% qidiruv. Qoldi % (ko'rish): EP-01 108 Sq Ft 51.6% (1,588) · EP-08 Grandma 49.3% (1,230) · 85 Sq Ft Drawer 45.0% (1,401) · EP-11 Closet 43.1% (841, 1-kun) · EP-10 Drums 41.4% (830) · EP-03 37.6% (702) · EP-09 Gym 36.1% (1,246) · EP-07 Baby 34.0% (694) · EP-05 Dog 30.1% (1,239) · EP-04 Office 28.7% (1,200) · EP-06 Nook 17.7% (629) · EP-02b 15.7% (571).
TUZATISH: 19-dek dagi "qahramonli ochilish 18–30%" xulosasi to'liq emas — EP-08 (buvi) 49.3% bilan 2-o'rinda. Qahramon taqiqlanmaydi; muhimi 0-kadrda o'lcham + aniq muammo.
USHLAB QOLISH EGRI CHIZIG'I (EP-01, 08, 09, 10): hammasida tomoshabinning yarmi 9–15 s da ketadi, oxiriga 14–22% yetadi. Video 26–31 s, natija (OLDIN|KEYIN) esa 23-s da — uni ko'pchilik ko'rmaydi.
QOIDA (EP-14 qisqa versiyadan boshlab, bitta o'zgaruvchi — uzunlik): 15–18 s; 5 qadam ~14 s gacha, darhol OLDIN|KEYIN + savol, loop. Kun/tun va "pol bo'sh %" sahnalari Shorts'dan chiqariladi. Maqsad: qoldi ≥45%, o'rtacha tomosha ≥80% (hozir 47–70%).
TALAB (YouTube qidiruvi, 23-dek): "This Tiny Bedroom Transformation Is Genius" 65M, "he created a luxurious bedroom 3D animation" 11M, "9 Smart Bedroom Space-Saving Ideas" 205K/2 kun, "2 Kids, 1 Tiny Bedroom! Genius 9m² Transformation" 5.5K/23 soat. Sarlavhada "Tiny Bedroom" + va'da ishlaydi; bizniki faqat "78 Sq Ft Shared..." — navbatdagi epizoddan "Tiny Bedroom" so'zi kiritilsin.

## AI BELGISI
HA — Buffer'ga `--ai` bilan (Shohjahon 13-dek: "Ha deb belgila"). Oldin `--ai`siz rejalangan postlar chiqqach chat Studio'da "Ha" qo'yadi.
