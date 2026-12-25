from functools import cache

@cache
def nexcript_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="nexcript-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/Nexcript-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#nexcript-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("Nexcript؛ JavaScript و TypeScript را داخل Python بنویس", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نوشتن فرانت‌اند معمولاً یعنی یک پروژهٔ جدا برای JavaScript، یک زنجیرهٔ build دیگر، تنظیمات جداگانه برای TypeScript و کلی مسیر که باید بین سرور و مرورگر هماهنگ بماند. ")
                        x.b("Nexcript")
                        x.span(" این کارها را ساده می‌کند: کد JavaScript یا TypeScript را داخل همان فایل Python می‌نویسی و Nexcript فایل ")
                        x.b(".js")
                        x.span(" نهایی را کنار آن تولید می‌کند.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نکتهٔ مهم این است که لازم نیست بگویی کدت JavaScript است یا TypeScript. Nexcript زبان را از روی سینتکس تشخیص می‌دهد؛ اگر TypeScript باشد آن را با Node.js به JavaScript تبدیل می‌کند و اگر JavaScript خالص باشد، بدون هیچ وابستگی اضافه‌ای خروجی را می‌سازد. همیشه از ")
                        x.b("with Nexcript(__file__) as n:")
                        x.span(" استفاده کن تا فایل خروجی نوشته شود.")
                    x.h4("چرا Nexcript را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("تشخیص خودکار JavaScript و TypeScript؛ بدون تنظیمات دستی و بدون فایل config جداگانه.")
                        x.li("مدیریت خودکار importها و url()؛ مسیرهای نسبی به آدرس‌های معتبر پروژه تبدیل می‌شوند.")
                        x.li("Scoping اختصاصی برای هر فایل تا متغیرها، توابع و انتخابگرها با هم تداخل نکنند.")
                        x.li("خروجی مستقیم کنار فایل Python؛ با اجرای کد، فایل .js به‌روز می‌شود.")
                        x.li("یکپارچگی با View؛ با x.scoping() و n.src به‌سادگی اسکریپت را به صفحه وصل می‌کنی.")
                        x.li("پیام‌های خطای روشن؛ مثلاً اگر TypeScript نیاز به Node.js 22.6 یا بالاتر داشته باشد، دقیقاً می‌دانی مشکل چیست.")
                    x.p("یک اسکریپت ساده با Nexcript فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Nexcript</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-call\">Nexcript</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">n</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">n</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">add_script</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">'''\n        const button = scoping(\"#save\");\n        button.addEventListener(\"click\", () =&gt; {\n            console.log(\"Saved!\");\n        });\n    '''</span><span class=\"ntg-punct\">)</span>")
                    x.p("Nexcript همان کد را با scoping و مسیرهای اصلاح‌شده به JavaScript استاندارد تبدیل می‌کند:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-storage\">const</span> <span class=\"ntg-name\">button</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-builtin\">document</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">querySelector</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">'#save'</span><span class=\"ntg-punct\">);</span>\n<span class=\"ntg-name\">button</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">addEventListener</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"click\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">()</span> <span class=\"ntg-operator\">=&gt;</span> <span class=\"ntg-punct\">{</span>\n    <span class=\"ntg-builtin\">console</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">log</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Saved!\"</span><span class=\"ntg-punct\">);</span>\n<span class=\"ntg-punct\">});</span>")
                    x.p("و در View، فایل تولیدشده را با آدرس خودش لینک می‌کنی:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">scoping</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Save\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"save\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">script</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">src</span><span class=\"ntg-operator\">=</span><span class=\"ntg-name\">n</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">src</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-builtin\">type</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"module\"</span><span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("برای TypeScript هم همین ساختار را داری؛ کافی است type annotation یا interface بنویسی و Nexcript خودش تشخیص می‌دهد. تنها پیش‌نیاز تبدیل TypeScript، نصب ")
                        x.b("Node.js 22.6+")
                        x.span(" است. برای JavaScript خالص حتی به Node.js هم نیازی نیست.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Nexcript مرز میان Python و JavaScript را کم‌رنگ می‌کند: منطق سرور، ساختار HTML و رفتار مرورگر در یک پروژه و با یک گردش کار کنار هم می‌مانند. کد کمتر پخش‌وپلا می‌شود، مسیرها خودکار درست می‌شوند و رفتار هر بخش قابل‌پیش‌بینی‌تر است.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("JavaScript را همان‌جا بنویس که پروژه‌ات را می‌سازی. ساده، خودکار و بدون اصطکاک.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("Nexcript — write JavaScript and TypeScript inside Python", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Frontend work usually means a separate JavaScript project, another build pipeline, dedicated TypeScript configuration, and a pile of paths that must stay in sync between the server and the browser. ")
                        x.b("Nexcript")
                        x.span(" simplifies that: you write JavaScript or TypeScript inside the same Python file, and Nexcript generates the final ")
                        x.b(".js")
                        x.span(" file next to it.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("The best part is that you do not have to declare whether the code is JavaScript or TypeScript. Nexcript detects the language from the syntax; TypeScript is transpiled to JavaScript using Node.js, while plain JavaScript is emitted with no extra dependency. Always use ")
                        x.b("with Nexcript(__file__) as n:")
                        x.span(" so the output file is written.")
                    x.h4("Why you will love Nexcript", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("Automatic JavaScript and TypeScript detection—no manual configuration or separate config file.")
                        x.li("Automatic import and url() resolution, turning relative paths into valid project URLs.")
                        x.li("Per-file scoping so variables, functions, and selectors never collide with other scripts.")
                        x.li("Direct output beside the Python file; running the code updates the generated .js file.")
                        x.li("Clean View integration: connect the script with x.scoping() and n.src.")
                        x.li("Clear error messages, including an explicit Node.js 22.6+ requirement for TypeScript.")
                    x.p("A simple Nexcript file is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Nexcript</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-call\">Nexcript</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">n</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">n</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">add_script</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">'''\n        const button = scoping(\"#save\");\n        button.addEventListener(\"click\", () =&gt; {\n            console.log(\"Saved!\");\n        });\n    '''</span><span class=\"ntg-punct\">)</span>")
                    x.p("Nexcript transforms that code into standard JavaScript with scoping and paths resolved:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-storage\">const</span> <span class=\"ntg-name\">button</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-builtin\">document</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">querySelector</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">'#save'</span><span class=\"ntg-punct\">);</span>\n<span class=\"ntg-name\">button</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">addEventListener</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"click\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">()</span> <span class=\"ntg-operator\">=&gt;</span> <span class=\"ntg-punct\">{</span>\n    <span class=\"ntg-builtin\">console</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">log</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Saved!\"</span><span class=\"ntg-punct\">);</span>\n<span class=\"ntg-punct\">});</span>")
                    x.p("Then link the generated file from a View using its own URL:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">scoping</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Save\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-builtin\">id</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"save\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">script</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">src</span><span class=\"ntg-operator\">=</span><span class=\"ntg-name\">n</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">src</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-builtin\">type</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"module\"</span><span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("TypeScript works through the same workflow: add type annotations or interfaces and Nexcript detects them automatically. The only requirement for TypeScript transpilation is ")
                        x.b("Node.js 22.6+")
                        x.span(". Plain JavaScript needs no Node.js at all.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Nexcript makes the boundary between Python and JavaScript less visible: server logic, HTML structure, and browser behavior stay in one project with one workflow. Less scattered code, automatically correct paths, and more predictable behavior in every part of the app.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Write JavaScript where you build your project. Simple, automatic, and friction-free.")
    return x
