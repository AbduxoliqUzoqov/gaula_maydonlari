# Galua maydonlari

## Chekli maydon nima?
Maydon — qo‘shish, ayirish, ko‘paytirish va nolga teng bo‘lmagan elementga bo‘lish bajariladigan algebraik tizim. Bu amallarning natijasi yana shu to‘plamga tegishli bo‘ladi. Masalan, ratsional sonlar maydon hosil qiladi, lekin unda elementlar soni cheksizdir.

Galua maydoni — elementlar soni chekli bo‘lgan maydon. U GF(q) yoki Fq bilan belgilanadi. Bu yerda q maydondagi elementlar sonidir. Chekli maydon mavjud bo‘lishi uchun q = pⁿ bo‘lishi kerak: p — tub son, n — musbat butun son. Har bir shunday q uchun maydon tuzilishi izomorfizmgacha yagona.

## p, n va q nimani bildiradi?
p — maydon xarakteristikasi: 1 elementini p marta qo‘shganda 0 hosil bo‘ladi. n — GF(p) ustidagi kengaytma darajasi. q = pⁿ esa elementlar sonidir.

Masalan, p = 2 va n = 3 bo‘lsa, q = 2³ = 8. Natijada GF(8) hosil bo‘ladi. Uning elementlarini darajasi 3 dan kichik va koeffitsiyentlari 0 yoki 1 bo‘lgan ko‘phadlar orqali yozamiz.

## GF(8) elementlari
0, 1, x, x + 1, x², x² + 1, x² + x, x² + x + 1.

Har bir element a₂x² + a₁x + a₀ ko‘rinishida bo‘lib, har bir aᵢ uchun ikki tanlov bor: 0 yoki 1. Shuning uchun 2 · 2 · 2 = 8 ta element mavjud.

## Muhim farq: GF(8) va modulo 8
GF(8) da elementlar ko‘phadlar bilan ifodalanadi; ular ustida amallar GF(2) koeffitsiyentlari va tanlangan modul polinomi bo‘yicha bajariladi. Bu butun sonlarni 8 ga bo‘lib qoldiq olish bilan bir xil emas. Masalan, butun sonlar modulo 8 da 2 · 4 = 0, shuning uchun bu tuzilmada nol bo‘lmagan barcha elementlarning teskarisi mavjud emas.

## Asosiy xossalar
- Qo‘shish va ko‘paytirish natijasi yana maydon elementi bo‘ladi.
- Qo‘shishda neytral element 0, ko‘paytirishda neytral element 1.
- Har bir elementning qo‘shishga nisbatan qarama-qarshisi mavjud.
- Har bir nol bo‘lmagan elementning ko‘paytirishga nisbatan teskarisi mavjud.
- Qo‘shish va ko‘paytirish o‘rin almashtirish hamda guruhlash qonunlariga, ko‘paytirish esa qo‘shishga nisbatan taqsimot qonuniga bo‘ysunadi.


## Maydonning to‘rtta asosiy amali
Qo‘shish va ko‘paytirish ixtiyoriy ikki element uchun aniqlangan. Ayirish a − b = a + (−b) orqali, bo‘lish esa a ÷ b = a · b⁻¹ orqali tushuniladi. Faqat nolga bo‘lish mumkin emas. Arifmetikani oddiy sonlar qoidalari bilan boshlash mumkin, ammo har bir natija tanlangan maydon qoidalari bo‘yicha qayta yoziladi.

## Xarakteristika qanday ishlaydi?
Xarakteristikasi p bo‘lgan maydonda 1 ni p marta qo‘shsak 0 chiqadi. Masalan, xarakteristika 3 da 1 + 1 + 1 = 0. Har qanday a uchun ham a + a + a = 0 bo‘ladi. GF(2ⁿ) da a + a = 0, shuning uchun a − b = a + b.

## Elementlarni qanday sanash mumkin?
GF(pⁿ) da har bir element a₀ + a₁x + ⋯ + aₙ₋₁xⁿ⁻¹ shaklida yoziladi. Har bir koeffitsiyent p ta qiymat oladi va n ta mustaqil koeffitsiyent mavjud: jami p · p · ⋯ · p = pⁿ variant. Masalan, GF(3²) elementlari 0, 1, 2, x, x + 1, x + 2, 2x, 2x + 1 va 2x + 2.

## Nol ko‘paytma xossasi
Maydonda ab = 0 bo‘lsa, a = 0 yoki b = 0. Haqiqatan, agar a ≠ 0 bo‘lsa, ikki tomonni a⁻¹ ga ko‘paytirib b = 0 ni olamiz. Bu xossa ba’zi modulo halqalardan farqlaydi. Masalan, modulo 8 da 2 va 4 nol emas, lekin 2 · 4 ≡ 0.

