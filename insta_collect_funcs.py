"""مولّد تلقائياً — مكتبة insta_collect لـ APL.

مكتبة insta_collect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية insta_collect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INSTA_COLLECT_FUNCS = {
    "ينستا_كوليكت_سافير_ساف_بيانات": "insta_collect.saver.save_data",
    "ينستا_كوليكت_سكرابير_جلب_بوست_ديتيلس": "insta_collect.scraper.get_post_details",
    "ينستا_كوليكت_سكرابير_سكراب_هاشتاج": "insta_collect.scraper.scrape_hashtag",
    "ينستا_كوليكت_سكرابير_عدد_سينتينسيس": "insta_collect.scraper.count_sentences",
    "ينستا_كوليكت_سكرابير_هل_لوجين_وال": "insta_collect.scraper.is_login_wall",
    "ينستا_كوليكت_سكرابير_يكستراكت_هاشتاجس_مينتيونس": "insta_collect.scraper.extract_hashtags_mentions",
    "ينستا_كوليكت_كلي_بريفيو_بوستس": "insta_collect.cli.preview_posts",
    "ينستا_كوليكت_كلي_سبينير_تاسك": "insta_collect.cli.spinner_task",
    "ينستا_كوليكت_كلي_سوبريس_ستداوت": "insta_collect.cli.suppress_stdout",
    "ينستا_كوليكت_كلي_مين": "insta_collect.cli.main",
    "ينستا_كوليكت_هتمل_بارسير_بارس_ينستاجرام_هتمل": "insta_collect.html_parser.parse_instagram_html",
    "ينستا_كوليكت_يكسبورتير_ساف_إلى_كسلسكس": "insta_collect.exporter.save_to_xlsx",
}

INSTA_COLLECT_CONSTS = {
    "ينستا_كوليكت_كلي_بريفيو_LIMIT": "insta_collect.cli.PREVIEW_LIMIT",
}

IMPORT_MODULES = ['insta_collect', 'insta_collect.cli', 'insta_collect.exporter', 'insta_collect.html_parser', 'insta_collect.saver', 'insta_collect.scraper']
IMPORT_CHECK = r"(?<![\w.])(?:insta_collect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INSTA_COLLECT_HELP = [
    "# insta_collect - مكتبة insta_collect للغة APL",
]

_INSTA_COLLECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _insta_collect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INSTA_COLLECT_CONSTS:
        return INSTA_COLLECT_CONSTS[word]
    if word in INSTA_COLLECT_FUNCS:
        return INSTA_COLLECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INSTA_COLLECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INSTA_COLLECT_TOKEN.sub(_insta_collect_replace, text)
