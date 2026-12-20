import re
from collections import Counter
from math import ceil

# Course samples use "Chapter 3: Title". Require a number and a non-empty title.
CHAPTER_PATTERN = re.compile(
    r"^\s*(chapter|unit)\s+(\d+)\s*[:.\-–—]\s*(\S.*)\s*$",
    re.IGNORECASE,
)
COURSE_SECTION_PATTERN = re.compile(
    r"^\s*section\s+(\d+)\s*[:.\-–—]\s*(\S.*)\s*$",
    re.IGNORECASE,
)
SECTION_MARKER_PATTERN = re.compile(r"^\s*section\s+\d+\s*$", re.IGNORECASE)


def normalize_title(value):
    value = value.casefold()
    value = re.sub(r"[\s:.\-–—]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def _footer_lines(pages):
    """Identify exact standalone footer text repeated across many pages."""
    counts = Counter()
    total = max(len(pages), 1)
    for page in pages:
        seen_on_page = set()
        for line in page.get("text", "").splitlines():
            value = line.strip()
            if value:
                seen_on_page.add(value)
        counts.update(seen_on_page)

    threshold = max(4, ceil(total * 0.15))
    # Only remove a known repeated course watermark, not arbitrary repeated lesson text.
    return {
        line for line, count in counts.items()
        if count >= threshold and normalize_title(line) == "codewithharry"
    }


def detect_chapters(pages):
    """
    Split pages into chapters while retaining text before the first chapter.
    Page-header repetitions are ignored when the same heading is already active.
    """
    pages = list(pages)
    chapters = []
    current_section = "General"
    current_chapter = None
    front_matter = []
    footer_lines = _footer_lines(pages)

    def add_front(line, page_number):
        if not front_matter:
            front_matter.append({"page": page_number, "lines": []})
        front_matter[-1]["lines"].append(line)

    for page in pages:
        page_number = page["page_number"]
        for raw_line in page.get("text", "").splitlines():
            line = raw_line.strip()

            if not line:
                if current_chapter:
                    current_chapter["text"] += "\n"
                elif front_matter:
                    front_matter[-1]["lines"].append("")
                continue

            if line in footer_lines or SECTION_MARKER_PATTERN.match(line):
                continue

            section_match = COURSE_SECTION_PATTERN.match(line)
            if section_match:
                current_section = (
                    f"Section {section_match.group(1)} - "
                    f"{section_match.group(2).strip()}"
                )
                continue

            match = CHAPTER_PATTERN.match(line)
            if match:
                kind, number, title_text = match.groups()
                title = f"{kind.capitalize()} {number} - {title_text.strip()}"
                key = normalize_title(title)

                if current_chapter and current_chapter["_key"] == key:
                    current_chapter["end_page"] = page_number
                    continue

                # A heading matching a recently active chapter can be a running header.
                # Only suppress exact duplicates of the currently active chapter.
                current_chapter = {
                    "title": title,
                    "number": number,
                    "section": current_section,
                    "start_page": page_number,
                    "end_page": page_number,
                    "text": "",
                    "_key": key,
                }
                chapters.append(current_chapter)
                continue

            if current_chapter:
                current_chapter["text"] += line + "\n"
                current_chapter["end_page"] = page_number
            else:
                add_front(line, page_number)

    # Preserve meaningful introductory material instead of silently dropping it.
    front_text = "\n".join(
        line for group in front_matter for line in group["lines"]
    ).strip()
    if front_text:
        start = front_matter[0]["page"]
        end = front_matter[-1]["page"]
        chapters.insert(0, {
            "title": "Front Matter",
            "number": "front",
            "section": "General",
            "start_page": start,
            "end_page": end,
            "text": front_text,
        })

    for chapter in chapters:
        chapter.pop("_key", None)

    if not chapters:
        complete_text = "\n\n".join(
            page.get("text", "") for page in pages if page.get("text", "").strip()
        )
        chapters.append({
            "title": "Complete Document",
            "number": "01",
            "section": current_section,
            "start_page": pages[0]["page_number"] if pages else 1,
            "end_page": pages[-1]["page_number"] if pages else 0,
            "text": complete_text,
        })

    return chapters
