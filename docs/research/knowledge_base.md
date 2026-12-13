# BILIM BAZASI — raqobatchi videolardagi maslahat, texnika, yangilik (har video qoldirilmasdan)
Shohjahon 2026-12-12: "videolardagi ma'lumotlarni o'rgan, malaka oshir, yangiliklarni o'rgan va foydalan, saqlab qo'y; hech qaysi maslahat yoki video qolib ketmasin".
Manba: docs/research/transcripts/<handle>.md (to'liq matn). Bu fayl — qisqa, amaliy xulosa. Har band: manba reel | nima | bizga qanday qo'llanadi.
Holat: arthur_mature 7/7 ✓; asror.iskandar0v 114/114 ✓ (83 o'qiladigan, 16 ovozsiz, 15 sifatsiz); maksiam, reelztema, tony.shev.ai, tema.na.lyam, solditallornothing, gologan_ai — transkripsiya ketyapti.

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

## D. @asror.iskandar0v (752K obunachi, o'zbekcha, shaxsiy brend/Instagram sotuv ustozi) — 114 video
Raqamlar (like / izoh): eng ko'p izoh "2026 deb yozing — darslik direktga" 81K / 106,138 (DUIv7GEjf9A); "AYOL" 7K / 4,321; "49" 3.2K / 612; "Dars" 4.2K / 530; "uch" 2.3K / 263. Eng ko'p like: shaxsiy marralar — mashina 115K, uy 56K, B variant yo'q 58K, ish xonasi 33K, qiz farzand 29K.
Maslahatlar (transkriptdan):
- IZOH-SO'Z + AVTO-DM (eng kuchli o'sish vositasi): "kommentariyada 2026 deb yozing, darslik avtomatik direktga boradi; sharti — obuna bo'lgan bo'lish". Izoh soni like'dan 1.3x ko'p. → IG profillarimiz (financier424, finansist424, redfrocco): ManyChat yoki IG avto-javob bilan sinab ko'rish. YouTube'da DM yo'q → pinned comment + "comment ONE word".
- KONTENT TUZILMASI (DgmzTldOpQM): boshida savol, o'rtada ma'lumot, oxirida CTA. "Boshi qiziq bo'lishi kerak." Ochiq halqa: "videoni oxirigacha ko'ring — tushuntirib beraman".
- CHASTOTA (DePFoTVsOJW): 2025'da kuniga 6–8 video ishlagan; 2026'da ko'p joylaganlarning qamrovi va ko'rishlari TUSHIB ketdi. Kuniga 1 yoki 2 kunda 1. Qo'shimcha videoni avval "trial reels" (sinov) orqali tekshir. Restoran kabi kundalik ehtiyoj nishasida ko'proq, uy qurilishi kabi nishada kamroq. → bizning "sifat > hajm" qoidamizni tasdiqlaydi.
- TELEFON SELFI > professional kamera (De2G087tbyz): norasmiy, samimiy gap "yaqin odamini eshitayotgandek" his beradi, arzon. Professional to'plam narxi ~$6–7K (DRVNG3MDbny).
- AI KONTENT ZAVODI (Deeq1hvtkZ6, 22K like): AI bilan oyiga 10 000 kontent chiqaradiganlar bor; Instagramda raqobat 2–5 yilda imkonsiz bo'ladi → "odam ekaningizga ishontiring", uzun YouTube videoga o'ting. → bizning AI-faceless kanallar uchun: originallik va "inson ovozi/hazili" farqlovchi bo'lsin; YouTube uzun formatni ham rejalashtirish.
- BIZNES EGASI O'ZI GAPIRSIN (DaKjNsRNEWv, DfzcXffNrIe): matnni 22 yoshli kopirayter yozib bersa ishonch yo'qoladi; mutaxassis faqat mavzu va boshlanishni beradi. Egasi gapirgan 1 kishilik marketing 30 kishilik bo'limdan samarali.
- MIJOZ BRENDINI ISHGA TUSHIRISH SHABLONI (6+ video): "Ismim X. [kamtar boshlanish: 500 so'm/bozor/yetim] → [raqamli natija: 1000 ishchi, 250 t/kun, 10 000 chexol/yil] → [qiyinchilik va saboq] → endi tajribamni Instagramda ko'rsataman, Asror bilan hamkorlik → obuna bo'ling". Natija misoli: 6 oyda 49 reel → 56K obunachi; 10 oyda savdo har oy +30%.
- SOTUV (DeJ65jntfeK, 23K like): sotuvchi emas, MASLAHATCHI pozitsiyasi: kimsiz, nima muammo, nima yechim kerak → mahsulot to'g'ri kelsa taklif, kelmasa "sizga to'g'ri kelmaydi" de. Bugun rad etilgan mijoz ertaga sodiq mijoz.
- BIZNES 2x O'SISHI (DXZWmdMjUiV): 1) fikrlash tarzi; 2) "tor bo'g'in"ni top (marketing / sotuvchi / kadr); 3) shaxsiy brend — kompaniya ortida kim turgani ishonch beradi.
- O'SISH NOTEKIS (DOi-uuwjaen): 5 yilda 300K, keyin 2 oyda +150K; kuchli tomoningni topguncha barqaror va davomiy ishlash.
- Biznes boshlash (DQUZk3ujSF9, 58K like): "o'xshata olmaslik" variantini olib tashla, yaxshi sherik tanla, birinchi 3 yil og'irligiga rozi bo'lib kir.
