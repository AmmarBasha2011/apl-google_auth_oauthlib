"""مولّد تلقائياً — مكتبة google_auth_oauthlib لـ APL.

مكتبة google_auth_oauthlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google_auth_oauthlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_AUTH_OAUTHLIB_FUNCS = {
    "جوجل_اوث_وثليب_فلو_WSGI_مهلة_خطأ": "google_auth_oauthlib.flow.WSGITimeoutError",
    "جوجل_اوث_وثليب_فلو_فلو": "google_auth_oauthlib.flow.Flow",
    "جوجل_اوث_وثليب_فلو_فلو_اوثوريزاتيون_ورل": "google_auth_oauthlib.flow.Flow.authorization_url",
    "جوجل_اوث_وثليب_فلو_فلو_اوثوريزيد_سيسيون": "google_auth_oauthlib.flow.Flow.authorized_session",
    "جوجل_اوث_وثليب_فلو_فلو_فروم_كلينت_إعداد": "google_auth_oauthlib.flow.Flow.from_client_config",
    "جوجل_اوث_وثليب_فلو_فلو_فروم_كلينت_سيكريتس_ملف": "google_auth_oauthlib.flow.Flow.from_client_secrets_file",
    "جوجل_اوث_وثليب_فلو_فلو_فيتش_توكين": "google_auth_oauthlib.flow.Flow.fetch_token",
    "جوجل_اوث_وثليب_فلو_ينستاليد_اب_فلو": "google_auth_oauthlib.flow.InstalledAppFlow",
    "جوجل_اوث_وثليب_فلو_ينستاليد_اب_فلو_شغّل_لوكال_سيرفير": "google_auth_oauthlib.flow.InstalledAppFlow.run_local_server",
    "جوجل_اوث_وثليب_هيلبيرس_سيسيون_فروم_كلينت_إعداد": "google_auth_oauthlib.helpers.session_from_client_config",
    "جوجل_اوث_وثليب_هيلبيرس_سيسيون_فروم_كلينت_سيكريتس_ملف": "google_auth_oauthlib.helpers.session_from_client_secrets_file",
    "جوجل_اوث_وثليب_هيلبيرس_كريدينتيالس_فروم_سيسيون": "google_auth_oauthlib.helpers.credentials_from_session",
    "جوجل_اوث_وثليب_ينتيراكتيف_جد_افتح_بورت": "google_auth_oauthlib.interactive.find_open_port",
    "جوجل_اوث_وثليب_ينتيراكتيف_جلب_وسير_كريدينتيالس": "google_auth_oauthlib.interactive.get_user_credentials",
    "جوجل_اوث_وثليب_ينتيراكتيف_هل_بورت_افتح": "google_auth_oauthlib.interactive.is_port_open",
}

GOOGLE_AUTH_OAUTHLIB_CONSTS = {
    "جوجل_اوث_وثليب_ينتيراكتيف_افتراضي_PORTS_TO_TRY": "google_auth_oauthlib.interactive.DEFAULT_PORTS_TO_TRY",
    "جوجل_اوث_وثليب_ينتيراكتيف_لوكالهوست": "google_auth_oauthlib.interactive.LOCALHOST",
}

IMPORT_MODULES = ['google_auth_oauthlib', 'google_auth_oauthlib.flow', 'google_auth_oauthlib.helpers', 'google_auth_oauthlib.interactive']
IMPORT_CHECK = r"(?<![\w.])(?:google_auth_oauthlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_AUTH_OAUTHLIB_HELP = [
    "# google_auth_oauthlib - مكتبة google_auth_oauthlib للغة APL",
]

_GOOGLE_AUTH_OAUTHLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_auth_oauthlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_AUTH_OAUTHLIB_CONSTS:
        return GOOGLE_AUTH_OAUTHLIB_CONSTS[word]
    if word in GOOGLE_AUTH_OAUTHLIB_FUNCS:
        return GOOGLE_AUTH_OAUTHLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_AUTH_OAUTHLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_AUTH_OAUTHLIB_TOKEN.sub(_google_auth_oauthlib_replace, text)
