import logging
import shutil
from pathlib import Path

from pdf_reader import read_pdf
from text_extractor import extract_clean_pages
from chapter_detector import detect_chapters
from markdown_generator import generate_markdown
from quality_checker import check_quality, save_quality_report


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"
BACKUP_DIR = BASE_DIR / "backup"


def setup_folders():
    for folder in (INPUT_DIR, OUTPUT_DIR, REPORT_DIR, LOG_DIR, BACKUP_DIR):
        folder.mkdir(parents=True, exist_ok=True)


def setup_logging():
    logging.basicConfig(
        filename=LOG_DIR / "system.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )


def process_pdf(pdf_path):
    print(f"\\nProcessing: {pdf_path.name}")
    logging.info("Started processing: %s", pdf_path)

    pdf_data = read_pdf(pdf_path)
    cleaned_pages = extract_clean_pages(pdf_data)
    chapters = detect_chapters(cleaned_pages)

    relative_folder = pdf_path.parent.relative_to(INPUT_DIR)
    pdf_output_folder = OUTPUT_DIR / relative_folder / pdf_path.stem
    pdf_output_folder.mkdir(parents=True, exist_ok=True)

    output_files = []
    for chapter in chapters:
        output_files.append(
            generate_markdown(chapter, pdf_path.name, pdf_output_folder)
        )

    warnings = check_quality(pdf_data, chapters, output_files)
    report_path = (
        REPORT_DIR / relative_folder / f"{pdf_path.stem}_quality_report.txt"
    )
    save_quality_report(
        pdf_path.name,
        pdf_data["total_pages"],
        chapters,
        output_files,
        warnings,
        report_path,
    )

    backup_path = BACKUP_DIR / relative_folder / pdf_path.name
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    if not backup_path.exists():
        shutil.copy2(pdf_path, backup_path)

    print(f"Pages processed: {pdf_data['total_pages']}")
    print(f"Chapters detected: {len(chapters)}")
    print(f"Markdown files created: {len(output_files)}")
    print(f"Quality warnings: {len(warnings)}")
    print(f"Output saved: {pdf_output_folder}")
    print(f"Report saved: {report_path}")
    logging.info(
        "Finished processing: %s | Chapters: %s | Warnings: %s",
        pdf_path, len(chapters), len(warnings)
    )


def main():
    setup_folders()
    setup_logging()
    pdf_files = sorted(
        path for path in INPUT_DIR.rglob("*")
        if path.is_file() and path.suffix.lower() == ".pdf"
    )
    if not pdf_files:
        print("No PDF files found inside the input folder.")
        return

    print("=" * 45)
    print("ANALYTICS AUTOMATION SYSTEM")
    print("PDF TO MARKDOWN PROCESSOR")
    print("=" * 45)
    print(f"PDF files found: {len(pdf_files)}")

    for pdf_path in pdf_files:
        try:
            process_pdf(pdf_path)
        except Exception as error:
            logging.exception("Failed to process %s", pdf_path)
            print(f"ERROR processing {pdf_path.name}: {error}")

    print("\\nProcessing session completed.")


if __name__ == "__main__":
    main()
