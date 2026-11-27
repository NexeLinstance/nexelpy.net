from nexelpy import Plugin, Nextyle

sidebar = [
    {
        "Getting started": [
            {"Quick Start": "/quick-start"},
            {"Installation": "/installation"},
        ]
    },
    {
        "Releasing Plugin": [
            {"Tutorial 1": "README.md"},
            {"Tutorial 2": "tutorial-2.md"}, 
        ]
    },
        {
        "Releasing Plugin": [
            {"Tutorial 1": "README.md"},
            {"Tutorial 2": "tutorial-2.md"}, 
        ]
    },
        {
        "Releasing Plugin": [
            {"Tutorial 1": "README.md"},
            {"Tutorial 2": "tutorial-2.md"}, 
        ]
    },
        {
        "Releasing Plugin": [
            {"Tutorial 1": "README.md"},
            {"Tutorial 2": "tutorial-2.md"}, 
        ]
    },
        {
        "Releasing Plugin": [
            {"Tutorial 1": "README.md"},
            {"Tutorial 2": "tutorial-2.md"}, 
            {"Tutorial 1": "README.md"},
                        {"Tutorial 2": "tutorial-2.md"}, 
                        {"Tutorial 1": "README.md"},
                                    {"Tutorial 2": "tutorial-2.md"}, 
                                    {"Tutorial 1": "README.md"},
                                                {"Tutorial 2": "tutorial-2.md"}, 
                                                {"Tutorial 1": "README.md"},
                                                            {"Tutorial 2": "tutorial-2.md"}, 
        ]
    },
]    

with Nextyle(__file__, phone="@media (max-width: 1000px)") as y:
    y.select(".desktop-sidebar").display("flex")
    y.select(".mobile-sidebar-wrapper").display("none")


    y.select(".desktop-sidebar").display(phone="none")
    y.select(".mobile-sidebar-wrapper").display(phone="flex")
    y.select(".sideBar-menu-popover").width(phone="70vw").height(phone="70vh").background_color(phone="#daeeff").padding(phone="2rem").border_radius(phone="1rem").border(phone="1px solid black")
    y.select(".search-dialog-container").width("70vw",lg="50vw").height("70vh",lg="50vh")

async def sideBar():
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)
    
    def render_sidebar_content():
        for section in sidebar:
            category_title = list(section.keys())[0]
            items_dict = list(section.values())[0]
            
            with x.details(Class="mb-2"):
                with x.summary(Class="fw-bold text-dark cursor-pointer py-1",accordion="sileBar", click=["toggleCollapse", "this", 0, 1000]):
                    x.span(category_title)
                
                with x.ul(Class="list-unstyled ps-3 mt-1"):
                    for sub_item in items_dict:
                        for title, href in sub_item.items():
                            with x.li(Class="mb-1"):
                                x.button(title, Class="btn", data__href=f"/docs{href}", click=[
                                    ["getCookie", "language", "lang"],
                                    ["getAttr", "this", ["data-href", "href"]],
                                    ["if", "{ lang == 'fa' }", ["redirect", "{ href } /fa"]],
                                    ["else", ["redirect", "{ href }"]],
                                ])

    with x.div(Class="desktop-sidebar flex-column p-3 bg-light rounded shadow-sm"):
        x.input(Class="form-control form-control", placeholder="search",focusin=[["blur", "this"],["showModal", "#search-dialog",{},True,0,1000]])
        render_sidebar_content()

    with x.div(Class="mobile-sidebar-wrapper align-items-center gap-2 mb-3"):
        x.button("☰", Class="btn btn-outline-primary btn text-nowrap", 
                 click=["showDialog", ["#sidebar-dialog", "start-top", 0, 10, True], ["this", "center-bottom"], 0, 800])
        x.input(Class="form-control form-control", placeholder="search",focusin=[["blur", "this"],["showModal", "#search-dialog",{},True,0,1000]])


    with x.dialog(id="search-dialog",parent=x.bodyTag):
        with x.div( Class="p-3 bg-secondary rounded search-dialog-container"):
            with x.div(Class="pb-3", dir="rtl"):
                x.button("✕", Class="btn btn-sm btn-outline-light", click=["hideModal", "#search-dialog",1000, 500])
            x.input(Class="form-control form-control", placeholder="search",props="autofocus",
                keyup=[ ["debounce", 1000],["getValue","this","ss"],["ajax","/docs/search","GET",{"search":"{ss}"}],
                ["ajaxSuccess", [["setHtmlTrust","#search-content","{response.view}"]]] ])
            x.div(id="search-content",Class="my-3")

    with x.dialog(id="sidebar-dialog"):
        with x.div(Class="bg-light d-flex flex-column sideBar-menu-popover"):
            with x.div(Class="d-flex justify-content-between align-items-center mb-3 border-bottom pb-2"):
                x.span("Navigation", Class="fw-bold text-dark")
                x.button("✕", Class="btn btn-sm btn-outline-secondary", click=["hideDialog", "#sidebar-dialog", 0,500])
            
            with x.div(Class="overflow-auto flex-grow-1"):
                render_sidebar_content()

    return x.RESPONSE()
