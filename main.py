from nexelpy import Nexelpy,View

app = Nexelpy(__file__,)#mountStatics="",secretKey="",ignore_watch_dirs=""


@app.route("/fordoc")
async def ff():
    x = View(__file__,title="Nexelpy")

    x.raw_html("""
                <h1>This is a Heading</h1>
                <p>This is a paragraph.</p>
            """)

    return x.RESPONSE()


if __name__ == "__main__" :  
    app.run() 


