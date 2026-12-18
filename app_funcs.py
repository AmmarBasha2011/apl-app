"""مولّد تلقائياً — مكتبة app لـ APL.

مكتبة app للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية app، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APP_FUNCS = {
    "تطبيق_أضف": "app.add",
    "تطبيق_بيرسون_بيرسون": "app.person.Person",
    "تطبيق_بيرسون_بيرسون_سليبينج": "app.person.Person.sleeping",
    "تطبيق_بيرسون_بيرسون_والكينج": "app.person.Person.walking",
    "تطبيق_بيرسون_بيرسون_يتينج": "app.person.Person.eating",
    "تطبيق_هيلو": "app.hello",
}

APP_CONSTS = {
}

IMPORT_MODULES = ['app', 'app.person']
IMPORT_CHECK = r"(?<![\w.])(?:app)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APP_HELP = [
    "# app - مكتبة app للغة APL",
]

_APP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _app_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APP_CONSTS:
        return APP_CONSTS[word]
    if word in APP_FUNCS:
        return APP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APP_TOKEN.sub(_app_replace, text)
