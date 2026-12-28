"""Build or verify the dated offline specialist copy using reviewed bytes only."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review"
EDITION = "2026-12-27-publication-18"
ZIP = REVIEW / "2026-12-27-specialist-final.zip"
GUIDE = REVIEW / "2026-12-27-specialist-guide.md"
ARTICLE = REVIEW / (EDITION + "-final")
SOURCE = "cbe73a55e8c070e8a7184730099cfbbb3baddbb88ffee30912cf27bc7dd00d51"


def check(ok, message):
    if not ok:
        raise SystemExit("FAIL  specialist copy " + message)


def inputs():
    page = EDITION + ".html"
    body = (REVIEW / page).read_bytes()
    old_link = b'href="../publication/main.tex"'
    check(body.count(old_link) == 1, "article source link")
    body = body.replace(old_link, b'href="source/paper/main.tex"')
    guide = GUIDE.read_bytes()
    style = (ROOT.parent / "tex/krs.sty").read_bytes()
    check(sha256(style).hexdigest().startswith("96d39b73944d"), "style version")
    content = {"README.md": guide, page: body, "tex/krs.sty": style}
    for source in sorted(ARTICLE.rglob("*.tex")):
        part = source.relative_to(ARTICLE).as_posix()
        content["source/paper/" + part] = source.read_bytes()
    master = content["source/paper/main.tex"].decode("utf8")
    check(r"\def\input@path{{../../tex/}}" in master, "shared style path")
    included = re.findall(r"\\input\{([\w/-]+)\}", master)
    check(len(content) == 26 and len(set(included)) == len(included) == 22, "input count")
    expanded = re.sub(r"\\input\{([\w/-]+)\}",
                      lambda m: content["source/paper/" + m[1] + ".tex"].decode("utf8"),
                      master).replace("\r\n", "\n")
    check(sha256(expanded.encode()).hexdigest() == SOURCE, "article digest")
    html = body.decode("utf8")
    check(SOURCE[:12].upper() in html and "<script" not in html, "reading copy")
    ids = set(re.findall(r'\bid="([^"]+)"', html))
    for target in re.findall(r'href="([^"]+)"', html):
        if target.startswith("#"):
            check(target[1:] in ids, target)
        elif not target.startswith("https://"):
            check(target in content, target)
    links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", guide.decode("utf8"))
    for title, url in links:
        file, _, anchor = url.partition("#")
        check(file == page, url)
        if anchor:
            check(html.count('id="' + anchor + '"') == 1, url)
            block = html.split('id="' + anchor + '">', 1)[1]
            if anchor.startswith("eq:"):
                check(block.split("<small>", 1)[1].startswith(title + "</small>"), title)
            elif anchor.startswith(("prop:", "lem:", "thm:")):
                check(block.startswith("<b>" + title + "</b>"), title)
    check(len(links) >= 20, "guide links")
    content["SHA256SUMS"] = "".join(
        f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(content.items())
    ).encode("utf8")
    return content


def verify():
    wanted = inputs()
    check(ZIP.is_file(), "missing archive")
    with ZipFile(ZIP, "r") as package:
        check(package.namelist() == list(wanted), "unexpected archive members")
        for name, data in wanted.items():
            check(package.read(name) == data, name)
    print(f"PASS  specialist package, {len(wanted)} files, guide anchors and manuscript")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="create the new dated archive once")
    if parser.parse_args().build:
        files = inputs()
        with ZipFile(ZIP, "x") as package:
            for filename, data in files.items():
                info = ZipInfo(filename, date_time=(2026, 12, 27, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                package.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    verify()
