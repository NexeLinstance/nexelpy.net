from datetime import datetime
from nexelpy import Plugin, Nextyle

with Nextyle(__file__) as y:
    y.select(".nx-footer").background_color("white").background_image("linear-gradient(180deg, #023F7C, #002F5F)").color("#eaf2ed").color("#002F5F")
    y.select(".nx-footer-inner").width("min(1120px, calc(100% - 40px))").margin("0 auto")
    y.select(".nx-footer-feature").display("flex").flex_direction("column", md="row").align_items("flex-start", md="center").justify_content("space-between").gap("24px").padding("42px 0").border_bottom("1px solid #456056")
    y.select(".nx-footer-feature h2").font_size("24px").font_weight("700").margin("0 0 8px")
    y.select(".nx-footer-feature p").color("#bbd0c3").margin("0").line_height("1.7")
    y.select(".nx-footer-cta").display("inline-block").background_color("#d1ed83").color("#172d27").padding("11px 20px").border_radius("6px").font_weight("700").text_decoration("none").white_space("nowrap")
    y.select(".nx-footer-cta").hover().background_color("#e2f5ac").color("#172d27")
    y.select(".nx-footer-grid").display("grid").grid_template_columns("1fr", md="repeat(2, minmax(0, 1fr))", lg="1.6fr repeat(3, minmax(0, 1fr))").gap("32px").padding("44px 0")
    y.select(".nx-footer-brand").font_size("26px").font_weight("800").color("#ffffff").margin("0 0 12px")
    y.select(".nx-footer-brand span").color("#d1ed83")
    y.select(".nx-footer-description").color("#bbd0c3").line_height("1.8").margin("0").max_width("280px")
    y.select(".nx-footer-heading").font_size("14px").font_weight("700").color("#d1ed83").margin("4px 0 17px")
    y.select(".nx-footer-list").display("flex").flex_direction("column").align_items("flex-start").gap("12px")
    y.select(".nx-footer-link").color("#d7e5db").text_decoration("none").font_size("14px")
    y.select(".nx-footer-link").hover().color("#d1ed83").text_decoration("underline")
    y.select(".nx-footer-bottom").display("flex").flex_direction("column", md="row").justify_content("space-between").gap("8px").padding("18px 0 24px").border_top("1px solid #456056").color("#a9c0b1").font_size("12px")

async def footer_site():
    x = Plugin(__file__)
    x.link(parent=x.headTag, rel="stylesheet", href=y.href)

    with x.div(Class="nx-footer"):
        with x.div(Class="nx-footer-inner"):
            # with x.div(Class="nx-footer-feature"):
            #     with x.div():
            #         x.h2("Build something with NexelPy")
            #         x.p("Start with the essentials, then explore the framework at your own pace.")
            #     x.a("Read the documentation →", href="/docs", Class="nx-footer-cta")

            with x.div(Class="nx-footer-grid"):
                with x.div():
                    with x.p(Class="nx-footer-brand"):
                        x.span("Nexel")
                        x.span("Py")
                    x.p("A Python framework for building web applications with a clear, modular approach.", Class="nx-footer-description")

                with x.div():
                    x.h3("Get started", Class="nx-footer-heading")
                    with x.div(Class="nx-footer-list"):
                        x.a("Quick Start", href="/docs/quick-start", Class="nx-footer-link")
                        x.a("Installation", href="/docs/installation", Class="nx-footer-link")
                        x.a("All documentation", href="/docs", Class="nx-footer-link")

                with x.div():
                    x.h3("Open source", Class="nx-footer-heading")
                    with x.div(Class="nx-footer-list"):
                        x.a("Source code", href="https://github.com/nexelpy/nexelpy", target="_blank", rel="noopener noreferrer", Class="nx-footer-link")
                        x.a("Report an issue", href="https://github.com/nexelpy/nexelpy/issues", target="_blank", rel="noopener noreferrer", Class="nx-footer-link")

                with x.div():
                    x.h3("About this project", Class="nx-footer-heading")
                    x.p("NexelPy is built for developers who want to keep the structure of their applications understandable.", Class="nx-footer-description")

            # with x.div(Class="nx-footer-bottom"):
            #     x.span(f"© {datetime.now().year} NexelPy")
            #     x.span("Built with NexelPy")

    return x.RESPONSE()
