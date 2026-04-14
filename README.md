
# Online Calculator - Team4

<div align="center">
  <img src="calculator_preview.png" alt="Online Calculator Preview" width="600">
</div>

## Tavsif

**Online Calculator - Team4** - bu foydalanuvchilarga matematik ifodalarni anonim sessiya orqali hisoblashi va oxirgi 10 ta amal tarixini ko'rishi mumkin bo'lgan zamonaviy veb-kalkulyator. Loyiha Django freymvorkida yaratilgan bo'lib, foydalanuvchi tajribasini yaxshilash uchun xavfsiz va intuitiv interfeys taqdim etadi.

## Asosiy Funksiyalar

- **Anonim Sessiya Asosida Tarix Saqlash:** Har bir foydalanuvchi uchun alohida sessiya yaratiladi, shuning uchun tarix faqat shu sessiyada saqlanadi.
- **Xavfsiz Matematik Hisoblash:** Regex validation yordamida faqat xavfsiz matematik ifodalarni qabul qiladi.
- **Ko'p Kiritish Usullari:** Ekran tugmalari va klaviatura orqali kiritish imkoniyati.
- **Amallar Tarixi:** Oxirgi 10 ta hisoblash amalini ko'rish va qayta ishlatish.
- **REST API:** POST so'rovi orqali hisoblash funksiyasini taqdim etadi.

## Ishlatilgan Texnologiyalar

- **Backend:** Python, Django, Django REST Framework
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Ma'lumotlar Bazasi:** SQLite (ishlab chiqish uchun)
- **Boshqa:** Git, GitHub

## O'rnatish Qo'llanmasi

Loyihani ishga tushirish uchun quyidagi qadamlar bajariladi:

1. **Repozitoriyani Klonlash:**

   ```bash
   git clone https://github.com/oydinov012/calculator.git
   cd calculator
   ```

2. **Virtual Muhit Yaratish:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac uchun
   # yoki
   venv\Scripts\activate     # Windows uchun
   ```

3. **Bog'liqliklarni O'rnatish:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Ma'lumotlar Bazasini Migratsiya Qilish:**

   ```bash
   python manage.py migrate
   ```

5. **Serverni Ishga Tushirish:**

   ```bash
   python manage.py runserver
   ```

Endi brauzerda `http://127.0.0.1:8000` manziliga o'ting va kalkulyatordan foydalaning.

## Foydalanish

- Kalkulyator interfeysida matematik ifodalarni kiriting.
- "=" tugmasini bosing yoki Enter tugmasini bosing.
- Tarix bo'limida oxirgi amallarni ko'ring.
- API orqali hisoblash uchun quyidagi bo'limni ko'ring.

## API

Loyiha REST API taqdim etadi. Hisoblash uchun POST so'rovi yuboring:

**Endpoint:** `/api/calculate/`

**Metod:** POST

**Body (JSON):**

```json
{
  "expression": "2 + 3 * 4"
}
```

**Javob:**

```json
{
  "result": "14"
}
```

## Hissa Qo'shish

Agar loyihaga hissa qo'shmoqchi bo'lsangiz:

1. Fork qiling.
2. Yangi branch yarating: `git checkout -b feature/your-feature`
3. O'zgarishlarni commit qiling: `git commit -m 'Add some feature'`
4. Push qiling: `git push origin feature/your-feature`
5. Pull Request yarating.

## Litsenziya

Bu loyiha MIT litsenziyasi ostida tarqatiladi. Batafsil ma'lumot uchun `LICENSE` faylini ko'ring.

## Aloqa

Savollaringiz bo'lsa, GitHub Issues orqali murojaat qiling yoki [email](mailto:oydinov01@gmail.com) yuboring.
