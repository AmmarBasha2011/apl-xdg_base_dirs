"""مولّد تلقائياً — مكتبة xdg_base_dirs لـ APL.

مكتبة xdg_base_dirs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xdg_base_dirs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XDG_BASE_DIRS_FUNCS = {
    "كسدج_أساس_ديرس_كسدج_إعداد_ديرس": "xdg_base_dirs.xdg_config_dirs",
    "كسدج_أساس_ديرس_كسدج_إعداد_هوم": "xdg_base_dirs.xdg_config_home",
    "كسدج_أساس_ديرس_كسدج_بيانات_ديرس": "xdg_base_dirs.xdg_data_dirs",
    "كسدج_أساس_ديرس_كسدج_بيانات_هوم": "xdg_base_dirs.xdg_data_home",
    "كسدج_أساس_ديرس_كسدج_حالة_هوم": "xdg_base_dirs.xdg_state_home",
    "كسدج_أساس_ديرس_كسدج_ذاكرة_مؤقتة_هوم": "xdg_base_dirs.xdg_cache_home",
    "كسدج_أساس_ديرس_كسدج_رونتيم_دير": "xdg_base_dirs.xdg_runtime_dir",
}

XDG_BASE_DIRS_CONSTS = {
}

IMPORT_MODULES = ['xdg_base_dirs']
IMPORT_CHECK = r"(?<![\w.])(?:xdg_base_dirs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XDG_BASE_DIRS_HELP = [
    "# xdg_base_dirs - مكتبة xdg_base_dirs للغة APL",
]

_XDG_BASE_DIRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xdg_base_dirs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XDG_BASE_DIRS_CONSTS:
        return XDG_BASE_DIRS_CONSTS[word]
    if word in XDG_BASE_DIRS_FUNCS:
        return XDG_BASE_DIRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XDG_BASE_DIRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XDG_BASE_DIRS_TOKEN.sub(_xdg_base_dirs_replace, text)
