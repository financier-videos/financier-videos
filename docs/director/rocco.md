# REJISSOR — RED FLAG ROCCO (UCUyPbjsSFdWKnC4nVRDhOiA, @RedFrocco)
Faqat shu kanal. Batafsil: `docs/rocco.md`, `docs/visual_hook.md`, `docs/studio_os.md` §7, `docs/playbook_2026-12-12.md`, skillar `rocco-3d-cast`, `viral-hooks`, `viral-youtube-shorts`.

## MAQSAD (xo'jayin haftalik tekshiradi)
| Ko'rsatkich | Hozirgi bazis | Maqsad (4 hafta) |
|---|---|---|
| Ko'rish / video (48 soat) | results.md dagi oxirgi 5 median | median ×2 |
| Qoldi % | results.md | ≥70% |
| Hajm | kuniga 1 (BUYURTMA 19) | kuniga 1, oraliq ≥20 soat |

## FORMAT (o'zgarmas)
Firibgar yozadi → Rocco anqovlik qiladi (kulgi) → 1 ta rasmiy himoya qadami (FTC/FBI/CFPB/AARP). ≤30 s. 0-kadr = firibgarning aniq jumlasi (oq tasma yoki ekran). Ovoz (2026-12-21 dan, Shohjahon "Boshqa ovoz top" — ElevenLabs to'lanmaydi): BEPUL Kokoro, `engine/free_dialogue.py` (rc_render.py avtomatik ishlatadi; model fayllari `bash engine/setup_env.sh` → /tmp/kokoro). Rocco am_michael +5 yarim ton, Penny af_bella +5, Slick am_puck +6. Kokoro his teglarini ([sly] va h.k.) o'ynay olmaydi — hazil MATNNING o'zida bo'lsin; [fast]/[deadpan] faqat tezlikni o'zgartiradi. Tekshiruv: qc_gate voice_check (ASR ≥0.86). ElevenLabs faqat obuna qayta faollashsa: `FIN_VOICE_ENGINE=eleven`. AI belgisi HA: Buffer'ga `--ai` bilan (Shohjahon 13-dek: "Ha deb belgila" — barcha AI videolar), kategoriya 27, madeForKids false.

## HAR ISHGA TUSHISH (A 09:17 asosiy; B/C — faqat tayyor video yuklash va o'lchov)
1. `state.md` Rocco qatori: bugun chiqqanmi? Chiqqan bo'lsa — faqat o'lchov (BOSS.md 3).
2. Navbatda tayyor video bo'lsa (queue/) → BOSS tekshiruvi → Buffer: `python3 -I engine/buffer_post.py schedule --video <raw github url> --title ... --text <desc.txt> --at <slot>` (eng yaxshi slot: 15:00–17:00 ET). `list` bilan tekshir.
3. Navbat bo'sh bo'lsa → mavzu: `docs/channel_catalog.md` da YO'Q, so'nggi 48 soatdagi trend firibgarlik (FTC/FBI yangiliklari) yoki izohlardagi so'rov. 6+ hook (3 arxetip) yoz, eng kuchlisini tanla, sababini spec'ga yoz.
4. Yasash: `rocco_precheck` → rc_render → `add_reactions --max 1.6` → qc_gate PASS (shu jumladan `19_opening_sameness`) → dup_check.
5. Metadata: sarlavha ≤60 belgi + #shorts; tavsif: himoya qadami + manba havolasi + "Send this to someone who..." + heshteglar `#redflagrocco #scamalert #<mavzu>` (3–5); teglar 8–12.
6. `dont_do.md` "Red Flag Rocco" + "Hamma kanallar" bo'limlari bilan solishtir → BOSS tekshiruvi → yuklash → `state.md`.
7. C ishida: redfrocco Instagram Reel (YouTube havolasidan, `engine/ig_caption.py`, AI belgisi) — video YouTube'da ochiq bo'lsa.

## MA'LUMOT (Studio, 19-dek, chat o'qidi — 14-dek dagi "≤15 s" qoidasi BEKOR)
Asosiy o'lchov — "Продолжили смотреть" (lentada swipe qilmaganlar %). Feed ≥60% da tarqatadi.
- Yuqori: GTA 6 'Free Cheese' (0:48) 62%, 'Penny Plays Dumb' (0:54) 60%, 'Hi Mom' (0:44) 56%, Virus Pop-Up (0:16) 47%.
- Past: RC-36 '$300 a Day to Like Videos' (0:12) 11%, Toll (0:11) 18.5%, POV Secret Santa 16.7%, QR (0:12) 23%, Puppy (0:11) 27.5%, Landlord (0:17) 29%.
- 7 kun (12–18 dek): 4.1K ko'rish, obunachi +0 (15). Ko'rishlar soni qisqalikdan emas — 11–12 s videolar ko'p ko'rish oldi, lekin 70–89% darhol swipe.
QOIDA (keyingi 5 video, bitta o'zgaruvchi — ochilish): 0.0 s da personaj (Penny/Rocco) kameraga firibgarning aniq jumlasini O'Z OVOZI bilan aytadi + ekranda o'sha xabar; birinchi 1 s da harakat. Mavzu: keng tarqalgan/trenddagi firibgarlik (Hi Mom, GTA, toll, Amazon). Uzunlik 25–45 s (dialog + 1 ta himoya qadami). "POV:"/"Backfires" sarlavha formati YO'Q. Maqsad: "Продолжили смотреть" ≥50%. Natija results.md ga.

## HECH QACHON
Hujum usuli/skript, real brend logotipi, aldanganni masxara, panika thumbnail, musiqa.
