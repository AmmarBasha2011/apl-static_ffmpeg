"""مولّد تلقائياً — مكتبة static_ffmpeg لـ APL.

مكتبة static_ffmpeg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية static_ffmpeg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STATIC_FFMPEG_FUNCS = {
    "ستاتيك_فمبيج_شغّل_تشيك_سيستيم": "static_ffmpeg.run.check_system",
    "ستاتيك_فمبيج_شغّل_جلب_بلاتفورم_دير": "static_ffmpeg.run.get_platform_dir",
    "ستاتيك_فمبيج_شغّل_جلب_بلاتفورم_مفتاح": "static_ffmpeg.run.get_platform_key",
    "ستاتيك_فمبيج_شغّل_جلب_بلاتفورم_هتب_اضمم": "static_ffmpeg.run.get_platform_http_zip",
    "ستاتيك_فمبيج_شغّل_جلب_ور_فيتش_بلاتفورم_يكسيكوتابليس_يلس_ريس": "static_ffmpeg.run.get_or_fetch_platform_executables_else_raise",
    "ستاتيك_فمبيج_شغّل_دونلود_ملف": "static_ffmpeg.run.download_file",
    "ستاتيك_فمبيج_شغّل_مين_برينت_باثس": "static_ffmpeg.run.main_print_paths",
    "ستاتيك_فمبيج_شغّل_مين_ستاتيك_فبروب": "static_ffmpeg.run.main_static_ffprobe",
    "ستاتيك_فمبيج_شغّل_مين_ستاتيك_فمبيج": "static_ffmpeg.run.main_static_ffmpeg",
}

STATIC_FFMPEG_CONSTS = {
    "ستاتيك_فمبيج_شغّل_LOCK_FILE": "static_ffmpeg.run.LOCK_FILE",
    "ستاتيك_فمبيج_شغّل_SELF_DIR": "static_ffmpeg.run.SELF_DIR",
    "ستاتيك_فمبيج_شغّل_مهلة": "static_ffmpeg.run.TIMEOUT",
}

IMPORT_MODULES = ['static_ffmpeg', 'static_ffmpeg.run']
IMPORT_CHECK = r"(?<![\w.])(?:static_ffmpeg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STATIC_FFMPEG_HELP = [
    "# static_ffmpeg - مكتبة static_ffmpeg للغة APL",
]

_STATIC_FFMPEG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _static_ffmpeg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STATIC_FFMPEG_CONSTS:
        return STATIC_FFMPEG_CONSTS[word]
    if word in STATIC_FFMPEG_FUNCS:
        return STATIC_FFMPEG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STATIC_FFMPEG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STATIC_FFMPEG_TOKEN.sub(_static_ffmpeg_replace, text)
