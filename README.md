# مكتبة spdx3_validate للغة APL

مكتبة spdx3_validate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spdx3_validate`.

## التثبيت

```
عمار مكتبة تحميل spdx3_validate
```

أو من داخل مشروعك:

```apl
استورد spdx3_validate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spdx3_validate`، فلازم تكون متسطبة:

```
pip install spdx3-validate
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 22، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبدكس_3_فاليدات_سبدكس_فيرسيونس_جد_فيرسيون` | `spdx3_validate.spdx_versions.find_version` | دالة |
| `سبدكس_3_فاليدات_سبدكس_فيرسيونس_جلب_3_0_0_يمبورتس` | `spdx3_validate.spdx_versions.get_3_0_0_imports` | دالة |
| `سبدكس_3_فاليدات_سبدكس_فيرسيونس_جلب_3_0_1_يمبورتس` | `spdx3_validate.spdx_versions.get_3_0_1_imports` | دالة |
| `سبدكس_3_فاليدات_سبدكس_فيرسيونس_سبدكس_فيرسيون` | `spdx3_validate.spdx_versions.SpdxVersion` | دالة |
| `سبدكس_3_فاليدات_كور_اقرأ_لوكاتيون` | `spdx3_validate.core.read_location` | دالة |
| `سبدكس_3_فاليدات_كور_تشيك_جراف` | `spdx3_validate.core.check_graph` | دالة |
| `سبدكس_3_فاليدات_كور_حمّل_فاليداتيون_بيانات` | `spdx3_validate.core.load_validation_data` | دالة |
| `سبدكس_3_فاليدات_كور_دوكومينت` | `spdx3_validate.core.Document` | دالة |
| `سبدكس_3_فاليدات_كور_دوكومينت_حمّل` | `spdx3_validate.core.Document.load` | دالة |
| `سبدكس_3_فاليدات_كور_دوكومينت_فروم_نص` | `spdx3_validate.core.Document.from_text` | دالة |
| `سبدكس_3_فاليدات_كور_ديريفيس_فروم` | `spdx3_validate.core.derives_from` | دالة |
| `سبدكس_3_فاليدات_كور_سبدكس_فاليدات_خطأ` | `spdx3_validate.core.SpdxValidateError` | دالة |
| `سبدكس_3_فاليدات_كور_ستشيما_فاليداتور` | `spdx3_validate.core.schema_validator` | دالة |
| `سبدكس_3_فاليدات_كور_فاليدات` | `spdx3_validate.core.validate` | دالة |
| `سبدكس_3_فاليدات_كور_فاليداتيون_خطأ` | `spdx3_validate.core.ValidationError` | دالة |
| `سبدكس_3_فاليدات_كور_فاليداتيون_نتيجة` | `spdx3_validate.core.ValidationResult` | دالة |
| `سبدكس_3_فاليدات_كور_ونكنون_فيرسيون_خطأ` | `spdx3_validate.core.UnknownVersionError` | دالة |
| `سبدكس_3_فاليدات_مين_برينت_ستشيما_خطأ` | `spdx3_validate.main.print_schema_error` | دالة |
| `سبدكس_3_فاليدات_مين_تكرار_فاليداتيون_يرورس` | `spdx3_validate.main.iter_validation_errors` | دالة |
| `سبدكس_3_فاليدات_مين_حمّل_كلي_دوكومينت` | `spdx3_validate.main.load_cli_document` | دالة |
| `سبدكس_3_فاليدات_مين_سبدكس_3_فاليدات` | `spdx3_validate.main.spdx3validate` | دالة |
| `سبدكس_3_فاليدات_مين_مين` | `spdx3_validate.main.main` | دالة |
| `سبدكس_3_فاليدات_فيرسيون_فيرسيون` | `spdx3_validate.version.VERSION` | ثابت |
| `سبدكس_3_فاليدات_مين_فيرسيون` | `spdx3_validate.main.VERSION` | ثابت |
