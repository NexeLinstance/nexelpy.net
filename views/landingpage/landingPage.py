from nexelpy import Route,View,Nextyle
from ..docs.plugins.libs_import import libs_importers
from ..public_plugins.navbar.navbar import NavBar
from ..public_plugins.footer.footer import footer_site

with Nextyle(__file__) as y:
    y.select(".bg-gradients").background_color("white").background_image("linear-gradient(180deg, #0197d4, #054491)")\
                                .padding("10rem 0").border_bottom_right_radius("1rem").border_bottom_left_radius("2rem")
    
    y.select(".faq-body").width("98%")

@Route("/")
async def landing():
    x = View(__file__)
    x.link(parent=x.headTag,rel="stylesheet",href=y.href)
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
            with x.div(Class="col-md-6 p-4"):
                x.h2("The Familiar Story", Class=" my-4")
                x.p("""You start a new web project. Juggling virtual environments, complex build tools, Webpack configs, and state synchronization across multiple languages drains your momentum.""")
                x.b("NexelPy Breaks This Cycle.")
                x.p(""" By unifying your interface, routing, styling, and database access into clean, async Python code, you ship real applications faster than ever.""")
            with x.div(Class="col-md-6 p-4"):
                
                with x.pre(Class="bg-dark text-white rounded p-3"):
                    x.code("""from nexelpy import NexelPy, View

app = NexelPy(__file__)

@app.route("/")
async def home():
    x = View(__file__, title="NexelPy")
    x.h1("Hello, NexelPy!")
    return x.RESPONSE()

if __name__ == "__main__":
    app.run()
""")
                    
# FAQ
        with x.div(Class="p-1 mb-3"):
            with x.details(Class="mb-3"):
                x.summary("Why trust nexelpy",Class="d-block text-white bg-dark p-3 rounded  marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.p("""
                    NexelPy is built on Starlette — one of the most mature and fastest ASGI frameworks for Python.

                    Feature	Starlette (NexelPy)	Other Frameworks
                    Async-native (ASGI)	✅	❌ (WSGI, limited async)
                    WebSocket	✅ Native	⚠️ Requires separate channel
                    HTTP/2	✅	⚠️
                    Request speed	🥇 Fastest	🐢 Slower
                    Overhead	Negligible	Medium to high
                    Starlette outperforms most Python frameworks in benchmarks. NexelPy is built on this foundation and has no extra middleware in the kernel — so every request in NexelPy is as fast as a pure Starlette request.

                    What We Don't Do (And Why It Matters)
                    ❌ Regenerate CSS/JS on every request — NexelPy doesn't. Only on startup.
                    ❌ Re-read AST on every request — NexelPy doesn't. Only in __init__.
                    ❌ Use a slow template engine — NexelPy doesn't have one. It's a string builder.
                    If Starlette is fast enough for you, NexelPy is too.
                    """)

            with x.details(Class="mb-3"):
                x.summary("Contribution",Class="d-block text-white bg-dark p-3 rounded  marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.p("Writing a plugin? Have an idea? NexelPy was designed for plugin extensibility from the start, and we welcome contributions.Share your plugins with others. Your code can be a tiny card, a full page, or an entire website. It can be a security tool or an SEO helper.")

            with x.details(Class="mb-3"):
                x.summary("Need Help?",Class="d-block text-white bg-dark p-3 rounded  marker-caret",click=["toggleCollapse", "this", 0, 700],accordion="FAQ")
                with x.div(Class="faq-body p-3 bg-light shadow border mx-auto"):
                    x.p("f you encounter any issues while working with the framework, please let us know.")

    x.importPlugin(await footer_site())

    return x.RESPONSE()