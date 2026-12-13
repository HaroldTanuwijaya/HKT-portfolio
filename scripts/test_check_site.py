"""Tests for the portfolio site checker."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_site  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent


class CheckSiteTests(unittest.TestCase):
    def test_no_phone_number(self):
        self.assertEqual(len(check_site.find_phone_numbers("call +62 819 5300 0054")), 1)
        self.assertEqual(check_site.find_phone_numbers("80% faster, 90%+ accuracy, 2022 - 2026"), [])

    def test_local_links_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text(
                '<a href="work/a.html">a</a> <a href="https://x.com">x</a>'
                ' <a href="mailto:a@b.c">m</a> <a href="#work">w</a>'
            )
            self.assertEqual(len(check_site.broken_local_links(root)), 1)
            (root / "work").mkdir()
            (root / "work" / "a.html").write_text('<a href="../index.html#work">back</a>')
            self.assertEqual(check_site.broken_local_links(root), [])

    def test_result_numbers_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text("80% and 70%")
            problems = check_site.missing_numbers(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("90%+", problems[0])

    def test_banned_styles(self):
        self.assertEqual(len(check_site.banned_styles("a { background: linear-gradient(red, blue); }")), 1)
        self.assertEqual(len(check_site.banned_styles("a { box-shadow: 0 0 20px #7c3aed; }")), 1)
        self.assertEqual(check_site.banned_styles("a { box-shadow: 0 1px 2px rgba(0,0,0,.08); }"), [])

    def test_vercelignore_covers_internal(self):
        ignored = (REPO_ROOT / ".vercelignore").read_text().split()
        for entry in ("docs/", "scripts/", ".superpowers/", ".impeccable/"):
            self.assertIn(entry, ignored)


if __name__ == "__main__":
    unittest.main()
