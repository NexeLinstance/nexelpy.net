import json
from pathlib import Path
from bs4 import BeautifulSoup
from nexelpy import Pathing, Run
from ...dict_of_route_info import routs


class SearchIndexGenerator:
    TAGS = ("h1", "h2", "h3", "h4", "h5", "h6", "p", "li")

    def __init__(self, docs_path):
        self.docs_dir = Path(docs_path)
        self.index_data = {"en": [], "fa": []}

    def parse_file(self, file_path: Path, language: str, page_url: str):
        soup = BeautifulSoup(file_path.read_text(encoding="utf-8"), "html.parser")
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
        for item in routs:
            route = item["route"]
            file_base = Path(item["file_base"])
            fa_file = file_base.with_name(f"{file_base.stem}_fa{file_base.suffix}")
            page_url = f"/docs{route}"
            for language, file_path, url in (("en", file_base, page_url), ("fa", fa_file, f"{page_url}/fa")):
                if file_path.is_file(): self.parse_file(file_path, language, url)
        for language, records in self.index_data.items():
            json_path = self.docs_dir / f"search-index-{language}.json"
            json_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
            py_path = self.docs_dir / f"search_data_{language}.py"
            py_path.write_text(f"SEARCH_INDEX = {repr(records)}\n", encoding="utf-8")
        return self.index_data


@Run("before")
def generate_search_index_file():
    SearchIndexGenerator(Pathing(__file__, ".../md")).generate()
