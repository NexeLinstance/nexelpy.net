from functools import cache

@cache
def TheFamiliarStory(view, lang="en"):
    x = view
    if lang=="fa":
        x.h2("داستان آشنا", dir="rtl")
        with x.p(dir="rtl"):
            x.span("پروژهٔ وب معمولاً یعنی جابه‌جایی مداوم بین ")
            x.b("Python")
            x.span("، ")
            x.b("HTML")
            x.span("، ")
            x.b("CSS")
            x.span(" و ")
            x.b("JavaScript")
            x.span("؛ و بعد صرف همان‌قدر وقت برای وصل‌کردن این قطعه‌ها به هم. هر لایه قواعد، مراحل ساخت و روش خودش را برای از هم‌گسستن دارد.")
        with x.p(dir="rtl"):
            x.b("NexelPy")
            x.span(" این لایه‌ها را در یک جریان کاری مبتنی بر ")
            x.b("Python")
            x.span(" کنار هم می‌آورد. مسیرها را تعریف کن و ویوهای ")
            x.b("HTML")
            x.span(" را با ")
            x.b("Python")
            x.span(" بساز، ")
            x.b("CSS")
            x.span(" را با ")
            x.b("Nextyle")
            x.span(" تولید کن و تعامل‌های مرورگر را با ")
            x.b("QuickEvent")
            x.span(" و دستورهای رویدادمحور توصیف کن. ابزارهای مشترک، ساختار مشترک و درزهای کمتر میان بخش‌های اپ.")
        with x.p(dir="rtl"):
            x.span("نتیجه پروژه‌ای است که برای توسعه‌دهنده‌های ")
            x.b("Python")
            x.span(" آشناست و در همان حال به زبان وب حرف می‌زند. نزدیک به کد می‌مانی، حلقهٔ بازخورد را کوتاه نگه می‌داری و وقت بیشتری را صرف شکل‌دادن به محصول می‌کنی، نه نگهداری چسب میان زنجیره‌ابزارهای جدا.")
        x.p("یک پروژه، با ابزارهایی که برای کار با هم طراحی شده‌اند.", dir="rtl")
    else:
        x.h2("The Familiar Story")
        with x.p():
            x.span("A web project often means moving between ")
            x.b("Python")
            x.span(", ")
            x.b("HTML")
            x.span(", ")
            x.b("CSS")
            x.span(", and ")
            x.b("JavaScript")
            x.span("—then spending just as much time wiring the pieces together. Every layer has its own conventions, its own build steps, and its own way of getting out of sync.")
        with x.p():
            x.b("NexelPy")
            x.span(" brings those layers into one ")
            x.b("Python")
            x.span("-based workflow. Define routes and build ")
            x.b("HTML")
            x.span(" views in ")
            x.b("Python")
            x.span(", generate ")
            x.b("CSS")
            x.span(" with ")
            x.b("Nextyle")
            x.span(", and describe browser interactions with ")
            x.b("QuickEvent")
            x.span(" using event-based commands. Shared tools, shared structure, and fewer seams between the parts of your app.")
        with x.p():
            x.span("The result is a project that feels familiar to ")
            x.b("Python")
            x.span(" developers while still speaking the language of the web. You stay close to the code, keep the feedback loop short, and spend more time shaping the product instead of maintaining the glue between separate toolchains.")
        x.p("One project, with tools designed to work together.")
    return x
