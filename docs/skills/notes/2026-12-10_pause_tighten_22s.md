# Pauzalarni qisqartirish — ≤22 s Short uchun (2026-12-10 B, BUYURTMA 12)
Manba (g'oya, kod ko'chirilmadi): auto-editor (PyPI 'auto-editor', public domain; ffmpeg LGPLv3) va lagmoellertim/unsilence (MIT) — ovozdagi jim joylarni kesib "jump cut" qilish.
Bizda o'rnatilmaydi: o'sha ishni ffmpeg o'zi qiladi.

## Qachon
Financier Short ≤22 s / ≤50 so'z (BUYURTMA 12) — ssenariy qisqargandan keyin ham TTS 23–26 s chiqsa. Rocco dialogida ham (40 s → 34 s).

## Qadamlar
1. TTS (ElevenLabs) mp3 ni RENDERDAN OLDIN siq — subtitr/lab-sinxron vaqtlari shu audiodan olinadi; render qilingan mp4 ni kesma (kadr tempi va caption buziladi).
2. `ffmpeg -i vo.mp3 -af "silenceremove=stop_periods=-1:stop_duration=0.35:stop_threshold=-40dB" vo_tight.mp3`
   — 0.35 s dan uzun har bir jimlikni ~0 ga qisqartiradi. Komik "beat" (pauza) kerak bo'lgan joyni ssenariyda '...' bilan belgilab, o'sha bo'lakni alohida qoldir.
3. Keyin `ffmpeg -i vo_tight.mp3 -af atempo=1.06` — ko'pi bilan 1.08 (undan tezi ovozni "sincap" qiladi; prosody_check o'tkazib ko'r).
4. voice_check (numbers_missing bo'sh) va −14 LUFS qayta.

## Cheklov
- Jimlikni 0.15 s dan kam qoldirma — jumlalar bir-biriga yopishadi, ASR moslik tushadi.
- Dialogda gapiruvchi almashinuvidagi 0.2–0.3 s pauza — "reaksiya" uchun kerak; faqat jumla ichidagi uzun pauzalarni kes.
Holat: SINALMAGAN (keyingi Financier ≤22 s videoda sinaladi).
