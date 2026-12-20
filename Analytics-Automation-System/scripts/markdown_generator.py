import re
from pathlib import Path


def create_slug(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "chapter"


def generate_markdown(chapter, source_name, output_folder):
    section_name = create_slug(chapter.get("section", "General"))
    section_folder = Path(output_folder) / f"Section - {section_name}"
    section_folder.mkdir(parents=True, exist_ok=True)

    slug = create_slug(chapter["title"])
    output_path = section_folder / f"{slug}.md"

    # Never silently overwrite an existing Markdown file.
    suffix = 2
    while output_path.exists():
        output_path = section_folder / f"{slug}-{suffix}.md"
        suffix += 1

    content = (
        f"# {chapter['title']}\n\n"
        f"**Source PDF:** {source_name}\n\n"
        f"**Section:** {chapter.get('section', 'General')}\n\n"
        f"**PDF pages:** {chapter.get('start_page', '?')}–"
        f"{chapter.get('end_page', '?')}\n\n"
        "---\n\n"
        f"{chapter.get('text', '').strip()}\n"
    )
    output_path.write_text(content, encoding="utf-8")
    return output_path
