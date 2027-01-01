"""Check the generated Hugo site using Python 3 and, for external links, curl."""
import argparse
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = "https://blog.buanet.de/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            if key == "id" or (tag == "a" and key == "name"):
                self.ids.add(value)
            if key in ("href", "src", "data-src", "poster"):
                self.links.add(value)


def request(url):
    result = subprocess.run([
        "curl", "--silent", "--show-error", "--location", "--max-redirs", "8",
        "--proto", "=https,http", "--max-time", "15", "--retry", "1",
        "--retry-delay", "2", "--output", "/dev/null", "--write-out", "%{http_code}",
        "--", url,
    ], capture_output=True, text=True)
    return result.stderr.strip() if result.returncode else result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--external", action="store_true")
    args = parser.parse_args()
    root = args.directory.resolve()
    pages = {p: Page(p) for p in root.rglob("*.html")}
    if root / "index.html" not in pages:
        parser.error("Keine index.html im Build-Verzeichnis gefunden")

    errors = 0
    external = defaultdict(set)
    for path, page in sorted(pages.items()):
        source = path.relative_to(root).as_posix()
        for link in sorted(page.links):
            url = urlsplit(urljoin(SITE + source, link))
            if url.scheme not in ("http", "https"):
                continue
            if url.hostname != urlsplit(SITE).hostname:
                external[url._replace(fragment="", path=url.path or "/").geturl()].add(source)
                continue
            target = (root / unquote(url.path).lstrip("/")).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(root) or not target.is_file():
                print(f"Ziel fehlt in {source} → {link}")
                errors += 1
            elif target in pages and url.fragment and unquote(url.fragment) not in pages[target].ids:
                print(f"Sprungmarke fehlt in {source} → {link}")
                errors += 1

    print(f"{len(pages)} HTML-Dateien, {errors} interne Fehler, {len(external)} externe URLs")
    if args.external:
        with ThreadPoolExecutor(max_workers=4) as pool:
            for url, status in zip(external, pool.map(request, external)):
                if status.isdigit() and 200 <= int(status) < 300:
                    continue
                missing = status in ("404", "410")
                errors += int(missing)
                label = "Nicht gefunden" if missing else "Manuell prüfen"
                print(f"{label} ({status}) {url} in {', '.join(sorted(external[url]))}")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
