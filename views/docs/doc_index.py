from nexelpy import View,Route
from pubic_plugins.navbar import navBar


@Route(prefix="/docs",route="",sitemap=True)
async def doc_index():
    x = View(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=x.url("./quickdesign.css"))
    x.script(parent=x.headTag, type="module", props="defer", src="https://nexelinstance.github.io/quickevent/quickevent.min.js")
    lang = await x.REQUEST.cookies("lang")

    with x.div():#break point
        x.p("micro", Class="d=none max-sm:d=block ")
        x.p("at-sm", Class="d=none at-sm:d=block ")
        x.p("at-md", Class="d=none at-md:d=block ")
        x.p("at-lg", Class="d=none at-lg:d=block ")
        x.p("at-ws", Class="d=none at-ws:d=block ")
        x.p("at-ul", Class="d=none at-ul:d=block")
        x.p("at-uw", Class="d=none at-uw:d=block")

    x.bodyTag.attribute["class"]="bg=slate-2 bg=bg font-face=Lexend|/static/fonts/Lexend/Lexend.woff2 t-font=Lexend t-weight=400"
    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#0197d4|#054491 mb=1rem sh=slate-6 dark:sh=0"):
        x.importPlugin( await navBar(lang))


    return x.RESPONSE()