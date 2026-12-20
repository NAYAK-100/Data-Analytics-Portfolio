import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from pdf_reader import read_pdf
from text_extractor import extract_clean_pages
from chapter_detector import detect_chapters


PDF_PATH = (
    PROJECT_ROOT
    / "input"
    / "Power_BI"
    / "power bi.pdf"
)


def main():
    print("=" * 55)
    print("PDF CHAPTER DETECTION DIAGNOSTIC")
    print("=" * 55)

    if not PDF_PATH.exists():
        print(f"PDF NOT FOUND: {PDF_PATH}")
        return

    print(f"PDF: {PDF_PATH.name}")

    pdf_data = read_pdf(PDF_PATH)
    cleaned_pages = extract_clean_pages(pdf_data)
    chapters = detect_chapters(cleaned_pages)

    print(f"\nTotal pages: {pdf_data['total_pages']}")
    print(f"Detected chapters: {len(chapters)}")

    print("\nCHAPTER DETAILS")
    print("-" * 55)

    for index, chapter in enumerate(chapters, start=1):
        print(f"\n{index}. {chapter['title']}")
        print(f"   Section: {chapter['section']}")
        print(f"   Pages: {chapter['start_page']}-{chapter['end_page']}")
        print(f"   Text characters: {len(chapter['text'])}")

    print("\nDIAGNOSTIC COMPLETED")
    print("No Markdown files were created or PDFs modified.")


if __name__ == "__main__":
    main()