## Bir xil hajm, turli ko‘rinish
Bir xil pⁿ elementli chekli maydonlar tuzilish jihatidan izomorf, ya’ni mos elementlar orasida amallarni saqlovchi birma-bir moslik mavjud. Ammo turli keltirilmaydigan modul polinomlari tanlansa, bir xil yozilgan ko‘phadlar aynan bir-biriga mos kelishi shart emas. Shu sabab misollarni solishtirganda p, n va m(x) ni birga tekshiring.

## Nega keltirilmaydigan modul kerak?
Agar m(x) = u(x)v(x) bo‘lib, u va v darajalari m darajasidan kichik bo‘lsa, modul bo‘yicha u · v ≡ 0 bo‘ladi. Bunda u va v noldan farqli qoldiq bo‘lishi mumkin; nol ko‘paytma xossasi buziladi. Keltirilmaydigan modul bunday holatning oldini oladi.
## Misol: maydon hajmi
Berilgan: p = 3, n = 2. Maydonda nechta element bor?

Yechish: q = pⁿ = 3² = 9. Demak, GF(9) da 9 ta element mavjud. Ularning har biri ax + b ko‘rinishida; a va b koeffitsiyentlari 0, 1 yoki 2 bo‘lishi mumkin.

## O‘qishda tavsiya etiladigan ketma-ketlik
Avval p modulida butun sonlar ustidagi amallarni, keyin ko‘phadlarning yozilishi va modul polinomini o‘rganing. Shundan keyin qo‘shish va ko‘paytirishga o‘ting. Teskari element hamda bo‘lish kengaytirilgan Evklidga, darajalar esa ko‘paytirishga tayanadi.

Maydon parametrlarini har bir misol boshida yozish foydali: GF(pⁿ), p, n, m(x). Shu ma’lumotlar bo‘lmasa, ko‘paytirishning aniq polinom ko‘rinishidagi javobi bir qiymatli belgilanmasligi mumkin.

# Tub son va xarakteristika

## Nazariya
Tub son — 1 dan katta, faqat 1 ga va o‘ziga bo‘linadigan butun son. 2, 3, 5 va 7 tub; 4 va 6 tub emas. GF(pⁿ) yozuvida p tub bo‘lishi zarur.

GF(p) da butun koeffitsiyentlar p ga bo‘lgandagi qoldiq bilan almashtiriladi. Masalan, GF(3) da 4 ≡ 1, 5 ≡ 2 va −1 ≡ 2. Xarakteristika 2 bo‘lsa, 1 + 1 = 0 va har bir element o‘zining qo‘shishga nisbatan qarama-qarshisidir.


## Qoldiqni to‘g‘ri olish
Koeffitsiyentni p ga karrali son qo‘shish yoki ayirish orqali 0, 1, …, p − 1 oralig‘iga keltiramiz. Masalan, mod 5 da −8 ≡ 2, chunki −8 + 2 · 5 = 2; mod 3 da 8 ≡ 2.

## Xarakteristika — elementlar soni emas
GF(3²) da xarakteristika 3, elementlar soni esa 9. 3 · 1 = 0 bo‘lsa ham, maydonda faqat uchta element yo‘q. GF(2³) da ham xarakteristika 2, elementlar soni 8.

## Qo‘shimcha misol
GF(5) da 4 + 3 = 7 ≡ 2; 2 − 4 = −2 ≡ 3; 3 · 4 = 12 ≡ 2. 2 ning teskarisi 3, chunki 2 · 3 = 6 ≡ 1 (mod 5).
## Misol
GF(3) da 2 + 2 va 1 − 2 ni hisoblang.

Yechish: 2 + 2 = 4 ≡ 1 (mod 3). Shuningdek, 1 − 2 = −1 ≡ 2 (mod 3).

## GF(3) ning kichik jadvallari
Qo‘shishda 2 + 2 = 1, 2 + 1 = 0, 1 + 1 = 2. Ko‘paytirishda 2 · 2 = 1, 2 · 1 = 2. Shunday qilib 2 o‘zining ko‘paytirish teskarisidir. Nol hech qachon teskari elementga ega emas.

## Tub bo‘lmagan asos nega muammo?
Masalan, modulo 6 da 2 · 3 = 0, lekin 2 va 3 nol emas. Demak, bu tuzilma maydon emas. GF(6) degan olti elementli maydon ham mavjud emas: 6 biror tub sonning butun musbat darajasi ko‘rinishida yozilmaydi.

# Polinomlar va elementlar

## Nazariya
Ko‘phad — koeffitsiyent va o‘zgaruvchi darajalaridan tuzilgan ifoda. Masalan, x² + 2x + 1 ning darajasi 2, eng yuqori had koeffitsiyenti 1. Eng yuqori koeffitsiyenti 1 bo‘lgan ko‘phad monik deyiladi.

GF(pⁿ) elementlari darajasi n dan kichik ko‘phadlar bilan ifodalanadi. Koeffitsiyentlar GF(p) dan olinadi. Elementni yozish uchun barcha darajalarni ko‘rsatish shart emas: koeffitsiyenti 0 bo‘lgan had yozilmaydi.


