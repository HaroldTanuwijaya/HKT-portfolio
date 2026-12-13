"""Check the static portfolio for rules a browser won't catch.

Run from the repo root: python3 -I scripts/check_site.py
Prints OK and exits 0 when the site passes, else one line per problem and exits 1.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

IGNORED_DIRS = {".git", ".superpowers", ".impeccable", "docs", "scripts", ".vercel"}
REQUIRED_NUMBERS = ("80%", "70%", "90%+")
# Indonesian mobile numbers in any common spacing: +62 8xx..., 08xx...
PHONE_PATTERN = re.compile(r"(?:\+62|\b0)\s?8\d{2}[\s-]?\d{3,4}[\s-]?\d{3,5}")
GLOW_PATTERN = re.compile(r"(?:box|text)-shadow\s*:\s*0(?:px)?\s+0(?:px)?\s+\d+px\s+#", re.IGNORECASE)


class _LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.links.append(value)


def served_files(root: Path) -> list[Path]:
    """HTML and CSS files Vercel would serve."""
    files = []
    for path in sorted(root.rglob("*")):
        if any(part in IGNORED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix in (".html", ".css"):
            files.append(path)
    return files


def find_phone_numbers(text: str) -> list[str]:
    return PHONE_PATTERN.findall(text)


def _is_external(link: str) -> bool:
    return link.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:"))


def broken_local_links(root: Path) -> list[str]:
    problems = []
    for page in served_files(root):
        if page.suffix != ".html":
            continue
        collector = _LinkCollector()
        collector.feed(page.read_text())
        for link in collector.links:
            if _is_external(link):
                continue
            target = (page.parent / link.split("#")[0].split("?")[0]).resolve()
            if not target.exists():
                problems.append(f"{page.relative_to(root)}: broken link {link}")
    return problems


def missing_numbers(root: Path) -> list[str]:
    home = (root / "index.html").read_text()
    return [f"index.html: missing result number {number}" for number in REQUIRED_NUMBERS if number not in home]


def banned_styles(css: str) -> list[str]:
    problems = []
    if "gradient(" in css:
        problems.append("gradient used")
    if GLOW_PATTERN.search(css):
        problems.append("coloured glow shadow used")
    return problems


def main() -> int:
    root = Path.cwd()
    problems = []
    for path in served_files(root):
        text = path.read_text()
        problems += [f"{path.relative_to(root)}: phone number {hit}" for hit in find_phone_numbers(text)]
        problems += [f"{path.relative_to(root)}: {issue}" for issue in banned_styles(text)]
    problems += broken_local_links(root)
    problems += missing_numbers(root)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
