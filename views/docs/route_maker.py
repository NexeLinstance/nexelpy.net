from nexelpy import Route,View,Nextyle
from ..public_plugin.libs_import import libs_importers
from ..public_plugin.navbar import NavBar
from .sidebar import sideBar






with Nextyle(__file__, phone="@media (max-width: 1000px)") as y:
    y.select(".sidebar-column").width(phone="100%", lg="25%")
    y.select(".sidebar-column").width(phone="100%")
    y.select(".desktop-sidebar").display(phone="none")
    y.select(".mobile-sidebar-wrapper").display(phone="flex")



def make_doc_route(html, title, prefix, route, description, canonical_url, lang="en"):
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
        with x.div(Class="container py-3"):
            with x.div(Class="row g-3"):
                with x.div(Class="col-12 col-lg-3 sidebar-column", id="sideBar-div"):
                    x.importPlugin(await sideBar())

                with x.div(Class="col-12 col-lg", dir=text_dir):
                    with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
                        x.div(Class="docs-content", text=html,
                              click=[
                                  ["getAttr","this",["data-src-copy","copy"]],
                                  ["getAttr","this",["data-src-copyied","check"]],
                                  ["setAttr","this",["src","{check}"]],
                                  ["setAttr","this",["src","{copy}",1000]],])
      

        x.script(src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-core.min.js")
        x.script(src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-python.min.js")
        x.script(src=x.url("./Prism-costom.js"))


# """)
        return x.RESPONSE()
