from nexelpy import Route,View
from ..docs.plugins.libs_import import libs_importers
from ..public_plugins.navbar.navbar import NavBar
from ..public_plugins.footer.footer import footer_site

@Route("/")
async def landing():
    x = View(__file__)
    libs_importers(x)
    x.importPlugin(await NavBar())
#hero                
    with x.div(Class="container py-5 my-5"):
        with x.div(Class="row",):
            with x.div(Class="col-md-7 d-flex flex-column justify-content-center align-items-center"):
                with x.h1("", Class="display-4"):
                    x.span("A full web app.",)
                    x.br()
                    x.span(" One", Class="text-primary")
                    x.span("language.")
                x.p("HTML, CSS, JavaScript, Database – all in Python.", Class="lead")
                with x.div(Class="d-flex justify-content-center"):
                    x.a("Get Started →", Class="btn btn-primary btn-lg mx-1", href="/docs", role="button")
                    x.a("View on GitHub", Class="btn border btn-lg mx-1", href="https://github.com/nexelpy/nexelpy", role="button", target="_blank")

            with x.div(Class="col-md-5 d-flex justify-content-start align-items-center"):
                x.img(src="/static/nexelpy-logo-logo.png",style="width:400px;")
#6 icons
        with x.div(Class="container py-3 border rounded shadow-sm my-5"):
            with x.div(Class="row justify-content-center"):
                with x.div(Class="col-md text-center rounded border-end"):
                    x.img(src="/static/edit/View.png" ,Class="btn",style="height: 60px;")
             

                with x.div(Class="col-md text-center rounded   border-start border-end"):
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
        with x.div(Class="row justify-content-stat"): 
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
    x.importPlugin(await footer_site())

    return x.RESPONSE()