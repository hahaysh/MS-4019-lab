"""Check local links and images in a built GitHub Pages site."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag in {"img", "script"} and attrs.get("src"):
            self.links.append(attrs["src"])
        if tag == "link" and attrs.get("href"):
            self.links.append(attrs["href"])


def main():
    root = Path(sys.argv[1]).resolve()
    base = sys.argv[2].rstrip("/")
    pages = list(root.rglob("*.html"))
    if not pages:
        raise SystemExit("No generated HTML pages found")

    parsed = {}
    for path in pages:
        parser = PageLinks()
        parser.feed(path.read_text(encoding="utf-8"))
        parsed[path] = parser

    errors = []
    checked = 0
    for page, parser in parsed.items():
        for ref in parser.links:
            parts = urlsplit(ref)
            if parts.scheme or parts.netloc:
                continue
            url_path = unquote(parts.path)
            if url_path.startswith("/"):
                if url_path != base and not url_path.startswith(base + "/"):
                    errors.append(f"{page.relative_to(root)}: outside base URL: {ref}")
                    continue
                target = root / url_path[len(base):].lstrip("/")
            else:
                target = page.parent / url_path if url_path else page
            target = target.resolve()
            if not target.is_relative_to(root):
                errors.append(f"{page.relative_to(root)}: outside site: {ref}")
                continue
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"{page.relative_to(root)}: missing: {ref}")
                continue
            anchor = unquote(parts.fragment)
            if anchor and target.suffix == ".html":
                if target not in parsed or anchor not in parsed[target].ids:
                    errors.append(f"{page.relative_to(root)}: missing anchor: {ref}")
                    continue
            checked += 1

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {checked} local links and assets across {len(pages)} pages.")


if __name__ == "__main__":
    main()
