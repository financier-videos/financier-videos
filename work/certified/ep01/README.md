# EP-01 Emu War — production notes (2026-12-11)
- Kadrlar: Higgsfield Nano Banana Pro, 9:16 1K (768x1376), 2 kredit/rasm, 20 rasm. Promptlar: docs/certified_idiots_s1.md 6-bo'lim (+ "3D animated feature film style..." STYLE).
- Ovoz: Higgsfield Audio TTS (Seed Audio 1.0, ~5.8 kredit), tavsif: "Male American narrator in his 30s, energetic, witty and sarcastic...". 52.4 s → 7.85–9.45 s pauza kesildi, "nine." dan keyin 0.9 s pauza qo'shildi.
- Render: python3 -I engine/certified/render_ep.py spec.json (PIL + ffmpeg; subtitr vaqtlari silencedetect + DP + anchors; whisper modeli tarmoqda yopiq).
- Fayllarni olish yo'li: Chrome (Browser 3, CertifiedIdiots profili) → sahifada JS bilan zip → Downloads → device_stage_files.
- Higgsfield cheklovi: bir vaqtda 4 ta generatsiya; prompt maydoni Lexical — __lexicalEditor.setEditorState bilan yoziladi, TTS da keyin bitta tugma bosish kerak.
