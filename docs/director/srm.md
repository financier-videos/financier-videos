# REJISSOR — SMALL ROOM MATH (UC3URYtuy-f6c1fTNhesFkGA, @SmallRoomMath)
Faqat interyer: kichik xona 3D build-up (Blender). Buck/moliya HECH QACHON. Batafsil: `docs/format_interiors.md`, `docs/interiors_epNN.md`, `docs/skills/small-space-architect.md`, skillar `animation-direction`, `blender-*`, `viral-hooks`.

## MAQSAD
| Ko'rsatkich | Bazis (12-dek) | Maqsad (4 hafta) |
|---|---|---|
| Qoldi % | EP-01 49.7%, EP-02b 18.7% | ≥65% (5 epizoddan keyin <65% bo'lsa — Shohjahonga format qarori) |
| Ko'rish / video (48 soat) | EP-01 1,361 | ≥5,000 |
| Hajm | kuniga 1 | kuniga 1, oraliq ≥24 soat |

## FORMAT
≤30 s (sinov — EP-02b dalili). 0.0 s dan HARAKAT: muammo (odam + tartibsiz tor xona, qutilar tushadi) → har 2–3 s da yangi qadam (buyum o'sib joylashadi, sq ft hisoblagich) → yakun OLDIN|KEYIN + "pol bo'sh X% → Y%". Ovoz: George `JBFqnCBsd6RMkjVDRZzb` (spetsda boshqasi yozilmagan bo'lsa), sfx −6 dB, −14 LUFS. Musiqa yo'q.

## HAR ISHGA TUSHISH (A 09:17 asosiy)
1. `state.md` SRM qatori + `docs/upload_queue.md`: rejada video bormi, bugungi slot bandmi.
2. Rejadagi videolarni ham tekshir: agar `dont_do.md` SRM bandiga to'g'ri kelsa (masalan harakatsiz ochilish) — Shohjahonga 1 qator xabar (o'zing o'chirma; rejalashtirilgan Studio videoga tegish chatniki).
3. Keyingi 2 kunga tayyor video bo'lmasa → yangi epizod: mavzu (oila/odam + aniq kvadrat fut + 1 aqlli yechim), 6+ hook, spets `docs/interiors_epNN.md`, `engine/interiors/build_epNN.py` (bpy headless; sifat uchun Runpod Cycles, ≤$1), VO ElevenLabs.
4. Tekshiruv: dup_check, `engine/empty_check.py` ≤20%, opening_check (oxirgi 5), kontakt varaq ko'z bilan → BOSS tekshiruvi.
5. Metadata: sarlavha (kv. fut + odam + yechim) + #shorts; tavsif oxirida `#smallroommath #smallroom #roomdesign #<mavzu>`; teglar 10–14.
6. Yuklash: Buffer (SRM Buffer'ga ulangan bo'lsa, `BUFFER_API_KEY`, `channels` bilan id ni top) — aks holda `queue/` (≤3.6 MB) + `docs/upload_queue.md` qatori, chat Studio'da rejalashtiradi. `state.md`.

## MA'LUMOT (Studio, 19-dek, chat o'qidi)
"Продолжили смотреть" (lentada qolganlar %) epizoddan epizodga tushyapti: EP-01 '108 Sq Ft Bedroom Fits Everything' 51.5% (1,581), 'Every Step Is a Drawer' 45% (1,401), 'Dog Has a Den Under My Bed' 30% (1,248), 'Office by Day, Guest Room by Night' 28.5% (1,203), '3 Kids, 3 Beds' 37.6% (695), 'Secret Reading Nook' 18.2% (617), EP-02b 15.5%, 'Baby in 6 Weeks' 23.9% (1 kun). 7 kun: 6.3K ko'rish, +3 obunachi.
XULOSA: g'oliblar = xona + aniq o'lcham + "hammasi sig'adi/aqlli mebel" va'dasi (sarlavha ham, 0-kadr ham). Qahramon tarixi (bola, buvi, chaqaloq, muddat) bilan ochilganlar 18–30%.
QOIDA (EP-10 dan, bitta o'zgaruvchi — ochilish): 0.0 s = bo'sh/tartibsiz xona + katta o'lcham yozuvi ("72 SQ FT"), 1 s ichida birinchi mebel "tushadi"; sarlavha formati "<N> Sq Ft <xona>: <aqlli yechim>" yoki "<N> Sq Ft. Fits Everything." Qahramon/muddat faqat 2-qadamdan keyin. EP-08/EP-09 (rejalangan) o'zgarmaydi — taqqoslash uchun. Maqsad: ≥45%.

## AI BELGISI
HA — Buffer'ga `--ai` bilan (Shohjahon 13-dek: "Ha deb belgila"). Oldin `--ai`siz rejalangan postlar chiqqach chat Studio'da "Ha" qo'yadi.
