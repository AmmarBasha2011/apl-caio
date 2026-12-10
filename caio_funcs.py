"""مولّد تلقائياً — مكتبة caio لـ APL.

مكتبة caio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية caio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAIO_FUNCS = {
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس": "caio.asyncio_base.AsyncioContextBase",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_أغلق": "caio.asyncio_base.AsyncioContextBase.close",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_اقرأ": "caio.asyncio_base.AsyncioContextBase.read",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_اكتب": "caio.asyncio_base.AsyncioContextBase.write",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_سوبميت": "caio.asyncio_base.AsyncioContextBase.submit",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_فدسينك": "caio.asyncio_base.AsyncioContextBase.fdsync",
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_فسينك": "caio.asyncio_base.AsyncioContextBase.fsync",
    "كيو_بيثون_يو_اسينسيو_اسينسيو_كونتيكست": "caio.python_aio_asyncio.AsyncioContext",
    "كيو_بيثون_يو_كونتيكست": "caio.python_aio.Context",
    "كيو_بيثون_يو_كونتيكست_أغلق": "caio.python_aio.Context.close",
    "كيو_بيثون_يو_كونتيكست_حالة": "caio.python_aio.ContextState",
    "كيو_بيثون_يو_كونتيكست_سوبميت": "caio.python_aio.Context.submit",
    "كيو_بيثون_يو_كونتيكست_كانسيل": "caio.python_aio.Context.cancel",
    "كيو_بيثون_يو_وب_كود": "caio.python_aio.OpCode",
    "كيو_بيثون_يو_وبيراتيون": "caio.python_aio.Operation",
    "كيو_بيثون_يو_وبيراتيون_اقرأ": "caio.python_aio.Operation.read",
    "كيو_بيثون_يو_وبيراتيون_اكتب": "caio.python_aio.Operation.write",
    "كيو_بيثون_يو_وبيراتيون_جلب_قيمة": "caio.python_aio.Operation.get_value",
    "كيو_بيثون_يو_وبيراتيون_ضبط_رد_نداء": "caio.python_aio.Operation.set_callback",
    "كيو_بيثون_يو_وبيراتيون_فدسينك": "caio.python_aio.Operation.fdsync",
    "كيو_بيثون_يو_وبيراتيون_فسينك": "caio.python_aio.Operation.fsync",
    "كيو_ثريد_يو_اسينسيو_اسينسيو_كونتيكست": "caio.thread_aio_asyncio.AsyncioContext",
    "كيو_لينوكس_ورينج_اسينسيو_اسينسيو_كونتيكست": "caio.linux_uring_asyncio.AsyncioContext",
    "كيو_لينوكس_يو_اسينسيو_اسينسيو_كونتيكست": "caio.linux_aio_asyncio.AsyncioContext",
    "كيو_مجرد_مجرد_كونتيكست": "caio.abstract.AbstractContext",
    "كيو_مجرد_مجرد_كونتيكست_سوبميت": "caio.abstract.AbstractContext.submit",
    "كيو_مجرد_مجرد_كونتيكست_كانسيل": "caio.abstract.AbstractContext.cancel",
    "كيو_مجرد_مجرد_وبيراتيون": "caio.abstract.AbstractOperation",
    "كيو_مجرد_مجرد_وبيراتيون_اقرأ": "caio.abstract.AbstractOperation.read",
    "كيو_مجرد_مجرد_وبيراتيون_اكتب": "caio.abstract.AbstractOperation.write",
    "كيو_مجرد_مجرد_وبيراتيون_جلب_قيمة": "caio.abstract.AbstractOperation.get_value",
    "كيو_مجرد_مجرد_وبيراتيون_ضبط_رد_نداء": "caio.abstract.AbstractOperation.set_callback",
    "كيو_مجرد_مجرد_وبيراتيون_فدسينك": "caio.abstract.AbstractOperation.fdsync",
    "كيو_مجرد_مجرد_وبيراتيون_فسينك": "caio.abstract.AbstractOperation.fsync",
}

CAIO_CONSTS = {
    "كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_MAX_ريكويستس_افتراضي": "caio.asyncio_base.AsyncioContextBase.MAX_REQUESTS_DEFAULT",
    "كيو_بيثون_يو_كونتيكست_MAX_POOL_SIZE": "caio.python_aio.Context.MAX_POOL_SIZE",
    "كيو_بيثون_يو_كونتيكست_حالة_OPEN": "caio.python_aio.ContextState.OPEN",
    "كيو_بيثون_يو_كونتيكست_حالة_كلوسيد": "caio.python_aio.ContextState.CLOSED",
    "كيو_بيثون_يو_كونتيكست_حالة_كلوسينج": "caio.python_aio.ContextState.CLOSING",
    "كيو_بيثون_يو_ناتيف_PREAD_بوريت": "caio.python_aio.NATIVE_PREAD_PWRITE",
    "كيو_بيثون_يو_وب_كود_FSYNC": "caio.python_aio.OpCode.FSYNC",
    "كيو_بيثون_يو_وب_كود_NOOP": "caio.python_aio.OpCode.NOOP",
    "كيو_بيثون_يو_وب_كود_READ": "caio.python_aio.OpCode.READ",
    "كيو_بيثون_يو_وب_كود_WRITE": "caio.python_aio.OpCode.WRITE",
    "كيو_بيثون_يو_وب_كود_فدسينك": "caio.python_aio.OpCode.FDSYNC",
    "كيو_ثريد_يو_اسينسيو_اسينسيو_كونتيكست_MAX_ريكويستس_افتراضي": "caio.thread_aio_asyncio.AsyncioContext.MAX_REQUESTS_DEFAULT",
    "كيو_لينوكس_ورينج_اسينسيو_سقبول_الويد": "caio.linux_uring_asyncio.SQPOLL_ALLOWED",
    "كيو_لينوكس_ورينج_سقبول_الويد": "caio.linux_uring.SQPOLL_ALLOWED",
}

IMPORT_MODULES = ['caio', 'caio.abstract', 'caio.asyncio_base', 'caio.linux_aio_asyncio', 'caio.linux_uring', 'caio.linux_uring_asyncio', 'caio.python_aio', 'caio.python_aio_asyncio', 'caio.thread_aio_asyncio']
IMPORT_CHECK = r"(?<![\w.])(?:caio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAIO_HELP = [
    "# caio - مكتبة caio للغة APL",
]

_CAIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _caio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAIO_CONSTS:
        return CAIO_CONSTS[word]
    if word in CAIO_FUNCS:
        return CAIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAIO_TOKEN.sub(_caio_replace, text)
