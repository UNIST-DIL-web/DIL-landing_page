"""Check links in the rendered project site, including all gallery albums."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

root = Path("_site")
prefix = "/DIL-landing_page/"
failures = []


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("src", "href") or not value:
                continue
            target = urlsplit(value)
            if target.scheme or target.netloc or not target.path:
                continue
            path = unquote(urljoin(prefix + self.page.as_posix(), target.path))
            if not path.startswith(prefix):
                failures.append((self.page, value))
                continue
            file = root / path[len(prefix):]
            if file.is_dir():
                file = file / "index.html"
            if not file.is_file():
                failures.append((self.page, value))


pages = list(root.rglob("*.html"))
for page in pages:
    parser = Links(page.relative_to(root))
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()
if failures:
    raise SystemExit(f"Broken links: {failures}")
print(f"Checked {len(pages)} pages.")

home = (root / "index.html").read_text(encoding="utf-8")
news = home.split('id="news"', 1)[-1].split('</section>', 1)[0]
if news.count('<li>') != 10:
    raise SystemExit('Recent News must contain ten entries. Check the publication markup.')
