from nexelpy import Plugin, Nextyle
from .dict_sidebar_info import list_sidebar

def render_sidebar_content(x):
    for section in list_sidebar:
        category_title = list(section.keys())[0]
        items_dict = list(section.values())[0]
        summary_id = f"sidebar-{category_title.replace(' ', '-')}"
        with x.details(Class="mb-2"):
            with x.summary(id=summary_id, Class="fw-bold text-secondary cursor-pointer py-1 px-0", data__collapse__sidebar="false", click=[
                ["toggleCollapse", "this", 0, 1000],
                ["getAttr", "this", ["data-collapse-sidebar", "dc"]],
                ["if", "{ dc == 'true' }", [["setAttr", "this", "data-collapse-sidebar", "false"]]],
                ["else", [["setAttr", "this", "data-collapse-sidebar", "true"]]],
            ]):
                x.span(category_title)
            with x.ul(Class="list-unstyled ps-3 mt-1"):
                for sub_item in items_dict:
                    for title, href in sub_item.items():
                        with x.li(Class="mb-1"):
                                x.button(title, Class="btn", data__href=f"/docs{href}", click=[
                                    ["getCookie", "language", "lang"],
                                    ["getAttr", "this", ["data-href", "href"]],
                                    ["if", "{ lang == 'fa' }", ["redirect", "{ href }/fa"]],
                                    ["else", ["redirect", "{ href }"]],
                                ])

with Nextyle(__file__) as y:
    with y.scoping():
        y.select(".s-desktop").display("none", lg="flex").flex_direction("column").height(lg="calc(100vh - 150px)").overflow_y(lg="auto")
        y.select(".s-mobile").display("flex", lg="none")
        y.select(".s-menu").width("70vw").max_width("360px").height("70vh").background_color("#daeeff").padding("2rem").border_radius("1rem").border("1px solid black")
        y.select(".s-search").width("70vw", lg="50vw").height("70vh", lg="50vh").overflow_y("auto")

async def sideBar():
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)

    with x.scoping():
        with x.div(Class="s-desktop p-3"):
            x.input(Class="form-control mb-3", placeholder="search", focusin=[["blur", "this"], ["showModal", "#search-dialog", {}, True, 0, 1000]])
            render_sidebar_content(x)

        with x.div(Class="s-mobile align-items-center gap-2 mb-3"):
            x.button("☰", Class="btn btn-outline-primary text-nowrap", click=["showDialog", ["#sidebar-dialog", "start-top", 0, 10, True], ["this", "center-bottom"], 0, 800])
            x.input(Class="form-control", placeholder="search", focusin=[["blur", "this"], ["showModal", "#search-dialog", {}, True, 0, 1000]])

        with x.dialog(id="search-dialog"):
            with x.div(Class="p-3 bg-secondary rounded s-search"):
                with x.div(Class="pb-3", dir="rtl"):
                    x.button("✕", Class="btn btn-sm btn-outline-light", click=["hideModal", "#search-dialog", 0, 500])
                x.input(Class="form-control", placeholder="search", props="autofocus", keyup=[
                    ["debounce", 1000],
                    ["getValue", "this", "ss"],
                    ["ajax", "/docs/search", "GET", {"search": "{ss}"}],
                    ["ajaxSuccess", [["setHtmlTrust", "#search-content", "{response.view}"]]],
                ])
                x.div(id="search-content", Class="my-3")

        with x.dialog(id="sidebar-dialog"):
            with x.div(Class="bg-light d-flex flex-column s-menu"):
                with x.div(Class="d-flex justify-content-between align-items-center mb-3 border-bottom pb-2"):
                    x.span("Navigation", Class="fw-bold text-dark")
                    x.button("✕", Class="btn btn-sm btn-outline-secondary", click=["hideDialog", "#sidebar-dialog", 0, 500])
                with x.div(Class="overflow-auto flex-grow-1", id="main-div-sidebar-container", data__sidebar__collapse__state=" "):
                    render_sidebar_content(x)

    return x.RESPONSE()
