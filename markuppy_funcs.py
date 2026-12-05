"""مولّد تلقائياً — مكتبة markuppy لـ APL.

مكتبة MarkupPy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية MarkupPy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKUPPY_FUNCS = {
    "ماركوب_بي_ماركوب_ارجومينت_خطأ": "MarkupPy.markup.ArgumentError",
    "ماركوب_بي_ماركوب_باج": "MarkupPy.markup.page",
    "ماركوب_بي_ماركوب_باج_أضف": "MarkupPy.markup.page.add",
    "ماركوب_بي_ماركوب_باج_أضف_راو": "MarkupPy.markup.page.add_raw",
    "ماركوب_بي_ماركوب_باج_ادفوتير": "MarkupPy.markup.page.addfooter",
    "ماركوب_بي_ماركوب_باج_ادكونتينت": "MarkupPy.markup.page.addcontent",
    "ماركوب_بي_ماركوب_باج_ادهيدير": "MarkupPy.markup.page.addheader",
    "ماركوب_بي_ماركوب_باج_سكريبتس": "MarkupPy.markup.page.scripts",
    "ماركوب_بي_ماركوب_باج_كس": "MarkupPy.markup.page.css",
    "ماركوب_بي_ماركوب_باج_ميتينفو": "MarkupPy.markup.page.metainfo",
    "ماركوب_بي_ماركوب_باج_ينيت": "MarkupPy.markup.page.init",
    "ماركوب_بي_ماركوب_دومي": "MarkupPy.markup.dummy",
    "ماركوب_بي_ماركوب_ديبريكاتيون_خطأ": "MarkupPy.markup.DeprecationError",
    "ماركوب_بي_ماركوب_روسيل": "MarkupPy.markup.russell",
    "ماركوب_بي_ماركوب_كلوسينج_خطأ": "MarkupPy.markup.ClosingError",
    "ماركوب_بي_ماركوب_كوستوميزاتيون_خطأ": "MarkupPy.markup.CustomizationError",
    "ماركوب_بي_ماركوب_ماركوب_خطأ": "MarkupPy.markup.MarkupError",
    "ماركوب_بي_ماركوب_نمط_خطأ": "MarkupPy.markup.ModeError",
    "ماركوب_بي_ماركوب_وبينينج_خطأ": "MarkupPy.markup.OpeningError",
    "ماركوب_بي_ماركوب_ونيسكاب": "MarkupPy.markup.unescape",
    "ماركوب_بي_ماركوب_يسكاب": "MarkupPy.markup.escape",
    "ماركوب_بي_ماركوب_يليمينت": "MarkupPy.markup.element",
    "ماركوب_بي_ماركوب_يليمينت_أغلق": "MarkupPy.markup.element.close",
    "ماركوب_بي_ماركوب_يليمينت_افتح": "MarkupPy.markup.element.open",
    "ماركوب_بي_ماركوب_يليمينت_ريندير": "MarkupPy.markup.element.render",
    "ماركوب_بي_ماركوب_ينفاليد_يليمينت_خطأ": "MarkupPy.markup.InvalidElementError",
}

MARKUPPY_CONSTS = {
}

IMPORT_MODULES = ['MarkupPy', 'MarkupPy.markup']
IMPORT_CHECK = r"(?<![\w.])(?:MarkupPy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKUPPY_HELP = [
    "# markuppy - مكتبة MarkupPy للغة APL",
]

_MARKUPPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markuppy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKUPPY_CONSTS:
        return MARKUPPY_CONSTS[word]
    if word in MARKUPPY_FUNCS:
        return MARKUPPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKUPPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKUPPY_TOKEN.sub(_markuppy_replace, text)
