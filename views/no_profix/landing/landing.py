from nexelpy import View,Route
from pubic_plugins.navbar import navBar
from .landing_ntgs.TheFamiliarStory import TheFamiliarStory
from .landing_ntgs.view_logo_modal import  view_logo_modal
from .landing_ntgs.plugin_logo_modal import plugin_logo_modal
from .landing_ntgs.vapi_logo_modal import vapi_logo_modal
from .landing_ntgs.nextyle_logo_modal import nextyle_logo_modal
from .landing_ntgs.nexcript_logo_modal import nexcript_logo_modal
from .landing_ntgs.quickdesign_logo_modal import quickdesign_logo_modal
from .landing_ntgs.quickevent_logo_modal import quickevent_logo_modal
from .landing_ntgs.ntg_logo_modal import ntg_logo_modal
from .landing_ntgs.detail_why_nexelpy import detail_why_nexelpy
from .landing_ntgs.detail_Contribute import detail_Contribute
from pubic_plugins.footer import footer

@Route(route="/",sitemap=True)
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/quickdesign.css")
    x.script(parent=x.headTag, type="module", props="defer", src="https://nexelinstance.github.io/quickevent/quickevent.min.js")
    lang = await x.REQUEST.cookies("lang")
    x.bodyTag.attribute["class"] = "bg=slate-2 bg=bg font-face=Lexend|/static/fonts/Lexend/Lexend.woff2 t-font=Lexend t-weight=400"
    with x.div():
        x.p("micro", Class="d=none max-sm:d=block ")
        x.p("at-sm", Class="d=none at-sm:d=block ")
        x.p("at-md", Class="d=none at-md:d=block ")
        x.p("at-lg", Class="d=none at-lg:d=block ")
        x.p("at-ws", Class="d=none at-ws:d=block ")
        x.p("at-ul", Class="d=none at-ul:d=block")
        x.p("at-uw", Class="d=none at-uw:d=block")

    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#0197d4|#054491 mb=1rem sh=slate-6 dark:sh=0"):
        x.importPlugin( await navBar(lang))

        with x.div(Class="container=ul flex=row my=3rem response-scale=max-sm:0.5|at-sm:0.8|at-md:0.6|at-lg:0.8|ws:1"):

            with x.div(Class="col=6 flex=col-center-center p=4rem max-md:col=12"):
                with x.h1("", Class="t-color=slate-1 t-size=4rem "):
                    x.span("A full web app.")
                    x.br()
                    x.span("One ", Class="t-gradient=linear|to-bottom|yellow-5|orange")
                    x.span("language.")
                with x.p("HTML, CSS, JavaScript, Database – ", Class="t=blue-4 mt=1rem t-size=1.5rem"):
                    x.b("all in Python.",Class="t-color=orange-8 t=")
                x.div(Class="hr=slate-1 my=1.5rem w=60%")
                with x.div(Class="flex=row-center-center gap=1rem"):
                    x.a("Get Started →", Class="btn=blue-8 btn-size=1.5rem t-color=slate-1", href="/docs", role="button")
                    x.a("View on GitHub", Class="btn-glass=5 btn-size=1.5rem border=1px t=slate-1 border-color=slate-1 hover:t=blue-6 hover:border-color=blue-6 ", href="https://github.com/nexelpy/nexelpy", role="button", target="_blank")

            with x.div(Class="col=6 flex=col-center-center flex-self=stretch max-md:d=none"):
                x.img(src="/static/logos/nexelpy-logo-logo.png",style="width:400px;")

