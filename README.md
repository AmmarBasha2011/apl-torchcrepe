# مكتبة torchcrepe للغة APL

مكتبة torchcrepe للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `torchcrepe`.

## التثبيت

```
عمار مكتبة تحميل torchcrepe
```

أو من داخل مشروعك:

```apl
استورد torchcrepe
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `torchcrepe`، فلازم تكون متسطبة:

```
pip install torchcrepe
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 40، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تورتشكريب_ثريشولد_سيلينك` | `torchcrepe.threshold.Silence` | دالة |
| `تورتشكريب_ثريشولد_عند` | `torchcrepe.threshold.At` | دالة |
| `تورتشكريب_ثريشولد_هيستيريسيس` | `torchcrepe.threshold.Hysteresis` | دالة |
| `تورتشكريب_حمّل_اوديو` | `torchcrepe.load.audio` | دالة |
| `تورتشكريب_حمّل_موديل` | `torchcrepe.load.model` | دالة |
| `تورتشكريب_ديكود_ارجماكس` | `torchcrepe.decode.argmax` | دالة |
| `تورتشكريب_ديكود_فيتيربي` | `torchcrepe.decode.viterbi` | دالة |
| `تورتشكريب_ديكود_ويغتيد_ارجماكس` | `torchcrepe.decode.weighted_argmax` | دالة |
| `تورتشكريب_صفّي_متوسط` | `torchcrepe.filter.mean` | دالة |
| `تورتشكريب_صفّي_نانفيلتير` | `torchcrepe.filter.nanfilter` | دالة |
| `تورتشكريب_صفّي_نانميديان` | `torchcrepe.filter.nanmedian` | دالة |
| `تورتشكريب_صفّي_نانميديان_1_د` | `torchcrepe.filter.nanmedian1d` | دالة |
| `تورتشكريب_صفّي_نانمين` | `torchcrepe.filter.nanmean` | دالة |
| `تورتشكريب_صفّي_وسيط` | `torchcrepe.filter.median` | دالة |
| `تورتشكريب_كور_بريبروسيس` | `torchcrepe.core.preprocess` | دالة |
| `تورتشكريب_كور_بريديكت` | `torchcrepe.core.predict` | دالة |
| `تورتشكريب_كور_بريديكت_فروم_فيليس_إلى_فيليس` | `torchcrepe.core.predict_from_files_to_files` | دالة |
| `تورتشكريب_كور_بريديكت_فروم_ملف` | `torchcrepe.core.predict_from_file` | دالة |
| `تورتشكريب_كور_بريديكت_فروم_ملف_إلى_ملف` | `torchcrepe.core.predict_from_file_to_file` | دالة |
| `تورتشكريب_كور_بوستبروسيس` | `torchcrepe.core.postprocess` | دالة |
| `تورتشكريب_كور_بيريوديسيتي` | `torchcrepe.core.periodicity` | دالة |
| `تورتشكريب_كور_ريسامبل` | `torchcrepe.core.resample` | دالة |
| `تورتشكريب_كور_يمبيد` | `torchcrepe.core.embed` | دالة |
| `تورتشكريب_كور_يمبيد_فروم_فيليس_إلى_فيليس` | `torchcrepe.core.embed_from_files_to_files` | دالة |
| `تورتشكريب_كور_يمبيد_فروم_ملف` | `torchcrepe.core.embed_from_file` | دالة |
| `تورتشكريب_كور_يمبيد_فروم_ملف_إلى_ملف` | `torchcrepe.core.embed_from_file_to_file` | دالة |
| `تورتشكريب_كور_ينفير` | `torchcrepe.core.infer` | دالة |
| `تورتشكريب_كونفيرت_بينس_إلى_سينتس` | `torchcrepe.convert.bins_to_cents` | دالة |
| `تورتشكريب_كونفيرت_بينس_إلى_فريكوينسي` | `torchcrepe.convert.bins_to_frequency` | دالة |
| `تورتشكريب_كونفيرت_ديثير` | `torchcrepe.convert.dither` | دالة |
| `تورتشكريب_كونفيرت_سينتس_إلى_بينس` | `torchcrepe.convert.cents_to_bins` | دالة |
| `تورتشكريب_كونفيرت_سينتس_إلى_فريكوينسي` | `torchcrepe.convert.cents_to_frequency` | دالة |
| `تورتشكريب_كونفيرت_فريكوينسي_إلى_بينس` | `torchcrepe.convert.frequency_to_bins` | دالة |
| `تورتشكريب_كونفيرت_فريكوينسي_إلى_سينتس` | `torchcrepe.convert.frequency_to_cents` | دالة |
| `تورتشكريب_لاودنيس_ا_ويغتيد` | `torchcrepe.loudness.a_weighted` | دالة |
| `تورتشكريب_لاودنيس_بيرسيبتوال_ويغتس` | `torchcrepe.loudness.perceptual_weights` | دالة |
| `تورتشكريب_موديل_كريب` | `torchcrepe.model.Crepe` | دالة |
| `تورتشكريب_موديل_كريب_فوروارد` | `torchcrepe.model.Crepe.forward` | دالة |
| `تورتشكريب_موديل_كريب_لير` | `torchcrepe.model.Crepe.layer` | دالة |
| `تورتشكريب_موديل_كريب_يمبيد` | `torchcrepe.model.Crepe.embed` | دالة |
| `تورتشكريب_CENTS_PER_BIN` | `torchcrepe.CENTS_PER_BIN` | ثابت |
| `تورتشكريب_MAX_FMAX` | `torchcrepe.MAX_FMAX` | ثابت |
| `تورتشكريب_PITCH_BINS` | `torchcrepe.PITCH_BINS` | ثابت |
| `تورتشكريب_عينة_RATE` | `torchcrepe.SAMPLE_RATE` | ثابت |
| `تورتشكريب_كور_CENTS_PER_BIN` | `torchcrepe.core.CENTS_PER_BIN` | ثابت |
| `تورتشكريب_كور_MAX_FMAX` | `torchcrepe.core.MAX_FMAX` | ثابت |
| `تورتشكريب_كور_PITCH_BINS` | `torchcrepe.core.PITCH_BINS` | ثابت |
| `تورتشكريب_كور_عينة_RATE` | `torchcrepe.core.SAMPLE_RATE` | ثابت |
| `تورتشكريب_كور_نافذة_SIZE` | `torchcrepe.core.WINDOW_SIZE` | ثابت |
| `تورتشكريب_كور_ونفويسيد` | `torchcrepe.core.UNVOICED` | ثابت |
| `تورتشكريب_لاودنيس_MIN_DB` | `torchcrepe.loudness.MIN_DB` | ثابت |
| `تورتشكريب_لاودنيس_REF_DB` | `torchcrepe.loudness.REF_DB` | ثابت |
| `تورتشكريب_نافذة_SIZE` | `torchcrepe.WINDOW_SIZE` | ثابت |
| `تورتشكريب_ونفويسيد` | `torchcrepe.UNVOICED` | ثابت |
