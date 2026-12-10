# مكتبة caio للغة APL

مكتبة caio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `caio`.

## التثبيت

```
عمار مكتبة تحميل caio
```

أو من داخل مشروعك:

```apl
استورد caio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `caio`، فلازم تكون متسطبة:

```
pip install caio
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 34، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس` | `caio.asyncio_base.AsyncioContextBase` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_أغلق` | `caio.asyncio_base.AsyncioContextBase.close` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_اقرأ` | `caio.asyncio_base.AsyncioContextBase.read` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_اكتب` | `caio.asyncio_base.AsyncioContextBase.write` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_سوبميت` | `caio.asyncio_base.AsyncioContextBase.submit` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_فدسينك` | `caio.asyncio_base.AsyncioContextBase.fdsync` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_فسينك` | `caio.asyncio_base.AsyncioContextBase.fsync` | دالة |
| `كيو_بيثون_يو_اسينسيو_اسينسيو_كونتيكست` | `caio.python_aio_asyncio.AsyncioContext` | دالة |
| `كيو_بيثون_يو_كونتيكست` | `caio.python_aio.Context` | دالة |
| `كيو_بيثون_يو_كونتيكست_أغلق` | `caio.python_aio.Context.close` | دالة |
| `كيو_بيثون_يو_كونتيكست_حالة` | `caio.python_aio.ContextState` | دالة |
| `كيو_بيثون_يو_كونتيكست_سوبميت` | `caio.python_aio.Context.submit` | دالة |
| `كيو_بيثون_يو_كونتيكست_كانسيل` | `caio.python_aio.Context.cancel` | دالة |
| `كيو_بيثون_يو_وب_كود` | `caio.python_aio.OpCode` | دالة |
| `كيو_بيثون_يو_وبيراتيون` | `caio.python_aio.Operation` | دالة |
| `كيو_بيثون_يو_وبيراتيون_اقرأ` | `caio.python_aio.Operation.read` | دالة |
| `كيو_بيثون_يو_وبيراتيون_اكتب` | `caio.python_aio.Operation.write` | دالة |
| `كيو_بيثون_يو_وبيراتيون_جلب_قيمة` | `caio.python_aio.Operation.get_value` | دالة |
| `كيو_بيثون_يو_وبيراتيون_ضبط_رد_نداء` | `caio.python_aio.Operation.set_callback` | دالة |
| `كيو_بيثون_يو_وبيراتيون_فدسينك` | `caio.python_aio.Operation.fdsync` | دالة |
| `كيو_بيثون_يو_وبيراتيون_فسينك` | `caio.python_aio.Operation.fsync` | دالة |
| `كيو_ثريد_يو_اسينسيو_اسينسيو_كونتيكست` | `caio.thread_aio_asyncio.AsyncioContext` | دالة |
| `كيو_لينوكس_ورينج_اسينسيو_اسينسيو_كونتيكست` | `caio.linux_uring_asyncio.AsyncioContext` | دالة |
| `كيو_لينوكس_يو_اسينسيو_اسينسيو_كونتيكست` | `caio.linux_aio_asyncio.AsyncioContext` | دالة |
| `كيو_مجرد_مجرد_كونتيكست` | `caio.abstract.AbstractContext` | دالة |
| `كيو_مجرد_مجرد_كونتيكست_سوبميت` | `caio.abstract.AbstractContext.submit` | دالة |
| `كيو_مجرد_مجرد_كونتيكست_كانسيل` | `caio.abstract.AbstractContext.cancel` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون` | `caio.abstract.AbstractOperation` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_اقرأ` | `caio.abstract.AbstractOperation.read` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_اكتب` | `caio.abstract.AbstractOperation.write` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_جلب_قيمة` | `caio.abstract.AbstractOperation.get_value` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_ضبط_رد_نداء` | `caio.abstract.AbstractOperation.set_callback` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_فدسينك` | `caio.abstract.AbstractOperation.fdsync` | دالة |
| `كيو_مجرد_مجرد_وبيراتيون_فسينك` | `caio.abstract.AbstractOperation.fsync` | دالة |
| `كيو_اسينسيو_أساس_اسينسيو_كونتيكست_أساس_MAX_ريكويستس_افتراضي` | `caio.asyncio_base.AsyncioContextBase.MAX_REQUESTS_DEFAULT` | ثابت |
| `كيو_بيثون_يو_كونتيكست_MAX_POOL_SIZE` | `caio.python_aio.Context.MAX_POOL_SIZE` | ثابت |
| `كيو_بيثون_يو_كونتيكست_حالة_OPEN` | `caio.python_aio.ContextState.OPEN` | ثابت |
| `كيو_بيثون_يو_كونتيكست_حالة_كلوسيد` | `caio.python_aio.ContextState.CLOSED` | ثابت |
| `كيو_بيثون_يو_كونتيكست_حالة_كلوسينج` | `caio.python_aio.ContextState.CLOSING` | ثابت |
| `كيو_بيثون_يو_ناتيف_PREAD_بوريت` | `caio.python_aio.NATIVE_PREAD_PWRITE` | ثابت |
| `كيو_بيثون_يو_وب_كود_FSYNC` | `caio.python_aio.OpCode.FSYNC` | ثابت |
| `كيو_بيثون_يو_وب_كود_NOOP` | `caio.python_aio.OpCode.NOOP` | ثابت |
| `كيو_بيثون_يو_وب_كود_READ` | `caio.python_aio.OpCode.READ` | ثابت |
| `كيو_بيثون_يو_وب_كود_WRITE` | `caio.python_aio.OpCode.WRITE` | ثابت |
| `كيو_بيثون_يو_وب_كود_فدسينك` | `caio.python_aio.OpCode.FDSYNC` | ثابت |
| `كيو_ثريد_يو_اسينسيو_اسينسيو_كونتيكست_MAX_ريكويستس_افتراضي` | `caio.thread_aio_asyncio.AsyncioContext.MAX_REQUESTS_DEFAULT` | ثابت |
| `كيو_لينوكس_ورينج_اسينسيو_سقبول_الويد` | `caio.linux_uring_asyncio.SQPOLL_ALLOWED` | ثابت |
| `كيو_لينوكس_ورينج_سقبول_الويد` | `caio.linux_uring.SQPOLL_ALLOWED` | ثابت |
