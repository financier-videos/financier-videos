# O'SISH JURNALI — "har kuni kechagidan yaxshiroq" (Shohjahon, 2026-11-20 07:07)
Har kuni KAMIDA bitta yozuv. Format: sana — O'RGANILDI (manba, sana) → O'ZGARTIRILDI (qaysi fayl/qoida) → O'LCHOV (ertaga nimaga qarab bilamiz). Taxmin va manbasiz "benchmark" yozilmaydi. A rejim har ish boshida oxirgi 5 yozuvni o'qib amal qiladi. 60 qatordan oshsa eng eskilarini 1 qatorlik xulosaga aylantir.

## 2026-11-20 (chat sessiyasi)
1. O'RGANILDI: YouTube 2026-10-01 da Shorts tavsiya tizimi original kontentga ustunlik berishini, boshqalarning videosini deyarli o'zgartirmay qayta yuklaydigan kanallar kam tarqatilishini e'lon qildi (ppc.land; MediaPost). "Shablon asosidagi kichik o'zgarishlar" originallik hisoblanmaydi.
   O'ZGARTIRILDI: bizga to'g'ridan tegmaydi (hammasi o'zimizniki), lekin b-roll ulushi past bo'lsin: Short'da ≤1 b-roll sahna, ≤4 s.
2. O'RGANILDI: YouTube 2026-07 da "inauthentic content" monetizatsiya qoidasini 3 toifaga ajratib tushuntirdi (Tubefilter 2026-07-13; TechCrunch 2026-07-20): (a) umumiy/takroriy/shablon kontent — ketma-ket ko'rganda bir xil tuyuladigan, kam izohli videolar; (b) yoqimsiz/aldamchi kontent; (c) AI personaj inson EKSPERT sifatida sog'liq, huquq, MOLIYA, siyosat bo'yicha MASLAHAT bersa.
   O'ZGARTIRILDI (bizning eng katta xavf — a va c): Buck HECH QACHON ekspert/maslahatchi emas — u hazilkash tanga, faqat manbali fakt aytadi; "you should", "always", "never invest" kabi maslahat jumlalari taqiq (S-10 dan olib tashlangan). Kuniga 4 Short bir xil qolipda bo'lmasin: har kuni kamida 2 xil tuzilma (vs-ochilish / stat-ochilish / savol-ochilish / afsona-haqiqat), har xil sahna soni va hazil usuli.
   O'LCHOV: 5 ta tungi video ketma-ket ko'rilganda bir xil tuyuladimi — keyingi B ishida 5 tasining 1-3-sahnalarini yonma-yon ko'rib baho yoz.
3. O'RGANILDI (tasdiqlanmagan, YouTube rasman aytmagan): tahlilchilar 30 kundan eski Shorts kam ko'rsatilayotganini xabar qilmoqda (Search Engine Journal; Tubefilter 2025-12-05).
   O'ZGARTIRILDI: hech narsa — faqat kuzatamiz; o'z videolarimizda 30 kundan keyin tekshiramiz.
4. XATO VA SABOQ: GPU lab-qimirlash renderida 540 kadrdan 300 tasi teksturasiz (qora tana) chiqdi va tekshiruvsiz repoga tushdi. SABOQ: har kutubxona pushidan oldin avtomatik "qora kadr" tekshiruvi (shaffof bo'lmagan piksellarning >30% i yorqinligi <12 bo'lsa — rad). Keyingi GPU ishida engine/gpu_render.py ga qo'shilsin; yetishmayotgan kayfiyatlar (point, proud, thumbsup, dizzy, sad, angry, sideeye t2/t3) qayta render.
5. XATO VA SABOQ: Gemini ssenariylarining 11 tasidan 9 tasida kamida bitta manbasiz yoki noto'g'ri raqam bor edi ($140,000, $42,000, $1,350, $150...). SABOQ: tashqi ssenariy hech qachon tekshiruvsiz ishlatilmaydi; har raqam birlamchi manbadan.
6. O'ZGARTIRILDI (Shohjahon 07:11 talabi — xilma-xillik): dvigatel v6.1 — 6 ta fon ko'rinishi ("theme": vault/mint/ember/royal/ocean/noir; berilmasa birinchi jumladan avtomatik); producer_task ga XILMA-XILLIK QOIDASI (8 format, 6 emotsiya, theme/ochilish/tuzilma almashinuvi). KAMCHILIK: tungi 5 video eski bir xil ko'rinishda va bir xil skeletda render bo'lgan. O'LCHOV: ertangi 4 video yonma-yon qo'yilganda 1-kadrlari bir-biridan farq qiladimi.
   HALI YO'Q: 3D muhit/proplar (kupyura, do'kon, samolyot), har videoga maxsus 3D kadr — eng katta xilma-xillik shundan keladi; GPU ishi, alohida bosqich.
7. O'ZGARTIRILDI (BUYURTMA 2, 07:25–08:05): tungi 7 Short qayta yasaldi. ESKIDAN FARQI: 7 videoda 5 xil theme (royal, ember, ocean, noir, mint) — avval hammasi bir xil fon; 7 xil format (raqam hikoyasi, taxmin o'yini, vs, detektiv, sanoq, afsona-haqiqat, "sen shu yerdasan"); ochilishlar har xil (b-roll+raqam, Buck center savol, katta raqam, "case file", vs-panel); emotsiyalar 6 xil. Ovoz: buzuq TTS take endi keshdagi belgi/soniya bilan avtomatik topiladi (<9 → qayta); raqamlar "say" da so'z bilan.
   O'LCHOV: 23:17 tahlilda 20-noy Shortlarining 3 s ushlab qolishi (vosita bersa) — kechagi (19-noy, eski uslub) bilan solishtir; ertangi B ishida 7 videoning 1-kadrlarini yonma-yon qo'yib "bir xil tuyuladimi" bahosi.

## 2026-11-20 (vazifa, A 09:19)
8. O'RGANILDI: kanalning birinchi Buck uzun videosi — 16:9 da dvigatel avval sinalmagan edi; sinov render (3 sahna) layout to'g'ri, lekin to'liq renderda sticker sarlavha va Buck shlyapasini yopardi; dvigatel bitta yadroda ishlaydi.
   O'ZGARTIRILDI: engine v6.2 — 16:9 da sticker Buck yonida; sahnaga o'z "show_source" matni; uzun video 3 bo'lakda parallel render (3 xil theme — bitta video ichida ham xilma-xillik); sticker sarlavhani takrorlamaydi (9 ta sarlavha almashtirildi).
   O'LCHOV: 23:17 C da uzun videoning o'rtacha ko'rish % (vosita bersa) va qaysi bobda tushish — keyingi uzun video tuzilmasiga.

## 2026-11-20 (vazifa, B 15:19)
9. O'RGANILDI: QC jurnalida (BUYURTMA 2) "vs-sahna boshida ~0.5 s bo'sh o'rta" — 1M+ qoidasi 2 ("hech bir kadr 1.5 s o'zgarishsiz / bo'sh o'rta yo'q") buzilardi; raqobatchi etaloni (Humphrey Yang, OutlierKit 2026-09) katta raqamni jismoniy masshtab bilan ko'rsatadi.
   O'ZGARTIRILDI: engine v6.3 — VS panel tushguncha joyida pulslanuvchi punktir "?" maket (kutish → ochilish; "no_ghost": true o'chiradi). Sinov render: 0.15/0.6/1.6/2.5 s kadrlarda o'rta bo'sh emas, maket panel tushishi bilan yo'qoladi. Playbook 5-bo'lim: "masshtab namoyishi" g'oyasi.
   O'LCHOV: keyingi vs-li Short (A 21-noy) kadrlarida 0–1 s oraliq bo'sh emasligi; 23:17 C da vs-ochilishli Shortlarning 3 s ushlab qolishi (vosita bersa) boshqa ochilishlar bilan.
