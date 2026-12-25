from functools import cache

@cache
def view_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="view-logo"):
        with x.div(Class="bg=slate-2 bg=bg br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src= f"/static/logos/h-50/View-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#view-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("View؛ جایی که HTML دوباره شبیه کد می‌شود", Class="t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("اگر از تکرار تگ‌های ")
                        x.b("HTML")
                        x.span("، چسباندن رشته‌ها و پرش مداوم بین فایل‌های قالب خسته شده‌ای، ")
                        x.b("View")
                        x.span(" همان نفس تازه است. View یک سازندهٔ HTML در دل ")
                        x.b("Python")
                        x.span(" است: هر تگ یک متد، هر فرزند یک بلوک ")
                        x.b("with")
                        x.span(" و هر صفحه یک تابع Python که می‌توانی بخوانی، تست کنی و نسخه‌بندی کنی.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("با ")
                        x.b("View")
                        x.span(" دیگر HTML را «تولید» نمی‌کنی؛ آن را می‌نویسی. ساختار درختی صفحه دقیقاً مثل کد Python پیش چشمت است. کامپوننت بساز، حلقه بزن، شرط بگذار، داده را از دیتابیس به تگ‌ها برسان و در نهایت یک پاسخ HTML تمیز تحویل بده؛ بدون قالب جدا، بدون context processor و بدون جادوی پنهان.")
                    x.h4("چرا برنامه‌نویس‌ها عاشق View می‌شوند؟", Class="t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("ساختار درختی با with؛ همان‌قدر خوانا که HTML و همان‌قدر قدرتمند که Python.")
                        x.li("کامپوننت‌های قابل استفادهٔ مجدد؛ هر بخش صفحه را به یک تابع یا Widget تبدیل کن.")
                        x.li("کنترل کامل روی attributeها؛ Class، id، data-* و هر چیزی که HTML می‌فهمد.")
                        x.li("یکپارچگی با QuickDesign و QuickEvent؛ طراحی و تعامل از همان اکوسیستم.")
                        x.li("قابل تست و قابل دیباگ؛ چون صفحه فقط یک تابع Python است.")
                    x.p("یک صفحهٔ واقعی با View فقط چند خط کد است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">View</span>\n\n<span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">View</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"container=sm p=2rem\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h1</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Hello, NexelPy\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"HTML, without leaving Python.\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Read the docs\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/docs\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("View برای صفحه‌های ساده هم سبک است و برای اپلیکیشن‌های بزرگ هم قابل گسترش. وقتی ساختار صفحه از دل کد Python بیرون می‌آید، دیگر لازم نیست بین ذهن برنامه‌نویس و DOM رفت‌وبرگشت کنی؛ هر دو یک زبان دارند.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("یک فایل، یک تابع، یک صفحه. ساده، صریح و کاملاً مال خودت.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("View — where HTML starts feeling like code again", Class="t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("If you are tired of repeating HTML tags, stitching strings together, and jumping between template files, ")
                        x.b("View")
                        x.span(" is the breath of fresh air. View is an HTML builder that lives inside ")
                        x.b("Python")
                        x.span(": every tag is a method, every child is a ")
                        x.b("with")
                        x.span(" block, and every page is a Python function you can read, test, and version.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("With ")
                        x.b("View")
                        x.span(" you do not generate HTML from the outside; you write it directly. The page tree is right in front of you, shaped like Python code. Build components, loop over data, add conditions, pass database records into tags, and return a clean HTML response—without a separate template layer, context processors, or hidden magic.")
                    x.h4("Why developers fall in love with View", Class="t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("A tree-shaped with syntax that is as readable as HTML and as powerful as Python.")
                        x.li("Reusable components: turn any part of a page into a function or Widget.")
                        x.li("Full control over attributes: Class, id, data-* and everything HTML understands.")
                        x.li("First-class integration with QuickDesign and QuickEvent for styling and interaction.")
                        x.li("Easy to test and debug because a page is just a Python function.")
                    x.p("A real page with View is only a few lines of code:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">View</span>\n\n<span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">View</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"container=sm p=2rem\"</span><span class=\"ntg-punct\">):</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h1</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Hello, NexelPy\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"HTML, without leaving Python.\"</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">a</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Read the docs\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">href</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"/docs\"</span><span class=\"ntg-punct\">)</span>\n\n<span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">()</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("View stays light for a small page and scales cleanly to a large application. When the page structure comes from Python, you no longer have to translate back and forth between your mental model and the DOM; both speak the same language.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("One file, one function, one page. Simple, explicit, and entirely yours.")
    return x
