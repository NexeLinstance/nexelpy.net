from nexelpy import Route,View,Nextyle
from .plugins.libs_import import libs_importers
from ..public_plugins.navbar.navbar import NavBar
from .sidebar.sidebar import sideBar
from .plugins.seo_heade_tags import seo_tags
from ..public_plugins.footer.footer import footer_site



with Nextyle(__file__, phone="@media (max-width: 1000px)") as y:
    y.select(".sidebar-column").width(phone="100%", lg="25%")
    y.select(".sidebar-column").width(phone="100%")
    y.select(".desktop-sidebar").display(phone="none")
    y.select(".mobile-sidebar-wrapper").display(phone="flex")

    #prism
    y.select("pre").margin("0 !important").border_top_left_radius("0 !important").border_top_right_radius("0 !important")
    y.select(".token.nexelpy-class").color("#46be99  !important")
    y.select(".token.nexelpy-method").color("#dfce5d !important")
    y.select(".token.nexelpy-var").color("#9cdcfe !important")
    y.select(".token.nexelpy-native-py").color("#c586c0 !important")
    y.select(".token.string").color("#ce9172 !important")
    y.select(".token.nexelpy-powerBlue").color("#569cd6 !important")

    #copy-clipboard
    y.select(".copy-to-clipboard").background_color("rgb(44, 44, 44)").display("flex").flex_direction("row-reverse")\
                    .align_items("center").justify_content("space-between").padding("10px").color("rgb(189, 189, 189)")\
                    .border_top_left_radius("15px").border_top_right_radius("15px")
    y.select(".copy-to-clipboard img").cursor("pointer").width("20px")

    y.select(".docs-scroll-column").height("calc(100vh - 150px)").overflow_y("auto")


def view_docs(html, title, prefix, route, description, canonical_url, lang="en"):
    @Route(prefix=prefix, route=route)
    async def doc():
        text_dir = "rtl" if lang == "fa" else "ltr"
        x = View(__file__, title=title)
        seo_tags(x,description,canonical_url,title,lang,route,prefix)
        libs_importers(x)
        x.importPlugin(await NavBar())

        with x.div(Class="container py-2"): #container

            with x.div(Class="row g-3"): #row

                with x.div(Class="col-12 col-lg-3 sidebar-column docs-scroll-column bg-light rounded ", id="sideBar-div"): #col sidebar 
                    x.importPlugin(await sideBar())

                with x.div(Class="col-12 col-lg  docs-scroll-column", dir=text_dir): #col body docs container
                    with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
                        x.div( text=html)
        x.importPlugin(await footer_site())
        return x.RESPONSE() 