7. O'RGANILDI (2026-11-20 18:50, Shohjahon bergan manba): Lemo-Opuscar uslublar kutubxonasi (github.com/lemomo-ai/lemo-opuscar) — LICENSE, rejissorlik va texnika qo'llanmalari o'qildi. O'ZGARTIRILDI: `docs/style_library.md` (litsenziya, "uslubli insert" tartibi, 12 rejissorlik saboqi), producer_task ga bo'lim. YANGI O'LCHOVLAR: ovoz −14 LUFS (hozir faqat mean dB o'lchanardi), blackdetect, 2 sukunat. O'LCHOV: birinchi insertli Short — keyingi A ishi; vaqt va natija shu yerga yoziladi.
8. O'RGANILDI (2026-11-20 19:10): GitHub'dan claude-youtube skill to'plami (MIT) ko'chirildi → docs/skills/; nomzodlar jadvali (Rhubarb lab-sinxron eng foydalisi). GIPOTEZA: Short uzunligi bo'yicha ikki manba bir-biriga zid (13/60 s vs 32–42 s) — o'zimiz 3 xil uzunlikda sinaymiz. O'LCHOV: 12 ta Short (4×15 s, 4×30 s, 4×55 s) ko'rish va o'rtacha ko'rish %.
9. QO'LLANDI (2026-11-20 19:15, Shohjahon: "skillarni yig'ib o'tirma, qo'lla"): ovoz-matn tekshiruvi yozildi va rejadagi 7 Shortda ishlatildi — mos kelish 0.98, 0.92, 0.96, 0.97, 0.94, 0.97, 1.00; buzuq yoki tushib qolgan jumla yo'q. Hugging Face yopiq edi → model GitHub releases'dan olindi. SABOQ: yangi skill o'sha kuni kamida bitta haqiqiy videoda ishlatilmasa — "qo'shildi" hisoblanmaydi.
10. QO'LLANDI (2026-11-20 20:10): Instagram skill to'plami o'rnatildi; hookscore bizning 5 hookni baholadi: fee_guess 75 (kuchli), giftcard 51, twenty_secrets 48, gate_story 47, costco_case 39 (kuchsiz: 'stakes' past). beats: gate_story hook 4.7 s (3 s dan uzun), 7-jumla 4.7 s. SABOQ: hooklarimiz uzun — birinchi jumla ≤8 so'z. O'LCHOV: ertangi 4 Short hook bali ≥50 va hook ≤3 s; keyin real ko'rishlar bilan solishtiriladi (costco_case past ball oldi — real natijasi bu o'lchov ishonchliligini ko'rsatadi).
11. QO'LLANDI (2026-11-20 20:25): ffmpeg-skill check.py — rejadagi 8 Short (shorts + reels spetsifikatsiyasi) va uzun video (youtube) tekshirildi: 0 xato; ovoz −14 LUFS atrofida, true peak ≤ −1 dBTP. 5 manba ko'rildi: 4 tasi ko'chirildi (MIT/Apache), OpenMontage (AGPL) — faqat eslatma.
12. QO'LLANDI (2026-11-20 20:55): dizayn skillari bo'yicha tipografika ko'rigi → "Source:" qatori o'qilmas edi (26 px, kulrang) → dvigatel v6.4 da 32 px, ochroq, konturli, avtomatik sig'adi. Ertangi videolardan boshlab. Eslatma: bu 3 manba veb-dizayn uchun — videoga faqat tamoyillari ko'chadi.

## 2026-11-20 (vazifa, BUYURTMA 3, 20:34)
13. O'RGANILDI: eleven_v3 /with-timestamps so'z vaqtlarini beradi va voice_settings (speed) ni qabul qiladi, lekin previous_text/next_text ni rad etadi (400 unsupported_model).
   O'ZGARTIRILDI: engine el_speak — v3 da prev/next yuborilmaydi. O'zbekcha namuna 1-urinishda chiqdi (38.4 s, −14 LUFS).
   O'LCHOV: Shohjahonning talaffuz bahosi; "ha" bo'lsa finansist424 uchun o'zbekcha Reellar shu yo'l bilan. v3 da kontekst yo'qligi sababli jumlalar orasidagi intonatsiya uzilishi bo'lishi mumkin — baho kelganda tekshiriladi.

## 2026-11-20 (vazifa, C 23:19)
14. O'RGANILDI (o'z kanalimiz, vidIQ ochiq hisob 23:20): yangi uslubdagi birinchi Short (trillion61 v2: Buck D ElevenLabs, 3D v2 + lip-sync, b-roll+raqam ochilishi, royal) ~3 soatda 241 ko'rish, 80 VPH, 3 izoh; eski uslub (Kokoro hikoyachi, 40–48 s) 1–2 kunda 22–78. Bitta video — xulosa emas, lekin farq 3–10x.
   O'ZGARTIRILDI: playbook 6-bo'lim — "IKKI BARAVAR OSHIR" (dastlabki): b-roll+katta raqam ochilishi; ertangi 4 Shortning 2 tasi shu ochilishda (XILMA-XILLIK: theme/format/emotsiya boshqa bo'lsin).
   O'LCHOV: 21-noy C da trillion61 vs fee_guess (hookscore 75, Buck center+savol ochilishi) 24 soatlik ko'rish va YouTube Analytics kelgan bo'lsa averageViewPercentage. HOOKSCORE MOSLIGI: hozircha ma'lumot yetarli emas (fee_guess chiqqaniga 10 daqiqa; trillion61 hookscore hisoblanmagan) — ertaga ikkalasini bir xil yoshda solishtir.

## 2026-11-21 (chat, 00:10 — Shohjahon: "youtube-skill o'rnat, eng yaxshilarini")
15. QO'SHILDI: yt-agent/youtube-skill GitHub'da yo'q → eng yaqin 3 ta (MIT): Jakeschincariol/youtube-agent-skill (to'liq, 11 skill), sergebulaev/youtube-skills (faqat bilim qismi), adityaarsharma comment-intel. Batafsil: docs/skills/README.md.
   QO'LLANDI: yt-package/title.py navbatdagi 7 sarlavhada — 4 tasi 100, eng pasti uzun video "The Subscription Trap: Why Canceling Is So Hard" 76 (47 belgi: mobil lentada kesiladi, raqam yo'q).
   O'LCHOV: A ishida har sarlavha title.py dan o'tadi (≥90 maqsad, lekin Shorts sarlavhasi ≤50 belgi qoidasi va aldamaslik ustun); keyingi uzun video sarlavhasi ≤40 belgi va raqam bilan — CTR ni subscription_trap bilan solishtir. retention.py — Analytics CSV kelgan birinchi C ishida.
16. O'RGANILDI (2026-11-21 00:30, Shohjahon: "har xil grafika, joylar, effektlar, kino kabi"): iart-ai motion skills (MIT) — 7 to'plam o'rnatildi; joylar uchun CC0 aktivlar (Poly Haven, Kenney City Kit), AI video (Wan 2.2, Apache-2.0, RunPod ~$0.06/s — pullik, ruxsat kerak). Batafsil: docs/skills/notes/2026-11-21_cinematic_visuals.md.
   O'ZGARTIRILDI: pilot — Vox uslubidagi xarita insert (work/pilot_map/map_insert.py): 1-urinishda xarita 9:16 da kesildi → kamera teskari (yaqindan → butun marshrut) qilindi, 2-urinish to'g'ri.
   O'LCHOV: keyingi sayohat/joy mavzusidagi Shortda 1 xarita sahnasi; o'sha sahnada ushlab qolish tushishi bor-yo'qligi (Analytics kelganda retention.py).
17. ULANDI (2026-11-21 01:10): Pixabay API ISHLADI (PIXABAY_API_KEY; "airport" → 187 video, 11–53 s) — b-roll endi vidIQ kreditisiz. RunPod: api.runpod.ai ochiq, RUNPOD_API_KEY bor, lekin barcha public endpointlar 403 "no permission" (kalit huquqi yetarli emas — Shohjahon "All" huquqli kalit yaratadi). O'LCHOV: ertangi A ishida 1 Short b-roll Pixabay'dan; Wan sinovi kalit tuzatilgach (1 klip, ≤$0.30).
13. QO'LLANDI (2026-11-21 02:00): vizual sifat skillining texnik standart bandi → dvigatel v6.5: x264 medium + CRF 16 (oldin veryfast + CRF 20), rang bt709 deb belgilanadi, audio 192k. Sinov: bitreyt ~2.2 baravar, rang siljimadi. Render vaqti biroz oshadi. 4K — yo'q (haqiqiy 4K alohida qaror: render ~4x sekin + Buck kutubxonasi GPU da qayta).

## 2026-11-21 (vazifa, A 01:46)
18. O'RGANILDI: cdn.pixabay.com bu muhitda proksi 403 (Pixabay API ishlaydi, video CDN yo'q) — 17-yozuvdagi "ertangi A da Pixabay b-roll" sinovi BAJARILMADI. O'rniga map_insert (NY→NJ, label'siz) — imzo kadr sifatida ishladi; yorliq subtitr/manba bilan to'qnashardi → map_insert.py: bo'sh --label endi yorliqni chizmaydi.
   O'ZGARTIRILDI: dvigatel v6.5.1 — eksportga bitreyt chegarasi (Short 12M, long 2M): parallel sessiyaning CRF16 i 30 s Shortni 111 MB qilgan, GitHub rad etgan. Chart "hi" (ajratiladigan ustun).
   O'LCHOV: keyingi Short fayllari ≤55 MB va sifat kadrlarda pasaymaganmi; Shohjahon Muhit sozlamasida cdn.pixabay.com ni ochsa — Pixabay b-roll sinovi.
19. QO'LLANDI: hookscore — 100 ball olgan BF varianti ("your money's catching up") ma'nosiz edi → olinmadi (fakt > ball). voice_check "can't"→"can" ni ushladi (ma'no teskari) va buzuq oxirgi take'ni (6.7 c/s, qichqiriq) — ikkalasi tuzatildi. SABOQ: inkor so'zlari ("can't") hookda — "can NOT".
   O'LCHOV (23:17 C): airport (hookscore 80.8, katta raqam) vs bfcm (64.8, vs-panel) — 24 soatlik ko'rish; birinchi o'zbekcha Reellar (finansist424) ko'rish/follower.
20. ULANDI (2026-11-21, Shohjahon): cdn.pixabay.com muhit tarmog'ida ochildi (tekshiruv: 200). Pixabay b-roll endi to'liq ishlaydi (API + video CDN). O'LCHOV: keyingi A/B ishida 1 Short b-roll Pixabay'dan (kadrlarni Read bilan ko'r; tavsifda "Pixabay" + muallif).
21. O'ZGARTIRILDI (2026-11-21, Shohjahon: "oddiy fon emas, har xil yaxshi fonlar"): dvigatel v6.6 — spec "bg" (haqiqiy klip/rasm fon: kichik o'lchamda dekod + gblur + theme bilan 62% aralash + qoraytirish + sekin siljish; ro'yxat sahnalar bo'yicha almashadi) va engine/pixabay_bg.py (Pixabay qidiruv, safesearch, odam/brend teglari chiqarib tashlanadi, muallifni chiqaradi). Sinov: aeroport/savdo markazi/tungi shahar fonlari, 3 sahna — matn va Buck aniq o'qiladi. producer_task XILMA-XILLIK 3a: har videoda majburiy.
   O'LCHOV: B ishidagi 2 Short "bg" bilan; render vaqti oshganmi (kutilgan +5–10%), kadrlar o'qiluvchanligi; C da ko'rish/ushlab qolish eski "oddiy fon"li videolar bilan.

