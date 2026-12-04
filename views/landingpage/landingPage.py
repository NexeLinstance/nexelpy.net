from nexelpy import Route,View,Nextyle
from .libs_import import libs_importers
from ..public_plugins.navbar.navbar import NavBar
from ..public_plugins.footer.footer import footer_site
from . import texts

with Nextyle(__file__) as y:
    y.select(".bg-gradients").background_color("white").background_image("linear-gradient(180deg, #0197d4, #054491)")\
                                .padding("10rem 0").border_bottom_right_radius("1rem").border_bottom_left_radius("2rem")
    
    y.select(".faq-body").width("98%")
    y.select(".collapse-hide-btn").width("50px").height("50px").hover().filter("hue-rotate(200deg)")

@Route("/")
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag,rel="stylesheet",href=y.href)
    x.link(parent=x.headTag,rel="icon",href="/static//edit/nexelpy-logo-logo.png",type="image/png")
    libs_importers(x)
    x.importPlugin(await NavBar())
#hero                
    with x.div(Class="container "):
        with x.div(Class="row bg-gradients",):
            with x.div(Class="col-md-7 d-flex flex-column justify-content-center align-items-center"):
                with x.h1("", Class="display-4 text-light"):
                    x.span("A full web app.",)
                    x.br()
                    x.span(" One", Class="text-dark")
                    x.span("language.")
                x.p("HTML, CSS, JavaScript, Database – all in Python.", Class="lead")
                with x.div(Class="d-flex justify-content-center"):
                    x.a("Get Started →", Class="btn btn-primary btn-lg mx-1", href="/docs", role="button")
                    x.a("View on GitHub", Class="btn btn-light border btn-lg mx-1", href="https://github.com/nexelpy/nexelpy", role="button", target="_blank")

            with x.div(Class="col-md-5 d-flex justify-content-start align-items-center"):
                x.img(src="/static/nexelpy-logo-logo.png",style="width:400px;")
#6 icons
        with x.div(Class="container py-3 border rounded shadow-sm my-4"):
            with x.div(Class="row justify-content-center"):
                with x.div(Class="col-md text-center rounded border-end"):
                    x.img(src="/static/edit/View.png" ,Class="btn",style="height: 60px;")
             

                with x.div(Class="col-md text-center rounded  border-start border-end"):
                    x.img(src="/static/edit/Plugin.png",Class="btn",style="height: 60px;")
                  
    
                with x.div(Class="col-md text-center rounded   border-start border-end"):
                    x.img(src="/static/edit/Vapi.png",Class="btn",style="height: 60px;")
              

                with x.div(Class="col-md text-center rounded   border-start border-end"):
                    x.img(src="/static/edit/Nextyle.png",Class="btn",style="height: 60px;")
              
            
                with x.div(Class="col-md text-center rounded   border-start border-end"):
                        x.img(src="/static/edit/Nexcript.png",Class="btn",style="height: 60px;")
                
                
                with x.div(Class="col-md text-center rounded  border-start "):
                        x.img(src="/static/edit/QE.png",Class="btn",style="height: 60px;")
                    

# The Familiar Story  
        with x.div(Class="row border rounded shadow mb-3"):
            with x.div(Class="col"):
                with x.div(Class="d-flex flex-column align-items-center justify-content-center p-4"):
                    x.img(src=x.url("./static/hero-coding.webp"), Class="w-100")
            with x.div(Class="col-md-6 d-flex"):
                with x.div(Class="d-flex flex-column justify-content-center flex-grow-1 p-4"):
                    x.h2(texts.h1, Class="my-4")
                    x.p(texts.p1)
                    x.p(texts.p2)
                    x.b(texts.b1)


                    
# FAQ
        with x.div(Class="p-1 mb-3"):
            with x.details(Class="mb-3"):
                x.summary(texts.h2,Class="d-block p-3 rounded border shadow marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ",id="sum-1")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.h2(texts.h2)
                    x.p(texts.p3 ,Class="my-0")
                    x.p(texts.p4)
                    x.h2(texts.h3)
                    x.p(texts.p5 ,Class="my-0")
                    x.p(texts.p6)
                    x.h2(texts.h4)
                    with x.ul():
                        with x.li():
                            x.b(texts.li1["b"])
                            x.p(texts.li1["p"])
                        with x.li():
                            x.b(texts.li2["b"])
                            x.p(texts.li2["p"])
                        with x.li():
                            x.b(texts.li3["b"])
                            x.p(texts.li3["p"])
                    x.h2(texts.h5)
                    x.p(texts.p7)
                    x.h2(texts.h6)
                    x.p(texts.p8 ,Class="my-0")
                    x.p(texts.p9)
                    with x.div(Class="d-flex justify-content-end"):
                        x.img(src="/static/icon/collapse_all.png",Class="collapse-hide-btn shadow btn border",click=["hideCollapse", "#sum-1", 0, 700])

            with x.details(Class="mb-3"):
                x.summary(texts.summary1,Class="d-block p-3 rounded border shadow marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ",id="sum-2")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.h2(texts.h7)
                    x.p(texts.p10 ,Class="my-0")
                    x.p(texts.p11)
                    x.h2(texts.h8)
                    x.p(texts.p11_2)
                    with x.ul():
                        x.li(texts.li10)
                        x.li(texts.li11)
                        x.li(texts.li12)
                        x.li(texts.li13)
                        x.li(texts.li14)
                        x.li(texts.li15)
                        x.li(texts.li16)
                    x.p(texts.p12)               
                    x.h2(texts.h9)
                    x.p(texts.p13 ,Class="my-0")
                    x.p(texts.p14)
                    x.h2(texts.h10)
                    x.p(texts.p15 ,Class="my-0")
                    x.p(texts.p16 ,Class="my-0")
                    x.p(texts.p17)
                    with x.div(Class="d-flex justify-content-end"):
                        x.img(src="/static/icon/collapse_all.png",Class="collapse-hide-btn shadow btn border",click=["hideCollapse", "#sum-2", 0, 700])

            with x.details(Class="mb-3"):
                x.summary(texts.h11,Class="d-block p-3 rounded border shadow marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ",id="sum-3")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.p(texts.p18)
                    x.a(texts.a1["text"],href=texts.a1["link"],Class="btn btn-dark ")
                    x.a(texts.a2["text"],href=texts.a2["link"],Class="btn btn-dark mx-3",target="_blank")
                    with x.div(Class="d-flex justify-content-end"):
                        x.img(src="/static/icon/collapse_all.png",Class="collapse-hide-btn shadow btn border",click=["hideCollapse", "#sum-3", 0, 700])

        with x.div(Class="row align-items-center border rounded shadow mb-3 p-4"):
            with x.div(Class="col-md-9"):
                with x.h3("Ready to build with ", Class="mb-2"):
                    x.span("NexelPy?", Class="text-primary")
                x.p("Explore the documentation and create your first project.", Class="mb-0")
            with x.div(Class="col-md-3 d-flex  justify-content-end"):
                x.a("Get Started →", Class="btn btn-primary btn", href="/docs", role="button")

    x.importPlugin(await footer_site())

    return x.RESPONSE()