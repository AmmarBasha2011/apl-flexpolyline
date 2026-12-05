"""مولّد تلقائياً — مكتبة flexpolyline لـ APL.

مكتبة flexpolyline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flexpolyline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLEXPOLYLINE_FUNCS = {
    "فليكسبوليلين_تكرار_قاموس_ديكود": "flexpolyline.iter_dict_decode",
    "فليكسبوليلين_ديكود": "flexpolyline.decode",
    "فليكسبوليلين_ديكودينج_إلى_سيجنيد": "flexpolyline.decoding.to_signed",
    "فليكسبوليلين_ديكودينج_بوليلين_هيدير": "flexpolyline.decoding.PolylineHeader",
    "فليكسبوليلين_ديكودينج_تكرار_ديكود": "flexpolyline.decoding.iter_decode",
    "فليكسبوليلين_ديكودينج_جلب_ثيرد_ديمينسيون": "flexpolyline.decoding.get_third_dimension",
    "فليكسبوليلين_ديكودينج_ديكود_حرف": "flexpolyline.decoding.decode_char",
    "فليكسبوليلين_ديكودينج_ديكود_هيدير": "flexpolyline.decoding.decode_header",
    "فليكسبوليلين_ديكودينج_ديكود_ونسيجنيد_قيم": "flexpolyline.decoding.decode_unsigned_values",
    "فليكسبوليلين_قاموس_ديكود": "flexpolyline.dict_decode",
    "فليكسبوليلين_قاموس_ينكود": "flexpolyline.dict_encode",
    "فليكسبوليلين_ينكودينج_بوليلين_هيدير": "flexpolyline.encoding.PolylineHeader",
    "فليكسبوليلين_ينكودينج_ينكود": "flexpolyline.encoding.encode",
    "فليكسبوليلين_ينكودينج_ينكود_سكاليد_قيمة": "flexpolyline.encoding.encode_scaled_value",
    "فليكسبوليلين_ينكودينج_ينكود_هيدير": "flexpolyline.encoding.encode_header",
    "فليكسبوليلين_ينكودينج_ينكود_ونسيجنيد_فارينت": "flexpolyline.encoding.encode_unsigned_varint",
}

FLEXPOLYLINE_CONSTS = {
    "فليكسبوليلين_LEVEL": "flexpolyline.LEVEL",
    "فليكسبوليلين_ابسينت": "flexpolyline.ABSENT",
    "فليكسبوليلين_التيتود": "flexpolyline.ALTITUDE",
    "فليكسبوليلين_ديكودينج_فورمات_فيرسيون": "flexpolyline.decoding.FORMAT_VERSION",
    "فليكسبوليلين_كوستوم1": "flexpolyline.CUSTOM1",
    "فليكسبوليلين_كوستوم2": "flexpolyline.CUSTOM2",
    "فليكسبوليلين_يليفاتيون": "flexpolyline.ELEVATION",
    "فليكسبوليلين_ينكودينج_LEVEL": "flexpolyline.encoding.LEVEL",
    "فليكسبوليلين_ينكودينج_ابسينت": "flexpolyline.encoding.ABSENT",
    "فليكسبوليلين_ينكودينج_التيتود": "flexpolyline.encoding.ALTITUDE",
    "فليكسبوليلين_ينكودينج_فورمات_فيرسيون": "flexpolyline.encoding.FORMAT_VERSION",
    "فليكسبوليلين_ينكودينج_كوستوم1": "flexpolyline.encoding.CUSTOM1",
    "فليكسبوليلين_ينكودينج_كوستوم2": "flexpolyline.encoding.CUSTOM2",
    "فليكسبوليلين_ينكودينج_يليفاتيون": "flexpolyline.encoding.ELEVATION",
    "فليكسبوليلين_ينكودينج_ينكودينج_TABLE": "flexpolyline.encoding.ENCODING_TABLE",
}

IMPORT_MODULES = ['flexpolyline', 'flexpolyline.decoding', 'flexpolyline.encoding']
IMPORT_CHECK = r"(?<![\w.])(?:flexpolyline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLEXPOLYLINE_HELP = [
    "# flexpolyline - مكتبة flexpolyline للغة APL",
]

_FLEXPOLYLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flexpolyline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLEXPOLYLINE_CONSTS:
        return FLEXPOLYLINE_CONSTS[word]
    if word in FLEXPOLYLINE_FUNCS:
        return FLEXPOLYLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLEXPOLYLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLEXPOLYLINE_TOKEN.sub(_flexpolyline_replace, text)
