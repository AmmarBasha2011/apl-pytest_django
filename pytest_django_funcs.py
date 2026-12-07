"""مولّد تلقائياً — مكتبة pytest_django لـ APL.

مكتبة pytest_django للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_django، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DJANGO_FUNCS = {
    "بيتيست_دجانجو_اسيرتس_ميساجيس_تيست_كاس": "pytest_django.asserts.MessagesTestCase",
    "بيتيست_دجانجو_بلوجين_بيتيست_ادوبتيون": "pytest_django.plugin.pytest_addoption",
    "بيتيست_دجانجو_بلوجين_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_django.plugin.pytest_load_initial_conftests",
    "بيتيست_دجانجو_بلوجين_بيتيست_ريبورت_هيدير": "pytest_django.plugin.pytest_report_header",
    "بيتيست_دجانجو_بلوجين_بيتيست_كوليكتستارت": "pytest_django.plugin.pytest_collectstart",
    "بيتيست_دجانجو_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_django.plugin.pytest_collection_modifyitems",
    "بيتيست_دجانجو_بلوجين_بيتيست_كونفيجور": "pytest_django.plugin.pytest_configure",
    "بيتيست_دجانجو_بلوجين_بيتيست_ونكونفيجور": "pytest_django.plugin.pytest_unconfigure",
    "بيتيست_دجانجو_بلوجين_بيتيست_يتيمكوليكتيد": "pytest_django.plugin.pytest_itemcollected",
    "بيتيست_دجانجو_بلوجين_دجانجو_دب_بلوكير": "pytest_django.plugin.DjangoDbBlocker",
    "بيتيست_دجانجو_بلوجين_دجانجو_دب_بلوكير_بلوك": "pytest_django.plugin.DjangoDbBlocker.block",
    "بيتيست_دجانجو_بلوجين_دجانجو_دب_بلوكير_ريستور": "pytest_django.plugin.DjangoDbBlocker.restore",
    "بيتيست_دجانجو_بلوجين_دجانجو_دب_بلوكير_ونبلوك": "pytest_django.plugin.DjangoDbBlocker.unblock",
    "بيتيست_دجانجو_بلوجين_فاليدات_دجانجو_يسولات_ابس": "pytest_django.plugin.validate_django_isolate_apps",
    "بيتيست_دجانجو_بلوجين_فاليدات_ورلس": "pytest_django.plugin.validate_urls",
    "بيتيست_دجانجو_دجانجو_كومبات_هل_دجانجو_ونيتيست": "pytest_django.django_compat.is_django_unittest",
    "بيتيست_دجانجو_رونير_تيست_رونير": "pytest_django.runner.TestRunner",
    "بيتيست_دجانجو_رونير_تيست_رونير_أضف_ارجومينتس": "pytest_django.runner.TestRunner.add_arguments",
    "بيتيست_دجانجو_رونير_تيست_رونير_شغّل_تيستس": "pytest_django.runner.TestRunner.run_tests",
    "بيتيست_دجانجو_فيكستوريس_دجانجو_اسيرت_نوم_كويريس": "pytest_django.fixtures.DjangoAssertNumQueries",
    "بيتيست_دجانجو_فيكستوريس_دجانجو_كابتور_عند_كوميت_كالباكس": "pytest_django.fixtures.DjangoCaptureOnCommitCallbacks",
    "بيتيست_دجانجو_فيكستوريس_سيتينجس": "pytest_django.fixtures.Settings",
    "بيتيست_دجانجو_فيكستوريس_فاليدات_دجانجو_دب": "pytest_django.fixtures.validate_django_db",
    "بيتيست_دجانجو_كسول_دجانجو_جلب_دجانجو_فيرسيون": "pytest_django.lazy_django.get_django_version",
    "بيتيست_دجانجو_كسول_دجانجو_دجانجو_سيتينجس_هل_كونفيجوريد": "pytest_django.lazy_django.django_settings_is_configured",
    "بيتيست_دجانجو_كسول_دجانجو_سكيب_يف_نو_دجانجو": "pytest_django.lazy_django.skip_if_no_django",
    "بيتيست_دجانجو_ليف_سيرفير_هيلبير_ليف_سيرفير": "pytest_django.live_server_helper.LiveServer",
    "بيتيست_دجانجو_ليف_سيرفير_هيلبير_ليف_سيرفير_إيقاف": "pytest_django.live_server_helper.LiveServer.stop",
    "بيتيست_دجانجو_ليف_سيرفير_هيلبير_ليف_سيرفير_بدء": "pytest_django.live_server_helper.LiveServer.start",
}

PYTEST_DJANGO_CONSTS = {
    "بيتيست_دجانجو_بلوجين_TYPE_تشيكينج": "pytest_django.plugin.TYPE_CHECKING",
    "بيتيست_دجانجو_بلوجين_بروجيكت_FOUND": "pytest_django.plugin.PROJECT_FOUND",
    "بيتيست_دجانجو_بلوجين_بروجيكت_NOT_FOUND": "pytest_django.plugin.PROJECT_NOT_FOUND",
    "بيتيست_دجانجو_بلوجين_بروجيكت_SCAN_ديسابليد": "pytest_django.plugin.PROJECT_SCAN_DISABLED",
    "بيتيست_دجانجو_بلوجين_سيتينجس_مودول_ENV": "pytest_django.plugin.SETTINGS_MODULE_ENV",
    "بيتيست_دجانجو_بلوجين_كونفيجوراتيون_ENV": "pytest_django.plugin.CONFIGURATION_ENV",
    "بيتيست_دجانجو_بلوجين_ينفاليد_تيمبلات_VARS_ENV": "pytest_django.plugin.INVALID_TEMPLATE_VARS_ENV",
    "بيتيست_دجانجو_دجانجو_كومبات_TYPE_تشيكينج": "pytest_django.django_compat.TYPE_CHECKING",
    "بيتيست_دجانجو_فيكستوريس_TYPE_تشيكينج": "pytest_django.fixtures.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_django', 'pytest_django.asserts', 'pytest_django.django_compat', 'pytest_django.fixtures', 'pytest_django.lazy_django', 'pytest_django.live_server_helper', 'pytest_django.plugin', 'pytest_django.runner']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_django)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DJANGO_HELP = [
    "# pytest_django - مكتبة pytest_django للغة APL",
]

_PYTEST_DJANGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_django_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DJANGO_CONSTS:
        return PYTEST_DJANGO_CONSTS[word]
    if word in PYTEST_DJANGO_FUNCS:
        return PYTEST_DJANGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DJANGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DJANGO_TOKEN.sub(_pytest_django_replace, text)
