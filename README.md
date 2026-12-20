# حمّلها

موقع لتحميل المقاطع من تيك توك وانستقرام وإكس وسناب شات، بدون إعلانات، مع تحميلات مجانية يومية وباقات اشتراك تُدفع عن طريق Tap.

## الملفات
- `app.py`: الخادم (التحميل، الحد المجاني، الدفع، الاشتراكات)
- `pages.py`: صفحات الموقع
- `store.py`: حفظ الطلبات والاشتراكات (Supabase، أو SQLite للتجربة)

## متغيرات البيئة في Render
| المتغير | وش هو |
|---|---|
| `TAP_SECRET_KEY` | المفتاح السري من لوحة Tap (يبدأ بـ `sk_live_` أو `sk_test_` للتجربة) |
| `SUPABASE_URL` | رابط مشروع Supabase |
| `SUPABASE_SERVICE_KEY` | مفتاح service_role من Supabase ← Settings ← API |
| `SECRET_KEY` | أي نص عشوائي طويل |
| `BASE_URL` | رابط الموقع، مثل `https://hammilha.onrender.com` |
| `FREE_DAILY` | عدد التحميلات المجانية باليوم (الافتراضي 3) |

الأسعار تتعدّل من `PLANS` في أول `app.py`.

Start command: `gunicorn app:app --timeout 120`