## Koeffitsiyent va daraja
3x² hadida 3 — koeffitsiyent, 2 — x ning darajasi. Doimiy hadning darajasi 0: 2 = 2x⁰. Nol polinom uchun odatda daraja alohida ta’riflanadi; uni odatiy darajali ko‘phad kabi qarash shart emas.

## Bir xil hadlarni yig‘ish
Faqat x ning darajasi bir xil hadlar birlashtiriladi. GF(3) da 2x² + 2x² = 4x² = x², lekin x² va x bir xil had emas. Koeffitsiyentlari nol bo‘lgan hadlar yozilmaydi.

## Yozuvlarni solishtirish
GF(2³) da (a₀, a₁, a₂) vektor ko‘rinishi past darajadan boshlansa, x² + x vektori (0, 1, 1) bo‘ladi. 110 bit yozuvida esa eng yuqori darajadan boshlanadi. Tartibni aytib qo‘yish muhim: aks holda ikkala yo‘nalish chalkashadi.
## Misol
GF(2³) da x² + 1 elementining koeffitsiyentlari (1, 0, 1): bunda tartib x⁰, x¹, x² bo‘yicha. Bitlar yuqori darajadan pastga yozilsa 101 hosil bo‘ladi. Bu ikkita yozuv bitta elementni ko‘rsatadi.

## Kiritishdagi amaliy maslahat
Dasturda ko‘paytirish belgisini koeffitsiyent va x orasiga qo‘yish mumkin: 2*x^2 + x + 1. Daraja ^ orqali yoziladi. Qavsli murakkab ifodalarni element maydoniga kiritish o‘rniga ko‘phadni avval ochib yozing.

## Element va modul darajasi
GF(2⁴) da x³ + x + 1 element bo‘lishi mumkin, chunki uning darajasi 4 dan kichik. x⁴ esa modulga keltiriladi. Masalan, m(x) = x⁴ + x + 1 bo‘lsa x⁴ ≡ x + 1.

# Modul polinomi

## Nazariya
GF(pⁿ) ni ko‘phadlar orqali qurish uchun GF(p) ustida darajasi n bo‘lgan monik, keltirilmaydigan m(x) tanlanadi. Hisoblangan ko‘phadning m(x) ga bo‘lgandagi qoldig‘i maydon elementi sifatida olinadi. Natijaning darajasi n dan kichik bo‘ladi.

Keltirilmaydigan polinomni GF(p) ustida darajasi musbat va o‘zidan kichik ikkita ko‘phad ko‘paytmasi sifatida yozib bo‘lmaydi. Modulni o‘zgartirish elementlarning yozuvini va aniq ko‘rinishdagi natijalarni o‘zgartirishi mumkin.


## Qoldiq nima uchun yagona?
Polinomlarni bo‘lish qoidasiga ko‘ra h(x) = m(x)q(x) + r(x), bunda r = 0 yoki r ning darajasi m darajasidan kichik. Ko‘effitsiyentlar GF(p) da bo‘lsa va m nol bo‘lmasa, q va r yagona. Dastur maydon natijasi sifatida aynan shu r(x) ni oladi.

## Modul va xarakteristikani ajrating
p koeffitsiyentlar ustidagi hisobni boshqaradi; m(x) esa x ning yuqori darajalarini kamaytiradi. Masalan GF(2³) da avval 1 + 1 = 0 qo‘llanadi, keyin x³ modul munosabati bilan almashtiriladi. Ular ikki alohida qadam.

## Qoldiq bilan tekshirish
m(x) = x³ + x + 1 bo‘lsa, x⁴ = x · m(x) + x² + x (GF(2) da). Shunday qilib x⁴ ning qoldig‘i x² + x ekanini bo‘lish orqali ham ko‘rish mumkin.
## Misol: darajani kamaytirish
GF(2³) da m(x) = x³ + x + 1 bo‘lsin. Modul bo‘yicha m(x) ≡ 0, demak x³ + x + 1 ≡ 0. GF(2) da ayirish qo‘shish bilan bir xil bo‘lgani uchun x³ ≡ x + 1.

Shu munosabatdan x⁴ ≡ x · (x + 1) = x² + x kelib chiqadi. Shunday qilib yuqori darajalar darajasi 3 dan kichik ko‘phadga keltiriladi.

## Bo‘lishni yana bir misolda tekshirish
GF(2) da (x³ + x² + 1) ni m(x) = x³ + x + 1 ga bo‘lganda bo‘linma 1, qoldiq x² + x. Sababi (x³ + x + 1) + (x² + x) = x³ + x² + 1. Qoldiq darajasi 2, modul darajasi 3; demak jarayon tugagan.

## Birinchi darajali maydon
n = 1 bo‘lsa, qoldiqning darajasi 1 dan kichik, ya’ni u doimiy sondir. Masalan GF(5) elementlari 0, 1, 2, 3, 4 ko‘rinishida bo‘ladi.

# Keltirilmaydigan polinom

