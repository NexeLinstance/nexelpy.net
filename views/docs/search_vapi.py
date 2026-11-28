from nexelpy import Vapi,Route,Pathing,Nextyle
from ..public_plugin.search_index_maker import SearchIndexGenerator
from .md.search_data import SEARCH_INDEX

generator = SearchIndexGenerator(Pathing(__file__,"./md")).generate()


def search_docs(query: str):
    query = query.strip().lower()
    if not query:
        return []
    
    results = []
    for page in SEARCH_INDEX:
        matched = False
        if query in page["title"].lower():
            matched = True
        else:
            for text_content in page["content"].values():
                if query in text_content.lower():
                    matched = True
                    break
        
        if matched:
            results.append([page["title"], page["url"]])
            
    return results
 
# with Nextyle(__file__) as y:
#     pass

@Route(prefix="/docs", route="/search")
async def search():
    x = Vapi(__file__)
    search_query = await x.REQUEST.payload("GET", "search")

    results = search_docs(search_query) if search_query else []


    if results:
        for title, url in results:
            with x.a(href=f"{url}", Class="card mb-2 text-decoration-none shadow-sm border hover-shadow transition"):
                with x.div(Class="card-body py-2 px-3 rounded"):
                    x.div(text=f"{title}", Class="fw-bold text-primary mb-1")
                    # x.div(text=f"{url}", Class="text-muted small text-truncate")
    else:
        with x.div(Class="text-center py-4 text-muted"):
            x.span(text="not find")
        
    return x.RESPONSE()


