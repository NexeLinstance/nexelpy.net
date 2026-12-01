from nexelpy import Plugin, Nextyle

with Nextyle(__file__) as y:
        y.select("pre").margin("0 !important").border_top_left_radius("0 !important").border_top_right_radius("0 !important")
        y.select(".token.nexelpy-class").color("#46be99 !important")
        y.select(".token.nexelpy-method").color("#dfce5d !important")
        y.select(".token.nexelpy-var").color("#9cdcfe !important")
        y.select(".token.nexelpy-native-py").color("#c586c0 !important")
        y.select(".token.string").color("#ce9172 !important")
        y.select(".token.nexelpy-powerBlue").color("#569cd6 !important")
        y.select(".copy-to-clipboard").background_color("rgb(44, 44, 44)").display("flex").flex_direction("row-reverse").align_items("center")\
                        .justify_content("space-between").padding("10px").color("rgb(189, 189, 189)").border_top_left_radius("15px").border_top_right_radius("15px")
        y.select(".copy-to-clipboard img").cursor("pointer").width("20px")

async def doc_content(html):
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/prism/prism-okaidia.min.css")
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/prism-core.min.js")
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/prism-python.min.js")
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/Prism-costom.js")
    with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
        x.div(text=html)
    return x.RESPONSE()