## 2026-11-21 (vazifa, B 09:17 — jadvaldan tashqari)
22. O'RGANILDI (MALAKA: komik timing): stend-ap tahlillari — punchline'dan oldin pauza (CogSci 2026, bizda bor) bilan birga, punchline'dan KEYIN ham pauza kerak (kulgi/tushunish uchun); bir xil bitda nutq segmentlari barqaror, o'zgaradigani — oraliqlar (ScienceBlog 2026, 20 kechalik bit; arXiv 2602.12763 intervyulari). Dalil asosan amaliyotchilardan — gipoteza.
   O'ZGARTIRILDI: dvigatel v6.7 — sahna "land" (jumladan keyingi sukunat, sekundda). Sinov: pink Short 8- va 9-sahnalarda land 0.3/0.4 — timings da sahna uzunligi mos o'sdi, kadrlarda bo'sh o'rta yo'q (Buck va stat turibdi).
   O'LCHOV: C (23:xx) da 22-noy videolari Analytics kelganda — pink (land bor) vs cart (land yo'q) o'rtacha ko'rish %; 3 kunlik farq yo'q bo'lsa "land" ni faqat aniq punchline'larda qoldir.
23. O'RGANILDI: multilingual_v2 oxirgi loop jumlasidagi "because..." ni cho'zib buzuq take beradi (pink 1-render: 52 belgi / 5.7 s, ASR "because" dan keyin noaniq so'z eshitdi). voice_check balli 0.907 (o'tgan!) — ya'ni ball bu xatoni ushlamaydi.
   O'ZGARTIRILDI: QC qadami — voice_check "heard" matnining OXIRGI jumlasini doim ko'z bilan o'qi; "..." bilan tugaydigan jumlani "Because..." deb alohida gapga ajrat (sinaldi: 2-renderda toza).
   O'LCHOV: keyingi 4 Shortda oxirgi jumla buzilishlari soni (maqsad 0).
24. BUYURTMA 4: yangi Buck v3 (chat) render o'rtasida tushdi → 8 EN + 2 UZ video v3 bilan 3 parallel renderda ~35 daqiqada; 6 eski post Metricool'da almashtirildi, hech biri slotga 60 daqiqadan yaqin emas edi. vidIQ keyword_research "rising" + niche — 1 ta aloqasiz natija (5 kredit isrof) → keyingi safar "questions"/"research" rejimi aniq mavzu bilan.
   SKILLAR (bugun 4 ta, hammasi SINALMAGAN): Rhubarb lip-sync, pyfxr, Parselmouth, ruptures — docs/skills/README.md. Ertangi sinov: Rhubarb (v3 talk kadrlari bilan) yoki Parselmouth "land" tekshiruvi.
25. O'RGANILDI (2026-11-21 12:20–12:50, Shohjahon: "hamma skillarni ko'rib chiqib yangiliklar qil"): SINALMAGAN skillardan 3 tasi sinaldi. Parselmouth: Buck D juda jonli (F0 diapazoni 5.6–23.4 st) — "monoton" xavfi yo'q; A-yoki-B savollar ohangi tabiiy pasayadi. title.py: 2 sarlavha raqamsiz, 3 tasi mobil kesimda raqamni yo'qotadi.
   O'ZGARTIRILDI: engine/prosody_check.py (yangi QC); dvigatel v6.8 — pyfxr 8-bit sfx palitrasi (engine/sfx_fxr.py); gift card sarlavhasi raqamli qilindi. Rhubarb — binar yuklash bloklandi.
   O'LCHOV: gift card Short (21-noy 13:00 ET) ko'rishi vs shu kungi qolgan 3 Short; fxr sfx ishlatilgan birinchi Shortlarda ushlab qolish (C da). Yangi muhitda: pip pillow --ignore-installed, Anton/ComicRelief google/fonts dan (aks holda render yiqiladi).
26. O'RGANILDI (2026-11-21 12:55, Shohjahon "Ruhsat"): Rhubarb 1.14.0 Linux binari ishlaydi (5.2 s ovoz → 12 s, 41 og'iz shakli).
   O'ZGARTIRILDI: dvigatel v6.8 lip-sync — talk_level endi fonema jadvalidan (rhubarb_cues), sprite tezligida (har 2 kadr); binar yo'q/xato → eski ovoz-balandligi usuli. graphify xaritasi yangilandi.
   O'LCHOV: keyingi 2 Shortda Buck og'zini 0.5x tezlikda ko'rib, eski usul bilan solishtir (lab "yolg'on gapirayotgandek" ko'rinmasligi); render vaqtiga +10–20 s.
27. O'RGANILDI (2026-11-21, Shohjahon yuborgan video: Kellan Henneberry, "How I Make $24,937/mo Posting YouTube Shorts (Using Claude AI)", 1.85M ko'rish, outlier 20x; vidIQ transkript, 10 kredit → qoldi 32): (1) "ranking" format 5–7 band + ARALASH tartib (#1 oxirida) — retention uchun; (2) ekrandagi sarlavha aniq 2 qator, kalit so'z boshqa rangda; (3) g'oyani "isbotlangan" videolardan ol — ilhom kanalining eng yaxshi videolari (vidIQ competitor breakdown); (4) har kuni uzilishsiz post. Uning da'volari ($0.42 RPM, "raqobat eng past") — tasdiqlanmagan, faqat uning kanali; bizga monetizatsiya hali yo'q.
   OLINMADI: TikTok/Instagram'dan begona kliplarni yig'ish (mualliflik va "inauthentic/reused content" — QAT'IY CHEGARA 1b), Viblo (pullik, affiliate havola), "hamma ruxsatga always allow".
   O'ZGARTIRILDI: playbook 4-bo'lim — REYTING FORMATI (i) va SARLAVHA-PLASHKA qoidasi; bankda S-12 konsept.
   O'LCHOV: birinchi reyting-Short (aralash tartib) ning o'rtacha ko'rish % i vs o'sha haftadagi sanoq (3 fakt) Shortlar.
28. O'RGANILDI (2026-11-21, Shohjahon yuborgan rus tilidagi "Amerika YouTube" darsi, 34 daq, asosan kurs reklamasi; vidIQ transkript 5 kredit → qoldi 27): (1) "hype" vs "doimiy" nisha — hype tez ko'rish beradi, lekin so'nadi; doimiy mavzu (bizda moliya) 5–10 yil passiv ko'rish beradi; (2) raqobatchi tahlili: kam obunachi + katta ko'rish = issiq nisha; eng mashhur mavzuning hali qilinmagan variantini birinchi bo'lib qil; (3) "o'zgartirilgan kontent" belgisi faqat real odamlar/realistik sahnalar uchun — Buck to'qima multfilm personaj, bizning isAiGeneratedContent=false to'g'ri; (4) post vaqtini raqobatchilar post qiladigan vaqtga qarab tanlash.
   OLINMADI: real odamlar (Bruce Lee, McGregor) bilan AI video — QAT'IY CHEGARA 1b; raqobatchi thumbnail'ini AI bilan o'zgartirish va suv belgisini kesib olib tashlash — mualliflik/litsenziya buzilishi; soxta tug'ilgan sana; "AI monetizatsiyasini saqlaydigan sirli personalizatsiya" — tushuntirilmagan, kurs reklamasi. Monetizatsiya raqamlari (1000 obunachi + 4000 soat yoki 10 mln Shorts) — hozirgi shart; playbook 2-bo'limdagi 2027 o'zgarishi o'z kuchida; O'zbekistonda YPP baribir yo'q.
   O'ZGARTIRILDI: playbook 4-bo'lim — "NISHA SIGNALI VA BIRINCHI BO'L" qoidasi (kuniga kamida 2 doimiy mavzu).
   O'LCHOV: 7 kundan keyin hype vs doimiy Shortlarning 7-kunlik ko'rish o'sishi (doimiylar sekin, lekin to'xtamay o'sishi kerak).

29. O'RGANILDI (chat, 2026-11-21 18:25, Shohjahon: "kanalni rivojlantirmayapsan, konkurentlarni kuzatmayapsan"): har video bo'yicha haqiqiy ko'rish olindi (vidiq_user_videos, 5 kredit → qoldi 22). Jami 1,712 (vidiq_user_channels 128 ko'rsatgan — kechikadi). Raqamli sarlavhali yangi uslub Shortlar 185–1,134, raqamsizlar 11–31. Raqobatchi kuzatuvi shu paytgacha 3 kanal bilan to'xtab qolgan edi.
   O'ZGARTIRILDI: producer_task 1.8 — har kuni 1 raqobatchi, har kuni 1 sinov, har kuni raqamli hisobot; docs/results.md va docs/competitors.md ochildi.
   O'LCHOV: 72 soatdan keyin results.md da raqamli vs raqamsiz sarlavha (6 ga 2); 7 kunda competitors.md da ≥7 yangi tahlil va ≥5 sinov natijasi.
30. O'RGANILDI (2026-11-21 kech, Shohjahon: "ranglarni ko'rib chiq"): rang bo'yicha mustaqil CTR tadqiqoti yo'q — izchil omil faqat KONTRAST (yorug'lik farqi) va 3 rangdan oshmaslik. O'lchov: palitra hammasi o'qiladi (qizil mint/ocean'da faqat katta matn); qizil/yashil deuteranopiyada chalkashadi (strelka bor — OK); videolarimiz qorong'i (o'rtacha yorug'lik 33–48/255, 20–40% qora).
   O'ZGARTIRILDI: color-expert skill (meodai, CC BY 4.0) + engine/color_check.py + qc_gate 9-qadam; qoidalar notes/2026-11-21_color.md (1 theme + oltin + 1 urg'u; Rocco fonlari qizil emas).
   O'LCHOV: A/B 1 hafta — 4 "yorug'" Short vs 4 odatiy: o'rtacha ko'rish % va "stayed to watch". Keyingi B: dvigatelga spec "bg_bright" (fon yorug'ligi ko'paytirgichi) qo'shish.
