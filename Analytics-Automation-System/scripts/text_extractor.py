import re


def clean_text(text):
    if not text:
        return ""
    text = text.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.splitlines()]
    text = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def extract_clean_pages(pdf_data):
    if "pages" not in pdf_data:
        raise ValueError("PDF data does not contain page information.")
    cleaned = []
    for page in pdf_data["pages"]:
        if "page_number" not in page or "text" not in page:
            raise ValueError("Invalid page data.")
        cleaned.append({
            "page_number": page["page_number"],
            "text": clean_text(page["text"]),
        })
    return cleaned
