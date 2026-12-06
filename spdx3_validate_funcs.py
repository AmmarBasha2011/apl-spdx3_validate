"""مولّد تلقائياً — مكتبة spdx3_validate لـ APL.

مكتبة spdx3_validate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spdx3_validate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPDX3_VALIDATE_FUNCS = {
    "سبدكس_3_فاليدات_سبدكس_فيرسيونس_جد_فيرسيون": "spdx3_validate.spdx_versions.find_version",
    "سبدكس_3_فاليدات_سبدكس_فيرسيونس_جلب_3_0_0_يمبورتس": "spdx3_validate.spdx_versions.get_3_0_0_imports",
    "سبدكس_3_فاليدات_سبدكس_فيرسيونس_جلب_3_0_1_يمبورتس": "spdx3_validate.spdx_versions.get_3_0_1_imports",
    "سبدكس_3_فاليدات_سبدكس_فيرسيونس_سبدكس_فيرسيون": "spdx3_validate.spdx_versions.SpdxVersion",
    "سبدكس_3_فاليدات_كور_اقرأ_لوكاتيون": "spdx3_validate.core.read_location",
    "سبدكس_3_فاليدات_كور_تشيك_جراف": "spdx3_validate.core.check_graph",
    "سبدكس_3_فاليدات_كور_حمّل_فاليداتيون_بيانات": "spdx3_validate.core.load_validation_data",
    "سبدكس_3_فاليدات_كور_دوكومينت": "spdx3_validate.core.Document",
    "سبدكس_3_فاليدات_كور_دوكومينت_حمّل": "spdx3_validate.core.Document.load",
    "سبدكس_3_فاليدات_كور_دوكومينت_فروم_نص": "spdx3_validate.core.Document.from_text",
    "سبدكس_3_فاليدات_كور_ديريفيس_فروم": "spdx3_validate.core.derives_from",
    "سبدكس_3_فاليدات_كور_سبدكس_فاليدات_خطأ": "spdx3_validate.core.SpdxValidateError",
    "سبدكس_3_فاليدات_كور_ستشيما_فاليداتور": "spdx3_validate.core.schema_validator",
    "سبدكس_3_فاليدات_كور_فاليدات": "spdx3_validate.core.validate",
    "سبدكس_3_فاليدات_كور_فاليداتيون_خطأ": "spdx3_validate.core.ValidationError",
    "سبدكس_3_فاليدات_كور_فاليداتيون_نتيجة": "spdx3_validate.core.ValidationResult",
    "سبدكس_3_فاليدات_كور_ونكنون_فيرسيون_خطأ": "spdx3_validate.core.UnknownVersionError",
    "سبدكس_3_فاليدات_مين_برينت_ستشيما_خطأ": "spdx3_validate.main.print_schema_error",
    "سبدكس_3_فاليدات_مين_تكرار_فاليداتيون_يرورس": "spdx3_validate.main.iter_validation_errors",
    "سبدكس_3_فاليدات_مين_حمّل_كلي_دوكومينت": "spdx3_validate.main.load_cli_document",
    "سبدكس_3_فاليدات_مين_سبدكس_3_فاليدات": "spdx3_validate.main.spdx3validate",
    "سبدكس_3_فاليدات_مين_مين": "spdx3_validate.main.main",
}

SPDX3_VALIDATE_CONSTS = {
    "سبدكس_3_فاليدات_فيرسيون_فيرسيون": "spdx3_validate.version.VERSION",
    "سبدكس_3_فاليدات_مين_فيرسيون": "spdx3_validate.main.VERSION",
}

IMPORT_MODULES = ['spdx3_validate', 'spdx3_validate.core', 'spdx3_validate.main', 'spdx3_validate.spdx_versions', 'spdx3_validate.version']
IMPORT_CHECK = r"(?<![\w.])(?:spdx3_validate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPDX3_VALIDATE_HELP = [
    "# spdx3_validate - مكتبة spdx3_validate للغة APL",
]

_SPDX3_VALIDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spdx3_validate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPDX3_VALIDATE_CONSTS:
        return SPDX3_VALIDATE_CONSTS[word]
    if word in SPDX3_VALIDATE_FUNCS:
        return SPDX3_VALIDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPDX3_VALIDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPDX3_VALIDATE_TOKEN.sub(_spdx3_validate_replace, text)
