# Analytics Automation System

A Python-based automation project that converts PDF learning materials into structured Markdown chapters.

## Overview

The Analytics Automation System automates repetitive steps involved in processing PDF-based learning materials. It extracts text, cleans the extracted content, identifies chapters and sections, and generates separate Markdown files.

The system also performs basic quality checks and maintains processing logs.

## Key Features

- **PDF Reading:** Extracts text from PDF documents.
- **Text Cleaning:** Cleans and normalizes extracted text.
- **Chapter Detection:** Identifies chapter, unit, and section headings.
- **Markdown Generation:** Creates separate Markdown files for detected chapters.
- **Quality Checks:** Flags missing output files, short content, and pages without extractable text.
- **Logging:** Records processing activities and errors.
- **Backup Management:** Maintains local backups of processed source PDFs.

## Technology Stack

- Python
- PyMuPDF
- pdfplumber (listed as a project dependency)
- Regular Expressions
- pathlib
- unittest

## Project Structure

```text
Analytics-Automation-System/
├── scripts/
│   ├── main.py
│   ├── pdf_reader.py
│   ├── text_extractor.py
│   ├── chapter_detector.py
│   ├── markdown_generator.py
│   ├── quality_checker.py
│   └── diagnose_pdf.py
├── tests/
│   └── test_chapter_detector.py
├── requirements.txt
└── .gitignore
```

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## How to Run

Place PDF files inside the `input` directory.

Run the application:

```powershell
python .\scripts\main.py
```

The system creates the required processing directories automatically.

## Run Tests

```powershell
python -m unittest discover -s tests -v
```

## Current Limitations

- OCR is not currently implemented.
- Scanned pages without extractable text are flagged for possible OCR processing.
- Chapter detection depends on recognizable heading patterns.
- Automated quality checks do not guarantee complete content accuracy.
- Manual review is recommended before publishing generated Markdown files.

## Project Status

The current implementation focuses on PDF text extraction, chapter detection, Markdown generation, and basic quality reporting.