## Nazariya
Keltirilmaydigan polinom maydon qurishda butun sonlardagi tub songa o‘xshash vazifani bajaradi. Agar modul keltiriladigan bo‘lsa, hosil bo‘lgan tuzilmada noldan farqli elementlarning ayrimlari teskari elementga ega bo‘lmasligi mumkin.

Darajasi 2 yoki 3 bo‘lgan polinom GF(p) da ildizga ega bo‘lmasa, u GF(p) ustida keltirilmaydi. Daraja 4 yoki undan yuqori bo‘lganda faqat ildizlarning yo‘qligi yetarli emas: masalan, ikkita ikkinchi darajali ko‘phad ko‘paytmasi bo‘lishi mumkin.


## Qanday tekshiriladi?
Avval polinomning darajasi va yetakchi koeffitsiyentiga qarang. Ikkinchi yoki uchinchi darajada GF(p) ning barcha p ta qiymatini qo‘yib, ildiz bor-yo‘qligini tekshirish yetarli. Ildiz topilsa, unga mos chiziqli ko‘paytuvchi mavjud va polinom keltiriladi.

Yuqori darajada barcha mos kichik darajali ko‘paytuvchilarni tekshirish yoki umumiy keltirilmaslik mezonlaridan foydalanish mumkin. Dastur avtomatik qidiruvda mezon bilan tekshiradi.

## Keltiriladigan polinomga misol
GF(2) da x² + 1 = (x + 1)(x + 1), chunki 2x = 0. Shu sabab x² + 1 modul sifatida GF(4) ni hosil qilmaydi. Taqqoslash uchun x² + x + 1 ning 0 va 1 da qiymati 1; u ikkinchi darajali bo‘lgani uchun keltirilmaydi.
## Misol
m(x) = x³ + x + 1 ni GF(2) da tekshiring.

m(0) = 1; m(1) = 1 + 1 + 1 = 1 (mod 2). Ikkala mumkin bo‘lgan qiymatda ham natija 0 emas. m uchinchi darajali bo‘lgani uchun u GF(2) ustida keltirilmaydi.

## Ildiz va ko‘paytuvchi bog‘lanishi
Agar f(c) = 0 bo‘lsa, f(x) polinom x − c ga qoldiqsiz bo‘linadi. Shu sabab birgina ildiz topish ham polinomning keltirilishini ko‘rsatadi. Aksincha, to‘rtinchi darajada ikkita ildizsiz kvadrat ko‘paytmasi bo‘lishi mumkin; shuning uchun ildiz topilmagani yetarli emas.

## Modulli arifmetikaga e’tibor
Ko‘paytuvchilarni tekshirganda koeffitsiyentlar GF(p) da olinadi. Masalan, x² + 1 polinomi GF(2) da (x + 1)², lekin GF(3) da uning 0, 1, 2 nuqtalardagi qiymatlari mos ravishda 1, 2, 2; shuning uchun u yerda keltirilmaydi.

# Qo‘shish

## Nazariya
Bir xil darajali hadlar koeffitsiyentlari qo‘shiladi va natija p modulida olinadi. Qo‘shishda modul polinomiga bo‘lish talab qilinmaydi, chunki ikki element yig‘indisining darajasi ham n dan kichik.

GF(2) da 1 + 1 = 0. Shuning uchun ikkita bir xil had bir-birini yo‘qotadi. Agar bir xil had uch marta uchrasa, ikkita had qisqarib, bittasi qoladi.


## Umumiy qoida
A = a₀ + a₁x + ⋯ va B = b₀ + b₁x + ⋯ bo‘lsa, A + B = (a₀ + b₀) + (a₁ + b₁)x + ⋯. Har bir qavs mustaqil ravishda mod p da hisoblanadi. Yo‘q hadning koeffitsiyenti 0 hisoblanadi.

## GF(3) da misol
(2x + 2) + (2x + 1) = (2 + 2)x + (2 + 1) = 4x + 3 ≡ x. Bu yerda 4 ≡ 1, 3 ≡ 0 (mod 3). GF(2) dagi juft hadlarni bevosita qisqartirish qoidasini boshqa xarakteristikaga ko‘chirmang.

## O‘zingizni tekshiring
A + 0 = A va A + B = B + A bo‘lishi kerak. GF(2ⁿ) da qo‘shimcha ravishda A + A = 0. Masalan, (x + 1) + (x + 1) = 0.
## Misol
GF(2³) da (x² + x + 1) + (x + 1) ni hisoblang.

(x² + x + 1) + (x + 1)
= x² + x + 1 + x + 1
= x² + (x + x) + (1 + 1)
= x² + 0 + 0
= x².

## Koeffitsiyentlar jadvali bilan misol
GF(3) da (2x² + x + 2) + (2x² + 2x + 2) ni darajalar bo‘yicha hisoblaymiz: x² oldida 2 + 2 ≡ 1; x oldida 1 + 2 ≡ 0; doimiy hadlarda 2 + 2 ≡ 1. Javob x² + 1.

