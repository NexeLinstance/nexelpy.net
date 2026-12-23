from nexelpy import Plugin


async def navBar():
    x = Plugin(__file__)
    
    with x.div(Class="container=ul bg=slate-2 p=1rem br=1rem sh=12px "):

        with x.nav(Class="flex=row-between-center p=0.5rem neu-inset=3 response-scale=0.5|at-sm:0.6|at-md:0.6|at-lg:0.7|at-ws:0.9|ul:1"):

            with x.div():#brand
                with x.a(href="/"):
                    x.img(src="/static/logos/h-50/nexelpy-50.png",Class="neu=3 p=1rem w=180px")

            nav_list=[["Home","/","3d-home-icon.png"],["Docs","/docs","3d-documents-icon.png"],["Marketplace","/marketplace","3d-marketplace-icon.png"],["Cloud","/cloud","3d-clouds-icon.png"],["Workspace","/workspace","3d-workspace-icon.png"]]
            with x.div():#items
                with x.ul(Class="flex=row-center-center gap=0.5rem max-md:d=none"):
                    for i in nav_list:
                        with x.a(href=i[1]): 
                            with x.li(Class="flex=row-center-center gap=0 w=auto btn-neu=1 btn-size=1.2rem t-color=blue-18 hover:t-color=blue-13"):
                                x.img(Class="svg-size=50px t-color=red",src=f"/static/icon/{i[2]}")
                                x.span(i[0])
            with x.div():#btns(humberger and user setting)
                with x.div(Class="flex=row-end-center"):
                    # x.button("☰", type="button",Class="md:d=none btn-size=1.5rem mx=0.5rem btn-neu=4 w=60px h=60px", aria__label="menu")
                    x.img(src="/static/icon/3d-hamburger-menu-icon.png" ,Class="cursor=pointer w=60px btn-neu=3 p=0 mr=8px md:d=none",click=["toggleClass","#nav-response","d=none"])
                    x.img(src="/static/icon/3d-user-menu-ico.png" ,Class="cursor=pointer w=60px btn-neu=3 p=0 mr=2px")


        with x.nav(id="nav-response",Class="flex=row-between-center p=1rem mt=1rem neu-inset=3 d=none"):#response items
            with x.div(Class="col=12"):
                with x.ul(Class="flex=col-start-center gap=0.75rem "):
                    for i in nav_list:
                        with x.a(href=i[1],Class="flex-self=stretch"): 
                            with x.li(Class="flex=row-start-center gap=0 w=100% btn-neu=1 btn-size=1.2rem t-color=blue-18 hover:t-color=blue-13"):
                                x.img(Class="svg-size=50px t-color=red",src=f"/static/icon/{i[2]}")
                                x.span(i[0])

    return x.RESPONSE()


