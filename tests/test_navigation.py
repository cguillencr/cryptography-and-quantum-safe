import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NavigationTest(unittest.TestCase):
    def test_course_index(self):
        course = ROOT / "learning/quantum-computing/ibm/basics-of-quantum-information"
        pages = set(course.glob("*/*.md"))
        self.assertEqual(len(pages), 17)
        index = (course / "README.md").read_text()
        for page in pages:
            self.assertIn(str(page.relative_to(course)), index)
            self.assertIn("https://quantum.cloud.ibm.com/learning/en/courses/", page.read_text())

    def test_inventory_reference(self):
        home = (ROOT / "README.md").read_text()
        for page in (36, 37):
            self.assertIn(f"sg248525.pdf#page={page}", home)
        self.assertIn("Table 2-3", home)

    def test_local_links(self):
        for area in ("learning", "labs", "tools-evaluations", "consulting", "basis", "resources", "tests", ".bob"):
            for page in (ROOT / area).rglob("*.md"):
                self.check_links(page)
        self.check_links(ROOT / "README.md")

    def check_links(self, page):
        for url in re.findall(r"\]\(([^)]+)\)", page.read_text()):
            if url.startswith("https://"):
                continue
            path, _, anchor = url.partition("#")
            target = (page.parent / path).resolve() if path else page
            self.assertTrue(target.is_relative_to(ROOT) and target.exists(), (page, url))
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
                self.assertIn(anchor, [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings], page)
