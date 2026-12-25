from functools import cache

def ltr(value, __nexel__):
    __nexel__.bdi(f"{value}", dir="ltr")

@cache
def detail_why_nexelpy(view, lang="en"):
    x = view
    if lang == "fa":
        with x.details(Class="mb=1rem", dir="rtl"):
            with x.summary(Class="neu=3 p=1rem"):
                x.span("چرا به ")
                ltr("NexelPy", __nexel__=x)
                x.span(" اعتماد کنیم؟")
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0"):
                with x.p(Class="mb=1rem"):
                    x.span("انتخاب ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" به معنای شروع از صفر نیست. ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" روی ")
                    ltr("Starlette", __nexel__=x)
                    x.span(" و زیرساخت ")
                    ltr("ASGI", __nexel__=x)
                    x.span(" آن ساخته شده و در کنار آن، ابزارهایی برای تعریف مسیرها، ساخت ")
                    ltr("View", __nexel__=x)
                    x.span("، مدیریت فایل‌ها و توسعهٔ پروژه در اختیار می‌گذارد.")
                with x.p(Class="mb=1.5rem"):
                    ltr("Starlette", __nexel__=x)
                    x.span(" لایهٔ وب زیرین را فراهم می‌کند و ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" جریان کاری و ابزارهای خودش را روی آن می‌سازد. نتیجه این است که هم به زیرساخت ")
                    ltr("Starlette", __nexel__=x)
                    x.span(" دسترسی داری و هم امکانات اختصاصی ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" را در همان پروژه استفاده می‌کنی.")
                x.h3("حداقل کار در زمان اجرا", Class="t-color=slate-18 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("یکی از اهداف اصلی ما عملکرد برنامه است. هر کاری که بتواند از قبل انجام شود، تا حد امکان از مسیر پردازش هر درخواست بیرون می‌آید و به زمان راه‌اندازی برنامه منتقل می‌شود؛ نه اینکه برای هر درخواست دوباره تکرار شود.")
                with x.p(Class="mb=1.5rem"):
                    x.span("هستهٔ ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" طوری طراحی شده که پردازش غیرضروری در زمان اجرا را کم کند. هدف این است که هزینهٔ خود فریمورک در هر درخواست تا حد ممکن نزدیک به اجرای مستقیم همان برنامه روی ")
                    ltr("Starlette", __nexel__=x)
                    x.span(" بماند و امکانات ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" به کار تکراری در هر درخواست وابسته نباشند.")
                x.h4("چه چیزهایی قبل از پردازش درخواست‌ها آماده می‌شوند؟", Class="t-color=slate-18 t-size=1.15rem mt=1.5rem mb=0.75rem")
                with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                    with x.li():
                        x.span("کشف و ثبت خودکار مسیرها: فایل‌های پروژه برای پیدا کردن ")
                        ltr("Route", __nexel__=x)
                        x.span("ها و هوک‌های چرخهٔ عمر اسکن می‌شوند.")
                    with x.li():
                        x.span("تولید خروجی ")
                        ltr("Nextyle", __nexel__=x)
                        x.span(" و ")
                        ltr("Nexcript", __nexel__=x)
                        x.span(": کد ")
                        ltr("CSS", __nexel__=x)
                        x.span(" و ")
                        ltr("JavaScript/TypeScript", __nexel__=x)
                        x.span(" در مرحلهٔ آماده‌سازی پروژه کامپایل می‌شود، نه در هر درخواست.")
                    x.li("کشف ساختار پروژه و مسیرها: منابع و مسیرهای موردنیاز در زمان راه‌اندازی آماده می‌شوند.")
                    with x.li():
                        x.span("ابزارهای ")
                        ltr("QuickDesign", __nexel__=x)
                        x.span(" و ")
                        ltr("NTG", __nexel__=x)
                        x.span(" هم می‌توانند خروجی‌های خود را در همین مرحلهٔ آماده‌سازی بسازند.")
                x.h3("آزادی در انتخاب معماری", Class="t-color=slate-18 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1.5rem"):
                    ltr("NexelPy", __nexel__=x)
                    x.span(" معماری واحدی را به همهٔ پروژه‌ها تحمیل نمی‌کند. تیم تو می‌تواند ساختار و الگوهای معماری متناسب با اندازه، نیازها و پیچیدگی پروژه را انتخاب کند.")
                with x.h3(Class="t-color=slate-18 t-size=1.35rem mt=1.5rem mb=0.75rem"):
                    x.span("چرا ")
                    ltr("NexelPy", __nexel__=x)
                    x.span("؟")
                with x.p(Class="mb=1rem"):
                    ltr("NexelPy", __nexel__=x)
                    x.span(" ابزارهای بخش‌های مختلف توسعهٔ وب را در یک پروژهٔ ")
                    ltr("Python", __nexel__=x)
                    x.span(" کنار هم قرار می‌دهد: تعریف ")
                    ltr("Route", __nexel__=x)
                    x.span(" و ساخت ")
                    ltr("View", __nexel__=x)
                    x.span("، تولید ")
                    ltr("CSS", __nexel__=x)
                    x.span(" با ")
                    ltr("Nextyle", __nexel__=x)
                    x.span("، تولید ")
                    ltr("JavaScript", __nexel__=x)
                    x.span(" و ")
                    ltr("TypeScript", __nexel__=x)
                    x.span(" با ")
                    ltr("Nexcript", __nexel__=x)
                    x.span("، تعامل‌های مرورگر با ")
                    ltr("QuickEvent", __nexel__=x)
                    x.span("، استایل ")
                    ltr("utility-first", __nexel__=x)
                    x.span(" با ")
                    ltr("QuickDesign", __nexel__=x)
                    x.span(" و نوشتن صفحه‌ها با ")
                    ltr("NTG", __nexel__=x)
                    x.span(".")
                with x.p(Class="mb=1rem"):
                    x.span("اگر می‌خواهی این ابزارها در یک جریان کاری واحد کنار هم کار کنند و بخش زیادی از توسعه را با ")
                    ltr("Python", __nexel__=x)
                    x.span(" مدیریت کنی، ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" ارزش بررسی دارد. هر ابزار قابلیت‌های مشخص خودش را دارد و جزئیات آن در مستندات آمده است.")
                with x.p():
                    x.b("یک پروژه، یک زبان، و ابزارهایی که برای کار با هم طراحی شده‌اند.")
    else:
        with x.details(Class="mb=1rem"):
            x.summary("Why Trust NexelPy?", Class="neu=3 p=1rem")
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0 "):
                with x.p(Class="mb=1rem"):
                    x.span("Choosing NexelPy does not mean starting from scratch. NexelPy is built on ")
                    x.b("Starlette")
                    x.span(" and uses its ASGI foundation. On top of it, NexelPy provides tools for defining routes, building views, managing project files, and developing the application.")
                with x.p(Class="mb=1.5rem"):
                    x.span("Starlette provides the underlying web layer, while NexelPy builds its own workflow and tools on top of it. That gives you access to Starlette’s infrastructure alongside NexelPy’s own features.")
                x.h3("Minimal runtime work", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("One of our main design concerns is application performance. Wherever possible, work that can be done ahead of time is moved out of the request-handling path and into application startup instead of being repeated for every request.")
                with x.p(Class="mb=1.5rem"):
                    x.span("NexelPy’s core is designed to minimize unnecessary runtime processing. The goal is for the framework’s own work during a request to stay as close as possible to running the same application directly on Starlette, without making NexelPy features depend on repeated work for every request.")
                x.h4("What is prepared before requests are handled?", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.15rem mt=1.5rem mb=0.75rem")
                with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                    x.li("Automatic route discovery and registration: project files are scanned to find and register routes and lifecycle hooks.")
                    x.li("Nextyle and Nexcript output generation: CSS and JavaScript/TypeScript are compiled during project preparation, not regenerated for every request.")
                    x.li("Project structure and path discovery: required resources and paths are prepared at startup, keeping avoidable repeated work out of request handling.")
                    x.li("QuickDesign and NTG can also generate their outputs during the same preparation phase.")
                x.h3("Freedom to choose your architecture", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1.5rem"):
                    x.span("NexelPy does not impose a single architecture on every project. Your team can choose the structure and architectural patterns that fit the project’s size, needs, and complexity.")
                x.h3("Why choose NexelPy?", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("NexelPy brings together tools for different parts of web development in one Python project: defining routes and building views, generating CSS with ")
                    x.b("Nextyle")
                    x.span(", generating JavaScript and TypeScript with ")
                    x.b("Nexcript")
                    x.span(", describing browser interactions with ")
                    x.b("QuickEvent")
                    x.span(", utility-first styling with ")
                    x.b("QuickDesign")
                    x.span(", and authoring pages with ")
                    x.b("NTG")
                    x.span(".")
                with x.p(Class="mb=1rem"):
                    x.span("If you want these tools to work together in one workflow and prefer to manage much of your development through Python, NexelPy is worth exploring. Each tool has a focused set of capabilities, covered in detail in the documentation.")
                with x.p():
                    x.b("One project, one language, and tools designed to work together.")
    return x
