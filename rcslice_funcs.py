"""مولّد تلقائياً — مكتبة rcslice لـ APL.

مكتبة rcslice للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rcslice، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RCSLICE_FUNCS = {
    "ركسليك_ركسليك_رو_شريحة": "rcslice.rcslice.RowSlice",
    "ركسليك_ركسليك_رو_شريحة_بارس_شريحة_نص": "rcslice.rcslice.RowSlice.parse_slice_string",
    "ركسليك_ركسليك_رو_شريحة_جلب_تو_ليس_فهرس": "rcslice.rcslice.RowSlice.get_two_less_index",
    "ركسليك_ركسليك_رو_شريحة_جلب_زيرو_فهرس_فروم_واحد_فهرس": "rcslice.rcslice.RowSlice.get_zero_index_from_one_index",
    "ركسليك_ركسليك_رو_شريحة_شريحة": "rcslice.rcslice.RowSlice.slice",
}

RCSLICE_CONSTS = {
}

IMPORT_MODULES = ['rcslice', 'rcslice.rcslice']
IMPORT_CHECK = r"(?<![\w.])(?:rcslice)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RCSLICE_HELP = [
    "# rcslice - مكتبة rcslice للغة APL",
]

_RCSLICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rcslice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RCSLICE_CONSTS:
        return RCSLICE_CONSTS[word]
    if word in RCSLICE_FUNCS:
        return RCSLICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RCSLICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RCSLICE_TOKEN.sub(_rcslice_replace, text)
