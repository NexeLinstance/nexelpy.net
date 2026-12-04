from nexelpy import Pathing, Run
import json
from pathlib import Path
from bs4 import BeautifulSoup


class SearchIndexGenerator:
    TAGS = ("h1", "h2", "h3", "h4", "h5", "h6", "p", "li")

    def __init__(self, docs_path):
        self.docs_dir = Path(getattr(docs_path, "path", docs_path))
        self.index_data = {"en": [], "fa": []}

    def parse_file(self, file_path: Path):
        soup = BeautifulSoup(file_path.read_text(encoding="utf-8"), "html.parser")
        relative_path = file_path.relative_to(self.docs_dir).with_suffix("")
        language = "fa" if relative_path.name.endswith("_fa") else "en"
        page_name = relative_path.name[:-3] if language == "fa" else relative_path.name
        route_parts = (*relative_path.parts[:-1], page_name)
        route = "" if route_parts == ("index",) else "/".join(route_parts)
        page_url = f"/docs/{route}".rstrip("/") if route else "/docs"
        if language == "fa": page_url = f"{page_url}/fa"
        page_h1 = soup.find("h1")
        page_title = page_h1.get_text(" ", strip=True) if page_h1 else file_path.stem

        for section in soup.find_all("section"):
            section_id = section.get("id")
            if not section_id: continue
            content = {tag_name: [] for tag_name in self.TAGS}
            if page_h1: content["h1"].append(page_title)
            for tag in section.find_all(self.TAGS):
                if tag.find_parent("section") is not section: continue
                if tag.name == "p" and tag.find_parent("li") is not None: continue
                text = tag.get_text(" ", strip=True)
                if text: content[tag.name].append(text)
            self.index_data[language].append({"title": page_title, "url": page_url, "section_id": section_id, "content": content})

    def generate(self):
        self.index_data = {"en": [], "fa": []}
        for file_path in sorted(self.docs_dir.rglob("*.html")):
            self.parse_file(file_path)
        for language, records in self.index_data.items():
            json_path = self.docs_dir / f"search-index-{language}.json"
            json_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
            py_path = self.docs_dir / f"search_data_{language}.py"
            py_path.write_text(f"SEARCH_INDEX = {repr(records)}\n", encoding="utf-8")
        return self.index_data


@Run("before")
def generate_search_index_file():
    SearchIndexGenerator(Pathing(__file__, ".../md")).generate()
