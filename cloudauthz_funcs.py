"""مولّد تلقائياً — مكتبة cloudauthz لـ APL.

مكتبة cloudauthz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudauthz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDAUTHZ_FUNCS = {
    "كلاوداوثز_بروفيديرس_ازور_اوثوريز": "cloudauthz.providers.azure.Authorize",
    "كلاوداوثز_بروفيديرس_ازور_اوثوريز_جلب_كريدينتيالس": "cloudauthz.providers.azure.Authorize.get_credentials",
    "كلاوداوثز_بروفيديرس_ازور_اوثوريز_يكسباند_إعداد": "cloudauthz.providers.azure.Authorize.expand_config",
    "كلاوداوثز_بروفيديرس_اوس_اوثوريز": "cloudauthz.providers.aws.Authorize",
    "كلاوداوثز_بروفيديرس_اوس_اوثوريز_جلب_كريدينتيالس": "cloudauthz.providers.aws.Authorize.get_credentials",
    "كلاوداوثز_بروفيديرس_اوس_اوثوريز_يكسباند_إعداد": "cloudauthz.providers.aws.Authorize.expand_config",
    "كلاوداوثز_بروفيديرس_جكب_اوثوريز": "cloudauthz.providers.gcp.Authorize",
    "كلاوداوثز_بروفيديرس_جكب_اوثوريز_جلب_كريدينتيالس": "cloudauthz.providers.gcp.Authorize.get_credentials",
    "كلاوداوثز_بروفيديرس_جكب_اوثوريز_يكسباند_إعداد": "cloudauthz.providers.gcp.Authorize.expand_config",
    "كلاوداوثز_كلاود_اوثز": "cloudauthz.CloudAuthz",
    "كلاوداوثز_كلاود_اوثز_اوثوريز": "cloudauthz.CloudAuthz.authorize",
    "كلاوداوثز_يكسيبتيونس_اكسيس_دينيد_استثناء": "cloudauthz.exceptions.AccessDeniedException",
    "كلاوداوثز_يكسيبتيونس_كلاود_اوثز_أساس_استثناء": "cloudauthz.exceptions.CloudAuthzBaseException",
    "كلاوداوثز_يكسيبتيونس_منتهي_توكين_استثناء": "cloudauthz.exceptions.ExpiredTokenException",
    "كلاوداوثز_يكسيبتيونس_ينفاليد_توكين_استثناء": "cloudauthz.exceptions.InvalidTokenException",
    "كلاوداوثز_يكسيبتيونس_ينفاليد_ريكويست_استثناء": "cloudauthz.exceptions.InvalidRequestException",
    "كلاوداوثز_ينتيرفاسيس_بروفيديرس_I_بروفيدير": "cloudauthz.interfaces.providers.IProvider",
    "كلاوداوثز_ينتيرفاسيس_بروفيديرس_I_بروفيدير_جلب_كريدينتيالس": "cloudauthz.interfaces.providers.IProvider.get_credentials",
    "كلاوداوثز_ينتيرفاسيس_بروفيديرس_I_بروفيدير_يكسباند_إعداد": "cloudauthz.interfaces.providers.IProvider.expand_config",
}

CLOUDAUTHZ_CONSTS = {
    "كلاوداوثز_بروفيديرس_ازور_اوثوريز_AUTH_يندبوينت": "cloudauthz.providers.azure.Authorize.AUTH_ENDPOINT",
    "كلاوداوثز_بروفيديرس_ازور_اوثوريز_ريساورك": "cloudauthz.providers.azure.Authorize.RESOURCE",
}

IMPORT_MODULES = ['cloudauthz', 'cloudauthz.exceptions', 'cloudauthz.interfaces.providers', 'cloudauthz.providers.aws', 'cloudauthz.providers.azure', 'cloudauthz.providers.gcp']
IMPORT_CHECK = r"(?<![\w.])(?:cloudauthz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDAUTHZ_HELP = [
    "# cloudauthz - مكتبة cloudauthz للغة APL",
]

_CLOUDAUTHZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudauthz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDAUTHZ_CONSTS:
        return CLOUDAUTHZ_CONSTS[word]
    if word in CLOUDAUTHZ_FUNCS:
        return CLOUDAUTHZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDAUTHZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDAUTHZ_TOKEN.sub(_cloudauthz_replace, text)
