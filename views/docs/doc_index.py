from nexelpy import View,Route

@Route(prefix="/docs",route="",sitemap=True)
async def doc_index():
    x = View(__file__)

    return x.RESPONSE()