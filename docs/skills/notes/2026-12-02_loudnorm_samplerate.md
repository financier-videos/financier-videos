# loudnorm 192 kHz tuzog'i — har audio qayta ishlashda -ar 48000 (2026-12-02)
Manba: FFmpeg hujjati (filters.texi, loudnorm: "audio stream will be upsampled to 192 kHz"), trac #6570 — o'z so'zimiz bilan.
NIMA: `loudnorm` true-peak uchun ichida 192 kHz ga ko'taradi; `-ar` berilmasa chiqish 96/192 kHz bo'lib qoladi.
Dalil: RC-26 (rc26.mp4 va _f0) 96 kHz audio bilan yuklandi; check.py "sample rate 96000" WARN berdi, qc_gate o'tkazib yuborgan.
QADAMLAR:
1. Har `-af ...loudnorm...` buyrug'iga `-ar 48000` (yoki filtr oxiriga `aresample=48000`).
2. Drawtext/hook recut'da `-c:a copy` — manba allaqachon 96 kHz bo'lsa ham shunday qoladi → manbani tekshir: `ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 f.mp4`.
3. qc_gate 4_export endi 44.1/48 kHz dan boshqasini FAIL qiladi (2026-12-02 B).
CHEKLOV: tovush sifatiga sezilarli ta'sir yo'q, lekin platformalar baribir qayta namunalaydi — ortiqcha bosqich va fayl hajmi.
