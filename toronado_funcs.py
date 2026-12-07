"""مولّد تلقائياً — مكتبة toronado لـ APL.

مكتبة toronado للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toronado، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORONADO_FUNCS = {
    "تورونادو_بروبيرتيس": "toronado.Properties",
    "تورونادو_بروبيرتيس_فروم_نص": "toronado.Properties.from_string",
    "تورونادو_رول": "toronado.Rule",
    "تورونادو_رول_حدّث": "toronado.Rule.update",
    "تورونادو_رول_كومبين": "toronado.Rule.combine",
    "تورونادو_فروم_نص": "toronado.from_string",
    "تورونادو_كومبريس_بوكس_بروبيرتي": "toronado.compress_box_property",
    "تورونادو_هل_ستيل_رول": "toronado.is_style_rule",
    "تورونادو_وارن_ونسوبورتيد_شورثاند_بروبيرتي": "toronado.warn_unsupported_shorthand_property",
    "تورونادو_يكسباند_بروبيرتي": "toronado.expand_property",
    "تورونادو_يكسباند_بوكس_بروبيرتي_ناميس": "toronado.expand_box_property_names",
    "تورونادو_يكسباند_شورثاند_بوكس_بروبيرتي": "toronado.expand_shorthand_box_property",
    "تورونادو_ينلين": "toronado.inline",
}

TORONADO_CONSTS = {
    "تورونادو_PY3": "toronado.PY3",
}

IMPORT_MODULES = ['toronado']
IMPORT_CHECK = r"(?<![\w.])(?:toronado)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORONADO_HELP = [
    "# toronado - مكتبة toronado للغة APL",
]

_TORONADO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toronado_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORONADO_CONSTS:
        return TORONADO_CONSTS[word]
    if word in TORONADO_FUNCS:
        return TORONADO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORONADO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORONADO_TOKEN.sub(_toronado_replace, text)
