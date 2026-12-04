"""مولّد تلقائياً — مكتبة mf2py لـ APL.

مكتبة mf2py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mf2py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MF2PY_FUNCS = {
    "مف_2_بي_بارس_بروبيرتي_تاريخ_ووقت": "mf2py.parse_property.datetime",
    "مف_2_بي_بارس_بروبيرتي_نص": "mf2py.parse_property.text",
    "مف_2_بي_بارس_بروبيرتي_ورل": "mf2py.parse_property.url",
    "مف_2_بي_بارس_بروبيرتي_يمبيديد": "mf2py.parse_property.embedded",
    "مف_2_بي_بارسير_بارس": "mf2py.parser.parse",
    "مف_2_بي_بارسير_بارسير": "mf2py.parser.Parser",
    "مف_2_بي_بارسير_بارسير_إلى_جسون": "mf2py.parser.Parser.to_json",
    "مف_2_بي_بارسير_بارسير_إلى_قاموس": "mf2py.parser.Parser.to_dict",
    "مف_2_بي_باكومبات_ابلي_روليس": "mf2py.backcompat.apply_rules",
    "مف_2_بي_باكومبات_روت": "mf2py.backcompat.root",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_نورماليز_تاريخ_ووقت": "mf2py.datetime_helpers.normalize_datetime",
    "مف_2_بي_تيمب_فيكسيس_رم_تيمبلاتيس": "mf2py.temp_fixes.rm_templates",
    "مف_2_بي_دوم_هيلبيرس_بارس_سركسيت": "mf2py.dom_helpers.parse_srcset",
    "مف_2_بي_دوم_هيلبيرس_تري_ورلجوين": "mf2py.dom_helpers.try_urljoin",
    "مف_2_بي_دوم_هيلبيرس_جلب_اتر": "mf2py.dom_helpers.get_attr",
    "مف_2_بي_دوم_هيلبيرس_جلب_تشيلدرين": "mf2py.dom_helpers.get_children",
    "مف_2_بي_دوم_هيلبيرس_جلب_ديسيندينتس": "mf2py.dom_helpers.get_descendents",
    "مف_2_بي_دوم_هيلبيرس_جلب_نص_كونتينت": "mf2py.dom_helpers.get_textContent",
    "مف_2_بي_دوم_هيلبيرس_جلب_يمج": "mf2py.dom_helpers.get_img",
    "مف_2_بي_قيمة_كلاس_باتيرن_تاريخ_ووقت": "mf2py.value_class_pattern.datetime",
    "مف_2_بي_قيمة_كلاس_باتيرن_نص": "mf2py.value_class_pattern.text",
    "مف_2_بي_مف_2_كلاسيس_روت": "mf2py.mf2_classes.root",
    "مف_2_بي_مف_2_كلاسيس_صفّي_كلاسيس": "mf2py.mf2_classes.filter_classes",
    "مف_2_بي_مف_2_كلاسيس_هل_بروبيرتي_كلاس": "mf2py.mf2_classes.is_property_class",
    "مف_2_بي_مف_2_كلاسيس_يملك_يمبيديد_كلاس": "mf2py.mf2_classes.has_embedded_class",
    "مف_2_بي_مف_هيلبيرس_جلب_ورل": "mf2py.mf_helpers.get_url",
    "مف_2_بي_مف_هيلبيرس_ونورديريد_قائمة": "mf2py.mf_helpers.unordered_list",
    "مف_2_بي_ميتافورماتس_بارس": "mf2py.metaformats.parse",
    "مف_2_بي_يمبليد_بروبيرتيس_اسم": "mf2py.implied_properties.name",
    "مف_2_بي_يمبليد_بروبيرتيس_فوتو": "mf2py.implied_properties.photo",
    "مف_2_بي_يمبليد_بروبيرتيس_ورل": "mf2py.implied_properties.url",
}

MF2PY_CONSTS = {
    "مف_2_بي_بارس_بروبيرتي_TIME_RE": "mf2py.parse_property.TIME_RE",
    "مف_2_بي_بارس_بروبيرتي_تاريخ_ووقت_RE": "mf2py.parse_property.DATETIME_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_AMPM_RE": "mf2py.datetime_helpers.AMPM_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_DATE_RE": "mf2py.datetime_helpers.DATE_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_SEC_RE": "mf2py.datetime_helpers.SEC_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_TIME_RE": "mf2py.datetime_helpers.TIME_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_تاريخ_ووقت_RE": "mf2py.datetime_helpers.DATETIME_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_تيميزون_RE": "mf2py.datetime_helpers.TIMEZONE_RE",
    "مف_2_بي_تاريخ_ووقت_هيلبيرس_راوتيم_RE": "mf2py.datetime_helpers.RAWTIME_RE",
    "مف_2_بي_قيمة_كلاس_باتيرن_DATE_RE": "mf2py.value_class_pattern.DATE_RE",
    "مف_2_بي_قيمة_كلاس_باتيرن_TIME_RE": "mf2py.value_class_pattern.TIME_RE",
    "مف_2_بي_قيمة_كلاس_باتيرن_تاريخ_ووقت_RE": "mf2py.value_class_pattern.DATETIME_RE",
    "مف_2_بي_قيمة_كلاس_باتيرن_تيميزون_RE": "mf2py.value_class_pattern.TIMEZONE_RE",
}

IMPORT_MODULES = ['mf2py', 'mf2py.backcompat', 'mf2py.datetime_helpers', 'mf2py.dom_helpers', 'mf2py.implied_properties', 'mf2py.metaformats', 'mf2py.mf2_classes', 'mf2py.mf_helpers', 'mf2py.parse_property', 'mf2py.parser', 'mf2py.temp_fixes', 'mf2py.value_class_pattern']
IMPORT_CHECK = r"(?<![\w.])(?:mf2py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MF2PY_HELP = [
    "# mf2py - مكتبة mf2py للغة APL",
]

_MF2PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mf2py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MF2PY_CONSTS:
        return MF2PY_CONSTS[word]
    if word in MF2PY_FUNCS:
        return MF2PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MF2PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MF2PY_TOKEN.sub(_mf2py_replace, text)
