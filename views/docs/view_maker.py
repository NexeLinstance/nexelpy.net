from nexelpy import Route,View,Nextyle
from .plugins.libs_import import libs_importers
from ..public_plugins.navbar.navbar import NavBar
from .sidebar.sidebar import sideBar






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



def view_docs(html, title, prefix, route, description, canonical_url, lang="en"):
    @Route(prefix=prefix, route=route)
    async def doc():
        text_dir = "rtl" if lang == "fa" else "ltr"
         
        x = View(__file__, title=title)
      
        
        x.meta(parent=x.headTag, name="description", content=description)
        x.link(parent=x.headTag, rel="canonical", href=canonical_url) 
        
  
        x.meta(parent=x.headTag, property="og:title", content=title)
        x.meta(parent=x.headTag, property="og:description", content=description)
        x.meta(parent=x.headTag, property="og:type", content="article")
        x.meta(parent=x.headTag, property="og:url", content=canonical_url)

        x.meta(parent=x.headTag, name="twitter:card", content="summary")
        x.meta(parent=x.headTag, name="twitter:title", content=title)
        x.meta(parent=x.headTag, name="twitter:description", content=description)

        if lang == "fa":
            fa_route = route
            en_route = route.removesuffix("/fa") 
        else:
            en_route = route
            fa_route = f"{route}/fa"

        base_domain = "https://nexelpy.net" 
        en_url = f"{base_domain}{prefix}{en_route}"
        fa_url = f"{base_domain}{prefix}{fa_route}"

        x.link(parent=x.headTag, rel="alternate", hreflang="en", href=en_url)
        x.link(parent=x.headTag, rel="alternate", hreflang="fa", href=fa_url)
        x.link(parent=x.headTag, rel="alternate", hreflang="x-default", href=en_url)


        libs_importers(x)
        
        x.importPlugin(await NavBar())

        with x.div(Class="container py-3"): #container

            with x.div(Class="row g-3"): #row

                with x.div(Class="col-12 col-lg-3 sidebar-column", id="sideBar-div"): #col sidebar 
                    x.importPlugin(await sideBar())

                with x.div(Class="col-12 col-lg", dir=text_dir): #col body docs container
                    with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
                        x.div(Class="docs-content", text=html,
                            #   click=[
                            #       ["getAttr","this",["data-src-copy","copy"]],
                            #       ["getAttr","this",["data-src-copyied","check"]],
                            #       ["setAttr","this",["src","{check}"]],
                            #       ["setAttr","this",["src","{copy}",1000]],]
                                  )
      


        return x.RESPONSE()
