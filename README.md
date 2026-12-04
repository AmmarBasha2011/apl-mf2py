# مكتبة mf2py للغة APL

مكتبة mf2py للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mf2py`.

## التثبيت

```
عمار مكتبة تحميل mf2py
```

أو من داخل مشروعك:

```apl
استورد mf2py
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mf2py`، فلازم تكون متسطبة:

```
pip install mf2py
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 31، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مف_2_بي_بارس_بروبيرتي_تاريخ_ووقت` | `mf2py.parse_property.datetime` | دالة |
| `مف_2_بي_بارس_بروبيرتي_نص` | `mf2py.parse_property.text` | دالة |
| `مف_2_بي_بارس_بروبيرتي_ورل` | `mf2py.parse_property.url` | دالة |
| `مف_2_بي_بارس_بروبيرتي_يمبيديد` | `mf2py.parse_property.embedded` | دالة |
| `مف_2_بي_بارسير_بارس` | `mf2py.parser.parse` | دالة |
| `مف_2_بي_بارسير_بارسير` | `mf2py.parser.Parser` | دالة |
| `مف_2_بي_بارسير_بارسير_إلى_جسون` | `mf2py.parser.Parser.to_json` | دالة |
| `مف_2_بي_بارسير_بارسير_إلى_قاموس` | `mf2py.parser.Parser.to_dict` | دالة |
| `مف_2_بي_باكومبات_ابلي_روليس` | `mf2py.backcompat.apply_rules` | دالة |
| `مف_2_بي_باكومبات_روت` | `mf2py.backcompat.root` | دالة |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_نورماليز_تاريخ_ووقت` | `mf2py.datetime_helpers.normalize_datetime` | دالة |
| `مف_2_بي_تيمب_فيكسيس_رم_تيمبلاتيس` | `mf2py.temp_fixes.rm_templates` | دالة |
| `مف_2_بي_دوم_هيلبيرس_بارس_سركسيت` | `mf2py.dom_helpers.parse_srcset` | دالة |
| `مف_2_بي_دوم_هيلبيرس_تري_ورلجوين` | `mf2py.dom_helpers.try_urljoin` | دالة |
| `مف_2_بي_دوم_هيلبيرس_جلب_اتر` | `mf2py.dom_helpers.get_attr` | دالة |
| `مف_2_بي_دوم_هيلبيرس_جلب_تشيلدرين` | `mf2py.dom_helpers.get_children` | دالة |
| `مف_2_بي_دوم_هيلبيرس_جلب_ديسيندينتس` | `mf2py.dom_helpers.get_descendents` | دالة |
| `مف_2_بي_دوم_هيلبيرس_جلب_نص_كونتينت` | `mf2py.dom_helpers.get_textContent` | دالة |
| `مف_2_بي_دوم_هيلبيرس_جلب_يمج` | `mf2py.dom_helpers.get_img` | دالة |
| `مف_2_بي_قيمة_كلاس_باتيرن_تاريخ_ووقت` | `mf2py.value_class_pattern.datetime` | دالة |
| `مف_2_بي_قيمة_كلاس_باتيرن_نص` | `mf2py.value_class_pattern.text` | دالة |
| `مف_2_بي_مف_2_كلاسيس_روت` | `mf2py.mf2_classes.root` | دالة |
| `مف_2_بي_مف_2_كلاسيس_صفّي_كلاسيس` | `mf2py.mf2_classes.filter_classes` | دالة |
| `مف_2_بي_مف_2_كلاسيس_هل_بروبيرتي_كلاس` | `mf2py.mf2_classes.is_property_class` | دالة |
| `مف_2_بي_مف_2_كلاسيس_يملك_يمبيديد_كلاس` | `mf2py.mf2_classes.has_embedded_class` | دالة |
| `مف_2_بي_مف_هيلبيرس_جلب_ورل` | `mf2py.mf_helpers.get_url` | دالة |
| `مف_2_بي_مف_هيلبيرس_ونورديريد_قائمة` | `mf2py.mf_helpers.unordered_list` | دالة |
| `مف_2_بي_ميتافورماتس_بارس` | `mf2py.metaformats.parse` | دالة |
| `مف_2_بي_يمبليد_بروبيرتيس_اسم` | `mf2py.implied_properties.name` | دالة |
| `مف_2_بي_يمبليد_بروبيرتيس_فوتو` | `mf2py.implied_properties.photo` | دالة |
| `مف_2_بي_يمبليد_بروبيرتيس_ورل` | `mf2py.implied_properties.url` | دالة |
| `مف_2_بي_بارس_بروبيرتي_TIME_RE` | `mf2py.parse_property.TIME_RE` | ثابت |
| `مف_2_بي_بارس_بروبيرتي_تاريخ_ووقت_RE` | `mf2py.parse_property.DATETIME_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_AMPM_RE` | `mf2py.datetime_helpers.AMPM_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_DATE_RE` | `mf2py.datetime_helpers.DATE_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_SEC_RE` | `mf2py.datetime_helpers.SEC_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_TIME_RE` | `mf2py.datetime_helpers.TIME_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_تاريخ_ووقت_RE` | `mf2py.datetime_helpers.DATETIME_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_تيميزون_RE` | `mf2py.datetime_helpers.TIMEZONE_RE` | ثابت |
| `مف_2_بي_تاريخ_ووقت_هيلبيرس_راوتيم_RE` | `mf2py.datetime_helpers.RAWTIME_RE` | ثابت |
| `مف_2_بي_قيمة_كلاس_باتيرن_DATE_RE` | `mf2py.value_class_pattern.DATE_RE` | ثابت |
| `مف_2_بي_قيمة_كلاس_باتيرن_TIME_RE` | `mf2py.value_class_pattern.TIME_RE` | ثابت |
| `مف_2_بي_قيمة_كلاس_باتيرن_تاريخ_ووقت_RE` | `mf2py.value_class_pattern.DATETIME_RE` | ثابت |
| `مف_2_بي_قيمة_كلاس_باتيرن_تيميزون_RE` | `mf2py.value_class_pattern.TIMEZONE_RE` | ثابت |
