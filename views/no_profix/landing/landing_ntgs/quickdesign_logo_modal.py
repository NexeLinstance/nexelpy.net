from functools import cache

@cache
def quickdesign_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="quickdesign-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/QuickDesign-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#quickdesign-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("QuickDesign؛ CSS کاربردی، مستقیم داخل کلاس‌ها", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نوشتن CSS برای هر صفحه معمولاً یعنی ساختن ده‌ها نام کلاس، جابه‌جایی مداوم بین فایل HTML و stylesheet و نگهداری قوانینی که شاید دیگر هیچ‌جا استفاده نشوند. ")
                        x.b("QuickDesign")
                        x.span(" این کار را به یک سیستم utility-first تبدیل می‌کند: ظاهر را مستقیم با کلاس‌های کوتاه و خوانا می‌نویسی و QuickDesign فقط CSS همان کلاس‌هایی را می‌سازد که واقعاً در پروژه استفاده کرده‌ای.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("قلب QuickDesign یک الگوی ساده است: ")
                        x.b("utility=value")
                        x.span(". مثلاً ")
                        x.b("bg=blue-6 p=1rem br=0.75rem")
                        x.span(" یعنی پس‌زمینهٔ آبی، فاصلهٔ داخلی و گوشه‌های گرد. رنگ‌ها از یک پالت ۲۰ درجه‌ای می‌آیند، اندازه‌ها هر مقدار CSS معتبری را می‌پذیرند و برای مقدارهای چندبخشی از ")
                        x.b("|")
                        x.span(" استفاده می‌کنی. در نهایت یک فایل CSS استاندارد و سبک تحویل می‌گیری؛ بدون کلاس‌های بی‌استفاده و بدون تنظیمات پیچیده.")
                    x.h4("چرا QuickDesign را دوست خواهی داشت؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("خروجی فقط بر اساس کلاس‌های واقعاً استفاده‌شده؛ CSS نهایی سبک و بدون زباله می‌ماند.")
                        x.li("سینتکس کوتاه utility=value با پالت رنگ، فاصله، فلکس، گرید، تایپوگرافی، سایه، فرم و دکمه.")
                        x.li("واریانت‌های واکنش‌گرا و حالت‌ها: hover، focus، active، dark و بریک‌پوینت‌های sm تا uw.")
                        x.li("تم روشن و تاریک با توکن‌های معنایی مثل bg، fg، surface، muted، line و primary.")
                        x.li("Preflight داخلی برای reset منطقی؛ قابل خاموش‌کردن با preflight=False.")
                        x.li("متغیرها و ماکروها با @ و @@ برای ساخت سریع‌تر و یکدست‌تر.")
                        x.li("بدون وابستگی خارجی و بدون مرحلهٔ build جداگانه؛ فقط Python و یک هوک @Run.")
                    x.p("راه‌اندازی QuickDesign در پروژه فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">QuickDesign</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Run</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Run</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"before\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">build_styles</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-call\">QuickDesign</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>")
                    x.p("بعد از آن، ظاهر صفحه را مستقیم در View می‌نویسی:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"container=lg p=2rem\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"bg=surface border=line br=1rem p=1.5rem sh=slate-8\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h1</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Hello, NexelPy\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"t-color=fg t-size=2rem\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span>\n            <span class=\"ntg-string\">\"Styled with QuickDesign.\"</span><span class=\"ntg-punct\">,</span>\n            <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"t-color=muted mt=0.5rem\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n            <span class=\"ntg-string\">\"Get started\"</span><span class=\"ntg-punct\">,</span>\n            <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"btn=blue-6 mt=1rem hover:bg=blue-8\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-punct\">)</span>")
                    x.p("واریانت‌ها و تم تاریک هم بخشی از همان سینتکس‌اند:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Responsive card\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"w=100% md:w=50% bg=surface p=1rem dark:bg=slate-18\"</span><span class=\"ntg-punct\">,</span>\n<span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("برای پروژه‌های بزرگ‌تر، ")
                        x.b("__QD__")
                        x.span(" متغیرها و ماکروها را در هر فایل پروژه تعریف می‌کند، ")
                        x.b("__QEdark__")
                        x.span(" رنگ‌های تم تاریک را بازنویسی می‌کند و ")
                        x.b("response-scale")
                        x.span(" اندازهٔ اجزای یک بخش را در بریک‌پوینت‌های مختلف مقیاس می‌دهد. یعنی QuickDesign هم برای یک صفحهٔ کوچک سریع است و هم برای یک طراحی بزرگ قابل کنترل.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("نتیجه یک زبان طراحی منسجم است: همهٔ بخش‌های رابط از همان پالت، فاصله‌ها، واریانت‌ها و توکن‌های تم استفاده می‌کنند. تغییر یک رنگ یا فاصله در سراسر پروژه ساده می‌شود و دیگر لازم نیست برای هر کامپوننت یک stylesheet جداگانه بسازی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("استایل را همان‌جا بنویس که صفحه را می‌سازی. سریع، تمیز و کاملاً واکنش‌گرا.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("QuickDesign — utility CSS, right in your classes", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Styling a page usually means inventing dozens of class names, jumping between HTML and stylesheets, and maintaining rules that may no longer be used anywhere. ")
                        x.b("QuickDesign")
                        x.span(" turns that into a utility-first system: you describe the look directly with short, readable classes, and QuickDesign generates CSS only for the classes your project actually uses.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("At the heart of QuickDesign is one simple pattern: ")
                        x.b("utility=value")
                        x.span(". For example, ")
                        x.b("bg=blue-6 p=1rem br=0.75rem")
                        x.span(" means a blue background, inner spacing, and rounded corners. Colors come from a 20-step palette, sizes accept any valid CSS value, and multi-part values use ")
                        x.b("|")
                        x.span(" as a separator. The result is a standard, lightweight CSS file—no unused classes and no complicated configuration.")
                    x.h4("Why you will love QuickDesign", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("Output is generated only for classes actually used, so the final CSS stays small and clean.")
                        x.li("A compact utility=value syntax covering colors, spacing, flex, grid, typography, shadows, forms, and buttons.")
                        x.li("Responsive variants and states: hover, focus, active, dark, and breakpoints from sm through uw.")
                        x.li("Light and dark themes through semantic tokens such as bg, fg, surface, muted, line, and primary.")
                        x.li("A built-in preflight reset that can be disabled with preflight=False.")
                        x.li("Variables and macros with @ and @@ for faster, more consistent styling.")
                        x.li("No external dependencies and no separate build pipeline—just Python and a @Run hook.")
                    x.p("Setting up QuickDesign in a project takes only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">QuickDesign</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Run</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Run</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"before\"</span><span class=\"ntg-punct\">)</span>\n<span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">build_styles</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-call\">QuickDesign</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>")
                    x.p("Then describe the look directly in your View:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"container=lg p=2rem\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"bg=surface border=line br=1rem p=1.5rem sh=slate-8\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h1</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Hello, NexelPy\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"t-color=fg t-size=2rem\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span>\n            <span class=\"ntg-string\">\"Styled with QuickDesign.\"</span><span class=\"ntg-punct\">,</span>\n            <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"t-color=muted mt=0.5rem\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">button</span><span class=\"ntg-punct\">(</span>\n            <span class=\"ntg-string\">\"Get started\"</span><span class=\"ntg-punct\">,</span>\n            <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"btn=blue-6 mt=1rem hover:bg=blue-8\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-punct\">)</span>")
                    x.p("Responsive variants and dark mode use the same syntax:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span>\n    <span class=\"ntg-string\">\"Responsive card\"</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"w=100% md:w=50% bg=surface p=1rem dark:bg=slate-18\"</span><span class=\"ntg-punct\">,</span>\n<span class=\"ntg-punct\">)</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("For larger projects, ")
                        x.b("__QD__")
                        x.span(" defines variables and macros in any project file, ")
                        x.b("__QEdark__")
                        x.span(" overrides dark-theme colors, and ")
                        x.b("response-scale")
                        x.span(" scales the size of a section across breakpoints. QuickDesign stays fast for a small page and remains controllable for a large design system.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("The outcome is one coherent design language: every part of the interface uses the same palette, spacing, variants, and theme tokens. Changing one color or spacing value across the project becomes simple, and you no longer need a separate stylesheet for every component.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Write styles where you build the page. Fast, clean, and fully responsive.")
    return x
