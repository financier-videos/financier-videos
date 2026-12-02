# IG Reel'ni YouTube havolasidan chiqarish (vidIQ) — 2026-12-02
NIMA: `vidiq_instagram_publish_reel` videoUrl sifatida raw.githubusercontent.com ni RAD etadi ("use an HTTPS link to a video hosted by vidIQ").
Ishlaydigan yo'l: videoUrl = public YouTube Short havolasi (https://www.youtube.com/watch?v=ID).
QADAMLAR:
1. YouTube'da video public bo'lgandan ≥2 soat keyin (studio_os §8).
2. publish_reel(platformAccountId, videoUrl=YT havola, caption, isAiGenerated=true) → mcpJobId.
3. vidiq_job_poll → "ready" bo'lguncha (≈1 daqiqa), keyin publish_reel(mcpJobId, account) — IN_PROGRESS bo'lsa har ~5 s qayta (RC-26 da ~8 marta).
4. PUBLISHED → permalink playbook/results ga.
Muqobil: avval vidiq_video_upload (repo URL) → mediaUrl. 0 kredit.
Sinov: RC-26 → redfrocco DgcVok4gcK4 (2026-12-02 B).
