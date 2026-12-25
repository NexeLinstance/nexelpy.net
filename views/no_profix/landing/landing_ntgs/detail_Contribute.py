from functools import cache

def ltr(value, __nexel__):
    __nexel__.bdi(f"{value}", dir="ltr")

@cache
def detail_Contribute(view, lang="en"):
    x = view
    if lang == "fa":
        with x.details(Class="mb=1rem", dir="rtl"):
            with x.summary(Class="neu=3 p=1rem"):
                x.span("مشارکت در ")
                ltr("NexelPy", __nexel__=x)
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0"):
                with x.p(Class="mb=1rem"):
                    x.span("چیزی ساختی که دیگران هم می‌توانند از آن استفاده کنند؟ یک دکمهٔ قابل تنظیم برای پروژه‌ات؟ یک فرم، نوبار یا کارت محصول که داده را از دیتابیس می‌گیرد؟ شاید یک سیستم احراز هویت، ابزار ")
                    ltr("SEO", __nexel__=x)
                    x.span(" یا حتی یک اپلیکیشن کامل؟ آن را به یک ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" تبدیل کن و با جامعهٔ ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" به اشتراک بگذار.")
                with x.p(Class="mb=1.5rem"):
                    x.span("نوشتن یک ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" می‌تواند به سادگی نوشتن یک تابع ")
                    ltr("Python", __nexel__=x)
                    x.span(" باشد. به‌جای ساختن دوبارهٔ یک قابلیت در پروژه‌های مختلف، آن را به ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" قابل استفادهٔ مجدد تبدیل کن و هر جا لازم داشتی ببر. معماری ")
                    ltr("View", __nexel__=x)
                    x.span(" در ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" طوری طراحی شده که بتوانی پوشهٔ ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" را بین پروژه‌ها منتقل کنی و همان کد را دوباره استفاده کنی.")
                x.h3("از یک کامپوننت کوچک تا یک اپلیکیشن کامل", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    ltr("Plugin", __nexel__=x)
                    x.span("ها محدود به المان‌های کوچک صفحه نیستند. تقریباً هر قابلیتی را می‌توانی بسته‌بندی کنی:")
                with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                    x.li("دکمه‌ها و کامپوننت‌های رابط کاربری با استایل و گزینه‌های قابل تنظیم")
                    x.li("فرم‌ها، کارت‌ها، نوبارها، فوترها و بخش‌های کامل صفحه")
                    with x.li():
                        ltr("View", __nexel__=x)
                        x.span("های کامل، صفحه‌های کاربردی یا حتی اپلیکیشن‌های مستقل")
                    x.li("کامپوننت‌هایی که داده را از دیتابیس می‌گیرند و محتوا می‌سازند")
                    x.li("ابزارهای سمت سرور مثل احراز هویت و مدیریت داده")
                    with x.li():
                        x.span("قابلیت‌های سمت کلاینت، از تعامل صفحه تا ابزارهای ")
                        ltr("SEO", __nexel__=x)
                    with x.li():
                        x.span("ابزارهای امنیتی یا هر قابلیت دیگری که برای پروژه‌های ")
                        ltr("NexelPy", __nexel__=x)
                        x.span(" ساخته‌ای")
                with x.p(Class="mb=1.5rem"):
                    x.span("یک ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" می‌تواند قابلیت سمت سرور، سمت کلاینت یا هر دو را ارائه بدهد. دامنهٔ آن را خودت انتخاب می‌کنی: از یک تابع کوچک تا مجموعه‌ای از قابلیت‌ها برای یک پروژهٔ بزرگ.")
                x.h3("از پروژهٔ خودت شروع کن", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    ltr("Plugin", __nexel__=x)
                    x.span(" لازم نیست از روز اول برای همه ساخته شود. ممکن است آن را برای حل مشکلی در پروژهٔ خودت بسازی. اگر قابل استفادهٔ مجدد بود، همان کد را به پروژه‌های دیگر ببر یا منتشرش کن تا دیگران هم استفاده کنند.")
                with x.p(Class="mb=1.5rem"):
                    x.span("هر پروژه می‌تواند فرصتی برای ساختن چیزی قابل اشتراک باشد. و هر ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" که منتشر می‌کنی می‌تواند نقطهٔ شروع پروژهٔ بعدی یک توسعه‌دهندهٔ دیگر باشد.")
                x.h3("Plugin خود را منتشر کن", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("وقتی ")
                    ltr("Plugin", __nexel__=x)
                    x.span(" آماده شد، یک نام برایش انتخاب کن و یک ")
                    ltr("README", __nexel__=x)
                    x.span(" بنویس که توضیح دهد چه کاری انجام می‌دهد، چطور استفاده می‌شود و چه گزینه‌هایی دارد. سپس آن را منتشر کن تا دیگران پیدا کنند و در پروژه‌هایشان استفاده کنند.")
                with x.p(Class="mb=1rem"):
                    x.b("یک بار بساز. در پروژه‌هایت دوباره استفاده کن. با جامعه به اشتراک بگذار.")
                with x.p():
                    x.span("ایدهٔ بعدی تو می‌تواند به ابزاری تبدیل شود که توسعه‌دهنده‌های دیگر در پروژه‌های ")
                    ltr("NexelPy", __nexel__=x)
                    x.span(" خود به آن تکیه کنند.")
    else:
        with x.details(Class="mb=1rem"):
            x.summary("Contribute to NexelPy", Class="neu=3 p=1rem")
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0"):
                with x.p(Class="mb=1rem"):
                    x.span("Built something others could use? A configurable button for your project? A form, navbar, or product card that pulls data from a database? Maybe an authentication system, an SEO tool, or even a complete application? Turn it into a plugin and share it with the NexelPy community.")
                with x.p(Class="mb=1.5rem"):
                    x.span("Writing a plugin can be as simple as writing a Python function. Instead of rebuilding the same features across different projects, package them as reusable plugins and bring them wherever you need them. NexelPy’s View architecture is designed so you can move a plugin folder between projects and reuse the same code.")
                x.h3("From a small component to a complete application", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("Plugins are not limited to small page elements. You can package almost any feature you build into something reusable, such as:")
                with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                    x.li("Buttons and UI components with customizable styles and options")
                    x.li("Forms, cards, navbars, footers, and complete page sections")
                    x.li("Full views, functional pages, or even standalone applications")
                    x.li("Components that fetch data from a database and build content from it")
                    x.li("Server-side tools, including authentication and data management")
                    x.li("Client-side features, from page interactions to SEO tools")
                    x.li("Security tools—or any other capability you have built for NexelPy projects")
                with x.p(Class="mb=1.5rem"):
                    x.span("A plugin can provide server-side functionality, client-side features, or both. You choose its scope: from a small function to a collection of features for a larger project.")
                x.h3("Start with your own project", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("Your plugin does not have to be built for everyone from day one. You might create it to solve a problem in your own project. If it can be reused, take that same code to other projects—or publish it so others can use it too.")
                with x.p(Class="mb=1.5rem"):
                    x.span("Every project can become an opportunity to create something shareable. And every plugin you publish could be the starting point for another developer’s next project.")
                x.h3("Publish your plugin", Class="t-color=slate-18 dark:t-color=slate-8 t-size=1.35rem mt=1.5rem mb=0.75rem")
                with x.p(Class="mb=1rem"):
                    x.span("When your plugin is ready, choose a name for it on the website and write a README explaining what it does, how to use it, and which options it provides. Then publish it so others can find it and use it in their projects.")
                with x.p(Class="mb=1rem"):
                    x.b("Build it once. Reuse it across your projects. Share it with the community.")
                with x.p():
                    x.span("Your next idea could become a tool that other developers rely on in their own NexelPy projects.")
    return x
