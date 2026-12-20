
import sys
from pathlib import Path
import unittest

# Allow the test to import modules from the scripts folder.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

sys.path.insert(0, str(SCRIPTS_DIR))

from chapter_detector import detect_chapters


class ChapterDetectorTests(unittest.TestCase):

    def test_chapter_heading_and_repeated_running_header(self):
        pages = [
            {
                "page_number": 1,
                "text": "Chapter 3: Installing Packages\nFirst lesson text."
            },
            {
                "page_number": 2,
                "text": "Chapter 3: Installing Packages\nMore lesson text."
            },
            {
                "page_number": 3,
                "text": "Chapter 4: Variables\nVariable lesson text."
            },
        ]

        result = detect_chapters(pages)

        self.assertEqual(len(result), 2)
        self.assertIn("More lesson text.", result[0]["text"])

    def test_section_marker_does_not_end_chapter(self):
        pages = [{
            "page_number": 1,
            "text": (
                "Chapter 1: Excel Basics\n"
                "First content\n"
                "SECTION 02\n"
                "More content"
            )
        }]

        result = detect_chapters(pages)

        self.assertEqual(len(result), 1)
        self.assertIn("More content", result[0]["text"])

    def test_titled_section_updates_metadata(self):
        pages = [{
            "page_number": 1,
            "text": (
                "Section 5: Advanced Python\n"
                "Chapter 1: Iterables\n"
                "Lesson content"
            )
        }]

        result = detect_chapters(pages)

        self.assertEqual(
            result[0]["section"],
            "Section 5 - Advanced Python"
        )

    def test_front_matter_is_preserved(self):
        pages = [{
            "page_number": 1,
            "text": (
                "Course introduction\n"
                "Welcome to the course\n"
                "Chapter 2: Excel\n"
                "Chapter content"
            )
        }]

        result = detect_chapters(pages)

        self.assertEqual(result[0]["title"], "Front Matter")
        self.assertIn("Course introduction", result[0]["text"])

    def test_numbered_subheading_is_not_a_chapter(self):
        pages = [{
            "page_number": 1,
            "text": (
                "Chapter 1: Python Basics\n"
                "1. What is Python?\n"
                "4.1 Examples\n"
                "Lesson text"
            )
        }]

        result = detect_chapters(pages)

        self.assertEqual(len(result), 1)
        self.assertIn("4.1 Examples", result[0]["text"])


if __name__ == "__main__":
    unittest.main()
