def libs_importers(x):
    x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/bootstrap/css/bootstrap.min.css")
    x.script(parent=x.headTag, type="module", src="/static/lib/quickevent/quickevent.min.js")
    x.link(parent=x.headTag,rel="stylesheet",href="/static/lib/quickevent/quickevent-markers.css") 




