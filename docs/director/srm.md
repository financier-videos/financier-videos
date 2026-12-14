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

## AI BELGISI
HA — Buffer'ga `--ai` bilan (Shohjahon 13-dek: "Ha deb belgila"). Oldin `--ai`siz rejalangan postlar chiqqach chat Studio'da "Ha" qo'yadi.
