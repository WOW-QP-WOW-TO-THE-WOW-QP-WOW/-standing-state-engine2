# sbp_medium_reader.py
# Standing State / SBP — Medium Reader Ingestion
#
# Purpose:
# Read Medium essays into local corpus files for SBP audit.
#
# Authority:
# READ ONLY.
# No posting.
# No editing.
# No deleting.
# No account changes.
#
# Rule:
# Medium may feed the corpus.
# Medium may not author the system.

import json
import os
import re
import time
import uuid
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from html.parser import HTMLParser


BASE_DIR = Path("sbp_medium")
URL_FILE = BASE_DIR / "medium_urls.txt"
ESSAY_JSONL = BASE_DIR / "medium_essays.jsonl"
ESSAY_TEXT_DIR = BASE_DIR / "texts"


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.capture = False
        self.parts = []
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.skip = True

        if tag in {"h1", "h2", "h3", "p", "blockquote", "li"}:
            self.capture = True

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"}:
            self.skip = False

        if tag in {"h1", "h2", "h3", "p", "blockquote", "li"}:
            self.capture = False
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip:
            return

        if self.capture:
            clean = data.strip()
            if clean:
                self.parts.append(clean + " ")

    def text(self):
        raw = "".join(self.parts)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        raw = re.sub(r"[ \t]{2,}", " ", raw)
        return raw.strip()


def now():
    return time.time()


def setup():
    BASE_DIR.mkdir(exist_ok=True)
    ESSAY_TEXT_DIR.mkdir(exist_ok=True)

    if not URL_FILE.exists():
        URL_FILE.write_text(
            "# Paste Medium essay URLs here, one per line.\n"
            "# Read-only ingestion. No publishing authority.\n",
            encoding="utf-8",
        )


def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"https?://", "", text)
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip("-")
    return text[:80] or str(uuid.uuid4())


def read_urls():
    setup()

    urls = []

    for line in URL_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        if not line:
            continue

        if line.startswith("#"):
            continue

        urls.append(line)

    return urls


def fetch_url(url):
    headers = {
        "User-Agent": "Mozilla/5.0 StandingStateSBPReader/1.0 read-only",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }

    cookie = os.environ.get("MEDIUM_COOKIE", "").strip()

    if cookie:
        headers["Cookie"] = cookie

    request = Request(url, headers=headers)

    with urlopen(request, timeout=25) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        html = response.read().decode(charset, errors="replace")

    return html


def extract_title(html, fallback):
    title_match = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)

    if title_match:
        title = re.sub(r"<.*?>", "", title_match.group(1))
        title = title.replace("&amp;", "&").strip()
        title = title.replace(" | by Leon Powdar", "").strip()
        title = title.replace(" | Medium", "").strip()

        if title:
            return title

    h1_match = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.I | re.S)

    if h1_match:
        title = re.sub(r"<.*?>", "", h1_match.group(1))
        title = title.replace("&amp;", "&").strip()

        if title:
            return title

    return fallback


def extract_text(html):
    parser = TextExtractor()
    parser.feed(html)
    return parser.text()


def write_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def save_essay(url, title, text):
    essay_id = str(uuid.uuid4())
    slug = slugify(title)
    text_path = ESSAY_TEXT_DIR / f"{slug}.txt"

    text_path.write_text(text, encoding="utf-8")

    record = {
        "essay_id": essay_id,
        "timestamp": now(),
        "source": "medium",
        "authority": "READ_ONLY",
        "url": url,
        "title": title,
        "text_file": str(text_path),
        "char_count": len(text),
        "word_count": len(text.split()),
        "admitted_for_audit": True,
        "authorship_authority": False,
        "publish_authority": False,
        "edit_authority": False,
        "delete_authority": False,
    }

    write_jsonl(ESSAY_JSONL, record)

    return record


def ingest():
    setup()

    urls = read_urls()

    print("\n==============================")
    print("SBP MEDIUM READER")
    print("==============================")
    print("authority: READ_ONLY")
    print("purpose: feed essays into SBP audit corpus")
    print("urls found:", len(urls))

    if not urls:
        print("\nNo URLs found.")
        print("Add Medium essay URLs to:")
        print(URL_FILE)
        return

    if ESSAY_JSONL.exists():
        ESSAY_JSONL.unlink()

    success = 0
    failed = 0

    for url in urls:
        print("\n--- FETCHING ---")
        print("url:", url)

        try:
            html = fetch_url(url)
            title = extract_title(html, slugify(url))
            text = extract_text(html)

            if len(text.split()) < 80:
                print("status: RESTORE")
                print("reason: essay text too short or blocked by Medium access")
                failed += 1
                continue

            record = save_essay(url, title, text)

            print("status: INGESTED")
            print("title:", record["title"])
            print("words:", record["word_count"])
            print("file:", record["text_file"])

            success += 1

        except HTTPError as e:
            print("status: FAILED")
            print("reason: HTTP error", e.code)
            failed += 1

        except URLError as e:
            print("status: FAILED")
            print("reason: URL error", e.reason)
            failed += 1

        except Exception as e:
            print("status: FAILED")
            print("reason:", str(e))
            failed += 1

    print("\n==============================")
    print("MEDIUM READER VERDICT")
    print("==============================")
    print("INGESTED:", success)
    print("FAILED:", failed)
    print("OUTPUT:", ESSAY_JSONL)
    print("\nCURRENT VERDICT:")
    print("Medium access is read-only.")
    print("Essays may enter SBP audit.")
    print("Authorship and publishing authority remain with Leon.")


if __name__ == "__main__":
    ingest()
