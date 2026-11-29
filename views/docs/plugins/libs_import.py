def libs_importers(x):
    x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/bootstrap/css/bootstrap.min.css")
    # x.script(parent=x.headTag, src="/static/lib/bootstrap/js/bootstrap.bundle.min.js", props="defer")
    x.script(parent=x.headTag, type="module", src="/static/lib/quickevent/quickevent.min.js")
    x.link(parent=x.headTag,rel="stylesheet",href="/static/lib/quickevent/quickevent-markers.css") 
    x.link(parent=x.headTag,rel="stylesheet",href=x.url("./view_maker.css")) 
    x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/prism/prism-okaidia.min.css")
    x.script(parent=x.headTag,props="defer",src="/static/lib/prism/prism-core.min.js")
    x.script(parent=x.headTag,props="defer",src="/static/lib/prism/prism-python.min.js")
    x.script(parent=x.headTag,props="defer",src=x.url("/static/lib/prism/Prism-costom.js"))



