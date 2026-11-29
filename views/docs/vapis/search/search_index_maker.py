from nexelpy import Pathing,Run
import json
from pathlib import Path
from bs4 import BeautifulSoup

class SearchIndexGenerator:
    def __init__(self, docs_path):
        if hasattr(docs_path, 'path'):
            self.docs_dir = Path(docs_path.path)
        elif isinstance(docs_path, (str, Path)):
            self.docs_dir = Path(docs_path)
        else:
            self.docs_dir = Path(str(docs_path))
        self.index_data = []

    def parse_file(self, file_path: Path):
        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        soup = BeautifulSoup(html_content, 'html.parser')
        
        rel_path = file_path.relative_to(self.docs_dir)
        path_str = rel_path.with_suffix('').as_posix()
        
        if path_str.endswith('_fa'):
            base_name = path_str[:-3]
            page_url = f"/views/docs/{base_name}/fa"
        else:
            page_url = f"/views/docs/{path_str}"
        
        h1_tags = soup.find_all('h1')
        page_title = h1_tags[0].get_text(strip=True) if h1_tags else file_path.stem

        content_dict = {}
        
        tags_to_check = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'p']
        for tag_name in tags_to_check:
            found_texts = []
            for tag in soup.find_all(tag_name):
                text = tag.get_text(strip=True)
                if text and text not in found_texts:
                    found_texts.append(text)
            if found_texts:
                content_dict[tag_name] = " ".join(found_texts)

        codes = []
        for tag in soup.find_all(['code', 'pre']):
            raw_text = tag.get_text(strip=True)
            if raw_text:
                single_line_code = " ".join(raw_text.split())
                if len(single_line_code) > 2 and single_line_code not in codes:
                    codes.append(single_line_code)
        
        if codes:
            content_dict['code'] = " ".join(codes)

        page_data = {
            "title": page_title,
            "url": page_url,
            "content": content_dict
        }
        
        self.index_data.append(page_data)

    def generate(self):
        for file_path in self.docs_dir.rglob('*.html'):
            self.parse_file(file_path)


        json_output_path = self.docs_dir / 'search-index.json'
        with open(json_output_path, 'w', encoding='utf-8') as f:
            json.dump(self.index_data, f, ensure_ascii=False, indent=2)

  
        py_output_path = self.docs_dir / 'search_data.py'
        py_content = f"# Auto-generated search data list\n\nSEARCH_INDEX = {repr(self.index_data)}\n"
        with open(py_output_path, 'w', encoding='utf-8') as f:
            f.write(py_content)

        return py_output_path

@Run("before")
def generate_search_index_file():
    SearchIndexGenerator(Pathing(__file__,".../md")).generate()