## Nega polinom moduliga bo‘lish yo‘q?
Har ikki kirish elementi darajasi n dan kichik. Qo‘shish yangi, kattaroq darajali had yaratmaydi; faqat mavjud koeffitsiyentlar yig‘iladi. Shuning uchun natija ham darajasi n dan kichik vakil bo‘ladi.

# Ayirish

## Nazariya
Bir xil darajali hadlar koeffitsiyentlari ayiriladi, so‘ng p modulidagi qoldiq olinadi. GF(2) da −1 ≡ 1 bo‘lgani uchun ayirish va qo‘shish bir xil natija beradi. p > 2 bo‘lsa, ular odatda farq qiladi.


## Ish tartibi
1. Ikkinchi qavs oldidagi minusni uning barcha hadlariga qo‘llang.
2. Bir xil darajali koeffitsiyentlarni ayiring.
3. Har bir manfiy yoki katta koeffitsiyentni mod p da 0 dan p − 1 gacha keltiring.

Masalan, mod 5 da −1 ≡ 4 va −3 ≡ 2. Shuning uchun (x + 1) − (3x + 4) = −2x − 3 ≡ 3x + 2.

## Tekshirish
A − B = C chiqsa, C + B ni hisoblang. Maydon qoidalari bo‘yicha u A ga teng bo‘lishi kerak. Bu usul qo‘lda ishora xatosini topishga yordam beradi.
## Misol
GF(3²) da (2x + 1) − (x + 2) ni hisoblang.

(2x + 1) − (x + 2)
= (2 − 1)x + (1 − 2)
= x − 1
= x + 2  (mod 3).

## Qarama-qarshi elementni topish
GF(5) da 1 ning qarama-qarshisi 4, 2 ning qarama-qarshisi 3. Polinomda har bir koeffitsiyent alohida almashtiriladi: −(2x + 4) = 3x + 1 (mod 5), chunki −2 ≡ 3 va −4 ≡ 1.

## Boshidan oxirigacha yana bir misol
GF(3) da (x² + 2x + 1) − (2x² + x + 2):
= (1 − 2)x² + (2 − 1)x + (1 − 2)
= −x² + x − 1
≡ 2x² + x + 2.

Tekshirish: (2x² + x + 2) + (2x² + x + 2) = 4x² + 2x + 4 ≡ x² + 2x + 1.

## Ishoralar haqida
GF(2) da minusni plyusga aylantirish mumkin. GF(3) yoki GF(5) da esa bu qoidani umumiy holda ishlatish xato; har bir manfiy koeffitsiyentni to‘g‘ri qoldiqqa keltirish kerak.

# Ko‘paytirish

## Nazariya
Avval birinchi ko‘phadning har bir hadini ikkinchi ko‘phadning har bir hadiga ko‘paytiramiz. Bir xil darajali hadlarni p modulida birlashtiramiz. Agar hosil bo‘lgan ko‘phad darajasi n dan kichik bo‘lmasa, uni m(x) ga bo‘lib qoldiq olamiz.


## Batafsil algoritm
1. Ikkala qavsdagi har bir had juftligini ko‘paytiring: axⁱ · bxʲ = abxⁱ⁺ʲ.
2. Koeffitsiyentlarni mod p da oling va bir xil darajali hadlarni birlashtiring.
3. Hosil bo‘lgan daraja modul darajasidan kichik bo‘lsa, natija tayyor.
4. Aks holda m(x) ga bo‘ling yoki m(x) ≡ 0 dan kelib chiqqan munosabatlarni qo‘llang.

## Modulga bo‘lishning ma’nosi
GF(2) da h(x) = x³ + 1 va m(x) = x³ + x + 1 uchun h(x) = m(x) · 1 + x. Chunki m(x) + x = x³ + x + 1 + x = x³ + 1. Demak, qoldiq x va maydondagi ko‘paytma x ga teng.

## Keng tarqalgan xato
Oddiy ko‘phad ko‘paytmasidan keyin to‘xtab qolmang: masalan, GF(2³) da x³ tayyor element yozuvi emas. Uni x + 1 ga kamaytirish kerak. Boshqa xato — barcha bir xil hadlarni koeffitsiyentga qaramasdan o‘chirish; qisqartirish har doim mod p qoidasidan kelib chiqadi.
## Misol
GF(2³), m(x) = x³ + x + 1. (x² + x + 1)(x + 1) ni hisoblang.

(x² + x + 1)(x + 1)
= x²(x + 1) + x(x + 1) + 1(x + 1)
= x³ + x² + x² + x + x + 1
= x³ + 1.

Moduldan x³ ≡ x + 1. Shuning uchun x³ + 1 ≡ (x + 1) + 1 = x. Javob: x.

## GF(3) da misol
GF(3²), m(x) = x² + 1 bo‘lsin. (x + 1)² = x² + 2x + 1. Moduldan x² ≡ −1 ≡ 2. Demak x² + 2x + 1 ≡ 2 + 2x + 1 = 2x. Bu misolda 2x had yo‘qolmaydi: xarakteristika 3.

