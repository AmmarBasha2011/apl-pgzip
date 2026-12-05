# مكتبة pgzip للغة APL

مكتبة pgzip للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgzip`.

## التثبيت

```
عمار مكتبة تحميل pgzip
```

أو من داخل مشروعك:

```apl
استورد pgzip
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgzip`، فلازم تكون متسطبة:

```
pip install pgzip
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 15، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجزيب_بجزيب_افتح` | `pgzip.pgzip.open` | دالة |
| `بجزيب_بجزيب_باديد_ملف_ابحث` | `pgzip.pgzip.padded_file_seek` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف` | `pgzip.pgzip.PgzipFile` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_أغلق` | `pgzip.pgzip.PgzipFile.close` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_اكتب` | `pgzip.pgzip.PgzipFile.write` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_امسح_اقرأ_بلوكس` | `pgzip.pgzip.PgzipFile.clear_read_blocks` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_بويلد_فهرس` | `pgzip.pgzip.PgzipFile.build_index` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_جلب_فهرس` | `pgzip.pgzip.PgzipFile.get_index` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_حمّل_فهرس` | `pgzip.pgzip.PgzipFile.load_index` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_شو_فهرس` | `pgzip.pgzip.PgzipFile.show_index` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_ضبط_اقرأ_بلوكس` | `pgzip.pgzip.PgzipFile.set_read_blocks` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_ضبط_اقرأ_بلوكس_حسب_اسم` | `pgzip.pgzip.PgzipFile.set_read_blocks_by_name` | دالة |
| `بجزيب_بجزيب_بجزيب_ملف_فلوش` | `pgzip.pgzip.PgzipFile.flush` | دالة |
| `بجزيب_بجزيب_ديكومبريس` | `pgzip.pgzip.decompress` | دالة |
| `بجزيب_بجزيب_كومبريس` | `pgzip.pgzip.compress` | دالة |
| `بجزيب_بجزيب_FHCRC` | `pgzip.pgzip.FHCRC` | ثابت |
| `بجزيب_بجزيب_FNAME` | `pgzip.pgzip.FNAME` | ثابت |
| `بجزيب_بجزيب_READ` | `pgzip.pgzip.READ` | ثابت |
| `بجزيب_بجزيب_SID` | `pgzip.pgzip.SID` | ثابت |
| `بجزيب_بجزيب_WRITE` | `pgzip.pgzip.WRITE` | ثابت |
| `بجزيب_بجزيب_فكومينت` | `pgzip.pgzip.FCOMMENT` | ثابت |
| `بجزيب_بجزيب_فيكسترا` | `pgzip.pgzip.FEXTRA` | ثابت |
