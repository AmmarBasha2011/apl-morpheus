"""مولّد تلقائياً — مكتبة morpheus لـ APL.

مكتبة morpheus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية morpheus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MORPHEUS_FUNCS = {
    "مكتبة_ريندير_ماركدون_نو_ينترا_يمفاسيس_ينلين_بارسير": "morpheus.render.markdown.NoIntraEmphasisInlineParser",
    "مكتبة_ريندير_ماركدون_نو_ينترا_يمفاسيس_ينلين_بارسير_بارس_يمفاسيس": "morpheus.render.markdown.NoIntraEmphasisInlineParser.parse_emphasis",
    "مكتبة_ريندير_ماركدون_يميل_ماركدون": "morpheus.render.markdown.EmailMarkdown",
    "مكتبة_ريندير_مين_ابلي_شورت_لينكس": "morpheus.render.main.apply_short_links",
    "مكتبة_ريندير_مين_ريندير_يميل": "morpheus.render.main.render_email",
    "مكتبة_ريندير_مين_سمس_طول": "morpheus.render.main.SmsLength",
    "مكتبة_ريندير_مين_سمس_طول_2": "morpheus.render.main.sms_length",
    "مكتبة_ريندير_مين_لوكس_ليك_لينك": "morpheus.render.main.looks_like_link",
    "مكتبة_ريندير_مين_ميساج_تو_لونج": "morpheus.render.main.MessageTooLong",
    "مكتبة_ريندير_مين_ميساج_ديف": "morpheus.render.main.MessageDef",
    "مكتبة_ريندير_مين_يميل_معلومات": "morpheus.render.main.EmailInfo",
}

MORPHEUS_CONSTS = {
}

IMPORT_MODULES = ['morpheus', 'morpheus.render.main', 'morpheus.render.markdown']
IMPORT_CHECK = r"(?<![\w.])(?:morpheus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MORPHEUS_HELP = [
    "# morpheus - مكتبة morpheus للغة APL",
]

_MORPHEUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _morpheus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MORPHEUS_CONSTS:
        return MORPHEUS_CONSTS[word]
    if word in MORPHEUS_FUNCS:
        return MORPHEUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MORPHEUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MORPHEUS_TOKEN.sub(_morpheus_replace, text)
