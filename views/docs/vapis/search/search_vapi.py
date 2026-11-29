from nexelpy import Vapi,Route
from ...md.search_data import SEARCH_INDEX

def search_docs(query: str, language: str = "en"):
    query = (query or "").strip().lower()
    language = (language or "en").strip().lower()

    if not query:
        return []

    results = []

    for page in SEARCH_INDEX:
        page_language = "fa" if page["url"].lower().rstrip("/").endswith("/fa") else "en"

        if page_language != language:
            continue

        matched = query in page["title"].lower()

        if not matched:
            for text_content in page["content"].values():
                if query in text_content.lower():
                    matched = True
                    break

        if matched:
            results.append([page["title"], page["url"]])

    return results


@Route(prefix="/docs", route="/search")
async def search():
    x = Vapi(__file__)
    search_query = await x.REQUEST.payload("GET", "search")
    language = await x.REQUEST.cookies("language")
    language = language or "en"

    results = search_docs(search_query, language) if search_query else []
    search_query = (search_query or "").strip()
    if results:
        for title, url in results:
            with x.a(href=url, Class="card mb-2 text-decoration-none shadow-sm border hover-shadow transition"):
                with x.div(Class="card-body py-2 px-3 rounded"):
                    x.div(text=title, Class="fw-bold text-primary mb-1")
    elif search_query:
        with x.div(Class="text-center py-4 text-muted"):
            x.span(text="نتیجه‌ای پیدا نشد" if language == "fa" else "No results found")


    return x.RESPONSE()