#-------------------------logos----------------------------------------------------------------------
    is_fa = lang == "fa"
    logos = [
        {
            "name": "View",
            "fa": "HTML را مستقیم در Python بنویس؛ هر تگ یک متد، هر فرزند یک بلوک with و هر صفحه یک تابع قابل تست است.",
            "en": "Write HTML directly in Python: every tag is a method, every child is a with block, and every page is a testable function.",
            "modal": "#view-logo",
        },
        {
            "name": "Plugin",
            "fa": "قطعه‌های قابل استفادهٔ مجدد مثل نوبار، فوتر و فرم را یک بار بساز و در هر View import کن.",
            "en": "Build reusable pieces such as navbars, footers, and forms once, then import them into any View.",
            "modal": "#plugin-logo",
        },
        {
            "name": "Vapi",
            "fa": "قطعهٔ HTML را در سرور بساز و برای درخواست‌های Ajax آماده و بدون بازسازی در مرورگر تحویل بده.",
            "en": "Build HTML fragments on the server and return them ready for Ajax requests without rebuilding them in the browser.",
            "modal": "#vapi-logo",
        },
        {
            "name": "Nextyle",
            "fa": "CSS را با API زنجیره‌ای Python بنویس؛ با scoping، بریک‌پوینت‌ها و keyframeهای خودکار.",
            "en": "Write CSS with a chainable Python API, with automatic scoping, breakpoints, and keyframes.",
            "modal": "#nextyle-logo",
        },
        {
            "name": "Nexcript",
            "fa": "JavaScript و TypeScript را داخل فایل Python بنویس و خروجی .js را به‌صورت خودکار دریافت کن.",
            "en": "Write JavaScript and TypeScript inside a Python file and get the generated .js output automatically.",
            "modal": "#nexcript-logo",
        },
        {
            "name": "QuickDesign",
            "fa": "استایل utility-first با کلاس‌های کوتاه؛ فقط CSS کلاس‌هایی که واقعاً استفاده کرده‌ای تولید می‌شود.",
            "en": "Utility-first styling with short classes; only CSS for the classes you actually use is generated.",
            "modal": "#quickdesign-logo",
        },
        {
            "name": "QuickEvent",
            "fa": "تعامل‌های مرورگر را با کامندهای ساده در HTML تعریف کن؛ بدون نوشتن JavaScript دستی.",
            "en": "Define browser interactions with simple commands in HTML, without hand-written JavaScript.",
            "modal": "#quickevent-logo",
        },
        {
            "name": "NTG.ntg",
            "fa": "صفحه‌ها را با تایپوگرافی فشرده بنویس؛ NTG آن را به View، ویجت و ایندکس جستجو کامپایل می‌کند.",
            "en": "Write pages in compact typography; NTG compiles them into Views, widgets, and a search index.",
            "modal": "#ntg-ntg-logo",
        },
    ]
    with x.div(Class="container=ul p=1rem "):
        with x.div(Class="grid=1 sm:grid=2 md:grid=2 lg:grid=3 ws:grid=4 gap=1rem"):
            for logo in logos:
                with x.div(Class="p=2rem neu-inset=3 flex=col-start-center cursor=pointer h=100%", click=["showModal", logo["modal"]]):
                    x.img(src=f"/static/logos/h-50/{logo['name']}-50.png", Class="h=35px ")
                    x.div(Class="hr=slate-8  my=0.5rem flex-self=center")
                    x.p(Class="t=slate t-clamp=4 flex-grow=1 min-h=6.5rem", text=logo["fa"] if is_fa else logo["en"])
                    x.span("read more...",Class="t-color=sky")

    
    with x.div(Class="container=ul mt=1rem"):
        with x.div(Class="flex=row-start-stretch neu=3"):
            with x.div(Class="col=6 p=2rem max-lg:d=none flex=col-stretch-start"):
                x.img(src=x.url("./static/vscode.png"),Class="neu-inset=4 p=1.5rem flex-grow=1 w=100% object=contain min-h=0",)

            with x.div(Class="col=6 p=2rem flex=col-start-center max-lg:col=12"):
                with x.div(Class="neu-inset=4 p=2rem flex=col gap=1rem flex-grow=1 w=100%"):
                    TheFamiliarStory(x,lang)
                    

    with x.div(Class="container=ul my=1rem p=1rem"):
        detail_why_nexelpy(x,lang)
        detail_Contribute(x,lang)

    view_logo_modal(x,lang)
    plugin_logo_modal(x,lang)
    vapi_logo_modal(x,lang)
    nextyle_logo_modal(x,lang)
    nexcript_logo_modal(x,lang)
    quickdesign_logo_modal(x,lang)
    quickevent_logo_modal(x,lang)
    ntg_logo_modal(x,lang)

    x.importPlugin(await footer(lang))
    return x.RESPONSE()