31. O'RGANILDI (2026-11-21 kech, Shohjahon: "rivojlan, to'xtab qolma; aytishimdan oldin qil"): yaxshilash faqat Shohjahon aytganda bo'layotgan edi; "slotlar to'la" ishlar bo'sh o'tayotgan edi (12:14, 15:18, 18:15).
   O'ZGARTIRILDI: docs/improvement_backlog.md + producer_task "O'Z-O'ZIDAN RIVOJLANISH" (har ishda 1–2 band); shu zahoti 2 band bajarildi: dvigatel v6.9 "bg_bright", Rocco ovozi (ElevenLabs Voice Design).
   O'LCHOV: har kuni backlog'dan yopilgan bandlar soni (maqsad ≥3/kun); Shohjahon "nega qilmading" degan holatlar soni (maqsad 0).

30. O'RGANILDI (chat, 2026-11-21 19:05, Shohjahon: "rivojlan"): vidIQ outliers — kichik inglizcha fakt-kanallarda portlagan 8 Shortdan 5 tasi 5–13 soniya, mavzusi keng "pul viktorinasi" (jadval: docs/competitors.md). Bizning Shortlar 30–48 s va yarmi do'kon narxlari haqida.
   O'ZGARTIRILDI: sprint 1.5 — har kuni 4 mikro (8–12 s) + 4 odatdagi; mikro mavzular ro'yxati.
   O'LCHOV: 72 soatda mikro vs odatdagi ko'rish (results.md "format" ustuni); qaror qoidasi sprint 1.5 da.
32. O'RGANILDI (2026-11-21, navbatdagi 8 video ko'rigi): grafik ustuni animatsiyasi (at + 0.5 s) qisqa sahnada tugamaydi — tomoshabin asosiy raqamni KO'RMAYDI (airport_cap: +15% o'rniga +11%). Teng oraliqli kontakt-varaq animatsiya o'rtasini olib yolg'on xato ko'rsatadi; eski rendered.json boshqa render vaqtlarini beradi.
   O'ZGARTIRILDI: dvigatel v6.10 (ustunlar sahna oxiridan 0.7 s oldin to'liq; loop jumlasida "..." TTS ga ketmaydi); qc_gate — kontakt-varaq har sahnaning 80% nuqtasidan, rendered.json davomiyligi mos kelmasa ogohlantiradi; map_insert yaqin marshrutni zoom qiladi. airport_cap b4 bilan almashtirildi.
   O'LCHOV: keyingi 10 videoda "asosiy raqam ekranda to'liq ko'rinmadi" holatlari soni (maqsad 0); airport_cap ko'rishi va o'rtacha ko'rish % (22-noy 10:00 ET).

### 2026-11-21 23:40 Toshkent — C ishi (vazifa sessiyasi)
O'RGANILDI: ikki sessiya bir vaqtda ishladi (kod sessiyasi claude/lucid-volta branchida, vazifa sessiyasi media'da); vazifa sessiyasi Buffer'dagi post ID ni "eski r01" deb o'chirdi, aslida u yangi r01 v2 edi. O'ZGARTIRILDI: Buffer/Metricool postini o'chirishdan OLDIN matnini repodagi spec/desc bilan solishtirish va boshqa branchlarni (`git ls-remote origin`) tekshirish — improvement_backlog ga band. O'LCHOV: r01 v2 22:00 UTC da chiqdimi — keyingi ishda Buffer list.
Raqamlar: jami 1,878 (+166), obunachi 3 (+1); "3 Secrets on a $20 Bill" 3.5 soatda 146.
KECHA vs BUGUN (2026-11-21 C): bugun chiqqan 2 Short (twenty_secrets b3, giftcard b3) — Buck v3, Pixabay fon, −14 LUFS (kecha −18 dB), voice_check ≥0.9; "$20 Bill" 3.5 soatda 146 (kechagi eng yaxshi start $1T 3 soatda 241 — sekinroq, lekin eski uslubdagi 22–78 dan ancha yuqori). Yomonlashgan: kanal jami o'sishi sekinlashdi (+166/kun; $1T to'xtagan). Ertaga: GTA 6 trend + raqamli sarlavhalar; yangi dvigatel v6.14 (shots, 1–3 so'z subtitr) birinchi haqiqiy natija.

### 2026-11-22 10:05 Toshkent — A ishi (vazifa sessiyasi)
O'RGANILDI: mehmon ovozining "taxmin?" savollari ElevenLabs'da tekis intonatsiya bilan chiqadi (prosody FLAT_Q 2 sahna). O'ZGARTIRILDI: taxminlar ishonchli noto'g'ri gap qilib yozildi ("Hmm... two cents. Tops." / "Easy. Twenty cents.") — prosody 0 flag, hazil kuchaydi (ishonch + xato). O'LCHOV: coins_v02 (23-noy 07:00 ET) 24/72 soatlik ko'rishni pink_r07 (savolli taxmin) bilan results.md da solishtirish.

### 2026-11-22 23:30 Toshkent — C ishi (vazifa sessiyasi)
O'RGANILDI: 24 soatda kanal 1,878 → 6,369 (+4,491). Yangi v6.14+ uslub (fullbleed/shots, 1–3 so'zli subtitr) + "$X Billion" sarlavha: 3 ta video 960–1,274; eski uslub 24–81 da qoldi. IG retention: mikro 14 s — 71%, 52 s masshtab — 22%, 26–31 s — 33–51%. Metricool bepul limiti 22-noy 13:00 ET da tugadi (post ERROR) — bu sprintning eng katta to'sig'i.
O'ZGARTIRILDI: script_bank — 4 ta IKKI BARAVAR davomi (G-1, H-1, H-2; G-2 Rocco'ga) va 2 SHOSHILINCH (Farm Bureau $58.63; Rocco bot-izohlar); backlog — Metricool limiti zaxira yo'li (vidIQ social_post yoki Buffer 3-kanal) bandi.
O'LCHOV: 23-noy C — G-1/H-1 davomlari 24 soatda ≥1,000 mi; Metricool post ERROR soni (maqsad 0).
KECHA vs BUGUN: kecha eng yaxshi kunlik start 146 (3.5 soat), bugun 964 (6 soat, GTA 4.7x) — ~6x. Kadr tempi kecha 3–7 s/kesim, bugungi videolarda 1.5–1.9 s. Yomonlashgan: 1 video chiqmadi (Metricool limit).

### 2026-11-23 23:40 Toshkent — C ishi (vazifa sessiyasi)
O'RGANILDI: kunlik o'sish +894 (kecha +4,491). Bugun chiqqan 6 video (Financier BK 3: 160/79/41; Rocco 3: 4/1/1) — hammasi 23-noy 01:17 UTC dagi 19 ta ketma-ket vidIQ yuklashdan. Kechagi trend+raqam videolari o'sishda davom etdi (GTA 4.7x +333 → 1,297). Gipoteza: burst yuklash + uploadLimitExceeded tavsiyani susaytirdi (isbot emas; Metricool 2026: haftasiga >7 post oylik ko'rishni pasaytiradi).
O'ZGARTIRILDI: backlog tepasi — burst taqiq qoidasi (kanalga kuniga ≤3–4, oraliq ≥2 soat, ikki kanal bir paytda emas) va 24-noy o'lchovi. IG ten_bill Reel slotida chiqarildi.
O'LCHOV: 24-noy C — 6 "burst" videoning 24 soatlik ko'rishi vs 22-noy videolari; vidIQ YT navbatidan ≥2 soat oraliq bilan chiqqanlar (nickel, ten_bill) 24 soatda ≥300 mi.
KECHA vs BUGUN: kecha 3 video 6 soatda 960–1,274 edi, bugun eng yaxshisi 7.5 soatda 160 — YOMONLASHDI. Sabab taxmini yuqorida; ertangi tuzatish: navbat oraliq bilan, Financier trend mavzusi (raqamli sarlavha) birinchi.

