from nexelpy import Plugin, Nextyle


with Nextyle(__file__) as y:
    with y.scoping():
        y.select(".n-user-panel").width("300px")
        y.select(".n-logo").width("220px", md="140px").height("40px")
        y.select(".n-bar").display("flex").align_items("center").justify_content("space-between").height("60px")
        y.select(".n-menu-list").display("flex").align_items("center").list_style_type("none").gap("20px").margin("0").padding("0")
        y.select(".n-logo-wrapper").display("flex").align_items("center").gap("15px")
        y.select(".n-right").display("inline-flex").align_items("center").gap("12px").position("relative")
        y.select(".n-hamburger").display("flex").align_items("center").font_size("20px").padding("4px 8px")
        y.select(".n-link").text_decoration("none").color("#333").display("block").padding("10px 0")
        y.select(".n-mobile-list").display("flex").flex_direction("column").list_style_type("none").padding("0")
        y.select(".n-mobile-dialog").width("90vw").border_radius("10px").padding("20px").background("#f8f9fa").border("1px solid #dee2e6").box_shadow("0 4px 12px rgba(0,0,0,0.15)")
        y.select(".n-avatar").cursor("pointer").width("50px").object_fit("cover")
        y.select(".n-badge").width("1.5rem").height("1.5rem")
        y.select(".n-language-panel").width("100px")


async def NavBar():
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)
    badge_number = 15

    with x.scoping():
        with x.div(Class="container-fluid py-2 shadow-sm", id="navbar-container"):
            with x.div(Class="container"):
                with x.div(Class="n-bar"):
                    with x.div(Class="n-logo-wrapper"):
                        with x.a(href="/"):
                            x.img(src="/static/nexelpy-logo-text.png", Class="n-logo")
                        x.button(
                            "☰",
                            Class="d-lg-none btn btn-outline-secondary n-hamburger",
                            click=["showDialog", ["#navbar-hamburger", "center-top", 0, 0, True], ["#navbar-container", "center-bottom"], 0, 800],
                        )

                    with x.div(Class="d-none d-lg-block"):
                        with x.ul(Class="n-menu-list"):
                            with x.li(): x.a("Home", Class="n-link", href="/")
                            with x.li(): x.a("Docs", Class="n-link", href="/docs")
                            with x.li(): x.a("Marketplace", Class="n-link", href="/marketplace")
                            with x.li(): x.a("Cloud", Class="n-link", href="/cloud")
                            with x.li(): x.a("Workspace", Class="n-link", href="/workspace")

                    with x.div(Class="n-right"):
                        x.img(
                            src="/static/user-2.png",
                            Class="rounded-circle border n-avatar",
                            click=["showDialog", ["#user-dialog", "end-top", 0, 5, True], ["this", "center-bottom"], 0, 1000],
                        )
                        x.span(badge_number, Class="position-absolute top-25 start-100 translate-middle text-light bg-danger text-center rounded-circle n-badge")

        cookie_lang = await x.REQUEST.cookies("language")
        with x.dialog(id="user-dialog"):
            with x.div(Class=f"bg-light p-3 rounded shadow border n-user-panel" ):
                with x.div(Class="d-flex flex-row my-1 justify-content-between rounded align-items-center bg-dark text-light"):
                    x.p("User menu", Class="m-1")
                    x.button("✕", Class="btn btn-sm text-light", click=["hideDialog", "#user-dialog", 500])

                with x.div(Class="btn d-flex justify-content-between btn-light"):
                    x.p("profile", Class="m-0" )
                    x.span("mahziar", Class="text-secondary rounded-circle")
                x.hr(Class="m-1")
                with x.div(Class="btn d-flex justify-content-between btn-light", mouseenter=["hideDialog", "#lang-select-menu"]):
                    x.p("What's new", Class="m-0")
                    x.span(badge_number, Class="bg-danger text-light rounded-circle n-badge")
                x.hr(Class="m-1")
                with x.div(Class="btn d-flex justify-content-between btn-light", mouseenter=["hideDialog", "#lang-select-menu"]):
                    x.p("What's next", Class="m-0")
                x.hr(Class="m-1")
                with x.div(
                    Class="btn d-flex justify-content-between btn-light",
                    mouseenter=["showDialog", ["#lang-select-menu", "start-top", 20, 0, True], ["#language-menu", "end-top"], 0, 0],
                ):
                    x.p("language", Class="m-0")
                    x.span("English >" if cookie_lang == "en" else "Persian >", Class="text-secondary rounded-circle", id="language-menu")

                x.hr(Class="m-1")
                with x.div(Class="btn d-flex justify-content-between btn-light", mouseenter=["hideDialog", "#lang-select-menu"]):
                    x.p("setting", Class="m-0")
                register_info = {"login": "/Login", "logout": "/logout", "signup": "/signup"}
                x.hr(Class="m-1")
                x.a("Login", href=register_info["login"], Class="btn btn-primary w-100")

        with x.dialog(id="lang-select-menu"):
            with x.div(Class="bg-white p-1 rounded shadow border n-language-panel"):
                x.p("English" if cookie_lang == "fa" else "English ✤", Class="m-0 btn btn-light p-1 d-block", click=[
                    ["setCookie", "language", "en", {"path": "/", "maxAge": 31536000}],
                    ["setText","#language-menu","English >"],
                    ["redirect", "{ replace(window.location.href, '/fa', '') }"],
                ])
                x.hr(Class="m-1")
                x.p("Persian ✤" if cookie_lang == "fa" else "Persian", Class="m-0 btn p-1 btn-light d-block", click=[
                    ["setCookie", "language", "fa", {"path": "/", "maxAge": 31536000}],
                    ["setText","#language-menu","Persian >"],
                    ["if","{window.location.pathname == '/'}",["redirect", "{ window.location.href }fa"]],
                    ["else",["redirect", "{ window.location.href }/fa"]]
                    
                ])

        with x.dialog(id="navbar-hamburger"):
            with x.div(Class="n-mobile-dialog"):
                with x.div(Class="d-flex justify-content-between align-items-center mb-3"):
                    x.span("Menu", Class="fw-bold")
                    x.button("✕", Class="btn btn-sm btn-outline-danger", click=["hideDialog", "#navbar-hamburger", 500])
                with x.ul(Class="n-mobile-list"):
                    for label, url in [("Home", "/"), ("Store", "/store"), ("Docs", "/docs"), ("Contact", "/contact")]:
                        with x.li():
                            x.hr()
                            x.a(label, Class="n-link", href=url)

    return x.RESPONSE()
