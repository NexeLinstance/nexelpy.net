from nexelpy import View,Route
from pubic_plugins.navbar import navBar

@Route(route="/marketplace",sitemap=True)
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/quickdesign.css")
    x.script(parent=x.headTag, type="module", props="defer", src="https://nexelinstance.github.io/quickevent/quickevent.min.js")
    x.bodyTag.attribute["class"] = "bg=slate-2 font-face=Lexend|/static/fonts/Lexend/Lexend.woff2 t-font=Lexend t-weight=400"

    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#0197d4|#054491  mb=1rem sh=slate-6"):
        x.importPlugin( await navBar())

    with x.div(Class="container=ul p=1rem br=1rem neu=3 mt=2rem"):
        with x.div(Class="flex=row-start-center neu-inset=3"):
            x.img(src="/static/icon/3d-marketplace-icon.png",Class="svg-size=100px t-weight=700")
            x.p("Marketplace is coming soon",Class="t-size=2rem")
        with x.div(Class="mt=1rem"):
            x.p("what is marketplace?",Class="t-size=1.5rem")
            x.p(Class="t=slate-17",text="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many")
            x.p(Class="t=slate-17",text="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many")
            x.p(Class="t=slate-17",text="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many")

    return x.RESPONSE()