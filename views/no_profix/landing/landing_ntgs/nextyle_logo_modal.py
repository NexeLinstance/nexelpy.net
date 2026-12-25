from functools import cache

@cache
def nextyle_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="nextyle-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/Nextyle-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#nextyle-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("Nextyle؛ CSS را مثل Python بنویس", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("هر پروژهٔ وب در نهایت به دو دنیای جدا می‌رسد: منطق در ")
                        x.b("Python")
                        x.span(" و استایل در فایل‌های CSS. بین این دو مدام جابه‌جا می‌شوی، نام کلاس‌ها را دستی هماهنگ می‌کنی و برای یک تغییر کوچک باید چند فایل را دنبال کنی. ")
                        x.b("Nextyle")
                        x.span(" این مرز را برمی‌دارد و به تو اجازه می‌دهد CSS را همان‌جا با Python بسازی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("در Nextyle هر انتخابگر یک متد است و هر ویژگی CSS یک متد زنجیره‌ای با نام آشنا: ")
                        x.b("background_color")
                        x.span("، ")
                        x.b("font_size")
                        x.span("، ")
                        x.b("margin_top")
                        x.span(". فایل CSS خروجی کنار کد Python ساخته می‌شود؛ بدون وابستگی خارجی، بدون مرحلهٔ build جداگانه و بدون جادوی پنهان. استایل‌ها بخشی از همان کدی می‌شوند که می‌شناسی، تست می‌کنی و نسخه‌بندی می‌کنی.")
                    x.h4("چرا Nextyle را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("یک زبان برای منطق، HTML و CSS؛ دیگر بین فایل‌ها و ابزارها پرش نمی‌کنی.")
                        x.li("سینتکس زنجیره‌ای و خوانا؛ انتخابگرها و ویژگی‌ها دقیقاً مثل CSS اما با API پایتونی.")
                        x.li("بریک‌پوینت‌های آمادهٔ sm، md، lg، ws، ul و uw برای استایل‌های واکنش‌گرا.")
                        x.li("Scoping خودکار برای انتخابگرها و keyframeها تا استایل‌ها با هم تداخل نکنند.")
                        x.li("پشتیبانی از @layer، @scope، @container، @font-face، متغیرهای CSS و keyframes.")
                        x.li("خروجی استاندارد CSS؛ همان چیزی که مرورگر می‌فهمد و هر توسعه‌دهنده‌ای می‌تواند بخواند.")
                    x.p("یک استایل کامل و واکنش‌گرا با Nextyle فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Nextyle</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-call\">Nextyle</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"body\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">background_color</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"black\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">color</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"white\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".card\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">padding</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"1rem\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">border_radius</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"1rem\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".title\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">font_size</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"14px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">sm</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"16px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">md</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"18px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">lg</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"20px\"</span><span class=\"ntg-punct\">)</span>")
                    x.p("انیمیشن‌ها هم با همان حس ساخته می‌شوند؛ نام keyframe به‌صورت خودکار scoped می‌شود:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">keyframes</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"slide\"</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">anim_name</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">step</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"0%\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">transform</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"translateX(-100%)\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">step</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"100%\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">transform</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"translateX(0)\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".modal\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">animation_name</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">anim_name</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">animation_duration</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"0.3s\"</span><span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("برای پروژه‌های بزرگ‌تر، ")
                        x.b("layer_order")
                        x.span(" ترتیب اولویت لایه‌ها را مشخص می‌کند، ")
                        x.b("font_face")
                        x.span(" فونت‌ها را تعریف می‌کند، ")
                        x.b("vars")
                        x.span(" متغیرهای CSS می‌سازد و ")
                        x.b("scoping")
                        x.span(" استایل‌ها را از بقیهٔ صفحه جدا نگه می‌دارد. یعنی Nextyle برای یک لندینگ کوچک سبک است و برای یک اپلیکیشن بزرگ هم کم نمی‌آورد.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نتیجه یک گردش کار منسجم است: منطق، ساختار صفحه و استایل همه از یک زبان بیرون می‌آیند و خروجی، CSS تمیز و قابل‌پیش‌بینی است. دیگر لازم نیست برای فهمیدن ظاهر یک کامپوننت بین چند فایل و چند ابزار بگردی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("یک زبان، یک پروژه، یک CSS تمیز. Nextyle استایل را دوباره بخشی از کد می‌کند.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("Nextyle — write CSS as Python", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Every web project eventually splits into two worlds: logic in ")
                        x.b("Python")
                        x.span(" and styling in CSS files. You jump between them constantly, keep class names in sync by hand, and chase several files for one small visual change. ")
                        x.b("Nextyle")
                        x.span(" removes that boundary and lets you build CSS right inside Python.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("In Nextyle every selector is a method and every CSS property is a chainable method with a familiar name: ")
                        x.b("background_color")
                        x.span(", ")
                        x.b("font_size")
                        x.span(", ")
                        x.b("margin_top")
                        x.span(". The generated CSS file sits next to your Python file—no external dependencies, no separate build step, and no hidden magic. Styles become part of the same code you already read, test, and version.")
                    x.h4("Why you will love Nextyle", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("One language for logic, HTML, and CSS—no more jumping between files and tools.")
                        x.li("A readable, chainable API where selectors and properties mirror real CSS.")
                        x.li("Built-in sm, md, lg, ws, ul, and uw breakpoints for responsive styles.")
                        x.li("Automatic scoping for selectors and keyframes so styles never collide.")
                        x.li("Support for @layer, @scope, @container, @font-face, CSS variables, and keyframes.")
                        x.li("Standard CSS output that browsers understand and any developer can read.")
                    x.p("A complete responsive stylesheet with Nextyle is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Nextyle</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-call\">Nextyle</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"body\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">background_color</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"black\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">color</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"white\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".card\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">padding</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"1rem\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">border_radius</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"1rem\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".title\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">font_size</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"14px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">sm</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"16px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">md</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"18px\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">lg</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"20px\"</span><span class=\"ntg-punct\">)</span>")
                    x.p("Animations feel just as natural, with automatically scoped keyframe names:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">keyframes</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"slide\"</span><span class=\"ntg-punct\">)</span> <span class=\"ntg-keyword\">as</span> <span class=\"ntg-name\">anim_name</span><span class=\"ntg-punct\">:</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">step</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"0%\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">transform</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"translateX(-100%)\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">step</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"100%\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">transform</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"translateX(0)\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-name\">y</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">select</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\".modal\"</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">animation_name</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">anim_name</span><span class=\"ntg-punct\">).</span><span class=\"ntg-attr\">animation_duration</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"0.3s\"</span><span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("For larger projects, ")
                        x.b("layer_order")
                        x.span(" controls cascade priority, ")
                        x.b("font_face")
                        x.span(" defines fonts, ")
                        x.b("vars")
                        x.span(" creates CSS variables, and ")
                        x.b("scoping")
                        x.span(" keeps styles isolated from the rest of the page. Nextyle stays lightweight for a small landing page and still scales to a large application.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("The result is one coherent workflow: logic, page structure, and styling all come from the same language, and the output is clean, predictable CSS. You no longer need to hunt through several files and tools to understand how a component looks.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("One language, one project, one clean stylesheet. Nextyle makes styling part of the code again.")
    return x
