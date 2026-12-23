# REJISSOR — RED FLAG ROCCO (UCUyPbjsSFdWKnC4nVRDhOiA, @RedFrocco)
Faqat shu kanal. Batafsil: `docs/rocco.md`, `docs/visual_hook.md`, `docs/studio_os.md` §7, `docs/playbook_2026-12-12.md`, skillar `rocco-3d-cast`, `viral-hooks`, `viral-youtube-shorts`.

## MAQSAD (xo'jayin haftalik tekshiradi)
| Ko'rsatkich | Hozirgi bazis | Maqsad (4 hafta) |
|---|---|---|
| Ko'rish / video (48 soat) | results.md dagi oxirgi 5 median | median ×2 |
| Qoldi % | results.md | ≥70% |
| Uzunlik | 23-dek dan 14–20 s | 14–20 s (Studio dalili pastda) |
| Hajm | kuniga 1 (BUYURTMA 19) | kuniga 1, oraliq ≥20 soat |

## FORMAT (o'zgarmas)
Firibgar yozadi → Rocco anqovlik qiladi (kulgi) → 1 ta rasmiy himoya qadami (FTC/FBI/CFPB/AARP). 14–20 s (HECH QACHON >23 s). 0-kadr = firibgarning aniq jumlasi (oq tasma yoki ekran). Ovoz (2026-12-21 dan, Shohjahon "Boshqa ovoz top" — ElevenLabs to'lanmaydi): BEPUL Kokoro, `engine/free_dialogue.py` (rc_render.py avtomatik ishlatadi; model fayllari `bash engine/setup_env.sh` → /tmp/kokoro). Rocco am_michael +5 yarim ton, Penny af_bella +5, Slick am_puck +6. Kokoro his teglarini ([sly] va h.k.) o'ynay olmaydi — hazil MATNNING o'zida bo'lsin; [fast]/[deadpan] faqat tezlikni o'zgartiradi. Tekshiruv: qc_gate voice_check (ASR ≥0.86). ElevenLabs faqat obuna qayta faollashsa: `FIN_VOICE_ENGINE=eleven`. AI belgisi HA: Buffer'ga `--ai` bilan (Shohjahon 13-dek: "Ha deb belgila" — barcha AI videolar), kategoriya 27, madeForKids false.

## HAR ISHGA TUSHISH (A 09:17 asosiy; B/C — faqat tayyor video yuklash va o'lchov)
1. `state.md` Rocco qatori: bugun chiqqanmi? Chiqqan bo'lsa — faqat o'lchov (BOSS.md 3).
2. Navbatda tayyor video bo'lsa (queue/) → BOSS tekshiruvi → Buffer: `python3 -I engine/buffer_post.py schedule --video <raw github url> --title ... --text <desc.txt> --at <slot>` (eng yaxshi slot: 15:00–17:00 ET). `list` bilan tekshir.
3. Navbat bo'sh bo'lsa → mavzu: `docs/channel_catalog.md` da YO'Q, so'nggi 48 soatdagi trend firibgarlik (FTC/FBI yangiliklari) yoki izohlardagi so'rov. 6+ hook (3 arxetip) yoz, eng kuchlisini tanla, sababini spec'ga yoz.
4. Yasash: `rocco_precheck` → rc_render → `add_reactions --max 1.6` → qc_gate PASS (shu jumladan `19_opening_sameness`) → dup_check.
5. Metadata: sarlavha ≤60 belgi + #shorts; tavsif: himoya qadami + manba havolasi + "Send this to someone who..." + heshteglar `#redflagrocco #scamalert #<mavzu>` (3–5); teglar 8–12.
6. `dont_do.md` "Red Flag Rocco" + "Hamma kanallar" bo'limlari bilan solishtir → BOSS tekshiruvi → yuklash → `state.md`.
7. C ishida: redfrocco Instagram Reel (YouTube havolasidan, `engine/ig_caption.py`, AI belgisi) — video YouTube'da ochiq bo'lsa.

## MA'LUMOT (Studio, 23-dek, chat o'zi o'qidi — 19-dek dagi "25–45 s, dialog" qoidasi BEKOR, u xato edi)
25-noyabrdan beri chiqqan Shortlar, ko'rish (umr bo'yi):
- 11–23 s (8 ta): 1,228 · 1,176 · 1,119 · 1,101 · 1,033 · 813 · 614 · 556.
- 25–59 s (20 ta): eng yaxshisi 244, ko'plari 0–60. RC-41 (35 s) 105.
Istisnosiz: bitta ham uzun video eng yomon qisqasiga yetmagan. (Chegara: 23–24-noyabrdagi yuklash portlashida qisqalar ham 1–3 ko'rish olgan — bir kunda ko'p yuklash uzunlikdan ham yomon.) 19-dek qoidasi 22–24-noyabr videolariga (Hi Mom, GTA, Penny Plays Dumb; 1.2–1.3K, 56–62%) tayangan edi — ular kanalning birinchi 3 kunidagi sinov ko'rsatishlari, keyin o'sha uzunlik boshqa ishlamadi.
Qisqalar ichida: RC-38 (0:17) 43.6% qoldi, 106% tomosha; RC-39 (0:17) 44.0%, 104%; Virus Pop-Up (0:23) 47.5%, 81%; Penny $300 (0:19) 11.0%, 59%; Toll (0:11) 18.5%, 134%.
RC-41 dagi pasayish sababini ovozga yuklama: 39.8% qoldi (RC-37 dan yaxshi), lekin 35 s — uzunlik guruhi bo'yicha odatiy natija. Kokoro ovozini 14–20 s videoda o'lchaymiz.
QOIDA: 14–20 s, 5–8 qisqa replika (≤50 so'z), 0.0 s da Slick tahdidni O'ZI baqiradi (aniq summa + muddat) + yuqorida o'sha jumla tasmasi; bitta hazil burilishi; himoya qadami punchline ichida (alohida 5 s nasihat yo'q). Tuzilma namunasi: RC-38, RC-39. Ovoz: birinchi replika ASR'da summa bilan aniq eshitilsin (r42s da "You missed jury duty" eshitilmadi → "You skipped jury duty! Fifteen hundred dollars...").
"Obunachi": 16 tadan 12 tasi uzun dialoglardan (Penny 6, Hi Mom 5, GTA 1) — uzun dialogni faqat YouTube uzun formatida sinash mumkin, Shorts'da emas.

## HECH QACHON
Hujum usuli/skript, real brend logotipi, aldanganni masxara, panika thumbnail, musiqa.
