from nexelpy import Plugin


async def footer(lang):
    x = Plugin(__file__)
    with x.div(Class="container=100% p=1rem bg-gradient=linear|to-bottom|#054491|#0197d4 "):
        with x.div(Class="container=ul bg=slate-2 bg=bg p=1rem br=1rem sh=12px "):
            with x.footer(Class="flex=row-around-center max-sm:flex=row-start-center max-sm:gap=0.5rem p=1rem neu-inset=3 response-scale=0.5|at-sm:0.6|at-md:0.6|at-lg:0.7|at-ws:0.9|ul:1"):
                #---------------------------------------------------col1
                with x.div(Class="flex=col-center-center"):
                    with x.div(Class="neu=2 p=0.5rem mb=0.75rem t-select=none flex=row-start-center t-size=1.1rem"):
                        x.span("nexelpy version : ")
                        # x.span(id="footer-spiner-1")
                        x.span(" ",Class="t-color=green-15 ml=0.5rem",loadDOM=[
                            ["showSpiner", "this", "ring", "1rem", "blue", 10, 0, 0],
                            ["ajax", "https://api.github.com/repos/nexelpy/nexelpy/releases/lates", "GET"],
                            ["ajaxSuccess", [["hideSpiner","this"],["setText","this","{response.tag_name}"]]]                            
                            ])
                    with x.div(Class="neu=2 p=0.5rem t-select=none w=100% flex=row-center-center t-size=1.1rem"):
                        x.span("QuickEvent version : ")
                        # x.span(id="footer-spiner-2",Class="d=inline w=2rem")
                        x.span("",Class="t-color=green-15 d=inline-block ml=0.5rem mr=1rem",loadDOM=[
                            ["showSpiner", "this", "ring", "1rem", "blue", 10,0,0],
                            ["ajax", "https://api.github.com/repos/NexeLinstance/quickeven/tags?per_page=1", "GET"],
                            ["ajaxSuccess", [["hideSpiner","this"],["setText","this","{response[0].name}"]]]
                        ])
                #---------------------------------------------------col2
                with x.div(Class="flex=col-center-center"):
                    with x.div(Class="flex=row gap=1rem mt=0.5rem"):
                        with x.a(href="https://github.com/nexelpy/nexelpy",target="_blank"): x.img(src="/static/icon/icons8-github-100.png" ,Class="neu=2 svg-size=45px m=0.3rem filter=saturate-0.4 hover:filter=contrast-2")
                        with x.a(href="https://pypi.org/project/nexelpy/",target="_blank"): x.img(src="/static/icon/icons8-python-100.png" ,Class="neu=2 svg-size=45px m=0.3rem filter=saturate-0.4 hover:filter=none")
                        x.img(src="/static/icon/icons8-telegram-app-100.png" ,Class="neu=2 svg-size=45px m=0.3rem filter=saturate-0.4 hover:filter=none")
                    with x.div(Class="flex=row gap=1rem"):
                        x.img(src="/static/icon/icons8-youtube-100.png" ,Class="neu=2 svg-size=45px m=0.3rem p=0.25rem filter=saturate-0.4 hover:filter=none")
                        x.img(src="/static/icon/icons8-gmail-100.png" ,Class="neu=2 svg-size=45px m=0.3rem p=0.25rem filter=saturate-0.4 hover:filter=none")
                        x.img(src="/static/icon/icons8-instagram-100.png" ,Class="neu=2 svg-size=45px m=0.3rem filter=saturate-0.4 hover:filter=none")
                #---------------------------------------------------col3
                with x.div(Class="flex=col-start-center"):
                    with x.ul(Class="t=1.3rem p=1rem neu-inset=2 t-color=slate-14"):
                        with x.a(href="#"):x.li("Syntax Refrence" ,Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("fine tune ai agent",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Documentaition",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Examples",Class="hover:t-color=slate-18")
                #---------------------------------------------------col4
                with x.div(Class="flex=col-start-center"):
                    with x.ul(Class="t=1.3rem p=1rem neu-inset=2 t-color=slate-14"):
                        with x.a(href="#"):x.li("Download QuickEvent",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Whats`s new?",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("NTG Extention",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("License",Class="hover:t-color=slate-18")
                #---------------------------------------------------col4
                with x.div(Class="flex=col-start-center"):
                    with x.ul(Class="t=1.3rem p=1rem neu-inset=2 t-color=slate-14"):
                        with x.a(href="#"):x.li("Discussions nexelpy",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Discussions QuickEvent",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Discussions QuickDesign",Class="hover:t-color=slate-18")
                        with x.a(href="#"):x.li("Sponcering",Class="hover:t-color=slate-18")

    return x.RESPONSE()
