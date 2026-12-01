from nexelpy import Route, View, Nextyle
from .plugins.seo_heade_tags import seo_tags
from .sidebar.sidebar import sideBar
from ..public_plugins.navbar.navbar import NavBar
from ..public_plugins.footer.footer import footer_site
from .content.doc_ccontent import doc_content

with Nextyle(__file__) as y:
    with y.scoping():
        y.select(".docScroll").height(lg="calc(100vh)").overflow_y(lg="auto")


def view_docs(html, title, prefix, route, description, canonical_url, lang="en"):
    @Route(prefix=prefix, route=route)
    async def doc():
        x = View(__file__, title=title)
        text_dir = "rtl" if lang == "fa" else "ltr"

        seo_tags(x, description, canonical_url, title, lang, route, prefix)
        x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/bootstrap/css/bootstrap.min.css")
        x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/quickevent/quickevent-markers.css")
        x.script(parent=x.headTag, type="module", src="/static/lib/quickevent/quickevent.min.js")
        x.link(parent=x.headTag, rel="stylesheet", href=y.href)

        x.importPlugin(await NavBar())

        with x.div(Class="container py-2"):
            with x.div(Class="row g-3"):
                #sidebar
                with x.div(Class="col-12 col-lg-3", id="sideBar-div"):
                    x.importPlugin(await sideBar())
                #contents doc
                with x.scoping(Class="col-12 col-lg", dir=text_dir):
                    with x.div(Class=f"{x.scopingSelector} docScroll"):
                        x.importPlugin(await doc_content(html))


        x.importPlugin(await footer_site())
        return x.RESPONSE()
