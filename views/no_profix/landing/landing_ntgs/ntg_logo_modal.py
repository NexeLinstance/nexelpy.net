from functools import cache

@cache
def ntg_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="ntg-ntg-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/NTG.ntg-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#ntg-ntg-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("NTG؛ تایپوگرافی فشرده که به Python و NexelPy کامپایل می‌شود", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نوشتن View با Python قدرتمند است، اما برای صفحه‌های پر از متن و ساختار، تکرار ")
                        x.b("x.div(...)")
                        x.span(" و ")
                        x.b("with")
                        x.span(" می‌تواند خسته‌کننده شود. ")
                        x.b("NTG")
                        x.span(" یا Nexel Typography یک زبان نشانه‌گذاری کوچک و خوانا است: هر فایل ")
                        x.b(".ntg")
                        x.span(" به یک فایل Python و یک تابع ویجت یا پلاگین تبدیل می‌شود؛ بدون اینکه از قدرت View و QuickDesign خارج شوی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("در NTG هر خط یا یک تگ است یا کد Python خام. تگ‌ها با تورفتگی مثل Python والد و فرزند پیدا می‌کنند، attributeها عیناً به فراخوانی View منتقل می‌شوند و متن‌های دارای ")
                        x.b(f"{{...}}")
                        x.span(" به f-string تبدیل می‌شوند. یعنی می‌توانی حلقه، شرط و منطق پایتونی را کنار تگ‌های HTML بنویسی و در نهایت همان View آشنای NexelPy را تحویل بگیری.")
                    x.h4("چرا NTG را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("سینتکس فشرده و خوانا؛ هر خط یک تگ، بدون پرانتز و withهای تکراری.")
                        x.li("ترکیب آزاد تگ‌ها با Python خام برای حلقه، شرط و محاسبه.")
                        x.li("ویجت‌های قابل استفادهٔ مجدد با def و امکان برگرداندن یک یا چند المنت.")
                        x.li("خروجی Widget سریع یا Plugin کامل با هدر Plugin(...).")
                        x.li("پشتیبانی از جدول با شورت‌کات pipe، کد رنگی و بلوک‌های چندخطی.")
                        x.li("ایندکس جستجوی خودکار و دستی با Search و metadata روی تگ‌ها.")
                        x.li("کامپایل خودکار با NTG(__file__) در هوک @Run(\"before\").")
                    x.p("یک بخش واقعی با NTG فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        x.code(f"Widget(lang)\n\nsection(Class=\"card p=2rem\")\n    h1:\"Hello, {{lang}}\"\n    p:\"Welcome to NTG\"\n    button(\"Read docs\", Class=\"btn=blue-6\")")
                    x.p("و خروجی آن یک ویجت Python است که مستقیم در View استفاده می‌شود:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">views</span><span class=\"ntg-punct\">.</span><span class=\"ntg-name\">index</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">index</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Route</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"/\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">home</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">View</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-call\">index</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">x</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">lang</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"English\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    x.p("ویجت‌های تکراری را با def بساز و المنت‌هایشان را برگردان:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        x.code(f"def card(title, body):\n    DIV=div(Class=\"bg=surface br=1rem p=1rem\")\n    h2:\"{{title}}\"\n    p:\"{{body}}\"\n    return DIV\n\ncard(\"First\", \"First body\"):\n    p:\"Extra content attached to the returned card\"")
                    x.p("جدول‌ها هم با یک سینتکس کوتاه ساخته می‌شوند:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        x.code("table:\n    th:\"id | name | age\"\n    tb:\"\"\"\n        1 | Alex | 23\n        2 | Sara | 34\n    \"\"\"")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("برای ساخت همهٔ فایل‌ها در زمان اجرا، کافی است ")
                        x.b("NTG(__file__)")
                        x.span(" را در یک هوک ")
                        x.b("@Run(\"before\")")
                        x.span(" صدا بزنی. NTG پوشه‌های پروژه را اسکن می‌کند، هر ")
                        x.b(".ntg")
                        x.span(" را به ")
                        x.b(".py")
                        x.span(" کنار خودش کامپایل می‌کند و فایل ")
                        x.b("ntg.css")
                        x.span(" را برای رنگ‌های هایلایت کد می‌سازد. با ")
                        x.b("Search(\"/docs\")")
                        x.span(" و metadataهایی مثل ")
                        x.b(f"{{keyword:\"view plugin\", tags:\"h2 h3\"}}")
                        x.span(" هم می‌توانی برای صفحه‌ها ایندکس جستجوی ساختاریافته بسازی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نکتهٔ مهم این است که NTG یک فریمورک جدا نیست؛ خروجی آن همان View و Plugin است. یعنی QuickDesign، QuickEvent، Nextyle و Vapi بدون هیچ تغییری کار می‌کنند. NTG فقط لایهٔ نوشتن را کوتاه‌تر و خواناتر می‌کند.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("صفحه را مثل متن بنویس، مثل Python سازمان بده و مثل NexelPy رندر کن.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("NTG — compact typography that compiles to Python and NexelPy", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Building a View in Python is powerful, but text-heavy pages can become repetitive with ")
                        x.b("x.div(...)")
                        x.span(" and ")
                        x.b("with")
                        x.span(" blocks everywhere. ")
                        x.b("NTG")
                        x.span(", or Nexel Typography, is a small, readable markup language: every ")
                        x.b(".ntg")
                        x.span(" file compiles to a Python file with a widget or plugin function, without taking away the power of View and QuickDesign.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("In NTG every line is either a tag or raw Python. Indentation defines parent and child just like Python, attributes are copied directly into the View call, and text containing ")
                        x.b(f"{{...}}")
                        x.span(" becomes an f-string. That means you can write loops, conditions, and Python logic right beside HTML tags and still get the familiar NexelPy View underneath.")
                    x.h4("Why you will love NTG", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("Compact, readable syntax: one tag per line without repetitive parentheses and with blocks.")
                        x.li("Free mixing of tags with raw Python for loops, conditions, and calculations.")
                        x.li("Reusable widgets with def and support for returning one or several elements.")
                        x.li("Fast Widget output or a full Plugin with the Plugin(...) header.")
                        x.li("Pipe-shorthand tables, syntax-highlighted code, and multi-line blocks.")
                        x.li("Automatic and manual search indexing with Search and tag metadata.")
                        x.li("Automatic compilation through NTG(__file__) in a @Run(\"before\") hook.")
                    x.p("A real section in NTG is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        x.code(f"Widget(lang)\n\nsection(Class=\"card p=2rem\")\n    h1:\"Hello, {{lang}}\"\n    p:\"Welcome to NTG\"\n    button(\"Read docs\", Class=\"btn=blue-6\")")
                    x.p("Its output is a Python widget you can use directly in a View:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">views</span><span class=\"ntg-punct\">.</span><span class=\"ntg-name\">index</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">index</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Route</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"/\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">home</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">View</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-call\">index</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">x</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">lang</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"English\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    x.p("Build reusable widgets with def and return their elements:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        x.code(f"def card(title, body):\n    DIV=div(Class=\"bg=surface br=1rem p=1rem\")\n    h2:\"{{title}}\"\n    p:\"{{body}}\"\n    return DIV\n\ncard(\"First\", \"First body\"):\n    p:\"Extra content attached to the returned card\"")
                    x.p("Tables use a compact pipe syntax:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 t-color=slate-2 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        x.code("table:\n    th:\"id | name | age\"\n    tb:\"\"\"\n        1 | Alex | 23\n        2 | Sara | 34\n    \"\"\"")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("To build every file at startup, call ")
                        x.b("NTG(__file__)")
                        x.span(" inside a ")
                        x.b("@Run(\"before\")")
                        x.span(" hook. NTG scans the project folders, compiles each ")
                        x.b(".ntg")
                        x.span(" into a ")
                        x.b(".py")
                        x.span(" file beside it, and writes ")
                        x.b("ntg.css")
                        x.span(" for syntax-highlighting colors. With ")
                        x.b("Search(\"/docs\")")
                        x.span(" and metadata such as ")
                        x.b(f"{{keyword:\"view plugin\", tags:\"h2 h3\"}}")
                        x.span(", you can also generate a structured search index for your pages.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Importantly, NTG is not a separate framework; its output is the same View and Plugin API. QuickDesign, QuickEvent, Nextyle, and Vapi all work unchanged. NTG simply makes the authoring layer shorter and easier to read.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Write the page like text, organize it like Python, and render it like NexelPy.")
    return x
