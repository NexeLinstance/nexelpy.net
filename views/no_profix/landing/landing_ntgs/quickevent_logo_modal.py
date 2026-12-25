from functools import cache

@cache
def quickevent_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="quickevent-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/QuickEvent-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#quickevent-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("QuickEvent؛ تعامل‌های مرورگر بدون نوشتن JavaScript دستی", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("برای هر کلیک، نمایش پیام، باز کردن مودال، ارسال فرم یا تغییر یک کلاس معمولاً باید چند خط JavaScript بنویسی؛ آن هم با انتخابگرها، listenerها و کدهای تکراری که در همهٔ صفحه‌ها پخش می‌شوند. ")
                        x.b("QuickEvent")
                        x.span(" این رفتارها را به یک سیستم ساده و attribute-driven تبدیل می‌کند: هر تعامل یک لیست از کامندهاست که مستقیم در HTML یا View تعریف می‌شود.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("هر کامند یک آرایه است که با نام آن شروع می‌شود؛ مثلاً ")
                        x.b("[\"setText\", \"#message\", \"Hello!\"]")
                        x.span(". چند کامند را می‌توانی در یک رویداد کنار هم بگذاری، با Expressionهایی مثل ")
                        x.b(f"{{name}}")
                        x.span(" مقدارها را محاسبه کنی و با کامندهای flow مثل ")
                        x.b("if")
                        x.span("، ")
                        x.b("for")
                        x.span("، ")
                        x.b("wait")
                        x.span(" و ")
                        x.b("ajaxSuccess")
                        x.span(" منطق واقعی بسازی. نتیجه: تعامل‌های سریع، خوانا و کاملاً قابل‌کنترل، بدون یک فایل JavaScript جداگانه برای هر صفحه.")
                    x.h4("چرا QuickEvent را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("کامندهای آماده برای متن، HTML، کلاس، استایل، attribute، فرم، JSON و localStorage.")
                        x.li("رویدادهای click، dblclick، keyup، change، submit، mouseenter، tick و loadDom.")
                        x.li("Expressionها با متغیرهایی مثل this، event، index و scopingSelector.")
                        x.li("کامندهای flow برای شرط، حلقه، تأخیر، debounce و اجرای ترتیبی.")
                        x.li("Ajax و WebSocket یکپارچه؛ همراه با Vapi برای تزریق HTML سمت سرور.")
                        x.li("مودال، دیالوگ، اسپینر، کولپس، آکاردئون، تایمر و انیمیشن‌های آماده.")
                        x.li("امنیت داخلی؛ DOMPurify برای HTML عادی و نسخه‌های Trust فقط برای محتوای معتبر سرور.")
                    x.p("یک تعامل واقعی در View فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">input</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"name\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">placeholder</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"Your name\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Greet\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"getValue\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#name\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"name\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setText\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#greeting\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"Hello {name}!\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"greeting\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">text</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"Waiting...\"</span><span class=\"ntg-punct\">)</span>")
                    x.p("و یک جستجوی زنده با debounce و Ajax:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">input</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"search\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">keyup</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"debounce\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"getValue\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajax\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"/api/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">:</span> <span class=\"ntg-string\">\"{q}\"</span><span class=\"ntg-punct\">}],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"then\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"appendHtmlTrust\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#results\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.view}\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>")
                    x.p("مودال، دیالوگ و اسپینر هم فقط یک کامند هستند:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Open\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"showModal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#modal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{},</span> <span class=\"ntg-const\">True</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">0</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"zoom\"</span><span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">dialog</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"modal\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h2</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"QuickEvent modal\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n        <span class=\"ntg-string\">\"Close\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"hideModal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#modal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">0</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"zoom\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("با ")
                        x.b("x.scoping()")
                        x.span(" می‌توانی چند کارت تکراری با ساختار یکسان بسازی و با ")
                        x.b(f"{{scopingSelector}}")
                        x.span(" تعامل هر کارت را فقط به همان کارت محدود کنی. QuickEvent با ")
                        x.b("Vapi")
                        x.span(" هم کامل جفت می‌شود: پاسخ HTML آمادهٔ سرور را با ")
                        x.b("setHtmlTrust")
                        x.span(" یا ")
                        x.b("appendHtmlTrust")
                        x.span(" مستقیم در صفحه قرار می‌دهد و assetهای لازم را هم به head اضافه می‌کند.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("در حالت توسعه، QuickEvent خطاها و هشدارهای مفیدی برای نام کامند یا آرگومان اشتباه می‌دهد و در تولید ساکت می‌ماند. یعنی همان کد ساده در توسعه قابل دیباگ است و در production بدون سربار اجرا می‌شود.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("رفتار مرورگر را در همان جایی بنویس که صفحه را می‌سازی. بدون JavaScript پراکنده، بدون listener تکراری.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("QuickEvent — browser interactions without hand-written JavaScript", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Every click, message update, modal, form submission, or class toggle usually means writing JavaScript with selectors, listeners, and repetitive code spread across pages. ")
                        x.b("QuickEvent")
                        x.span(" turns those behaviors into a simple, attribute-driven system: each interaction is a list of commands defined directly in HTML or a View.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Every command is an array starting with its name—for example, ")
                        x.b("[\"setText\", \"#message\", \"Hello!\"]")
                        x.span(". You can place several commands in one event, evaluate expressions such as ")
                        x.b(f"{{name}}")
                        x.span(", and build real logic with flow commands like ")
                        x.b("if")
                        x.span(", ")
                        x.b("for")
                        x.span(", ")
                        x.b("wait")
                        x.span(", and ")
                        x.b("ajaxSuccess")
                        x.span(". The result is fast, readable, fully controllable interaction without a separate JavaScript file for every page.")
                    x.h4("Why you will love QuickEvent", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("Ready-made commands for text, HTML, classes, styles, attributes, forms, JSON, and localStorage.")
                        x.li("Events including click, dblclick, keyup, change, submit, mouseenter, tick, and loadDom.")
                        x.li("Expressions with identifiers such as this, event, index, and scopingSelector.")
                        x.li("Flow commands for conditions, loops, delays, debounce, and ordered execution.")
                        x.li("First-class Ajax and WebSocket support, plus Vapi for injecting server-rendered HTML.")
                        x.li("Modals, dialogs, spinners, collapse, accordions, timers, and built-in animations.")
                        x.li("Built-in safety: DOMPurify for regular HTML and Trust variants only for trusted server content.")
                    x.p("A real interaction in a View is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">input</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"name\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">placeholder</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"Your name\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Greet\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"getValue\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#name\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"name\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setText\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#greeting\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"Hello {name}!\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"greeting\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">text</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"Waiting...\"</span><span class=\"ntg-punct\">)</span>")
                    x.p("And a live search with debounce and Ajax:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">input</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"search\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">keyup</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"debounce\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"getValue\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajax\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"/api/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">:</span> <span class=\"ntg-string\">\"{q}\"</span><span class=\"ntg-punct\">}],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"then\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"appendHtmlTrust\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#results\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.view}\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>")
                    x.p("Modals, dialogs, and spinners are also just commands:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Open\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"showModal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#modal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{},</span> <span class=\"ntg-const\">True</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">0</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"zoom\"</span><span class=\"ntg-punct\">],</span>\n<span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">dialog</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"modal\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h2</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"QuickEvent modal\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n        <span class=\"ntg-string\">\"Close\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"hideModal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#modal\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">0</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-number\">300</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"zoom\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("With ")
                        x.b("x.scoping()")
                        x.span(" you can render repeated cards with the same structure and use ")
                        x.b(f"{{scopingSelector}}")
                        x.span(" to keep each card's interaction local to that card. QuickEvent also pairs perfectly with ")
                        x.b("Vapi")
                        x.span(": server-rendered HTML can be inserted with ")
                        x.b("setHtmlTrust")
                        x.span(" or ")
                        x.b("appendHtmlTrust")
                        x.span(", and required assets are added to the page head automatically.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("In development, QuickEvent provides helpful errors and warnings for unknown commands or invalid arguments, while staying quiet in production. The same simple code is debuggable during development and runs without overhead in production.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Write browser behavior where you build the page. No scattered JavaScript and no duplicated listeners.")
    return x
