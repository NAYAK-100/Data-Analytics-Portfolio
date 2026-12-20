from pathlib import Path
import pymupdf


def read_pdf(pdf_path):
    pdf_path = Path(pdf_path)
    if not pdf_path.exists() or not pdf_path.is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Expected a PDF file: {pdf_path}")

    pages = []
    scanned_pages = []
    with pymupdf.open(pdf_path) as document:
        if document.is_encrypted:
            raise ValueError(f"Password-protected PDF: {pdf_path.name}")
        total_pages = len(document)
        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text").strip()
            if not page_text:
                scanned_pages.append(page_number)
            pages.append({"page_number": page_number, "text": page_text})

    return {
        "file_name": pdf_path.name,
        "total_pages": total_pages,
        "pages": pages,
        "scanned_pages": scanned_pages,
    }
