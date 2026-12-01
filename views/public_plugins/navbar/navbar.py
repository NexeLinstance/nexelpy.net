from nexelpy import Plugin, Nextyle

with Nextyle(__file__) as y:
    y.select(".nav-logo").width("120px", md="140px")
    y.select(".custom-navbar").display("flex").align_items("center").justify_content("space-between").height("60px")
    y.select(".nav-menu-list").display("flex").align_items("center").list_style_type("none").gap("20px").margin("0").padding("0")
    y.select(".logo-wrapper").display("flex").align_items("center").gap("15px")
    y.select(".nav-right-section").display("flex").align_items("center").gap("12px")
    y.select(".hamburger-btn").display("flex").align_items("center").font_size("20px").padding("4px 8px")
    y.select(".nav-link").text_decoration("none").color("#333").display("block").padding("10px 0")
    y.select(".mobile-menu-list").display("flex").flex_direction("column").list_style_type("none").padding("0")
    y.select(".mobile-menu-dialog").width("90vw").border_radius("10px").padding("20px").background("#f8f9fa").border("1px solid #dee2e6").box_shadow("0 4px 12px rgba(0,0,0,0.15)")

1
async def NavBar():
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)
    
    with x.div(Class="container-fluid  py-2 shadow-sm ", id="navbar-container"):
        with x.div(Class="container"):
            with x.div(Class="custom-navbar"):
                
                with x.div(Class="logo-wrapper"):
                    with x.a(href="/"):
                        x.img(src="/static/nexelpy-logo-text.png", Class="nav-logo")
                    x.button("☰", Class="d-md-none btn btn-outline-secondary hamburger-btn",
                             click=["showDialog", ["#navbar-hamburger", "center-top", 0, 0, True], ["#navbar-container", "center-bottom"], 0, 800])

                with x.div(Class="d-none d-md-block"):
                    with x.ul(Class="nav-menu-list align-items-center"):
                        with x.li(): x.a("Home", Class="nav-link", href="/")
                        with x.li(): x.a("Docs", Class="nav-link", href="/docs")
                        with x.li(): x.a("Marketplace", Class="nav-link", href="/marketplace")
                        with x.li(): x.a("Cloud", Class="nav-link", href="/cloud")
                        with x.li(): x.a("Workspace", Class="nav-link", href="/workspace")

                with x.div(Class="nav-right-section" ,style="position: relative; display: inline-flex;"):
                    # with x.select(id="language-selector-desktop", Class="form-select form-select-sm", change=[
                    #     ["getValue", "#language-selector-desktop", "language"],
                    #     ["setCookie", "language", "{language}", {"path": "/", "maxAge": 31536000}],
                    #     ["getCookie", "language", "lang"],
                    #     ["if", "{ lang == 'fa' }", ["redirect", "{ window.location.href }/fa"]],
                    #     ["else", ["redirect", "{ replace(window.location.href, '/fa', '') }"]],
                    # ]):
                    #     cookie_lang = await x.REQUEST.cookies("language")
                    #     x.option("English", value="en", props="selected" if cookie_lang != "fa" else "")
                    #     x.option("Persian", value="fa", props="selected" if cookie_lang == "fa" else "")
                        
                    x.img(src="/static/user-2.png", Class="rounded-circle border", style="cursor: pointer; width:50px; object-fit: cover;",
                        click=["showDialog", ["#user-dialog", "end-top", 0, 5, True], ["this", "center-bottom"], 0, 1000])
                    BadgeNumber = 15
                    x.span(BadgeNumber,Class=f"position-absolute top-25 start-100 translate-middle text-light bg-danger text-center rounded-circle",style="width:1.5rem;height:1.5rem;")

    with x.dialog(id="user-dialog"):
        with x.div(Class="bg-light p-3 rounded shadow border", style="width: 300px;"):
            with x.div(Class="d-flex flex-row my-1 justify-content-between rounded align-items-center bg-dark text-light"):
                x.p("User menu",Class="m-1")
                x.button("✕", Class="btn btn-sm text-light ", click=["hideDialog", "#user-dialog", 500])

            with x.div(Class="btn d-flex justify-content-between btn-light" ):
                x.p(f"profile",Class="m-0")
                x.span("mahziar",Class=f" text-secondary rounded-circle")
            x.hr(Class="m-1")
            with x.div(Class="btn d-flex justify-content-between btn-light" ,mouseenter=["hideDialog","#lang-select-menu"]):
                x.p(f"What's new",Class="m-0" )
                x.span(BadgeNumber,Class=f"bg-danger text-light rounded-circle",style="width:1.5rem;height:1.5rem;")
            x.hr(Class="m-1")
            with x.div(Class="btn d-flex justify-content-between btn-light" ,mouseenter=["hideDialog","#lang-select-menu"]):
                x.p(f"What's next",Class="m-0" )
            x.hr(Class="m-1")
            with x.div(Class="btn d-flex justify-content-between btn-light",
                       mouseenter=["showDialog",["#lang-select-menu","start-top",20,0,True],["#language-menu","end-top"],0,0]):
                x.p(f"language",Class="m-0")
                x.span("english >",Class=f" text-secondary rounded-circle" ,id="language-menu")
            with x.dialog(id="lang-select-menu"):
                cookie_lang = await x.REQUEST.cookies("language")

                with x.div(Class="bg-white p-1 rounded shadow border", style="width: 100px;"):
                    x.p(f"English"if cookie_lang=="fa" else "English ✤",Class="m-0 btn btn-light p-1 d-block",click=[
                        ["setCookie", "language", "en", {"path": "/", "maxAge": 31536000}],
                        ["redirect", "{ replace(window.location.href, '/fa', '') }"],
                    ])
                    x.hr(Class="m-1")
                    x.p(f"Persian ✤"if cookie_lang=="fa" else "Persian",Class="m-0 btn p-1 btn-light d-block",click=[
                            ["setCookie", "language", "fa", {"path": "/", "maxAge": 31536000}],
                            ["redirect", "{ window.location.href }/fa"],
                        ])
            x.hr(Class="m-1")
            with x.div(Class="btn d-flex justify-content-between btn-light" ,mouseenter=["hideDialog","#lang-select-menu"]):
                x.p(f"setting",Class="m-0")
            registerInfo={"login":"/Login","logout":"/logout","signup":"/signup"}
            x.hr(Class="m-1")
            x.a("Login",href=registerInfo["login"],Class="btn btn-primary w-100")
               


    with x.dialog(id="navbar-hamburger"): 
        with x.div(Class="mobile-menu-dialog"):
            with x.div(Class="d-flex justify-content-between align-items-center mb-3"):
                x.span("Menu", Class="fw-bold")
                x.button("✕", Class="btn btn-sm btn-outline-danger", click=["hideDialog", "#navbar-hamburger", 500])
            with x.ul(Class="mobile-menu-list"):
                for label, url in [("Home", "/"), ("Store", "/store"), ("Docs", "/docs"), ("Contact", "/contact")]:
                    with x.li(): 
                        x.hr()
                        x.a(label, Class="nav-link", href=url)
                    
    return x.RESPONSE()
