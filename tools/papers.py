#!/usr/bin/env python3
"""Look up pinned papers. Only 'fetch' uses the network. Python 3.11+."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "sources" / "cache"


def catalogue(path=ROOT / "sources" / "refs.bib"):
    """Read the project's one-field-per-line BibTeX subset."""
    result = {}
    for key, body in re.findall(r"^@\w+\{([\w-]+),\s*(.*?)^\}", path.read_text(encoding="utf-8"), re.M | re.S):
        row = dict(re.findall(r"^\s*(\w+)\s*=\s*\{(.*?)\},?\s*$", body, re.M))
        if key in result or not row.get("url"):
            raise ValueError("Missing URL or duplicate entry: " + key)
        if "eprint" in row:
            ident = row["eprint"] + row["version"]
            if not re.fullmatch(r"(?:[0-9]{4}\.[0-9]{4,5}|math/[0-9]{7})v[1-9][0-9]*", ident):
                raise ValueError("Unexpected identifier: " + ident)
            row["ident"] = ident
            row["pdf"] = "https://arxiv.org/pdf/" + ident
        result[key] = row
    return result


def location(key, row):
    return CACHE / (key + "-" + row.get("version", "journal") + ".pdf")


def save_pdf(data, target):
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-4096:]:
        raise ValueError("Not a complete PDF")
    target.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
        temp = Path(tmp.name)
        tmp.write(data)
    try:
        os.link(temp, target)  # never replace an existing local copy
    finally:
        temp.unlink(missing_ok=True)


def main():
    papers = catalogue()
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("list")
    get = commands.add_parser("fetch", help="download named public preprints from arxiv.org")
    get.add_argument("keys", nargs="+", choices=sorted(papers))
    pages = commands.add_parser("pages", help="read physical PDF pages from local cache with pdftotext")
    pages.add_argument("key", choices=sorted(papers))
    pages.add_argument("first", type=int)
    pages.add_argument("last", type=int, nargs="?")
    args = parser.parse_args()
    if args.mode == "list":
        for key, row in papers.items():
            file = location(key, row)
            print(f"{key:10} {'local' if file.exists() else 'link ':5} {file.name:20} {row.get('pdf', row['url'])}")
    elif args.mode == "pages":
        last = args.first if args.last is None else args.last
        if args.first < 1 or last < args.first:
            parser.error("use ascending one-based PDF page numbers")
        file = location(args.key, papers[args.key])
        if not file.is_file():
            parser.error(f"No local file at {file}. See 'list' for the source link.")
        if not shutil.which("pdftotext"):
            parser.error("pdftotext is optional. Open the PDF directly.")
        raise SystemExit(subprocess.call(["pdftotext", "-layout", "-f", str(args.first), "-l", str(last), str(file), "-"]))
    else:
        failures, started = 0, False
        for key in dict.fromkeys(args.keys):
            row = papers[key]
            file = location(key, row)
            if file.exists():
                print("Already local:", file.name)
                continue
            if "pdf" not in row:
                print("Journal only. Open", row["url"], "and use a lawfully obtained copy:", file.name)
                continue
            if started:
                time.sleep(3.2)
            started = True
            try:
                req = Request(row["pdf"], headers={"User-Agent": "TMS-KRS research notes/1.0 (manual preprint lookup)"})
                with urlopen(req, timeout=35) as stream:
                    data = stream.read(64 * 1024 * 1024 + 1)
                if len(data) > 64 * 1024 * 1024:
                    raise ValueError("File exceeds the local 64 MiB cap")
                save_pdf(data, file)
                print("Saved", file.name)
            except (OSError, ValueError) as err:
                failures += 1
                print(key, err, "Open", row["pdf"], "manually.")
        raise SystemExit(int(bool(failures)))


if __name__ == "__main__":
    main()