## Tekshirish uchun
Natija darajasi n dan kichikligini tekshiring. So‘ng ko‘paytuvchilar tartibini almashtirib hisoblang: ab = ba. Agar natijalar farq qilsa, yoyish yoki modulga keltirishda xato bo‘lishi mumkin.

# Teskari element

## Nazariya
Nol bo‘lmagan a element uchun a · a⁻¹ = 1 bo‘lsa, a⁻¹ uning teskari elementidir. Nolning teskarisi mavjud emas. Kengaytirilgan Evklid algoritmi bilan a(x) va modul m(x) uchun s(x)a(x) + t(x)m(x) = 1 munosabat topiladi. Modul bo‘yicha t(x)m(x) ≡ 0, demak s(x) a ning teskarisidir.


## Evklid algoritmining mohiyati
Avval m(x) ni a(x) ga, keyin oldingi bo‘luvchini qoldiqqa ketma-ket bo‘lamiz. Oxirgi nol bo‘lmagan qoldiq eng katta umumiy bo‘luvchidir. Modul keltirilmaydigan va a nol bo‘lmaganligi sababli bu qoldiq noldan farqli doimiy ko‘phad bo‘ladi; zarur bo‘lsa uni GF(p) da 1 ga keltiramiz.

## Orqaga qo‘yish
1. Birinchi marta 1 yoki nol bo‘lmagan doimiy qoldiq chiqqan tenglamani ajrating.
2. Bu ifodadagi oldingi qoldiqni unga teng bo‘lgan ifoda bilan almashtiring.
3. Modul va a dan boshqa qoldiqlar qolmaguncha davom eting.
4. Agar chap tomondagi doimiy son 1 bo‘lmasa, uning GF(p) dagi teskarisiga ko‘paytiring.
5. a oldidagi koeffitsiyentning modul bo‘yicha qoldig‘i a⁻¹ bo‘ladi.

## Tekshirish sharti
Topilgan natijani a ga ko‘paytirib, m(x) ga bo‘lgandagi qoldiqni oling. Qoldiq 1 chiqishi kerak. Shunchaki oddiy ko‘phad ko‘paytmasi 1 bo‘lishi shart emas: tenglik modul bo‘yicha qaraladi.
## Misol
GF(2³), m(x) = x³ + x + 1. x ning teskarisini toping.

x³ + x + 1 = x · (x² + 1) + 1.
1 = (x³ + x + 1) − x · (x² + 1).

GF(2) da minus plyusga teng. Modul polinomi bo‘yicha 1 ≡ x · (x² + 1). Demak, x⁻¹ = x² + 1.

Tekshirish: x(x² + 1) = x³ + x ≡ (x + 1) + x = 1.

## Boshqa xarakteristikadagi doimiy qoldiq
GF(3) da 2 ning teskarisini izlaylik. 2 · 2 = 4 ≡ 1; shuning uchun 2⁻¹ = 2. Evklid jarayonida oxirgi noldan farqli qoldiq 2 bo‘lsa, uning o‘ziga teskari 2 ga ko‘paytirib chap tomonni 1 qilamiz. Xarakteristika 2 dan boshqa maydonlarda bu normalizatsiyani unutmaslik kerak.

## Teskarining yagonaligi
Agar a · b = 1 va a · c = 1 bo‘lsa, b = b · 1 = b · (a · c) = (b · a) · c = c. Demak, nol bo‘lmagan elementning teskarisi bitta.

# Bo‘lish

## Nazariya
Maydonda a ni b ga bo‘lish, b ning teskari elementiga ko‘paytirish demakdir: a ÷ b = a · b⁻¹. Bunda b nol bo‘lishi mumkin emas. Avval teskari elementni topib, keyin ko‘paytmani modul bo‘yicha kamaytiramiz.


## Amal ketma-ketligi
1. Maxraj b nol emasligini tekshiring.
2. b⁻¹ ni kengaytirilgan Evklid algoritmi bilan toping.
3. Surat a ni b⁻¹ ga ko‘paytiring.
4. Ko‘paytmani m(x) bo‘yicha kamaytiring.
5. Natijani b ga qayta ko‘paytiring: a hosil bo‘lishi kerak.

## Nima uchun maxraj nol bo‘la olmaydi?
Agar 0 ning teskarisi c bo‘lganida, 0 · c = 1 bo‘lishi kerak edi. Ammo 0 · c har doim 0. Demak, nolga bo‘lish aniqlanmagan; nolni nol bo‘lmagan elementga bo‘lish esa 0 beradi.
## Misol
GF(2³), m(x) = x³ + x + 1. (x² + x + 1) ÷ (x + 1) ni hisoblang.

x³ + x + 1 = (x + 1)(x² + x) + 1, shuning uchun (x + 1)⁻¹ = x² + x.

(x² + x + 1) ÷ (x + 1)
= (x² + x + 1)(x² + x)
= x⁴ + x³ + x³ + x² + x² + x
= x⁴ + x.

