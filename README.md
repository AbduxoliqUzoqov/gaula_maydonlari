# Galua Lab

**Galua maydonlarida hisoblash va yechimlarni bosqichma-bosqich o‘rganish uchun desktop ilova.**

Galua Lab berilgan GF(pⁿ) chekli maydonining elementlari ustida amallar bajaradi. Dastur natijani polinom ko‘rinishida chiqaradi, hisoblash bosqichlarini ko‘rsatadi va mavzuni o‘rganish uchun jadvallar hamda o‘zbek tilidagi qo‘llanmani taqdim etadi.

![Galua Lab dasturining bosh sahifasi](docs/preview.png)

## Imkoniyatlar

- **Maydonni sozlash:** tub son `p`, kengaytma darajasi `n` va keltirilmaydigan `m(x)` polinomini kiritish; mos polinomni avtomatik qidirish.
- **Kalkulyator:** qo‘shish, ayirish, ko‘paytirish, bo‘lish, butun darajaga oshirish va teskari elementni topish.
- **Bosqichma-bosqich yechim:** ko‘phadlarni yoyish, modul bo‘yicha qoldiq olish va kengaytirilgan Evklid algoritmini ko‘rish.
- **Amallar jadvallari:** qo‘shish va ko‘paytirish jadvallari; tanlangan katakning satri, ustuni va natijasini ko‘rsatish.
- **O‘quv qo‘llanma:** Galua maydonlari nazariyasi va qo‘lda ishlangan misollar.
- **Oflayn ishlash:** o‘rnatilgan dastur va qo‘llanma uchun internet aloqasi talab qilinmaydi.

## Windows’da o‘rnatish

1. [GaluaLab-Setup.exe](setup/GaluaLab-Setup.exe) faylini oching va GitHub sahifasidagi **Download raw file** tugmasi orqali yuklab oling.
2. Yuklab olingan faylni ishga tushirib, o‘rnatuvchi ko‘rsatmalariga amal qiling.
3. O‘rnatilgach, **Boshlash / Start** menyusidan **Galua Lab** dasturini oching.

O‘rnatuvchi 64-bit Windows 10 yoki Windows 11 uchun mo‘ljallangan. Kerakli Python muhiti o‘rnatuvchiga kiritilgan, shuning uchun **Python’ni alohida o‘rnatish shart emas**. Standart o‘rnatish manzili `C:\Program Files\Galua Lab`; o‘rnatish administrator ruxsatini so‘raydi.

> O‘rnatuvchi hozircha raqamli imzolanmagan. Windows uni ishga tushirishda noma’lum nashriyotchi haqida ogohlantirishi mumkin.

## Tezkor misol

Chap panelda quyidagi maydonni tanlang:

```text
p = 2
n = 3
m(x) = x^3 + x + 1
```

Kalkulyatorda **Ko‘paytirish** amalini tanlab, quyidagi elementlarni kiriting:

```text
A = x^2 + x + 1
B = x + 1
```

Natija: **`x`**. Chunki yoyilgandan keyin `x^3 + 1` hosil bo‘ladi, moduldan esa `x^3 = x + 1`; GF(2) da `1 + 1 = 0`.

Shu maydonda `x` ning teskari elementi **`x^2 + 1`** bo‘ladi.

## Manba kodidan ishga tushirish

Python 3.10 yoki yangiroq versiyasi va Tkinter kerak. Loyihani yuklab olib, uning papkasida quyidagi buyruqni bajaring:

```powershell
git clone https://github.com/AbduxoliqUzoqov/gaula_maydonlari.git
cd gaula_maydonlari
py app.py
```

Agar `py` buyrug‘i mavjud bo‘lmasa, `python app.py` dan foydalaning. Ilovaning o‘zi Python standart kutubxonasidan foydalanadi; ishga tushirish uchun qo‘shimcha Python paketlari talab qilinmaydi.

## Maydon parametrlari va cheklovlar

- `p` tub son; `n` esa 1 dan 32 gacha bo‘lgan musbat butun son bo‘lishi kerak.
- `m(x)` monik, `n`-darajali va GF(p) ustida keltirilmaydigan polinom bo‘lishi kerak.
- Elementlar `x^2 + x + 1` kabi polinom shaklida kiritiladi; koeffitsiyentlar `p` modulida olinadi.
- Avtomatik polinom qidiruvi uchun `n ≤ 12` va `pⁿ ≤ 200 000`.
- Qo‘shish va ko‘paytirish jadvallari uchun maydon hajmi `q ≤ 64`. Polinom qidiruvi jadvalida ko‘pi bilan 500 ta nomzod tekshiriladi.
- Nolga bo‘lish va nolning teskari elementini topish mumkin emas.

## Loyiha tuzilishi

```text
galua_maydonlari/
├── app.py                 # Interfeys va yechimlarni ko‘rsatish
├── galua.py               # Chekli maydon va polinom arifmetikasi
├── table_view.py          # Interaktiv jadval komponenti
├── oquv_qollanma.md       # O‘quv qo‘llanma matni
├── app.ico                # Ilova belgisi
├── build_windows.ps1      # Windows o‘rnatuvchisini yig‘ish
├── installer/             # O‘rnatuvchi sozlamalari
├── setup/                 # Tayyor Windows o‘rnatuvchisi
└── docs/                  # Loyiha hujjatlari va bosh sahifa rasmi
```

## Hujjatlar

- [Galua maydonlari bo‘yicha referat](docs/Galua_maydonlari_referat.docx)
- [Amaliy qism va dastur kodlari](docs/Galua_Lab_Amaliy_dastur_kodlari.docx)

## O‘rnatuvchini qayta yig‘ish

Yig‘uvchi kompyuterda 64-bit Python, `pip` va Inno Setup kompilyatori bo‘lishi kerak. PowerShell’da loyiha papkasidan:

```powershell
./build_windows.ps1 -PythonExe python
```

Skript PyInstaller’ni mahalliy `.builddeps` papkasiga o‘rnatadi, dastur fayllarini yig‘adi va `setup/GaluaLab-Setup.exe` o‘rnatuvchisini yaratadi. Inno Setup boshqa joyda o‘rnatilgan bo‘lsa, `-InnoCompiler` orqali `ISCC.exe` manzilini ko‘rsatish mumkin.

Qo‘llanma manbasi [`oquv_qollanma.md`](oquv_qollanma.md) faylida. Uni o‘zgartirgandan so‘ng yangi o‘rnatuvchi yig‘ish kerak. O‘rnatilgan dasturda qo‘llanma faqat o‘qish uchun ko‘rsatiladi.

## Litsenziya

Loyiha manba kodi [MIT litsenziyasi](LICENSE) ostida tarqatiladi. Koddan foydalanish, uni o‘zgartirish va tarqatish mumkin; litsenziya matni hamda mualliflik huquqi haqidagi yozuv saqlanishi kerak. Dastur hech qanday kafolatsiz taqdim etiladi.

O‘rnatuvchiga kiritilgan uchinchi tomon komponentlari o‘z litsenziyalariga ega.

---

Galua Lab — chekli maydonlar arifmetikasini o‘rganish uchun yaratilgan o‘quv loyihasi.
