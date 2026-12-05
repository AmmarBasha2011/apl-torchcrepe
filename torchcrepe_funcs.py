"""مولّد تلقائياً — مكتبة torchcrepe لـ APL.

مكتبة torchcrepe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية torchcrepe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORCHCREPE_FUNCS = {
    "تورتشكريب_ثريشولد_سيلينك": "torchcrepe.threshold.Silence",
    "تورتشكريب_ثريشولد_عند": "torchcrepe.threshold.At",
    "تورتشكريب_ثريشولد_هيستيريسيس": "torchcrepe.threshold.Hysteresis",
    "تورتشكريب_حمّل_اوديو": "torchcrepe.load.audio",
    "تورتشكريب_حمّل_موديل": "torchcrepe.load.model",
    "تورتشكريب_ديكود_ارجماكس": "torchcrepe.decode.argmax",
    "تورتشكريب_ديكود_فيتيربي": "torchcrepe.decode.viterbi",
    "تورتشكريب_ديكود_ويغتيد_ارجماكس": "torchcrepe.decode.weighted_argmax",
    "تورتشكريب_صفّي_متوسط": "torchcrepe.filter.mean",
    "تورتشكريب_صفّي_نانفيلتير": "torchcrepe.filter.nanfilter",
    "تورتشكريب_صفّي_نانميديان": "torchcrepe.filter.nanmedian",
    "تورتشكريب_صفّي_نانميديان_1_د": "torchcrepe.filter.nanmedian1d",
    "تورتشكريب_صفّي_نانمين": "torchcrepe.filter.nanmean",
    "تورتشكريب_صفّي_وسيط": "torchcrepe.filter.median",
    "تورتشكريب_كور_بريبروسيس": "torchcrepe.core.preprocess",
    "تورتشكريب_كور_بريديكت": "torchcrepe.core.predict",
    "تورتشكريب_كور_بريديكت_فروم_فيليس_إلى_فيليس": "torchcrepe.core.predict_from_files_to_files",
    "تورتشكريب_كور_بريديكت_فروم_ملف": "torchcrepe.core.predict_from_file",
    "تورتشكريب_كور_بريديكت_فروم_ملف_إلى_ملف": "torchcrepe.core.predict_from_file_to_file",
    "تورتشكريب_كور_بوستبروسيس": "torchcrepe.core.postprocess",
    "تورتشكريب_كور_بيريوديسيتي": "torchcrepe.core.periodicity",
    "تورتشكريب_كور_ريسامبل": "torchcrepe.core.resample",
    "تورتشكريب_كور_يمبيد": "torchcrepe.core.embed",
    "تورتشكريب_كور_يمبيد_فروم_فيليس_إلى_فيليس": "torchcrepe.core.embed_from_files_to_files",
    "تورتشكريب_كور_يمبيد_فروم_ملف": "torchcrepe.core.embed_from_file",
    "تورتشكريب_كور_يمبيد_فروم_ملف_إلى_ملف": "torchcrepe.core.embed_from_file_to_file",
    "تورتشكريب_كور_ينفير": "torchcrepe.core.infer",
    "تورتشكريب_كونفيرت_بينس_إلى_سينتس": "torchcrepe.convert.bins_to_cents",
    "تورتشكريب_كونفيرت_بينس_إلى_فريكوينسي": "torchcrepe.convert.bins_to_frequency",
    "تورتشكريب_كونفيرت_ديثير": "torchcrepe.convert.dither",
    "تورتشكريب_كونفيرت_سينتس_إلى_بينس": "torchcrepe.convert.cents_to_bins",
    "تورتشكريب_كونفيرت_سينتس_إلى_فريكوينسي": "torchcrepe.convert.cents_to_frequency",
    "تورتشكريب_كونفيرت_فريكوينسي_إلى_بينس": "torchcrepe.convert.frequency_to_bins",
    "تورتشكريب_كونفيرت_فريكوينسي_إلى_سينتس": "torchcrepe.convert.frequency_to_cents",
    "تورتشكريب_لاودنيس_ا_ويغتيد": "torchcrepe.loudness.a_weighted",
    "تورتشكريب_لاودنيس_بيرسيبتوال_ويغتس": "torchcrepe.loudness.perceptual_weights",
    "تورتشكريب_موديل_كريب": "torchcrepe.model.Crepe",
    "تورتشكريب_موديل_كريب_فوروارد": "torchcrepe.model.Crepe.forward",
    "تورتشكريب_موديل_كريب_لير": "torchcrepe.model.Crepe.layer",
    "تورتشكريب_موديل_كريب_يمبيد": "torchcrepe.model.Crepe.embed",
}

TORCHCREPE_CONSTS = {
    "تورتشكريب_CENTS_PER_BIN": "torchcrepe.CENTS_PER_BIN",
    "تورتشكريب_MAX_FMAX": "torchcrepe.MAX_FMAX",
    "تورتشكريب_PITCH_BINS": "torchcrepe.PITCH_BINS",
    "تورتشكريب_عينة_RATE": "torchcrepe.SAMPLE_RATE",
    "تورتشكريب_كور_CENTS_PER_BIN": "torchcrepe.core.CENTS_PER_BIN",
    "تورتشكريب_كور_MAX_FMAX": "torchcrepe.core.MAX_FMAX",
    "تورتشكريب_كور_PITCH_BINS": "torchcrepe.core.PITCH_BINS",
    "تورتشكريب_كور_عينة_RATE": "torchcrepe.core.SAMPLE_RATE",
    "تورتشكريب_كور_نافذة_SIZE": "torchcrepe.core.WINDOW_SIZE",
    "تورتشكريب_كور_ونفويسيد": "torchcrepe.core.UNVOICED",
    "تورتشكريب_لاودنيس_MIN_DB": "torchcrepe.loudness.MIN_DB",
    "تورتشكريب_لاودنيس_REF_DB": "torchcrepe.loudness.REF_DB",
    "تورتشكريب_نافذة_SIZE": "torchcrepe.WINDOW_SIZE",
    "تورتشكريب_ونفويسيد": "torchcrepe.UNVOICED",
}

IMPORT_MODULES = ['torchcrepe', 'torchcrepe.convert', 'torchcrepe.core', 'torchcrepe.decode', 'torchcrepe.filter', 'torchcrepe.load', 'torchcrepe.loudness', 'torchcrepe.model', 'torchcrepe.threshold']
IMPORT_CHECK = r"(?<![\w.])(?:torchcrepe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORCHCREPE_HELP = [
    "# torchcrepe - مكتبة torchcrepe للغة APL",
]

_TORCHCREPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _torchcrepe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORCHCREPE_CONSTS:
        return TORCHCREPE_CONSTS[word]
    if word in TORCHCREPE_FUNCS:
        return TORCHCREPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORCHCREPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORCHCREPE_TOKEN.sub(_torchcrepe_replace, text)