### 2026-11-24 23:35 Toshkent — C ishi (vazifa sessiyasi)
O'RGANILDI: kunlik o'sish +465 (kecha +894). 23-noy burst videolari 24+ soatda: Financier 295/124/157, Rocco 5/1/1 (o'smadi). Bugun oraliq bilan yuklangan Rocco "Hi Mom" 4 soatda 834 — burst gipotezasi Rocco'da kuchli tasdiqlandi. Financier bugungi 4 video (nickel 31/6 soat, $10 bill 88/3 soat, penny 24, bank_fees 7) — trendsiz, kichik raqamli mavzular: 22-noy trend+milliard videolaridan ~10x sekin.
O'ZGARTIRILDI: script_bank SHOSHILINCH U-3 (AAA 81.5M Thanksgiving, aviachipta $800) va U-4 (benzin rekordi — faqat tasdiqlansa); backlog — "kunda kamida 1 trend/katta raqam Short navbat boshida" bandi. IG Reel'ni YouTube havolasidan chiqarish (vidiq_video_upload'siz) ishladi.
O'LCHOV: 25-noy C — print_100/buck_1748/cancel_sub (trendsiz) vs U-3 (trend) 24 soatlik ko'rish; Rocco "Hi Mom" 24 soatda ≥1,000 mi.
KECHA vs BUGUN: kecha eng yaxshi yangi video 7.5 soatda 160, bugun Financier eng yaxshisi 3 soatda 88 (taxminan teng temp), Rocco 4 soatda 834 (kechagi 1–4 dan ~200x) — Rocco YAXSHILANDI, Financier o'zgarmadi. Sabab: Financier navbatida trend mavzu yo'q; tuzatish — U-3 navbat boshiga.

## 2026-11-25 (A, erta 07:20–08:15 Toshkent)
O'RGANILDI: auto_shots bitta klipli sahnaga boshqa mavzudagi klip qo'shadi (kurka → Yer); tungi osmon / oq fon kliplari empty_panel ni buzadi (38% → 21% → PASS).
O'ZGARTIRILDI: U-3 trend Short (AAA 81.5M) navbat boshiga; har sahnada ≤2 s oraliqli o'z kliplari bilan aniq "shots". Faktlar render oldidan qayta tekshirildi (AAA, 16-noy benzin).
O'LCHOV: 26-noy C — U-3 24 soatlik ko'rish vs print_100/buck_1748 (trendsiz). Gipoteza: trend + katta raqam ≥3x.

## 2026-11-25 10:15 Toshkent (vazifa, A)
O'RGANILDI: vidIQ trending — 201 obunachili kanalning "Fake 50% Off Black Friday tag" mexanizm Shorti 2 kunda 1.05M (22.7K vph). Kichik kanal + mexanizm ("qanday yasaladi") + bayram = eng kuchli signal.
O'ZGARTIRILDI: (1) U-5 [TREND] bankka (FTC 16 CFR 233.1, WalletHub 2025 36%/24%, Oxylabs 2024 75%) — 26-noy 07:00 ET 1-yuklash; (2) dvigatel v6.18 sahna "pool" + auto_pool "scene" (U-3 dagi begona klip xatosi).
O'LCHOV: v6.18 — keyingi Short qc_gate 14_empty_panel PASS va kontakt-varaqda begona klip yo'qligi; U-5 — 24 soatlik ko'rish vs print_100/buck_1748.

## 2026-11-25 B (15:20 Toshkent)
O'RGANILDI: (1) YouTube Shorts okt-2026 "originality" yangilanishi — qayta yuklangan/minimal tahrirli Shortlar tarqatilishi kesildi (Android Headlines, MediaPost; YouTube rasmiy bloglarida tasdiqni tekshirish kerak). (2) YPP "inauthentic content" (2026-07-16): moliya kabi sezgir mavzuda AI persona — demonetizatsiya xavfi (TechRepublic, Android Headlines 2026-07). Buck ekspert emas, maslahat bermaydi — qoida saqlanadi; har videoda o'z tadqiqot + manba.
O'ZGARTIRILDI: U-5 da birinchi marta `auto_pool: "scene"` (dvigatel v6.18) — avto-kesimlar faqat o'z sahna klipidan; how_made "Step 1/2/3" mexanizm + kostyum gag'i; FTC qoidasi + shtat soni (28/90) — huquqiy fakt videoda birinchi marta.
O'LCHOV: 26-noy C — U-5 24 soatlik ko'rish vs U-3 (trend) va print_100 (trendsiz); auto_pool kontakt-varaqda "sahnaga mos bo'lmagan kadr" soni (U-3 da 1 ta edi).

## 2026-11-25 C (23:30 Toshkent)
KECHA vs BUGUN: bugungi 2 Financier Short (U-3 trend 5 ko'rish, print_100 0 — 6 soatda) kechagidan YOMON (kecha nickel 6 soatda 31, ten_bill 3 soatda 88). Sabab (dalil bilan): ikkalasi YouTube'da bir paytda ochilgan (12:00:05 va 12:00:29 UTC) — print_100 publishAt navbat surilganda yangilanmagan. Trend gipotezasi (U-3 ≥3x) hali YUTQAZDI, lekin sinov toza emas (burst-2).
O'RGANILDI: BK-03 "Paying Off the US Debt at $1M a Day" 887 — gipotetik katta raqam 3-kun ham №1; bank_fees skit 24 soatda 6 → kichik raqamli skit TO'XTAT.
O'ZGARTIRILDI: backlog tepasiga publishAt tekshiruvi (har YT yuklashdan oldin draft_update + keyin publishedAt tekshiruvi, ≥3 soat oraliq). script_bank SHOSHILINCH: ICSC $124B (kamaydi), Adobe BF $12.9B.
O'LCHOV: 26-noy C — U-5 (yolg'iz, oraliqli) 24 soatlik ko'rish vs U-3/print_100; publishedAt slotga mosmi.

## 2026-11-26 B (15:20 Toshkent)
YANGILIKLAR (2 WebSearch): (1) YouTube Shorts — noyabr 2026 da RASMIY yangi algoritm xabari topilmadi; oktyabr 2026: Shorts tavsiyasi original kontentni afzal ko'radi, past-mehnatli qayta yuklash kamaytiriladi (androidauthority, "rasman tasdiqlanmagan" ikkinchi manba). Biz uchun: o'z footage + o'z ssenariy qoidasi to'g'ri. (2) Adobe prognozi (news.adobe.com 2026-09): Thanksgiving (BUGUN, 26-noy) $6.9B onlayn (+8.5%, 63% mobil), Black Friday $12.9B, Cyber Monday ~$15.1B, Cyber Week $47.5B, BF da BNPL $807M — PROGNOZ, haqiqiy natija 27–28-noy Adobe'dan.
O'RGANILDI: BK-11 doskada "yuklanmagan" turgan, aslida 05:23Z yuklangan — doska bilan post_list har ishda solishtiriladi (shu ishda tuzatildi).
O'ZGARTIRILDI: qc_gate 7b_title_copy (trend manbasi sarlavhasi bilan ≥0.6 ustma-ustlik = FAIL). IG Rocco caption: o'yin javobi caption'da ochilmaydi.
O'LCHOV: keyingi trend Short spec'ida "source_titles" bor va 7b PASS; Rocco P1#2 Reel (DgM4Z0TN__9) 24 soatlik ko'rishi C ishida.

## 2026-11-27 B (15:20 Toshkent)
YANGILIKLAR (2 WebSearch): (1) Shorts — noyabr 2026 da rasmiy yangi algoritm xabari yo'q; 2026-10 originallik o'zgarishi (qayta yuklash reach kamaydi) hali eng so'nggi; "freshness" — YouTube tasdiqlamagan. (2) Adobe: Thanksgiving kuni prognoz $6.9B (+8.5%), 63% mobil; Cyber Week $47.5B; haqiqiy natija hali yo'q.
O'RGANILDI: Montra Explains (625 obun. → 74.3K) — 2-shaxs "If you… But… So…" zanjiri, har 3–5 s halqa, "Congratulations… But" loop. Teg muammosi: teglar draftda berilsa yuklangan videoda saqlanadi.
O'ZGARTIRILDI: skill notes/2026-11-27_build_it_chain.md va _shorts_originality_oct2026.md; hyperframes o'chirildi (sinalmagan, hajm limiti); junk_drawer teglar bilan yuklandi.
O'LCHOV: keyingi Financier Short BUT/SO zanjirida — 72 soatda U-5 (4 ko'rish/24 soat) bilan solishtirish; junk_drawer 24 soatlik ko'rishi 29-noy C da.

## 2026-11-27 C (23:20 Toshkent)
KECHA vs BUGUN: Financier — kecha 5 yangi video ≤13, bugun 7 yangi video ≤17 (BK-12 trend kunida 8/5.5 soat) → yomonlashuv davom; eski g'oliblar ham +0 (BK-03 1,025 → 1,025). Rocco — A1 80 → 138, kanal +243/kun. IG financier424 7 kunlik views 2,927 → 3,133.
O'RGANILDI: channel_analytics (22–27-noy, video): 25-noydan keyingi videolar hali analytics'da yo'q (≥2 kun kechikish); retention eng yuqori — "13 Years Later, GTA Made 4.7x More" 77%, "$10 Bill Dies First" 75%, Thanksgiving 68%; eng past — bank_fees 25.5%, "1 of 3" tipidagi eski. Engaged/views nisbati g'oliblarda 0.23–0.38.
O'ZGARTIRILDI: IG Reel'lar YouTube havolasidan (yuklash shart emas) — 2 ta, ~3 daqiqada; vidIQ krediti 311 — kunlik byudjet 13 kr (trend skan WebSearch'ga, user_videos faqat C da).
O'LCHOV: 28-noy C — BK-11 va junk_drawer 6 soatlik ko'rishi; ≤20 bo'lsa kanal darajasidagi sabab (burst/dublikat) gipotezasi kuchayadi.

## 2026-11-28 A (09:20 Toshkent)
O'RGANILDI: (1) add_cutaways spec "pool"siz flat rangli kartochka qo'yadi → empty_panel FAIL (30–43%); qora fonli kliplar (3D pul stack, kosmos) ham. (2) "…, right?" qatori prosody FLAT_Q → "obviously." bilan PASS. (3) Hook qatoridagi katta son TTS'da sekin (8 so'z 4.8 s) — speed 1.12→1.22 bilan 3.7 s. (4) Adobe BF/Thanksgiving 2026 haqiqiy raqami 28-noy 04:30Z da hali indekslanmagan.
O'ZGARTIRILDI: BK-16 (masshtab: $275.1B prognoz → 186.7 mil) yangi footage bilan (100% yangi Pixabay), k_scale o'lchagich birligi spec'dan (mil), add_cutaways ogohlantirishi.
O'LCHOV: 30-noy C — BK-16 24 soatlik ko'rishi vs BK-11/junk_drawer (28-noy); ≥100 bo'lsa masshtab yo'nalishi davom, <20 bo'lsa kanal darajasidagi sabab gipotezasi.

## 2026-11-28 B (15:20 Toshkent)
O'RGANILDI: (1) iart-ai short-form-video (MIT): kadr-loop — oxirgi kadr 1-kadrga kompozitsiya/rang bo'yicha mos bo'lsa loop sezilmaydi; 9:16 xavfsiz zona (markaz 900x1400, past 320 px, o'ng 120 px). (2) YouTube Shorts: 2026-10 originallik yangilanishi (qayta yuklash reach'i kesiladi), 2026-07 inauthentic content — 'AI persona sensitive subjects (finance)' toifasi; noyabr uchun rasmiy yangi o'zgarish topilmadi. (3) Adobe BF 2026 haqiqiy raqami hali yo'q (prognoz $12.9B).
O'ZGARTIRILDI: engine/loop_seam_check.py + qc_gate 17_loop_seam (WARN). 10 video o'lchandi: g'oliblar trillion61 0.07 / gift card 0.04 SMOOTH; BK-14 0.35 va BK-16 JUMP.
O'LCHOV: 1-dek C — BK-13 (SMOOTH) vs BK-16 (JUMP) avg view %; farq ≥10 p.p. bo'lsa 17-qadam FAIL'ga ko'tariladi, bo'lmasa WARN qoladi.

## 2026-11-28 C (23:20 Toshkent)
O'RGANILDI: (1) cancel_sub (skit + aniq $21 + "It Begged." burilishi) 24 soatda 414 — sovuq kanalda birinchi chiqish; BK-12 (per second, trend) 23. Demak 27-noy "skit to'xtatildi" xulosasi faqat format bo'yicha bo'lgani noto'liq bo'lishi mumkin — sarlavhadagi hissiyotli burilish ham omil (1 nuqta). (2) BK-11 4.4 soatda 1 ko'rish — Mj7LU_swigY (private) bilan aynan bir xil sarlavha; dublikat bostirish gipotezasi. (3) Adobe BF 2026 haqiqiy raqami 18:20Z da hali yo'q.
O'ZGARTIRILDI: backlog'ga 2 band (dublikat sarlavha → keyingi qayta yuklashlarda sarlavha majburan boshqacha; skit+raqam qayta sinovi). IG Reel'lar YouTube havolasidan (BK-11, SoL#4).
O'LCHOV: 29-noy C — BK-11 24 soatlik (≤20 bo'lsa dublikat gipotezasi kuchayadi), junk_drawer va cancel_sub 48 soatlik; KECHA vs BUGUN: kecha eng yaxshi yangi video 8 (BK-12 5.5 soat), bugun 414 (cancel_sub) — yaxshilandi, sababi aniq emas.

