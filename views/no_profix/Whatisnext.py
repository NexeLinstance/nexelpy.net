from nexelpy import View,Route
from pubic_plugins.navbar import navBar

@Route(route="/What-is-next",sitemap=True)
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/quickdesign.css")
    x.script(parent=x.headTag, type="module", props="defer", src="https://nexelinstance.github.io/quickevent/quickevent.min.js")
    x.bodyTag.attribute["class"] = "bg=slate-2 font-face=Lexend|/static/fonts/Lexend/Lexend.woff2 t-font=Lexend t-weight=400"
    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#0197d4|#054491  mb=1rem sh=slate-6"):
        x.importPlugin( await navBar())

    return x.RESPONSE()


