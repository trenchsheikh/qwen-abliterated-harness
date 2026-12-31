"""Transport only. No model or shell access."""
import json
import sys
from urllib.parse import urlsplit
from ddgs import DDGS


def plain(value, limit):
    return " ".join("".join(c if c.isprintable() else " " for c in str(value or "")).split())[:limit]


def search(query):
    seen = set()
    for row in DDGS(timeout=12, verify=True).text(query, max_results=5):
        link = plain(row.get("href") or row.get("url"), 420)
        parsed = urlsplit(link)
        key = (parsed.hostname, parsed.path.rstrip("/"), parsed.query)
        body = plain(row.get("body"), 350)
        if (parsed.scheme not in ("https", "http") or not parsed.hostname
                or parsed.username is not None or key in seen or not body):
            continue
        seen.add(key)
        print(json.dumps([plain(row.get("title"), 100), link, body], ensure_ascii=True))


if __name__ == "__main__":
    try:
        search(sys.argv[1][:200])
    except Exception:
        sys.exit(1)
