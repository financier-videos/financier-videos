# BILIM BAZASI — raqobatchi videolardagi maslahat, texnika, yangilik (har video qoldirilmasdan)
Shohjahon 2026-12-12: "videolardagi ma'lumotlarni o'rgan, malaka oshir, yangiliklarni o'rgan va foydalan, saqlab qo'y; hech qaysi maslahat yoki video qolib ketmasin".
Manba: docs/research/transcripts/<handle>.md (to'liq matn). Bu fayl — qisqa, amaliy xulosa. Har band: manba reel | nima | bizga qanday qo'llanadi.
Holat: arthur_mature 7/7 ✓; asror.iskandar0v, maksiam, reelztema, tony.shev.ai, tema.na.lyam, solditallornothing, gologan_ai — transkripsiya ketyapti.

## A. Ssenariy va retention texnikalari
- DOFAMIN HALQASI (arthur DgvHfqbs2uc, 132K, 3.2K izoh): 1) NIMA XAVF OSTIDA — qahramon + yo'qotadigan narsa + vaqt bosimi (tomoshabinga shaxsan tegishli bo'lsin); 2) ASOSIY SAVOL — savol o'zi tug'iladigan darajada tafsilot ber; 3) BURILISH — tomoshabin A javobni kutadi, B ni ko'rsat (kontrast); 4) YANGI ILMOQ — darhol keyingi savol. Kuchli ssenariyda halqalar ketma-ket. → CI: "Imagine you are..." + nima yo'qotadi + muddat; burilish = ahmoqona qaror; har 15–20 s yangi halqa. Rocco: qurbon nimani yo'qotadi + firibgar burilishi. SRM: xona muammosi + vaqt/pul bosimi + kutilmagan yechim.
- CTA "izohga SO'Z yoz — shaxsiyga yuboraman" izohni like'dan ko'p qiladi (3,184 vs 2,591). YouTube Shorts'da avtomatik DM yo'q → ekvivalenti: "Comment ONE word: A or B".

## B. Video yasash vositalari (ochiq kod, Claude Code bilan) — sinab ko'rish ro'yxati
- animate (/animate, 7 uslub: qog'oz kesma, piksel, ink, crosshatch) — inserts uchun.
- open-motion — boshqa rolikning kadrlar/o'tishlar/tempini olib, o'z brendiga qayta yig'adi (andoza o'rganish uchun, nusxa ko'chirish uchun EMAS).
- video-use — jonli yozuvni transkript bo'yicha montaj, duduqlanishni kesadi.
- open-montage — mavzudan to'liq rolik (ssenariy, rasm, ovoz, musiqa).
- HyperFrames (HeyGen) — saytdan video. Bizda 2026-11-27 o'chirilgan edi (7 kun sinalmagan); qayta ko'rib chiqish mumkin.
- arXivisual — arxiv maqolani animatsiyaga (arxiv→arxivisual).
- Claude'ga videoni KO'RSATISH repo (kadr+ekran matni+taymkod) → YouTube darsidan skill yasash. Bizning "kontakt varaq" usulimizga o'xshash.
- maksiam (DffdeKgSOfr, 200K): "Claude o'zi montaj qiladi" — 5 bepul skill: Ghost Editor, ffmpeg-skill, HyperFrames, Claude Shorts, +1 (transkript kutilmoqda). Bizda ghost-editor, ffmpeg-skill, claude-shorts bor (docs/skills/).

## C. AI yangiliklari (kontent g'oyasi va ish uchun)
- Colibri (C, MoE ekspertlarini SSD'dan yuklaydi): DeepSeek V4 Flash 16 GB RAM, Kimi K3 32 GB, Qwen-coder 8 GB.
- Rust Anything: Python/Node → Rust bo'lakma-bo'lak, har bo'lak original bilan tekshiriladi.
- Stanford "Engineering AI Agents" — 13 ma'ruza, ~17 soat, bepul (MCP, xotira, multi-agent, Terminal-Bench).
