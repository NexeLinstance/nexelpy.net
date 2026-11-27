import logging
from pathlib import Path
import markdown

logger = logging.getLogger(__name__)

def Convert_markdown_files(pathing_obj):
    target_dir = Path(pathing_obj).resolve()
    
    if not target_dir.is_dir():
        logger.error("Target directory not found: %s", target_dir)
        return []
        
    md_files = list(target_dir.rglob("*.md"))
    if not md_files:
        logger.warning("No markdown files found in: %s", target_dir)
        return []
        
    output_files = []
    for md_file in md_files:
        try:
            content = md_file.read_text(encoding="utf-8")
            html = markdown.markdown(content)
            out_file = md_file.with_suffix(".html")
            out_file.write_text(html, encoding="utf-8")
            output_files.append(out_file)
            logger.info("Successfully converted %s to %s", md_file.name, out_file.name)
        except OSError:
            logger.exception("File I/O error occurred while processing: %s", md_file)
            
    return output_files