## 2026-11-29 A (09:18 Toshkent)
O'RGANILDI: (1) Adobe haqiqiy Black Friday 2026 >$13B (+11%), prognozdan ($12.9B) yuqori; rasmiy sahifa tarmoqda ochilmadi — Retail Dive (Adobe Analytics) manbasi, "more than" bilan va pastki chegara $13B hisobida. (2) rc_render /tmp/buck3d bo'lmasa Buck'ni ogohlantirishsiz chizmasdi — kontakt-varaqni ko'rish xatoni ushladi.
O'ZGARTIRILDI: BK-17 (masofa masshtabi — BK-16 balandlikdan boshqa o'q); qc_gate 7c_own_title_dup (o'z sarlavhalarimiz takrori FAIL, docs/own_titles.txt); rc_render Buck kutubxonasini avtomatik ochadi.
O'LCHOV: 30-noy C — BK-17 24 soatlik ko'rishi vs BK-16 (balandlik) va BK-12 (per second); ikkalasi ≥100 bo'lsa masshtab yo'nalishi SERIYA (keyingisi Cyber Monday haqiqiy raqami).

## 2026-11-29 B (15:19 Toshkent)
O'RGANILDI: (1) RC-25 doskada 'rejada' turgan, lekin hech kim draft yaratmagan — trigger yo'q video jimgina o'tkazib yuboriladi. (2) draft_create'dagi teglar YouTube'ga tushmaydi (draft_update'dagilar tushadi). (3) Qotgan ochilishni qayta render qilmasdan 1.2 s ffmpeg punch-out + qizil alert bilan tuzatish mumkin: motion 0.06→0.174.
O'ZGARTIRILDI: RC-25 hook qayta kesildi, sarlavha 90 ballik variantga; QC vositalari Rocco rc spec'larini o'qiydi.
O'LCHOV: 30-noy C — RC-25 24 soatlik ko'rishi va swipe vs RC-23/RC-24 (hook re-cut ta'siri).

## 2026-11-30 A (09:19 Toshkent)
O'RGANILDI: navbatdagi Financier videolar (BK-13/14/15) hammasi hook_check FAIL bilan turgan; BK-13 shu holatda yuklangan. Hook recut faqat hook'ni tuzatadi — empty_panel (tekis kartochka) qayta renderni talab qiladi.
O'ZGARTIRILDI: BK-15 hook recut (gamma ko'tarish + punch zoom) → draft media almashtirildi; BK-14 ushlandi.
O'LCHOV: 1-dek C — BK-15 (hookfix) vs BK-13 (FAIL holatda) 24 soatlik ko'rish va swipe.

## 2026-12-01 A (09:22 Toshkent)
O'RGANILDI: BK-13/14 dagi tekis kartochka sababi — yangi konteynerda /tmp fon kliplari yo'q, rc_render jim o'tkazib yuborgan; xato faqat render+TTS'dan keyin qc'da ko'ringan.
O'ZGARTIRILDI: rc_render.py yetishmagan bg/bg2 klipni TTS'dan oldin aniqlaydi va exit 3 beradi (BK-14 spec bilan sinaldi: 7 klip, rc=3).
O'LCHOV: keyingi Buck/Rocco rc_render'larida empty_panel FAIL soni (maqsad 0) va bekor TTS chaqiruvlari yo'qligi.

## 2026-12-01 B (vazifa sessiyasi)
O'RGANILDI: navbatdagi 3 videoning 0-kadri ko'rildi — RC-26 da faqat kichik topline (studio_os §0a taqiq); make_video.py ham yetishmagan klipni jim o'tkazardi.
O'ZGARTIRILDI: RC-26 ga 0–1.7 s katta va'da matni (TTS'siz, drawtext), draft media almashtirildi (rev c3241768); dvigatel v6.19 — make_video yo'q klipda TTS'dan oldin exit 3.
O'LCHOV: RC-26 24 soatlik ko'rish va engaged % (3-dek C) vs RC-24 (bir xil format, 0-kadrsiz) — 95/9 soat; maqsad engaged ≥45%.

## 2026-12-01 C (vazifa sessiyasi)
O'RGANILDI: 15_competitors har Financier videoda protsedura sababli FAIL (tashqi benchmark kam, kredit 32) — o'z g'olibimiz (cancel_sub 421) eng yaqin etalon, lekin hisobga olinmasdi.
O'ZGARTIRILDI: qc_gate 15_competitors — 2 tashqi YOKI 1 tashqi (≤7 kun) + 1 o'z g'olibi (docs/own_winners.md, ≤14 kun, ≥400). IG Reel SK-2 va RC-01 chiqarildi.
O'LCHOV: 3-dek SK-3 qc'da 15_competitors PASS (vcPnUMJNdkw o'rniga yangi tashqi skit namunasi + Ay5tJcVRfuo); FAIL soni 0 maqsad.

## 2026-12-02 A (vazifa sessiyasi)
O'RGANILDI: script_check SK-4 ni SK-3 bilan bir xil skelet deb topdi (sahna turi ketma-ketligi va 2-qator ohang tegi) — skit seriyasi ichida ham skelet o'zgarishi kerak.
O'ZGARTIRILDI: SK-4 da 2-qator tegi 'warmly', 8-sahnaga '+$10' stat (to'lovlar yig'ilishi gagi) → PASS. humanize.py qisqartma tuzatildi.
O'LCHOV: SK-4 chiqsa — 72 soatda SK-2/SK-3 bilan solishtirish (engaged ≥45%).

## 2026-12-02 B (vazifa)
O'RGANILDI: RC-26 96 kHz audio bilan chiqqan (check.py faqat WARN, qc_gate o'tkazgan) — FFmpeg loudnorm 192 kHz ga ko'taradi, -ar bo'lmasa shunday qoladi. vidIQ IG Reel raw GitHub URL ni qabul qilmaydi.
O'ZGARTIRILDI: qc_gate 4_export — 44.1/48 kHz dan boshqasi FAIL (RC-26 → FAIL, SK-4 → o'tadi). IG Reel YouTube havolasidan (RC-26 DgcVok4gcK4).
O'LCHOV: keyingi 5 videoda 4_export sample-rate FAIL soni (maqsad 0); RC-26 Reel ko'rishi C da.

