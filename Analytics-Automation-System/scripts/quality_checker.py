from pathlib import Path


def check_quality(pdf_data, chapters, output_files):
    warnings = []
    if not pdf_data.get("pages"):
        warnings.append("No pages were extracted from the PDF.")
    if not chapters:
        warnings.append("No chapters were detected.")
    if pdf_data.get("scanned_pages"):
        warnings.append(
            "Pages with no extractable text: "
            + ", ".join(map(str, pdf_data["scanned_pages"]))
            + ". These may require OCR."
        )

    for chapter in chapters:
        if len(chapter.get("text", "").strip()) < 100:
            warnings.append(
                f"Very little text found in: {chapter.get('title', 'Untitled')}"
            )

    for file_path in output_files:
        path = Path(file_path)
        if not path.exists():
            warnings.append(f"Missing Markdown file: {path.name}")
        elif path.stat().st_size < 100:
            warnings.append(f"Very small Markdown file: {path.name}")
    return warnings


def save_quality_report(
    pdf_name, total_pages, chapters, output_files, warnings, report_path
):
    report_path = Path(report_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "PDF TO MARKDOWN - QUALITY REPORT",
        "=" * 40,
        f"Source PDF: {pdf_name}",
        f"Total PDF pages: {total_pages}",
        f"Chapters detected: {len(chapters)}",
        f"Markdown files created: {len(output_files)}",
        "",
        "QUALITY WARNINGS",
        "-" * 40,
    ]
    lines.extend(
        [f"- {warning}" for warning in warnings]
        if warnings else ["No basic quality warnings detected."]
    )
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path
