# مكتبة humiolib للغة APL

مكتبة humiolib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `humiolib`.

## التثبيت

```
عمار مكتبة تحميل humiolib
```

أو من داخل مشروعك:

```apl
استورد humiolib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `humiolib`، فلازم تكون متسطبة:

```
pip install humiolib
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 21، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هوميوليب_كلي_كوماند_ينجيست` | `humiolib.cli.command_ingest` | دالة |
| `هوميوليب_كلي_مين` | `humiolib.cli.main` | دالة |
| `هوميوليب_كويري_جوب_أساس_كويري_جوب` | `humiolib.QueryJob.BaseQueryJob` | دالة |
| `هوميوليب_كويري_جوب_أساس_كويري_جوب_بول` | `humiolib.QueryJob.BaseQueryJob.poll` | دالة |
| `هوميوليب_كويري_جوب_بول_نتيجة` | `humiolib.QueryJob.PollResult` | دالة |
| `هوميوليب_كويري_جوب_ستاتيك_كويري_جوب` | `humiolib.QueryJob.StaticQueryJob` | دالة |
| `هوميوليب_كويري_جوب_ستاتيك_كويري_جوب_بول` | `humiolib.QueryJob.StaticQueryJob.poll` | دالة |
| `هوميوليب_كويري_جوب_ستاتيك_كويري_جوب_بول_ونتيل_دون` | `humiolib.QueryJob.StaticQueryJob.poll_until_done` | دالة |
| `هوميوليب_كويري_جوب_ليف_كويري_جوب` | `humiolib.QueryJob.LiveQueryJob` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_HTTP_استثناء` | `humiolib.HumioExceptions.HumioHTTPException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_استثناء` | `humiolib.HumioExceptions.HumioException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_كونيكتيون_استثناء` | `humiolib.HumioExceptions.HumioConnectionException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_كونيكتيون_دروبيد_استثناء` | `humiolib.HumioExceptions.HumioConnectionDroppedException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_كويري_جوب_منتهي_استثناء` | `humiolib.HumioExceptions.HumioQueryJobExpiredException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_كويري_جوب_يكسهاوستيد_استثناء` | `humiolib.HumioExceptions.HumioQueryJobExhaustedException` | دالة |
| `هوميوليب_هوميو_يكسيبتيونس_هوميو_مهلة_استثناء` | `humiolib.HumioExceptions.HumioTimeoutException` | دالة |
| `هوميوليب_ويب_كالير_ويب_ستريمير` | `humiolib.WebCaller.WebStreamer` | دالة |
| `هوميوليب_ويب_كالير_ويب_كالير` | `humiolib.WebCaller.WebCaller` | دالة |
| `هوميوليب_ويب_كالير_ويب_كالير_استدعاء_جرافقل` | `humiolib.WebCaller.WebCaller.call_graphql` | دالة |
| `هوميوليب_ويب_كالير_ويب_كالير_استدعاء_ريست` | `humiolib.WebCaller.WebCaller.call_rest` | دالة |
| `هوميوليب_ويب_كالير_ويب_كالير_ريسبونس_اس_جسون` | `humiolib.WebCaller.WebCaller.response_as_json` | دالة |