## 2026-12-02 C (vazifa)
O'RGANILDI: vidIQ post_list studiya yuklagan postni ham ko'rsatadi, lekin bir necha soat kechikib (B 10:40Z da yo'q, C 18:30Z da completed 10:26Z). Barcha hozirgi render skriptlari 48 kHz beradi.
O'ZGARTIRILDI: IG Reel YouTube havolasi usuli 2-marta ishladi (BK-14 DgdMskDSXou) — usul tasdiqlandi.
O'LCHOV: 4-dek C — SK-2 72 soat, BK-14/RC-26 48 soat (kredit 21-dek gacha yo'q bo'lsa — Shohjahondan Studio skrinshoti).

## 2026-12-03 A (vazifa)
O'RGANILDI: studiya publish trigger'lari 3 kun ketma-ket 03:00Z da ishlamadi (SK-2, BK-14, SK-3) — bir martalik emas, tizimli.
O'ZGARTIRILDI: setup_env.sh Buck sprite kutubxonasini /tmp/buck3d ga ochadi (yangi konteynerda Buck'siz render xavfi yopildi).
O'LCHOV: SK-3 13:00Z gacha yuklanadimi (B 10:17Z tekshiradi); keyingi render sessiyasida setup_env'dan keyin rc_render 'NOTE: Buck library was missing' chiqarmasligi.

## 2026-12-03 B (vazifa)
O'RGANILDI: SK-4 ikki "protsedura FAIL"i yolg'on yoki hal qilinadigan edi — 7c o'zining oldindan yozilgan draft sarlavhasiga mos tushgan; 15_competitors uchun competitor_watch'da 6 kunlik mos tashqi namuna (lifemem 'app price vs real price') bor edi. Draft postId qisqa yozilgani uchun yo'qoldi.
O'ZGARTIRILDI: qc_gate own_titles() shu spec teg + 'draft' qatorini o'tkazib yuboradi; SK-4 qc PASS; yangi draft to'liq UUID bilan vidiq_drafts.json da.
O'LCHOV: C da SK-4 publish completed + 4-dek 13:00Z scheduledPublishAt; 72 soatda SK-4 vs SK-2/SK-3 (raqam — vidIQ yangilanishi 21-dek yoki Studio skrinshoti).

## 2026-12-04 A (vazifa)
O'RGANILDI: vidIQ publish 'completed' YouTube'dagi holatni kafolatlamaydi — SK-4 unlisted + scheduledPublishAt null bo'lib qolgan (13:00Z da ochilmasdi). Whisper 'pay in four' ni 'payin for' deb eshitadi.
O'ZGARTIRILDI: SK-4 update_video bilan private + 13:00Z; qoida — publish'dan keyin user_videos tekshiruvi (changes, backlog). SK-5 da TTS iborasi 'four easy payments' ga almashtirildi.
O'LCHOV: SK-4 13:00Z da public bo'ladimi (B tekshiradi); SK-5 24 soatda SK-3 (40/16 soat) bilan solishtirish.

## 2026-12-04 C (vazifa)
O'RGANILDI: SK-4 (mehmonxona resort fee skiti) 5.3 soatda 667 — cancel_sub (423/7 kun) dan tez; bir xil formatdagi SK-2 (17) va SK-3 (40) o'lik. Farq formatda emas, sarlavha/1-kadr va'dasida: aniq narx + kutilmagan burilish ("It's December.", "It Begged.") vs kutilgan yakun ("I Did the Math.", "Thanks, Bank.").
O'ZGARTIRILDI: own_winners.md += SK-4 (15_competitors o'z benchmarki 18-dek gacha); setup_env.sh 'rocco' argumenti /tmp/fin_rocco_lib ni quradi (backlog tepasi); keyingi skit sarlavhasi qoidasi: "$X narsa + burilish bo'lagi" (kutilgan xulosa emas).
O'LCHOV: SK-4 72 soatda (7-dek C) ≥1,000 → seriya; SK-5 (5-dek) 24 soatda SK-4 bilan solishtirish — "For Now." burilishli sarlavha.

## 2026-12-05 A (vazifa)
O'RGANILDI: prosody_check FLAT_Q savol qatorlarini (Is that a bag? / And the flight back?) ushlaydi — skitda savolni darak gapga aylantirish ("That's a bag.", "And the flight back is free.") ham hazilni saqlaydi; 12 s fakt sahnasida 2 ta klip temp FAILga olib keladi (18 kesim) — 7 klip bilan 25. Ko'k studiya fonli chamadon klipi empty_panel 23% beradi.
O'ZGARTIRILDI: SK-6 (bagaj skiti, sarlavha SK-4 g'olib qoidasi: aniq narx + burilish) — teal grade, 9 yangi Pixabay klip, savolsiz dialog.
O'LCHOV: SK-6 qc 15_competitors dan boshqa hammasi PASS; publish benchmark/qaror kelgach. 24 soatda SK-4 (667/5.3 soat) bilan solishtirish.

## 2026-12-05 B (vazifa)
O'RGANILDI: ElevenLabs text-to-dialogue butun dialogni qayta generatsiya qiladi — 1 so'zni tuzatish uchun matnni o'zgartirish boshqa jumlalarni buzdi (0.965 → 0.953 + prosody FAIL → 0.953). Kesh tufayli eng yaxshi take'ga matnni qaytarish bepul.
O'ZGARTIRILDI: rc_render.py ochilish punch-out (spec "open_punch") — 2D qo'ng'iroq ochilishi endi 1-soniyada harakatlanadi.
O'LCHOV: RC-28 hook_check motion1 0.058 → 0.12 (PASS). Ko'rish natijasi — publish bo'lgach (benchmark blokeri).

