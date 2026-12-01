# 0-kadr va'dasini TTS'siz qo'yish (2026-12-01, vazifa sessiyasi; o'z tajribamiz — tashqi manba yo'q)
NIMA: studio_os §0a "0-KADR QOIDASI" — 0.00 s da videoning butun va'dasi katta matnda o'qilsin. Render qilingan
videoda faqat kichik topline bo'lsa, qayta render (TTS, vaqt) shart emas: ffmpeg drawtext bilan 0–1.7 s ga katta blok.
QACHON: yuklashdan oldin `ffmpeg -ss 0 -i v.mp4 -frames:v 1 f0.png` ko'rigida matn kichik / yo'q bo'lsa.
QADAMLAR:
1. Va'da = sarlavha mazmuni, 2 qator, 3–5 so'z: oq qator (vaziyat) + sariq qator (burilish). Masalan RC-26:
   "HE TRIED TO SCAM HER" / "IT BACKFIRED". Javobni (pul summasi, kim yutdi tafsiloti) ochib qo'yma.
2. Joy: personaj yuzini yopmasin; Rocco 2D split'da tepa 150–480 px (tulki quloqlari qisman yopiladi — qabul).
3. Buyruq (Anton OFL, audio copy):
   F=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
   ffmpeg -i in.mp4 -vf "drawbox=x=60:y=150:w=960:h=330:color=black@0.72:t=fill:enable='lt(t,1.7)',
     drawtext=fontfile=$F:text='LINE 1':fontsize=104:fontcolor=white:x=(w-text_w)/2:y=175+8*max(0\,1-t/0.25):enable='lt(t,1.7)',
     drawtext=fontfile=$F:text='LINE 2':fontsize=128:fontcolor=0xFFD23F:x=(w-text_w)/2:y=310:enable='lt(t,1.7)'"
     -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy out.mp4
4. Tekshir: hook_check (yomonlashmasin), check.py --platform shorts, blackdetect 0, 0-kadrni Read bilan ko'r.
5. vidIQ: video_upload (localFile) → draft_update(media, publishAt qayta) → javobda scheduledFor ≠ null → yangi revision board'ga.
CHEKLOV: harakatni oshirmaydi (RC-26 motion1 0.078 → 0.072, WARN qoldi) — qotgan ochilish uchun notes/2026-11-29_hook_punch_recut.md bilan birga.
