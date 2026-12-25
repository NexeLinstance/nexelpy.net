from functools import cache

@cache
def plugin_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="plugin-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/Plugin-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#plugin-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("Plugin؛ قطعه‌ای از اپ که هر جا بخواهی ظاهر می‌شود", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("هر اپلیکیشن واقعی از بخش‌های تکراری ساخته می‌شود: نوبار، فوتر، منو، کارت، فرم ورود و ده‌ها قطعهٔ دیگر که نباید در هر صفحه از نو نوشته شوند. ")
                        x.b("Plugin")
                        x.span(" در NexelPy دقیقاً برای همین لحظه ساخته شده است: یک قطعهٔ مستقل از رابط کاربری و منطق که آن را یک بار می‌سازی و در هر جای پروژه import می‌کنی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("هر Plugin یک ")
                        x.b("PluginBuilder")
                        x.span(" است؛ یعنی مثل یک صفحهٔ کوچک، تگ‌های HTML، فایل‌های head، کوکی‌ها و حتی مقدارهای بازگشتی خودش را دارد. وقتی آن را با ")
                        x.b("importPlugin")
                        x.span(" وارد یک View می‌کنی، NexelPy بدنه‌اش را در جای درست قرار می‌دهد، assetهای head را با صفحه ادغام می‌کند و اگر چیزی return کرده باشد، همان را در اختیار والد می‌گذارد.")
                    x.h4("چرا Plugin را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("یک بار بساز، همه‌جا استفاده کن؛ بدون کپی‌پیست و بدون تکرار.")
                        x.li("هر Plugin می‌تواند async باشد و داده‌های خودش را از دیتابیس یا API بگیرد.")
                        x.li("head و assetهایش هنگام import با صفحه ادغام می‌شوند؛ CSS و JS تکراری نداریم.")
                        x.li("می‌تواند مقدار برگرداند؛ مثلاً نام کاربر یا نتیجهٔ یک محاسبه را به View بدهد.")
                        x.li("با QuickDesign، QuickEvent و NTG به‌طور طبیعی کنار هم کار می‌کند.")
                    x.p("ساخت یک نوبار قابل استفادهٔ مجدد با Plugin فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Plugin</span>\n\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">navbar</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">Plugin</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">nav</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"flex=row-between-center p=1rem\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Home\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Docs\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/docs\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    x.p("و در هر View فقط importش می‌کنی:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">importPlugin</span><span class=\"ntg-punct\">(</span><span class=\"ntg-keyword\">await</span> <span class=\"ntg-call\">navbar</span><span class=\"ntg-punct\">())</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Plugin مرز بین «صفحه» و «قطعه» را حذف می‌کند. یک نوبار، یک فوتر یا یک فرم پیچیده دیگر یک کد جداگانه نیست؛ یک تابع Python است که می‌توانی تستش کنی، تغییرش بدهی و در هر صفحه دوباره استفاده کنی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("یک بار بساز، همه‌جا import کن. این یعنی مهندسی، نه کپی‌کردن.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("Plugin — a piece of your app that shows up anywhere", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Every real application is made of repeated pieces: navigation bars, footers, menus, cards, login forms, and dozens of other fragments that should never be rewritten on every page. ")
                        x.b("Plugin")
                        x.span(" in NexelPy exists for exactly that moment: an independent piece of UI and logic that you build once and import anywhere in your project.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Every Plugin is a ")
                        x.b("PluginBuilder")
                        x.span(", so it behaves like a small page: it owns HTML tags, head assets, cookies, and even return values. When you import it into a View with ")
                        x.b("importPlugin")
                        x.span(", NexelPy places its body in the right spot, merges its head assets into the page, and hands any returned value back to the parent.")
                    x.h4("Why you will love Plugin", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("Build once, use everywhere—no copy-paste and no duplication.")
                        x.li("Each Plugin can be async and fetch its own data from a database or API.")
                        x.li("Head assets are merged on import, so CSS and JS are never duplicated.")
                        x.li("It can return values, such as the current user or a computation result, back to the View.")
                        x.li("It works naturally with QuickDesign, QuickEvent, and NTG.")
                    x.p("A reusable navbar with Plugin is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Plugin</span>\n\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">navbar</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">Plugin</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">nav</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"flex=row-between-center p=1rem\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Home\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Docs\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/docs\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    x.p("Then import it into any View:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">importPlugin</span><span class=\"ntg-punct\">(</span><span class=\"ntg-keyword\">await</span> <span class=\"ntg-call\">navbar</span><span class=\"ntg-punct\">())</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Plugin removes the boundary between a page and a piece. A navbar, a footer, or a complex form is no longer separate boilerplate; it is a Python function you can test, change, and reuse on any page.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Build once, import everywhere. That is engineering, not copy-paste.")
    return x
