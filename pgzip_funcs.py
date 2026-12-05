"""مولّد تلقائياً — مكتبة pgzip لـ APL.

مكتبة pgzip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgzip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGZIP_FUNCS = {
    "بجزيب_بجزيب_افتح": "pgzip.pgzip.open",
    "بجزيب_بجزيب_باديد_ملف_ابحث": "pgzip.pgzip.padded_file_seek",
    "بجزيب_بجزيب_بجزيب_ملف": "pgzip.pgzip.PgzipFile",
    "بجزيب_بجزيب_بجزيب_ملف_أغلق": "pgzip.pgzip.PgzipFile.close",
    "بجزيب_بجزيب_بجزيب_ملف_اكتب": "pgzip.pgzip.PgzipFile.write",
    "بجزيب_بجزيب_بجزيب_ملف_امسح_اقرأ_بلوكس": "pgzip.pgzip.PgzipFile.clear_read_blocks",
    "بجزيب_بجزيب_بجزيب_ملف_بويلد_فهرس": "pgzip.pgzip.PgzipFile.build_index",
    "بجزيب_بجزيب_بجزيب_ملف_جلب_فهرس": "pgzip.pgzip.PgzipFile.get_index",
    "بجزيب_بجزيب_بجزيب_ملف_حمّل_فهرس": "pgzip.pgzip.PgzipFile.load_index",
    "بجزيب_بجزيب_بجزيب_ملف_شو_فهرس": "pgzip.pgzip.PgzipFile.show_index",
    "بجزيب_بجزيب_بجزيب_ملف_ضبط_اقرأ_بلوكس": "pgzip.pgzip.PgzipFile.set_read_blocks",
    "بجزيب_بجزيب_بجزيب_ملف_ضبط_اقرأ_بلوكس_حسب_اسم": "pgzip.pgzip.PgzipFile.set_read_blocks_by_name",
    "بجزيب_بجزيب_بجزيب_ملف_فلوش": "pgzip.pgzip.PgzipFile.flush",
    "بجزيب_بجزيب_ديكومبريس": "pgzip.pgzip.decompress",
    "بجزيب_بجزيب_كومبريس": "pgzip.pgzip.compress",
}

PGZIP_CONSTS = {
    "بجزيب_بجزيب_FHCRC": "pgzip.pgzip.FHCRC",
    "بجزيب_بجزيب_FNAME": "pgzip.pgzip.FNAME",
    "بجزيب_بجزيب_READ": "pgzip.pgzip.READ",
    "بجزيب_بجزيب_SID": "pgzip.pgzip.SID",
    "بجزيب_بجزيب_WRITE": "pgzip.pgzip.WRITE",
    "بجزيب_بجزيب_فكومينت": "pgzip.pgzip.FCOMMENT",
    "بجزيب_بجزيب_فيكسترا": "pgzip.pgzip.FEXTRA",
}

IMPORT_MODULES = ['pgzip', 'pgzip.pgzip']
IMPORT_CHECK = r"(?<![\w.])(?:pgzip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGZIP_HELP = [
    "# pgzip - مكتبة pgzip للغة APL",
]

_PGZIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgzip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGZIP_CONSTS:
        return PGZIP_CONSTS[word]
    if word in PGZIP_FUNCS:
        return PGZIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGZIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGZIP_TOKEN.sub(_pgzip_replace, text)
