from functools import cache

@cache
def vapi_logo_modal(view, lang="en"):
    x = view
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("...../ntg.css"))
    with x.dialog(id="vapi-logo"):
        with x.div(Class="bg=slate-2 br=2rem max-h=85vh lg:w=1000px max-lg:w=80vw p=1rem flex=col"):
            with x.div(Class="p=1.5rem flex=row-between-center neu=3 br=2rem "):
                x.img(src=f"/static/logos/h-50/Vapi-50.png",Class="h=35px ")
                x.button("X", Class="btn-neu=3",click=["hideModal","#vapi-logo"])
            if lang=="fa":
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0",dir="rtl"):
                    x.h3("Vapi؛ HTML سمت سرور، برای دنیای Ajax", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("وقتی یک بخش از صفحه باید بدون رفرش عوض شود، معمولاً چه می‌کنیم؟ سرور JSON برمی‌گرداند و بعد در JavaScript با رشته‌ها و ")
                        x.b("innerHTML")
                        x.span(" همان HTML را از نو می‌سازیم. نتیجه؟ منطق نمایش دو بار نوشته می‌شود، قالب‌ها از هم دور می‌افتند و امنیت هم به دست ما می‌افتد.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Vapi")
                        x.span(" این چرخه را می‌شکند. با Vapi قطعهٔ HTML را همان‌جا در سرور و با همان APIهای ")
                        x.b("View")
                        x.span(" و ")
                        x.b("Plugin")
                        x.span(" می‌سازی؛ بعد پاسخ JSONی برمی‌گردانی که HTML آماده را در کلید ")
                        x.b("view")
                        x.span(" دارد. مرورگر فقط همان قطعه را در DOM قرار می‌دهد. نه قالب تکراری، نه منطق پخش‌وپلا، نه HTML‌سازی دستی در JavaScript.")
                    x.h4("چرا Vapi یک تغییر بازی است؟", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pr=1.25rem"):
                        x.li("HTML قطعه در سرور ساخته می‌شود؛ کلاینت فقط آن را جای‌گذاری می‌کند.")
                        x.li("منطق کسب‌وکار و داده‌ها در سرور می‌ماند و فقط HTML نهایی به مرورگر می‌رسد.")
                        x.li("QE_links_header به‌صورت خودکار CSS، JS و متای موردنیاز قطعه را به head صفحه اضافه می‌کند.")
                        x.li("status_message، status_code و هر دادهٔ دلخواه دیگر را می‌توانی همراه پاسخ برگردانی.")
                        x.li("با QuickEvent کامل جفت می‌شود: ajax، response.view و سپس setHtmlTrust یا appendHtmlTrust.")
                        x.li("از PluginBuilder ارث می‌برد؛ پس همهٔ امکانات View و Plugin را دارد.")
                    x.p("یک endpoint واقعی با Vapi فقط چند خط است:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Route</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Vapi</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Route</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"/api/products/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">methods</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">])</span>\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">search_products</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">Vapi</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">query</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-keyword\">await</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">REQUEST</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">args</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"flex=col gap=1rem\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h3</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Search results\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">f\"Query: </span><span class=\"ntg-punct\">{</span><span class=\"ntg-name\">query</span><span class=\"ntg-punct\">}</span><span class=\"ntg-string\">\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">(</span>\n        <span class=\"ntg-name\">status_message</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"ok\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-name\">total</span><span class=\"ntg-operator\">=</span><span class=\"ntg-number\">1</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-punct\">)</span>")
                    x.p("و در سمت مرورگر، QuickEvent پاسخ را مستقیم در صفحه می‌نشاند:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem",dir="ltr"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n    <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajax\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"/api/products/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">:</span> <span class=\"ntg-string\">\"python\"</span><span class=\"ntg-punct\">}],</span>\n    <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajaxSuccess\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setHtmlTrust\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#results\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.view}\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setText\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#status\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.status_message}\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">]],</span>\n<span class=\"ntg-punct\">]</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Vapi به تو اجازه می‌دهد صفحه‌های زنده بسازی بدون اینکه معماری‌ات به دو اپ جدا تقسیم شود: یک اپ Python در سرور که HTML را می‌شناسد و یک کلاینت که فقط نتیجه را نمایش می‌دهد. نتیجه، کدی کمتر، امن‌تر و قابل‌نگهداری‌تر است.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("یک سرور، یک زبان، یک قطعهٔ HTML آماده برای هر لحظهٔ تعاملی.")
            else:
                with x.div(Class="p=2rem neu-inset=3 w=95% mx=auto mt=1rem overflow-y=auto scrollbar=none flex-grow=1 min-h=0"):
                    x.h3("Vapi — server-rendered HTML for the Ajax world", Class="t-color=slate-18 t-size=1.8rem mb=1rem")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("When part of a page needs to change without a reload, what do we usually do? The server returns JSON, and then JavaScript rebuilds the same HTML from strings and ")
                        x.b("innerHTML")
                        x.span(". The result: view logic written twice, templates drifting apart, and security left in our hands.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("Vapi")
                        x.span(" breaks that cycle. With Vapi you build the HTML fragment on the server using the same ")
                        x.b("View")
                        x.span(" and ")
                        x.b("Plugin")
                        x.span(" APIs, then return a JSON response whose ")
                        x.b("view")
                        x.span(" key contains ready-to-insert HTML. The browser simply places that fragment into the DOM. No duplicated templates, no scattered view logic, no manual HTML construction in JavaScript.")
                    x.h4("Why Vapi is a game changer", Class="t-color=slate-18 t-size=1.25rem mt=1.5rem mb=0.75rem")
                    with x.ul(Class="flex=col gap=0.5rem mb=1.5rem pl=1.25rem"):
                        x.li("The HTML fragment is built on the server; the client only inserts it.")
                        x.li("Business logic and data stay on the server; only the final HTML reaches the browser.")
                        x.li("QE_links_header automatically adds the fragment's CSS, JS, and meta tags to the page head.")
                        x.li("status_message, status_code, and any custom data can travel with the response.")
                        x.li("It pairs perfectly with QuickEvent: ajax, response.view, then setHtmlTrust or appendHtmlTrust.")
                        x.li("It inherits from PluginBuilder, so you get all View and Plugin capabilities.")
                    x.p("A real Vapi endpoint is only a few lines:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-keyword\">from</span> <span class=\"ntg-name\">nexelpy</span> <span class=\"ntg-keyword\">import</span> <span class=\"ntg-name\">Route</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">Vapi</span>\n\n<span class=\"ntg-operator\">@</span><span class=\"ntg-call\">Route</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"/api/products/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-name\">methods</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">])</span>\n<span class=\"ntg-keyword\">async</span> <span class=\"ntg-storage\">def</span> <span class=\"ntg-def\">search_products</span><span class=\"ntg-punct\">():</span>\n    <span class=\"ntg-name\">x</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-call\">Vapi</span><span class=\"ntg-punct\">(</span><span class=\"ntg-builtin\">__file__</span><span class=\"ntg-punct\">)</span>\n    <span class=\"ntg-name\">query</span> <span class=\"ntg-operator\">=</span> <span class=\"ntg-keyword\">await</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">REQUEST</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">args</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">with</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">div</span><span class=\"ntg-punct\">(</span><span class=\"ntg-name\">Class</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"flex=col gap=1rem\"</span><span class=\"ntg-punct\">):</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">h3</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">\"Search results\"</span><span class=\"ntg-punct\">)</span>\n        <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">p</span><span class=\"ntg-punct\">(</span><span class=\"ntg-string\">f\"Query: </span><span class=\"ntg-punct\">{</span><span class=\"ntg-name\">query</span><span class=\"ntg-punct\">}</span><span class=\"ntg-string\">\"</span><span class=\"ntg-punct\">)</span>\n\n    <span class=\"ntg-keyword\">return</span> <span class=\"ntg-name\">x</span><span class=\"ntg-punct\">.</span><span class=\"ntg-attr\">RESPONSE</span><span class=\"ntg-punct\">(</span>\n        <span class=\"ntg-name\">status_message</span><span class=\"ntg-operator\">=</span><span class=\"ntg-string\">\"ok\"</span><span class=\"ntg-punct\">,</span>\n        <span class=\"ntg-name\">total</span><span class=\"ntg-operator\">=</span><span class=\"ntg-number\">1</span><span class=\"ntg-punct\">,</span>\n    <span class=\"ntg-punct\">)</span>")
                    x.p("On the browser side, QuickEvent drops the response straight into the page:", Class="t-size=1.05rem mb=0.75rem")
                    with x.pre(Class="bg=slate-18 br=1rem p=1.25rem overflow-x=auto mb=1.5rem"):
                        with x.code():
                            x.raw_html("<span class=\"ntg-name\">click</span><span class=\"ntg-operator\">=</span><span class=\"ntg-punct\">[</span>\n    <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajax\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"/api/products/search\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"GET\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">{</span><span class=\"ntg-string\">\"q\"</span><span class=\"ntg-punct\">:</span> <span class=\"ntg-string\">\"python\"</span><span class=\"ntg-punct\">}],</span>\n    <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"ajaxSuccess\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-punct\">[</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setHtmlTrust\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#results\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.view}\"</span><span class=\"ntg-punct\">],</span>\n        <span class=\"ntg-punct\">[</span><span class=\"ntg-string\">\"setText\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"#status\"</span><span class=\"ntg-punct\">,</span> <span class=\"ntg-string\">\"{response.status_message}\"</span><span class=\"ntg-punct\">],</span>\n    <span class=\"ntg-punct\">]],</span>\n<span class=\"ntg-punct\">]</span>")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.span("Vapi lets you build live pages without splitting your architecture into two separate apps: one Python app on the server that understands HTML, and a client that simply renders the result. The outcome is less code, better security, and a codebase that is easier to maintain.")
                    with x.p(Class="t-size=1.05rem mb=1rem"):
                        x.b("One server, one language, one ready-to-render HTML fragment for every interaction.")
    return x
