from nexelpy import Vapi, Route
from ...md.search_data_en import SEARCH_INDEX as SEARCH_INDEX_EN
from ...md.search_data_fa import SEARCH_INDEX as SEARCH_INDEX_FA

import re

PERSIAN_LETTERS = re.compile(r"[\u0621-\u063A\u0641-\u064A\u0671-\u06D3\u06FA-\u06FF]")

def search_docs(query: str):
    query = (query or "").strip().casefold()
    if not query: return []
    index = SEARCH_INDEX_FA if PERSIAN_LETTERS.search(query) else SEARCH_INDEX_EN
    results = []
    for page in index:
        content = page.get("content") or {}
        texts = {tag: [value] if isinstance(value, str) else value or [] for tag, value in content.items()}
        searchable = [page.get("title", "")] + [text for values in texts.values() for text in values if isinstance(text, str)]
        if not any(query in text.casefold() for text in searchable): continue
        title = next((text for tag in ("h2", "h3", "h4", "h5", "h6") for text in texts.get(tag, []) if text), page.get("title", ""))
        preview = " ".join(text for tag in ("p", "li") for text in texts.get(tag, []) if isinstance(text, str)).strip()
        url = page.get("url", "")
        if page.get("section_id"): url = f"{url}#{page['section_id']}"
        results.append((title, url, preview))
    return results

def search_docs(query: str, language: str = "en"):
    query = (query or "").strip().casefold()
    if not query: return []
    index = SEARCH_INDEX_FA if (language or "en").strip().lower() == "fa" else SEARCH_INDEX_EN
    results = []
    for page in index:
        content = page.get("content") or {}
        texts = {tag: [value] if isinstance(value, str) else value or [] for tag, value in content.items()}
        searchable = [page.get("title", "")] + [text for values in texts.values() for text in values if isinstance(text, str)]
        if not any(query in text.casefold() for text in searchable): continue
        title = next((text for tag in ("h2", "h3", "h4", "h5", "h6") for text in texts.get(tag, []) if text), page.get("title", ""))
        preview = " ".join(text for tag in ("p", "li") for text in texts.get(tag, []) if isinstance(text, str)).strip()
        url = page.get("url", "")
        if page.get("section_id"): url = f"{url}#{page['section_id']}"
        results.append((title, url, preview))
    return results


@Route(prefix="/docs", route="/search")
async def search():
    x = Vapi(__file__)
    search_query = (await x.REQUEST.payload("GET", "search") or "").strip()
    language = "fa" if PERSIAN_LETTERS.search(search_query) else "en"
    results = search_docs(search_query, language)
    with x.scoping():
        if results:
            for title, url, preview in results:
                with x.a(href=url, Class="docs-result", dir="rtl" if language == "fa" else "ltr"):
                    x.div(text=title, Class="docs-result-title")
                    if preview: x.div(text=preview, Class="docs-result-preview")
                    x.div(text="مشاهدهٔ بخش ←" if language == "fa" else "View section →", Class="docs-result-link")
        elif search_query:
            with x.div(Class="text-center py-4 text-muted"):
                x.span(text="نتیجه‌ای پیدا نشد" if language == "fa" else "No results found")
    return x.RESPONSE()
