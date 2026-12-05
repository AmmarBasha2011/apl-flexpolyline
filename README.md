# مكتبة flexpolyline للغة APL

مكتبة flexpolyline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flexpolyline`.

## التثبيت

```
عمار مكتبة تحميل flexpolyline
```

أو من داخل مشروعك:

```apl
استورد flexpolyline
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flexpolyline`، فلازم تكون متسطبة:

```
pip install flexpolyline
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 16، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فليكسبوليلين_تكرار_قاموس_ديكود` | `flexpolyline.iter_dict_decode` | دالة |
| `فليكسبوليلين_ديكود` | `flexpolyline.decode` | دالة |
| `فليكسبوليلين_ديكودينج_إلى_سيجنيد` | `flexpolyline.decoding.to_signed` | دالة |
| `فليكسبوليلين_ديكودينج_بوليلين_هيدير` | `flexpolyline.decoding.PolylineHeader` | دالة |
| `فليكسبوليلين_ديكودينج_تكرار_ديكود` | `flexpolyline.decoding.iter_decode` | دالة |
| `فليكسبوليلين_ديكودينج_جلب_ثيرد_ديمينسيون` | `flexpolyline.decoding.get_third_dimension` | دالة |
| `فليكسبوليلين_ديكودينج_ديكود_حرف` | `flexpolyline.decoding.decode_char` | دالة |
| `فليكسبوليلين_ديكودينج_ديكود_هيدير` | `flexpolyline.decoding.decode_header` | دالة |
| `فليكسبوليلين_ديكودينج_ديكود_ونسيجنيد_قيم` | `flexpolyline.decoding.decode_unsigned_values` | دالة |
| `فليكسبوليلين_قاموس_ديكود` | `flexpolyline.dict_decode` | دالة |
| `فليكسبوليلين_قاموس_ينكود` | `flexpolyline.dict_encode` | دالة |
| `فليكسبوليلين_ينكودينج_بوليلين_هيدير` | `flexpolyline.encoding.PolylineHeader` | دالة |
| `فليكسبوليلين_ينكودينج_ينكود` | `flexpolyline.encoding.encode` | دالة |
| `فليكسبوليلين_ينكودينج_ينكود_سكاليد_قيمة` | `flexpolyline.encoding.encode_scaled_value` | دالة |
| `فليكسبوليلين_ينكودينج_ينكود_هيدير` | `flexpolyline.encoding.encode_header` | دالة |
| `فليكسبوليلين_ينكودينج_ينكود_ونسيجنيد_فارينت` | `flexpolyline.encoding.encode_unsigned_varint` | دالة |
| `فليكسبوليلين_LEVEL` | `flexpolyline.LEVEL` | ثابت |
| `فليكسبوليلين_ابسينت` | `flexpolyline.ABSENT` | ثابت |
| `فليكسبوليلين_التيتود` | `flexpolyline.ALTITUDE` | ثابت |
| `فليكسبوليلين_ديكودينج_فورمات_فيرسيون` | `flexpolyline.decoding.FORMAT_VERSION` | ثابت |
| `فليكسبوليلين_كوستوم1` | `flexpolyline.CUSTOM1` | ثابت |
| `فليكسبوليلين_كوستوم2` | `flexpolyline.CUSTOM2` | ثابت |
| `فليكسبوليلين_يليفاتيون` | `flexpolyline.ELEVATION` | ثابت |
| `فليكسبوليلين_ينكودينج_LEVEL` | `flexpolyline.encoding.LEVEL` | ثابت |
| `فليكسبوليلين_ينكودينج_ابسينت` | `flexpolyline.encoding.ABSENT` | ثابت |
| `فليكسبوليلين_ينكودينج_التيتود` | `flexpolyline.encoding.ALTITUDE` | ثابت |
| `فليكسبوليلين_ينكودينج_فورمات_فيرسيون` | `flexpolyline.encoding.FORMAT_VERSION` | ثابت |
| `فليكسبوليلين_ينكودينج_كوستوم1` | `flexpolyline.encoding.CUSTOM1` | ثابت |
| `فليكسبوليلين_ينكودينج_كوستوم2` | `flexpolyline.encoding.CUSTOM2` | ثابت |
| `فليكسبوليلين_ينكودينج_يليفاتيون` | `flexpolyline.encoding.ELEVATION` | ثابت |
| `فليكسبوليلين_ينكودينج_ينكودينج_TABLE` | `flexpolyline.encoding.ENCODING_TABLE` | ثابت |
