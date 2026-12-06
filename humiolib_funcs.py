"""مولّد تلقائياً — مكتبة humiolib لـ APL.

مكتبة humiolib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية humiolib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUMIOLIB_FUNCS = {
    "هوميوليب_كلي_كوماند_ينجيست": "humiolib.cli.command_ingest",
    "هوميوليب_كلي_مين": "humiolib.cli.main",
    "هوميوليب_كويري_جوب_أساس_كويري_جوب": "humiolib.QueryJob.BaseQueryJob",
    "هوميوليب_كويري_جوب_أساس_كويري_جوب_بول": "humiolib.QueryJob.BaseQueryJob.poll",
    "هوميوليب_كويري_جوب_بول_نتيجة": "humiolib.QueryJob.PollResult",
    "هوميوليب_كويري_جوب_ستاتيك_كويري_جوب": "humiolib.QueryJob.StaticQueryJob",
    "هوميوليب_كويري_جوب_ستاتيك_كويري_جوب_بول": "humiolib.QueryJob.StaticQueryJob.poll",
    "هوميوليب_كويري_جوب_ستاتيك_كويري_جوب_بول_ونتيل_دون": "humiolib.QueryJob.StaticQueryJob.poll_until_done",
    "هوميوليب_كويري_جوب_ليف_كويري_جوب": "humiolib.QueryJob.LiveQueryJob",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_HTTP_استثناء": "humiolib.HumioExceptions.HumioHTTPException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_استثناء": "humiolib.HumioExceptions.HumioException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_كونيكتيون_استثناء": "humiolib.HumioExceptions.HumioConnectionException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_كونيكتيون_دروبيد_استثناء": "humiolib.HumioExceptions.HumioConnectionDroppedException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_كويري_جوب_منتهي_استثناء": "humiolib.HumioExceptions.HumioQueryJobExpiredException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_كويري_جوب_يكسهاوستيد_استثناء": "humiolib.HumioExceptions.HumioQueryJobExhaustedException",
    "هوميوليب_هوميو_يكسيبتيونس_هوميو_مهلة_استثناء": "humiolib.HumioExceptions.HumioTimeoutException",
    "هوميوليب_ويب_كالير_ويب_ستريمير": "humiolib.WebCaller.WebStreamer",
    "هوميوليب_ويب_كالير_ويب_كالير": "humiolib.WebCaller.WebCaller",
    "هوميوليب_ويب_كالير_ويب_كالير_استدعاء_جرافقل": "humiolib.WebCaller.WebCaller.call_graphql",
    "هوميوليب_ويب_كالير_ويب_كالير_استدعاء_ريست": "humiolib.WebCaller.WebCaller.call_rest",
    "هوميوليب_ويب_كالير_ويب_كالير_ريسبونس_اس_جسون": "humiolib.WebCaller.WebCaller.response_as_json",
}

HUMIOLIB_CONSTS = {
}

IMPORT_MODULES = ['humiolib', 'humiolib.HumioClient', 'humiolib.HumioExceptions', 'humiolib.QueryJob', 'humiolib.WebCaller', 'humiolib.cli']
IMPORT_CHECK = r"(?<![\w.])(?:humiolib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUMIOLIB_HELP = [
    "# humiolib - مكتبة humiolib للغة APL",
]

_HUMIOLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _humiolib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUMIOLIB_CONSTS:
        return HUMIOLIB_CONSTS[word]
    if word in HUMIOLIB_FUNCS:
        return HUMIOLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUMIOLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUMIOLIB_TOKEN.sub(_humiolib_replace, text)
