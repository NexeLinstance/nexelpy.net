from pathlib import Path
from .view_maker import view_docs
from .dict_of_route_info import routs
from nexelpy import Pathing,Run
from .plugins.convert_markdown_files import Convert_markdown_files

def open_html(file_base, lang="en"):
    base_path = Path(file_base)
    if lang == "fa":
        target_path = base_path.with_name(f"{base_path.stem}_fa{base_path.suffix}")
    else:
        target_path = base_path
    if target_path.exists():
        with open(target_path, "r", encoding="utf-8") as h:
            return h.read()
    return f"<p>Content not found for {target_path.name}.</p>"



@Run("before")
def Convert_markdown():
    Convert_markdown_files(Pathing(__file__, "./md"))

    base_domain = "https://nexelpy.net"
    prefix = "/docs"

    for item in routs:
        route_base = item["route"]
        file_base = item["file_base"]
        
        view_docs(
            html=open_html(file_base, lang="en"),
            title=item["title_en"],
            prefix=prefix,
            route=route_base,
            description=item.get("desc_en", ""),
            canonical_url=f"{base_domain}{prefix}{route_base}",
            lang="en"
        )

        fa_route = f"{route_base}/fa"
        view_docs(
            html=open_html(file_base, lang="fa"),
            title=item.get("title_fa", item["title_en"]),
            prefix=prefix,
            route=fa_route,
            description=item.get("desc_fa", item.get("desc_en", "")),
            canonical_url=f"{base_domain}{prefix}{fa_route}",
            lang="fa"
        )
