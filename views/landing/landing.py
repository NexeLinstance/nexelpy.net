from nexelpy import View,Route
from pubic_plugins.navbar import navBar

@Route(route="/",sitemap=True)
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/quickdesign.css")
    x.script(parent=x.headTag, type="module", props="defer", src="https://nexelinstance.github.io/quickevent/quickevent.min.js")
    x.bodyTag.attribute["class"] = "bg=slate-2 font-face=Lexend|/static/fonts/Lexend/Lexend.woff2 t-font=Lexend t-weight=400"

    # with x.div():
    #     x.p("micro", Class="d=none max-sm:d=block ")
    #     x.p("at-sm", Class="d=none at-sm:d=block ")
    #     x.p("at-md", Class="d=none at-md:d=block ")
    #     x.p("at-lg", Class="d=none at-lg:d=block ")
    #     x.p("at-ws", Class="d=none at-ws:d=block ")
    #     x.p("at-ul", Class="d=none at-ul:d=block")
    #     x.p("at-uw", Class="d=none at-uw:d=block")

    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#0197d4|#054491  mb=1rem sh=slate-6"):
        
        x.importPlugin( await navBar())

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
    logos=["View","Plugin","Vapi","Nextyle","Nexcript","QuickDesign","QuickEvent","NTG.ntg"]
    with x.div(Class="container=ul p=1rem "):
        with x.div(Class="grid=1 sm:grid=2 md:grid=2 lg:grid=3 ws:grid=4 gap=1rem"):
            for i in logos:
                with x.div(Class="p=2rem neu-inset=3 flex=col-start-center cursor=pointer"):
                    x.img(src= f"/static/logos/h-50/{i}-50.png",Class="h=35px ")
                    x.div(Class="hr=slate-8  my=0.5rem flex-self=center")
                    x.p(Class="t=slate t-clamp=4",text="Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many")
                    x.span("read more...",Class="t-color=sky")

    
    with x.div(Class="container=ul mt=1rem"):
        with x.div(Class="flex=row neu=3"):
            with x.div(Class="col=6 p=2rem max-lg:d=none"):
                x.img(src=x.url("./static/vscode.png"),Class="neu-inset=4 p=1.5rem")

            with x.div(Class="col=6 p=2rem flex=col-start-center flex-self=stretch  max-lg:col=12"):
                with x.div(Class="neu-inset=4 p=2rem h=100%"):
                    x.h2("The Familiar Story")
                    x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
                    x.p("NexelPy brings several parts of that workflow into a Python-based project: define routes and build HTML views with Python, use Nextyle to generate CSS, and use QuickEvent to describe browser interactions with event-based commands.")
                    x.p("One project, with tools designed to work together.")

    with x.div(Class="container=ul my=1rem p=1rem"):
        with x.details(Class="mb=1rem"):
            x.summary("Why Trust NexelPy?",Class="neu=3 p=1rem ")
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0"):
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")

        with x.details(Class="mb=1rem"):
            x.summary("What Is Prepared Before Requests Are Handled?",Class="neu=3 p=1rem",id="m")
            with x.div(Class="neu-inset=3 p=2rem container=95% br-t=0"):
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
                x.p("A web projpect often means switching between Python, HTML, CSS, and JavaScript—and wiring their pieces together.")
    return x.RESPONSE()





