from nexelpy import Plugin


async def navBar(lang):
    x = Plugin(__file__) 
    theme = await x.REQUEST.cookies("theme") or "light"
    x.htmlTag.attribute["data-theme"] = theme
    x.link(parent=x.headTag, rel="stylesheet", href="pubic_plugins/quickdesign.css")
    with x.div(Class="container=ul bg=slate-2 bg=bg p=1rem br=1rem sh=12px "):

        with x.nav(Class="flex=row-between-center p=0.5rem neu-inset=3 response-scale=0.5|at-sm:0.6|at-md:0.6|at-lg:0.7|at-ws:0.9|ul:1"):

            with x.div():#brand
                with x.a(href="/"):
                    x.img(src="/static/logos/h-50/nexelpy-50.png",Class="neu=2 p=1rem w=180px")

            nav_list=[["Home","/","3d-home-icon.png"],["Docs","/docs","3d-documents-icon.png"],["Marketplace","/marketplace","3d-marketplace-icon.png"],["Cloud","/cloud","3d-clouds-icon.png"],["Workspace","/workspace","3d-workspace-icon.png"]]
            with x.div():#items
                with x.ul(Class="flex=row-center-center gap=0.5rem max-md:d=none"):
                    for i in nav_list:
                        with x.a(href=i[1]): 
                            with x.li(Class="flex=row-center-center gap=0 w=auto btn-neu=1 btn-size=1.2rem t-color=blue-18 hover:t-color=blue-13 dark:t-color=blue-8"):
                                x.img(Class="svg-size=50px neu-inset=2 p=3px t-color=red",src=f"/static/icon/{i[2]}")
                                x.span(i[0])
            with x.div():#btns(humberger and user setting)
                with x.div(Class="flex=row-end-center"):
                    # x.button("☰", type="button",Class="md:d=none btn-size=1.5rem mx=0.5rem btn-neu=4 w=60px h=60px", aria__label="menu")
                    x.img(src="/static/icon/3d-hamburger-menu-icon.png" ,Class="cursor=pointer w=60px btn-neu=3 p=0 mr=8px md:d=none",click=["toggleClass","#nav-response","d=none"])
                    x.img(src="/static/icon/3d-user-menu-ico.png" ,Class="cursor=pointer w=60px btn-neu=3 p=0 mr=2px",click=["toggleDialog",["#userMenu","end-top","5px","13px"],["this","end-bottom"]])


        with x.nav(id="nav-response",Class="flex=row-between-center p=1rem mt=1rem neu-inset=3 d=none"):#response items
            with x.div(Class="col=12"):
                with x.ul(Class="flex=col-start-center gap=0.75rem "):
                    for i in nav_list:
                        with x.a(href=i[1],Class="flex-self=stretch"): 
                            with x.li(Class="flex=row-start-center gap=0 w=100% btn-neu=1 btn-size=1.2rem t-color=blue-18 hover:t-color=blue-13"):
                                x.img(Class="svg-size=50px t-color=red",src=f"/static/icon/{i[2]}")
                                x.span(i[0])

    with x.dialog(id="userMenu"):
        with x.nav(Class="w=300px br=1rem p=1rem bg-slate-3 bg=bg"):
            with x.ul():
                with x.element(tagName="a" ,href="/profile"):
                    with x.li(Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4 hover:dark:bg=slate-16"):
                        x.span("profile",Class="t-select=none")
                        x.span("Guest",Class="t-color=slate-14 t-select=none")

                with x.a(href="/What-is-new"):
                    with x.li(Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4 hover:dark:bg=slate-16"):
                        x.span("What's new")
                        x.span(99,Class="bg=red br=50% circle=1.5rem t-color=slate-3")

                with x.a(href="/What-is-next"):        
                    with x.li(Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4 hover:dark:bg=slate-16"):
                        x.span("What's next")
                        x.span(2,Class="bg=slate-9 br=50% circle=1.5rem t-color=slate-3")

                with x.a(href="#"):        
                    with x.li(Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4  hover:dark:bg=slate-16",click=["showDialog",["#langChoice","start-top","18px"],["this","end-top"]]):
                        x.span("Language")
                        x.span(f"Persian >" if lang =="fa" else "English >",Class="t-color=slate-14")

                with x.a(href="#"):        
                    with x.li(Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4 hover:dark:bg=slate-16"):
                        x.span("Theme")
                        checkbox_state={"dark":"checked","light":"",None:""}
                        x.input(type="checkbox", Class="input-switch=slate-7 checked:input-switch=slate-10 hover:dark:bg=slate-16" ,props=checkbox_state[theme],change=[
                                                                                                                    ["getValue","this","theme"]
                                                                                                                    ,["if","{theme}==true",[['setAttr', 'html', 'data-theme', 'dark'],["setCookie", "theme", "dark"]]],
                                                                                                                    ["else",[['setAttr', 'html', 'data-theme', 'light'],["setCookie", "theme", "light"]]]
                                                                                                                    ])


                x.div(Class="hr=1px my=1rem")
                with x.button(Class="btn-neu=2 btn-size=1.3rem w=100% t-weight=300 p=0.5rem hover:bg=slate-4 hover:btn-size=1.3rem hover:t-weight=300 hover:dark:bg=slate-16"):
                    x.span("login",Class="bg-gradient=linear|to-bottom|#0197d4|#054491 w=100% br=0.5rem p=0.5rem t-color=slate-2")

    with x.dialog(id="langChoice"):
        with x.nav(Class="w=120px bg=slate-3 dark:bg=bg br=0.5rem p=1rem"):
            with x.ul():
                with x.a(href="#"):
                    x.li("English",Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4",click=[["setCookie", "lang", "en"],["redirect","{window.location.href}"]])
                with x.a(href="#"):
                    x.li("Persian",Class="neu=1 px=1rem p=0.5rem mt=0.5rem flex=row-between-center hover:bg=slate-4",click=[["setCookie", "lang", "fa"],["redirect","{window.location.href}"]])


    return x.RESPONSE()