x⁴ ≡ x² + x, demak x⁴ + x ≡ x². Javob: x².

## Bo‘lishdagi qavslar
(a₁ + a₂) ÷ b = (a₁ + a₂) · b⁻¹. Suratdagi barcha hadlar teskari elementga ko‘paytiriladi. a ÷ (b₁ + b₂) ni esa avval maxraj yig‘indisini hisoblamasdan a ÷ b₁ + a ÷ b₂ deb yozib bo‘lmaydi.

## Oddiyroq misol
GF(2³), m(x) = x³ + x + 1 da 1 ÷ x ni toping. x⁻¹ = x² + 1 bo‘lgani uchun 1 ÷ x = x² + 1. Tekshiruv: x(x² + 1) ≡ 1.

## Oldingi misolni tekshirish
Agar (x² + x + 1) ÷ (x + 1) = x² bo‘lsa, javobni maxrajga ko‘paytiramiz: x²(x + 1) = x³ + x² ≡ x + 1 + x². Bu dastlabki suratga teng.

## Polinom bo‘lishidan farqi
Oddiy polinom bo‘lishidagi bo‘linma va qoldiq — alohida tushuncha. Maydon ichidagi a ÷ b natijasi teskari element orqali topiladi va boshqa qoldiq vakili bo‘lishi mumkin.

# Darajaga oshirish

## Nazariya
Musbat daraja elementning takroriy ko‘paytmasini bildiradi. Hisobni qisqartirish uchun daraja 2 ning darajalari yig‘indisiga ajratiladi. Masalan, 5 = 4 + 1, 37 = 32 + 4 + 1. Avval a², a⁴, a⁸ va keyingi kerakli darajalar kvadratlash orqali topiladi, keyin tanlanganlari ko‘paytiriladi. Har ko‘paytirishdan so‘ng modul bo‘yicha qoldiq olinadi.

Nol bo‘lmagan a uchun a⁻ᵏ = (a⁻¹)ᵏ. Dastur nolinchi darajada 1 natijani qabul qiladi.


## Darajalarni ajratish
Masalan, 13 = 8 + 4 + 1. Avval a² = a · a, a⁴ = a² · a², a⁸ = a⁴ · a⁴ hisoblanadi. Keyin a¹³ = a⁸ · a⁴ · a topiladi. Har bir ko‘paytma maydon moduliga keltiriladi.

## Maxsus holatlar
a¹ = a. Nol bo‘lmagan a uchun a⁰ = 1 va a⁻¹ mavjud. a = 0 bo‘lsa, musbat daraja 0; manfiy daraja aniqlanmaydi. Ushbu dastur hisoblash qoidasi sifatida 0⁰ uchun ham 1 qaytaradi.

## Foydali tekshiruv
q elementli chekli maydonda a ≠ 0 bo‘lsa, a^(q−1) = 1. Masalan, GF(8) da har bir nol bo‘lmagan a uchun a⁷ = 1. Bundan a⁸ = a ham keladi. Bu tengliklar natijani tekshirishga yordam beradi.
## Misol
GF(2³), m(x) = x³ + x + 1, a = x² + x + 1. a⁵ ni hisoblang.

5 = 4 + 1, demak a⁵ = a⁴ · a.
a² = (x² + x + 1)² = x⁴ + x² + 1 ≡ x + 1.
a⁴ = (x + 1)² = x² + 1.
a⁵ = (x² + 1)(x² + x + 1) ≡ x² + x.

## 5 va 37 ni ajratish
5 = 4 + 1 bo‘lgani uchun a⁵ = a⁴a. 37 = 32 + 4 + 1 bo‘lgani uchun a³⁷ = a³²a⁴a. a³² ni olish uchun a², a⁴, a⁸, a¹⁶ va a³² ketma-ket kvadratlanadi. Har bir bosqichda maydon modulidan qoldiq olinadi.

## Manfiy darajaga misol
GF(2³), m(x) = x³ + x + 1 da x⁻¹ = x² + 1. Demak x⁻² = (x⁻¹)² = (x² + 1)² = x⁴ + 1 ≡ x² + x + 1. Tekshirish uchun x² ga ko‘paytirilganda qoldiq 1 chiqadi.

# Amallar jadvallari

## Nazariya
Jadvalning yuqori satri va chap ustunida maydon elementlari yoziladi. Satr va ustun kesishgan katak shu ikki element ustida tanlangan amal natijasini bildiradi. q ta elementli maydon uchun asosiy jadval q × q ta natijadan iborat.

Qo‘shish jadvalida 0, ko‘paytirish jadvalida 1 neytral elementdir. Ko‘paytirish jadvalida 0 dan boshqa har bir elementning satrida 1 uchraydi; shu ustundagi element uning teskarisi bo‘ladi.


