# Hook punch-out re-cut (qotgan ochilishni TTS'siz tuzatish) — 2026-11-29, o'z tajribamiz
Manba g'oyasi: "add-zooms" (louisedesadeleer, so'z boshiga sinxron punch-zoom; litsenziya ko'rinmadi — kod olinmadi, faqat g'oya) + docs/visual_hook.md.
QACHON: hook_check FAIL "frozen opening" (motion1 < 0.06), audio va qolgan video yaxshi, qayta render qimmat (ElevenLabs).
QADAMLAR:
1. Birinchi 1.2 s ni ajrat, scale=eval=frame bilan 1.22→1.0 zum (0.9 s ichida), markazdan crop 1080x1920.
2. Mavzuga mos 2–3 qisqa urg'u (masalan "virus" uchun qizil ramka 0.12 s, drawbox enable=between(t,..)).
3. Qolgan qismni concat, audio -c:a copy (sinxron buzilmaydi).
4. hook_check (≥0.10 maqsad) + qc_gate to'liq; kontakt-varaqda tepadagi yozuv 0.6 s gacha kesilishi mumkin — qabul.
NATIJA: RC-25 motion 0.06 → 0.174 (PASS), 1 daqiqa, 0 ElevenLabs belgisi.
CHEKLOV: tepadagi sarlavha zum vaqtida kadrdan chiqadi; matnli 1-kadr bo'lsa zumni 1.12 dan boshlang. Ko'rish natijasi (swipe) hali o'lchanmagan — 30-noy C.
Buyruq namunasi: work/rocco/r25 commit xabari va docs/changes.md 2026-11-29 10:35.
