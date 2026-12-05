import re
import json
import logging
from pathlib import Path
import markdown

logger = logging.getLogger(__name__)

def parse_params(param_str):
    params = {}
    items = re.findall(r'(\w+)=["\']?([^"\']+)["\']?', param_str)
    for key, value in items:
        params[key] = value
    return params

from html import escape

def process_nexelcode(content):
    pattern = re.compile(r'^:::nexelcode\{([^\n}]*)\}[ \t]*\n(.*?)^[ \t]*:::nexelcodeend[ \t]*$', re.MULTILINE | re.DOTALL)
    matches = list(pattern.finditer(content))
    used_ids = {params["id"] for match in matches if (params := parse_params(match.group(1))).get("id")}
    counter = 1

    def replacer(match):
        nonlocal counter
        params = parse_params(match.group(1))
        code_id = params.get("id")
        if not code_id:
            while f"code-{counter}" in used_ids: counter += 1
            code_id = f"code-{counter}"
            used_ids.add(code_id)
            counter += 1
        code_lang = params.get("class", "language-nexelpy")
        title = params.get("title", "nexelpy.py")
        modal = params.get("modal", "").strip()
        show_result = f'''<button type="button" class="btn btn-sm text-dark bg-primary p-0 px-1" click='["showModal","{modal}"]'>show result</button>''' if modal else ""
        code = escape(match.group(2).strip())
        return f'''\n\n<div class="nexel-code-block">
            <div class="copy-to-clipboard">
                <span class="code-title">{escape(title)}</span>
                <div class="code-actions">
                    {show_result}
                    <img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" click='[["copyClipboard", "#{code_id}"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{{check}}"],["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{{copy}}"]]'>
                </div>
            </div>
            <pre dir="ltr"><code id="{code_id}" class="{code_lang}">{code}</code></pre>
        </div>\n\n'''

    return pattern.sub(replacer, content)



    return pattern.sub(replacer, content)


def process_section(content):
    pattern = re.compile(r':::section\{(.*?)\}\n(.*?)\n:::sectionend', re.DOTALL)
    def replacer(match):
        params = parse_params(match.group(1))
        attrs = " ".join(f'{k}="{v}"' for k, v in params.items())
        return f'<section markdown="block" {attrs}>\n\n{match.group(2).strip()}\n\n</section>'
    return pattern.sub(replacer, content)

from bs4 import BeautifulSoup


def add_section_ids(html):
    soup = BeautifulSoup(html, "html.parser")
    used_ids = {tag["id"] for tag in soup.find_all(id=True)}
    counter = 1
    for section in soup.find_all("section"):
        if section.get("id"):
            continue
        while f"section-{counter}" in used_ids:
            counter += 1
        section_id = f"section-{counter}"
        section["id"] = section_id
        used_ids.add(section_id)
        counter += 1
    return str(soup)





def Convert_markdown_files(pathing_obj, processors=None):
    if processors is None: processors = [process_nexelcode]
    target_dir = Path(pathing_obj).resolve()
    md_files = list(target_dir.rglob("*.md"))
    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        for proc in processors: content = proc(content)
        md = markdown.Markdown(extensions=["pymdownx.blocks.html", "tables"])
        if "dialog" not in md.block_level_elements: md.block_level_elements.append("dialog")
        html = md.convert(content)
        html = add_section_ids(html)
        md_file.with_suffix(".html").write_text(html, encoding="utf-8")
        logger.info("Processed: %s", md_file.name)



from nexelpy import Run,Pathing

@Run("before")
def make_markdown():
    Convert_markdown_files(Pathing(__file__,"../md"),processors=[]) #[process_nexelcode,process_section]