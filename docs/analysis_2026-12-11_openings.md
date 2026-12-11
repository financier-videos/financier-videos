# Financier — "hamma video bir xil ochiladi" (chat Trade, 2026-12-11 23:50 Toshkent; Studio + kadrlar)

Shohjahon: "YouTube'ni o'xshata olmayapsan". Tekshirildi: Studio (kanal va video), oxirgi 8 videoning birinchi 2 soniyasi (docs/looks_samples/opening_template_2026-12-11.jpg).

## Raqamlar
- SK-11 (birinchi ≤22 s video, 20.8 s): 6 soatda 13 ko'rish; lentada qoldi 33% / ketdi 67%; engaged 4. SK-10: 14.
- Kanal, 28 kun: auditoriya 4.4 ming, obunachi +4, yangi tomoshabin 99.7%, qaytgan 0%. Davlatlar: AQSH 19.4%, Britaniya 14.1% (auditoriya to'g'ri — muammo geografiyada emas).
- Eng yaxshi 5 video: 1.3K, 1.2K, 1.1K, 1.1K, 1.1K — hammasi bir xil shiftda to'xtagan (lenta birinchi sinovi), birortasi o'tmagan.

## Topilma
8 ta video (8 dan 1,108 gacha ko'rish) BIR XIL ochiladi: tepada qora sarlavha bloki, orqada stok lavha, pastda bir joyda, bir xil jilmaygan Buck.
Ko'rish soni bilan birinchi kadr orasida farq ko'rinmaydi — ya'ni natija tasodif (sinov guruhiga kim tushgani), hech biri lentani to'xtatmaydi.
Buyurtma 10 (vizual hook) "tekshiruv o'tdi" darajasida bajarilgan: hook_check faqat yorug'lik va harakatni o'lchaydi, shablonni ko'rmaydi — bu chatning xatosi.
Uzunlikni qisqartirish (Buyurtma 12) o'zi yetmaydi: SK-11 qisqa, lekin 1-kadri "$192,000 EVERY SECOND" matni + pul bog'lami — 27-noyabrda to'xtatilgan "sekundiga raqam" ochilishi.

## BUYURTMA 13 — SHABLON OCHILISH TAQIQ (dvigatel ishi; shu bajarilmaguncha Financier'da yangi video chiqmaydi)
1. Doimiy sarlavha bloki olib tashlanadi. Birinchi 2 s da ekranda sarlavha YO'Q — faqat voqea. (Sarlavha YouTube'ning o'z sarlavhasida bor.)
2. Buck birinchi kadrda bir joyda/bir yuz bilan turmaydi. Har video boshqa: yaqin plan (yuz butun ekran), orqadan, kadrga yugurib kirish, yiqilish, buyum ichidan chiqish, yoki umuman yo'q (2-soniyada kiradi).
3. 1-kadr = SAHNA, stok fon emas: personaj + buyum + harakat bitta kadrda (mehmonxona skitida: Buck hovuz oldida, qo'lida ulkan chek; chek pastga o'ralib tushyapti).
4. Ketma-ket 5 videoda ochilish turi takrorlanmaydi (docs/visual_hook.md A–H).
5. YANGI GATE: `engine/opening_check.py` (qc_gate 19-qadam `19_opening_sameness`) — yangi videoning 0.05 va 0.8 s kadrlari shu kanalning oxirgi 5 videosi bilan solishtiriladi; o'xshashlik ≥ 0.60 = FAIL.
   O'lchov (bugun): Financier o'zaro 0.45–0.69, Rocco o'zaro 0.54–0.70, Financier↔Rocco 0.31–0.34. Demak Rocco ochilishlari ham shablon — unga ham tegishli.
6. Chiqarishdan oldin: 1-kadr + 0.8 s kadr varag'i (`--sheet`) docs/looks_samples/ ga; chat ko'radi.
7. O'lchov: har video "qoldi %" (Studio). Maqsad ≥ 65%. 5 ta yangi ochilishli videodan keyin chat xulosa qiladi: o'tmasa — Financier'da kundalik chiqarish to'xtatiladi.