## 2026-12-05 C (vazifa)
O'RGANILDI: NRF 2026 bayram prognozi $1.013 trln (+4.2%), Experian — 43% bayram xaridida BNPL rejalashtiradi; USPS 24-noy: haqiqiy USPS SMS'da havola yo'q. → script_bank SHOSHILINCH 5-dek.
O'ZGARTIRILDI: IG Reel caption'lariga 'The dialogue is a comedy skit; the numbers are real' / 'Dramatized cartoon' ochiq yozildi (fakt tekshiruvchi §4 dramatizatsiya qoidasi IG'ga ham).
O'LCHOV: raqam yo'q (vidIQ 4 kr). 15_competitors blokeri 3-sessiya ketma-ket 2 videoni ushlab turibdi — Shohjahonga bildirishnoma yuborildi.

### 2026-12-06 C (vazifa)
O'RGANILDI: NY Fed — kredit karta balansi ≈ $1.29 trln (rekord), Fed 3Q-2026 karta foizi 22.36%, BEA jamg'arma 4.1%; Treasury OCCIP 2026 bayram firibgarlik advisory. → script_bank SHOSHILINCH 6-dek (SK 'yanvar hisobi' burilishi, Rocco SMS/do'kon/xayriya).
O'ZGARTIRILDI: SK-6 IG caption'da skit dramatizatsiyasi ochiq yozildi (narxlar namunaviy) — 5-dek qoidasining davomi; YouTube havolasi orqali Reel (raw URL rad etiladi) 4-marta barqaror ishladi.
O'LCHOV: raqam yo'q (vidIQ 4 kr). Ertaga (7-dek A): SK-6 vs SK-4 solishtirish uchun raqam manbasi kerak — Shohjahon skrinshoti yoki 21-dek.

### 2026-12-07 B (vazifa)
O'RGANILDI: RC-28 3 kun "Rocco o'z g'olibi yo'q" deb ushlangan — aslida "Hi Mom" lFYpbLSIqa4 (24-noy, 1,213) results_2026-11-29 da bor, lekin own_winners.md ga yozilmagan edi. Yangiliklar (2 WebSearch): dekabr 2026 uchun yangi Shorts e'loni topilmadi (oxirgisi iyul 2026: 2x tezlik, Clear Screen — metricool.com); FTC noyabr 2026 arxivi: Giving Tuesday xayriya, bayram xarid, sayohat yashirin to'lovlari; Treasury OCCIP 2026 advisory (bankka qo'ng'iroq qil) — RC-28 himoya qadami bilan mos.
O'ZGARTIRILDI: own_winners ga Hi Mom; RC-28 qc PASS (fallback WARN) → N0RoELI-r6s 14:00Z. engine/first_clip_luma.py — render oldidan 0-kadr klipi yorqinligi (SK-7 9 daqiqalik qayta render saboq).
O'LCHOV: RC-28 24 soatlik ko'rish — 8-dek C (raqam manbasi: kredit yo'q → Shohjahon Studio). first_clip_luma keyingi Buck renderida (8-dek A) build oldidan ishga tushiriladi — qayta render soni 0 bo'lishi kerak.

### 2026-12-08 A (vazifa)
O'RGANILDI: voice_check 36 s videoda 'I just get... smaller.' pauzasidan keyin 12 s nutqni 'eshitmadi' — audio joyida edi (alohida tinglandi). Soxta FAIL = vaqt yo'qotish va xavfli 'qo'lda o'tkazish' odati.
O'ZGARTIRILDI: voice_check ≤12 s bo'laklar + ko'p sahnali qayta tekshiruv. SK-8 — birinchi marta 'yordamchi' sarflashga emas, SARFLAMASLIKKA undaydi (teskari burilish), ayol mehmon ovozi (Laura).
O'LCHOV: SK-8 24/72 soatlik ko'rish vs SK-7 (raqam: vidIQ 4 kr → Shohjahon Studio yoki 21-dek). voice_check keyingi 3 videoda soxta FAIL soni (maqsad 0).

### 2026-12-08 B (vazifa)
O'RGANILDI: script_check (12) faqat qc_gate ichida ishlaydi — RC-29 1-renderi Penny 2-qatori 'Oh no!' (RC-28 bilan bir xil) sababli FAIL. → O'ZGARTIRILDI: ochilish 'My package! The one from Grandma?'; backlog'ga render oldi pre-check. → O'LCHOV: RC-29 BUx3v91E1z8 24/48 soatlik ko'rish (Rocco yetkazish SMS sxemasi vs RC-28 bank) — C/9-dek (vidIQ 4 kr bo'lsa Studio).

### 2026-12-09 A (vazifa)
O'RGANILDI: voice_check yana qisqa baqiriq ibora ('I said thirty!', 1.6 s) ni o'tkazib yubordi — oraliqni alohida ASR qilganda aniq eshitildi; soxta 'missing' 3-marta (SK-8 pauza, SK-9 baqiriq). Green-screen multfilm kliplari (kuryer, to'lov) Pixabay'da tez-tez chiqadi — kadr ko'rigida tashlandi (empty_panel xavfi).
O'ZGARTIRILDI: SK-9 — eskalatsiya to'lovlar emas, 'mantiq zanjiri' (bo'yin → qo'l → shapka → palto → etik); yangi mehmon ovozi Alice; tag'da Buck o'zi '7%' ichida ekanini tan oladi; oxirgi gap boshlanishga ulanadi ('Now Dad. Under thirty?'). Render oldidan first_clip_luma (0.52) — qayta render 0.
O'LCHOV: SK-9 i-RQR4uJz80 24/72 soatlik ko'rish vs SK-8 (raqam: vidIQ 4 kr → Shohjahon Studio yoki 21-dek). first_clip_luma oldindan ishlatilganda qayta render soni: 0 (maqsadga yetdi).

### 2026-12-09 B (vazifa)
O'RGANILDI: add_reactions --max 2.0 bilan 40 s dialogda rejali 26 kesimdan ffmpeg faqat 19 tasini qattiq kesim deb ko'rdi (cu_p→cu_p bir xil fon) — 11_pacing FAIL. 0-kadr overlay standart joyi (y 150–480) split 'call' kadrda tulki ko'zlarini yopdi.
O'ZGARTIRILDI: RC-30 da --max 1.6 (30 rejali → 20 qattiq, PASS); overlay Penny yarmiga (y 1040–1310). make_video v6.20: noma'lum grade → ogohlantirish.
O'LCHOV: RC-30 Q_Ek9iLvhJ4 (soxta agent, IC3 $1.6B) 24/48 soatlik ko'rish vs RC-29 (yetkazish SMS) — C/10-dek (raqam: 4 kr → Studio yoki 21-dek).

## 2026-12-09 C (vazifa)
O'RGANILDI: IG caption har C da qo'lda yozilardi; desc'dagi 'U.S.' kabi qisqartma oddiy jumla bo'luvchida faktni kesib qo'yadi.
O'ZGARTIRILDI: engine/ig_caption.py (qisqartmani o'tkazib yuboradi); sk8/sk9 desc'da sinaldi.
O'LCHOV: keyingi C da caption ig_caption.py dan olinsa — qo'lda tahrir kerak bo'ldimi (ha/yo'q).
O'RGANILDI (Shohjahon: 'rivojlanmading'): voice_check raqamlarni umuman tekshirmas edi (fakt kanali uchun eng katta xavf), 2 so'zli tushib qolgan iboralar tekshirilmasdi.
O'ZGARTIRILDI: voice_check numbers_missing + ≥2 so'z qayta tinglash; 3 eski videoda soxta ogohlantirish 0, ataylab buzilgan raqam ushlandi.
O'LCHOV: 10–16-dek renderlarida numbers_missing soxta ogohlantirish soni (maqsad 0 → rc 1).

## 2026-12-10 A (vazifa)
O'RGANILDI: first_clip_luma va script_check render oldidan PASS bo'lsa ham, qora fonli 'mahsulot' kliplari (sham qora studiyada) va tungi ko'cha 14_empty_panel ni FAIL qiladi (32%) — kadr ko'rigida faqat odobni emas, qora maydon ulushini ham ko'rish kerak. ElevenLabs v3 '[listing slowly]' tegi sahnani 9 s ga cho'zdi.
O'ZGARTIRILDI: SK-10 — mehmon personaj Buck'ning cheki (yangi ovoz Bill, keksa quruq ovoz); eskalatsiya 'savat to'ldi' emas, 'o'sha narsa, yangi narx' auditi; warm grade; qora kliplar yorug'iga almashtirildi (2-render empty 15%).
O'LCHOV: SK-10 Rm2_in8zodE 24/72 soatlik ko'rish vs SK-9 (raqam: vidIQ 4 kr → 21-dek yoki Shohjahon Studio); 52 s uzunlik SK-9 40 s dan uzun — retention farqi kuzatiladi. voice_check numbers_missing soxta ogohlantirish: 0 (SK-10).

## 2026-12-10 B (vazifa)
O'RGANILDI: rocco_precheck render OLDIDAN line2 ('my') va yakun ('bye') takrorini ushladi — 0 render yo'qotildi (RC-29 da 1 render yo'qolgan edi). add_reactions --max 1.6 birinchi urinishda 11_pacing PASS (25 kesim) — 2.0/2.3 standarti eskirgan edi.
O'ZGARTIRILDI: add_reactions.py standarti 1.6; RC-31 da yangi joylar to'plami (penny_xmas + slick_refunds + rocco_office); yakun 'Bye-bye' o'rniga 'Happy holidays!'.
O'LCHOV: RC-31 0gVIC6Uykj0 24/48 soat ko'rish vs RC-30 (BUYURTMA 11 sinovi; raqam — vidIQ 21-dek yoki Shohjahon Studio). Rocco 42.6 s — Financier BUYURTMA 12 (≤22 s) Rocco'ga ham kerakmi, Studio 'qoldi %' bilan tekshirish.

## 2026-12-10 C (vazifa)
O'RGANILDI: BUYURTMA 12 (≤22 s) faqat matnda edi — qc_gate uni tekshirmasdi; 11-dek A da 35+ s video yana chiqib ketishi mumkin edi. changes.md ga konflikt belgilari (<<<<<<< / >>>>>>>) commit qilingan edi.
O'ZGARTIRILDI: qc_gate 18_fin_length (Financier >25 s FAIL); changes.md tozalandi; IG caption'da kesilgan 'Sources: … 2.8 percentage...' qatori qo'lda tuzatildi (ig_caption.py uzun manba qatorini '...' bilan kesadi — backlog).
O'LCHOV: 11-dek SK-11 qc_gate 18_fin_length PASS (≤22 s) bo'lishi; 72 soatda SK-11 vs SK-10 ko'rish/qoldi % (Studio yoki vidIQ 21-dek).

## 2026-12-11 A (vazifa)
O'RGANILDI: 7 sahna/40 so'z ham ElevenLabs v3 da 23.5 s beradi — gap-ichidagi pauzalar va sahna chetlari. Dvigatelda 2026-11-20 dan beri `tempo`/`max_pause` bor edi (ishlatilmagan).
O'ZGARTIRILDI: SK-11 — birinchi ≤22 s Financier (20.8 s), natija (raqam) 0-kadrda, mehmon = hamyon (Charlie), tempo 1.07 + max_pause 0.3 (Buck va mehmon).
O'LCHOV: SK-11 l7r7PO2ENN0 'qoldi %' (≥65) va 'o'rtacha ko'rilgan %' (≥80) — chat Studio'dan; SK-10 (52 s) bilan solishtirish.

## 2026-12-11 B (vazifa)
O'RGANILDI: YouTube YPP o'zgarishi (tubefilter/emarketer, avg-2026 e'lon, fev-2027 dan): yangi kanallar 8 000 soat yoki 20M Shorts ko'rish/90 kun; Shorts daromadini saqlash uchun 10M malakali ko'rish/90 kun (mavjud a'zolarga ta'sir qilmaydi). Dekabr Shorts algoritm yangiligi topilmadi.
O'ZGARTIRILDI: Rocco ≤30 s sinovi — RC-32 70 so'z, speed 1.1, 31.0 s (RC-31 42.6 s); 0-kadr va'da overlay saqlandi.
O'LCHOV: RC-32 FQAmCAmmnv8 vs RC-31 0gVIC6Uykj0 — 'qoldi %' va 'o'rtacha ko'rilgan %' (chat Studio'dan); yutsa Rocco ham ≤30 s standart.

## 2026-12-11 C (vazifa)
O'RGANILDI: ig_caption.py 140 belgidan uzun manba qatorini so'z o'rtasida '...' bilan kesardi — SK-10 va SK-11 da ikki kun ketma-ket qo'lda tuzatish kerak bo'ldi.
O'ZGARTIRILDI: ig_caption.py endi ':' gacha (manba nomi + sana) kesadi va nuqta qo'yadi; SK-11 Reel caption'i to'liq manba bilan chiqdi.
O'LCHOV: 12-dek C da SK-12/RC-33 caption qo'lda tuzatishsiz chiqishi; SK-11 (20.8 s) vs SK-10 (52.2 s) 'qoldi %' — Studio yoki vidIQ 21-dek.
