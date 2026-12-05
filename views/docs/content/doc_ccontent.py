from nexelpy import Plugin, Nextyle

with Nextyle(__file__) as y:
        with y.scoping():
            y.select("pre").margin("0 !important").border_top_left_radius("0 !important").border_top_right_radius("0 !important")
            y.select(".token.nexelpy-class").color("#46be99 !important")
            y.select(".token.nexelpy-method").color("#dfce5d !important")
            y.select(".token.nexelpy-var").color("#9cdcfe !important")
            y.select(".token.nexelpy-native-py").color("#c586c0 !important")
            y.select(".token.string").color("#ce9172 !important")
            y.select(".token.nexelpy-powerBlue").color("#569cd6 !important")
            y.select(".copy-to-clipboard").background_color("rgb(44, 44, 44)").display("flex").flex_direction("row").align_items("center").justify_content("space-between").gap("10px").padding("10px").color("rgb(189, 189, 189)").border_top_left_radius("15px").border_top_right_radius("15px")
            y.select(".copy-to-clipboard .code-title").min_width(0)
            y.select(".copy-to-clipboard .code-actions").display("flex").align_items("center").gap("10px").margin_inline_start("auto")
            y.select(".copy-to-clipboard img").cursor("pointer").width("20px")
            y.select("h1").font_size("2rem").font_weight("bold").margin_bottom("1rem")
            y.select("h2").font_size("1.5rem").font_weight("bold").margin_bottom("0.5rem")
            y.select("h3").font_size("1.3rem")
            y.select("h4").font_size("1.1rem")
            y.select("h5").font_size("1rem")
            y.select("h6").font_size("1rem")
            y.select("section").padding("1rem").border_radius("0.8rem").margin_bottom("1rem").border("1px solid #ccc").background_color("#f9f9f9")

            # table
            y.select("table").width("100%").margin_bottom("1rem").border_collapse("collapse").border("1px solid #ccc").background_color("#fff").direction("ltr")
            y.select("th").padding("0.7rem 0.9rem").border("1px solid #ccc").background_color("#f1f5f8").font_weight("bold").text_align("start")
            y.select("td").padding("0.7rem 0.9rem").border("1px solid #ccc").vertical_align("top")
            y.select("tbody tr:nth-child(even)").background_color("#f9f9f9")

async def doc_content(html):
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href="/static/lib/prism/prism-okaidia.min.css")
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/prism-core.min.js")
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/prism-python.min.js")
    x.script(parent=x.headTag, props="defer", src="/static/lib/prism/Prism-costom.js")
    x.script(parent=x.headTag,props="defer",src="/static/lib/prism/prism-markup.min.js")
    with x.scoping():
        with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
            x.div(text=html)
    return x.RESPONSE()
