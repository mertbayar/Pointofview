"""Check the homepage's navigation and core assets without a browser or network."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Homepage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = set()
        self.assets = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.add(attrs["href"])
        if tag == "script" or (tag == "link" and attrs.get("rel") == "stylesheet"):
            url = urlsplit(attrs.get("src" if tag == "script" else "href") or "")
            if url.path and not url.netloc and not url.scheme:
                self.assets.add(url.path)


class NavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = Homepage()
        cls.page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        cls.page.close()

    def test_section_links_have_one_target(self):
        for link in sorted(self.page.links):
            if link.startswith("#") and len(link) > 1:
                with self.subTest(link=link):
                    self.assertEqual(self.page.ids.count(link[1:]), 1)

    def test_reader_and_writer_routes(self):
        for path in ("articles.html", "projects.html", "add-essay.html"):
            with self.subTest(path=path):
                self.assertIn(path, self.page.links)
                self.assertTrue((ROOT / path).is_file())

    def test_local_scripts_and_styles(self):
        self.assertTrue(self.page.assets)
        for path in sorted(self.page.assets):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())


if __name__ == "__main__":
    unittest.main()