## Jadvalni o‘qish
Avval chapdan birinchi elementni, yuqoridan ikkinchi elementni tanlang. Ular kesishgan katakdagi qiymat javob. Satr va ustunlarni almashtirsangiz, qo‘shish va ko‘paytirishda javob o‘zgarmaydi, chunki bu amallar kommutativ.

## Qo‘shish jadvalida nimalarga qarash kerak?
0 satri elementlarning o‘zini qaytaradi. Har bir satrda 0 uchragan joy shu satr elementining qo‘shishga nisbatan qarama-qarshisini ko‘rsatadi. GF(2ⁿ) da qarama-qarshi element o‘ziga teng, shuning uchun diagonalda 0 turadi.

## Ko‘paytirish jadvalida nimalarga qarash kerak?
0 satri faqat nollardan iborat; 1 satri elementlarni o‘zgartirmaydi. Nol bo‘lmagan satrda 1 turgan ustun o‘sha elementning teskarisini beradi. Har bir nol bo‘lmagan satrda barcha elementlar aynan bir martadan uchraydi.

## O‘lcham va cheklov
GF(16) jadvali 16 × 16 = 256 natijadan, GF(32) jadvali 32 × 32 = 1024 natijadan iborat. Hajm q² bilan o‘sadi. Dastur hozir q ≤ 64 uchun jadval yaratadi; katta jadvalni gorizontal va vertikal surib ko‘rish mumkin.
## Misol
GF(2³), m(x) = x³ + x + 1. Ko‘paytirish jadvalida x satri va x² + 1 ustuni kesishgan katakni toping.

x · (x² + 1) = x³ + x ≡ (x + 1) + x = 1. Demak, katak qiymati 1 va x² + 1 element x ning teskarisidir.

## Jadval orqali teskari element
Masalan, GF(8) ko‘paytirish jadvalining x satrida 1 qaysi ustunda turganini topamiz. U x² + 1 ustunida bo‘ladi. Demak, jadvalga ko‘ra x⁻¹ = x² + 1. Faqat 0 satrida 1 topilmaydi.

## Nega har bir satr takrorlanmaydi?
Agar a ≠ 0 va a · b = a · c bo‘lsa, ikki tomonni a⁻¹ ga ko‘paytirib b = c ni olamiz. Demak, b va c har xil bo‘lsa, natijalari ham har xil. Bu ko‘paytirish jadvalini tekshirish uchun qulay mezon.

# Qo‘llanishlar

## Nazariya
Chekli maydonlar kriptografiya, xatolarni aniqlash va tuzatish, aloqa tizimlari hamda kompyuter algebra tizimlarida ishlatiladi. Amaliy tizimlarda maydon o‘lchami bilan birga elementlarni qanday ifodalash va qaysi modul tanlangani ham muhimdir.

AES da baytlar bilan ishlash uchun GF(2⁸) arifmetikasidan foydalaniladi. Uning standart modul polinomi x⁸ + x⁴ + x³ + x + 1. Reed–Solomon kodlari esa ma’lumot uzatish yoki saqlash paytida yuzaga kelgan xatolarni tuzatishda chekli maydonlardan foydalanadi.


## Kriptografiya
AES baytlarni GF(2⁸) elementlari sifatida qaraydigan amallardan foydalanadi. Ammo arifmetikani ko‘rsatadigan o‘quv kalkulyatori to‘liq shifrlash tizimi emas: standart algoritmda yana kalit jadvali, almashtirish va boshqa bosqichlar ham bor.

## Xatolarni tuzatish
Reed–Solomon kodlarida ma’lumot maydon elementlari orqali ifodalanadi va qo‘shimcha tekshiruv ma’lumotlari hisoblanadi. Qabul qilishda bu ma’lumotlar ayrim xatolarni aniqlash va tuzatishga yordam beradi. Aniq tuzatish imkoniyati tanlangan kod parametrlariga bog‘liq.

## Boshqa sohalar
Chekli maydonlar kodlash nazariyasi, ayrim raqamli aloqa usullari va algebraik hisoblashlarda uchraydi. Turli vazifalarda element yozuvi va modul boshqacha bo‘lishi mumkin; shu sabab standart parametrlarini tekshirish zarur.
## Misol
GF(2⁸) ning elementlar soni 2⁸ = 256. Har bir element 8 ta ikkilik koeffitsiyent bilan, ya’ni bitta bayt orqali ifodalanishi mumkin.

## Misolni standart bilan solishtirish
Ikkita dastur bir xil q = 256 maydon o‘lchamidan foydalansa ham, polinomlari yoki bitlarni elementlarga moslash qoidalari boshqacha bo‘lishi mumkin. Bayt ko‘rinishidagi aniq natijalarni solishtirishda aynan shu parametrlarni tekshiring.

## Chegarani anglash
Ushbu dastur maydon arifmetikasini tushuntirish uchun mo‘ljallangan. AES yoki xatoni tuzatish algoritmlarini to‘liq va ishonchli amalga oshirish uchun tegishli standartlar va maxsus tekshirilgan dasturiy kutubxonalar kerak.
