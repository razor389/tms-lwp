"""Check a dated pair of manuscripts, or create a new private reading copy."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from html import unescape
from pathlib import Path
import posixpath
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import specialist

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review"
NAME = "2026-12-28-endpoint"
FIRST = NAME + "-01"
VERSIONS = {
    FIRST: "958F5E365E06F4A3DB6C19C5B972071C25E20446D8EF632C1CFB0674BB819F13",
    NAME + "-02": "C76A750B68A002E501953B966A94952801E07BB44ED3DAB8824629621C431964",
    NAME + "-03": "A36768CF0620F48546F78504264CC9D544D99597D532026962460E6C21F2A067",
}
CURRENT = NAME + "-03"
GUIDE = NAME + "-specialist-guide.md"
READER = REVIEW / (NAME + "-specialist.zip")
DRAFT = REVIEW / (NAME + "-draft.zip")
STRICT = specialist.EDITION


def require(test, what):
    if not test:
        raise SystemExit("FAIL  endpoint " + str(what))


def digest(data):
    return sha256(data).hexdigest().upper()


def read_source(folder, expected):
    files = {p.relative_to(folder).as_posix(): p.read_bytes()
             for p in sorted(folder.rglob("*.tex"))}
    master = files["main.tex"].decode("utf8")
    parts = re.findall(r"\\input\{([\w/-]+)\}", master)
    require(len(set(parts)) == len(parts) == expected, "input list")
    require(set(files) == {"main.tex", *(s + ".tex" for s in parts)}, "orphan source")
    require(r"\def\input@path{{../../tex/}}" in master, "shared notation")
    full = re.sub(r"\\input\{([\w/-]+)\}",
                  lambda m: files[m[1] + ".tex"].decode("utf8"), master)
    return files, full.replace("\r\n", "\n")


def reader(folder, edition, first=False):
    files, full = read_source(folder, 11)
    version = digest(full.encode())
    html = (REVIEW / (edition + ".html")).read_text(encoding="utf8")
    require(version == VERSIONS[edition], edition + " changed TeX")
    require(version[:12] in html and "<script" not in html, edition + " fingerprint")
    if first:
        require(version.startswith("958F5E365E06"), "first review edition")
    body = full.split(r"\maketitle")[1].split(r"\end{document}")[0]
    require(not re.search(r"(?:\b[LM]\d{1,3}[-.]|work/|AGENTS\.md|review/|\bG-\d\d\b)", body),
            "research history in manuscript")
    labels = re.findall(r"\\label\{([^}]+)\}", body)
    require(len(set(labels)) == len(labels), "duplicate label")
    citations = re.findall(r"\\cite(?:\[[^\]]+\])?\{([^}]+)\}", body)
    bibliography = re.findall(r"\\bibitem\{([^}]+)\}", body)
    require(set(citations) == set(bibliography) and len(bibliography) == 4, "bibliography")
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", body)
    require(set(refs) <= set(labels), "unresolved references")
    ids = re.findall(r'\bid="([^"]+)"', html)
    expected = set(labels) | {"bib-" + k for k in bibliography}
    if first:
        expected |= {k for k in ids if k.startswith("auto:")}
    require(len(ids) == len(set(ids)) and set(ids) == expected, "reader anchors")
    targets = re.findall(r'href="#([^"]+)"', html)
    toc = re.findall(r"\\section\{[^}]+\}\\label\{([^}]+)\}", body)
    require(len(toc) == 10 and Counter(targets) ==
            Counter(refs + toc + ["bib-" + c for c in citations]), "reader links")
    require(sorted(re.findall(r'href="(https://[^"]+)"', html)) ==
            sorted(re.findall(r"\\href\{(https://[^}]+)\}", body)), "source URLs")

    stack = []
    for tag, env in re.findall(r"\\(begin|end)\{([^}]+)\}", full):
        if tag == "begin":
            stack.append(env)
        else:
            require(stack and stack.pop() == env, "environment " + env)
    require(not stack and full.count("{") == full.count("}"), "block balance")
    numbers = []
    theorem = 0
    for section, block in enumerate(re.split(r"\\section\{", body)[1:], 1):
        entries = re.findall(r"\\begin\{equation\}\\label\{([^}]+)\}", block)
        for eq, key in enumerate(entries, 1):
            number = f"({section}.{eq})"
            numbers.append(number)
            tail = html.split('id="' + key + '">', 1)[1].split("</div>", 1)[0]
            require(tail.endswith("<small>" + number + "</small>"), key)
        for env, key in re.findall(r"\\begin\{(lemma|theorem|proposition)\}\\label\{([^}]+)\}", block):
            theorem += 1
            require(f'id="{key}"><b>{env.title()} {theorem}</b>' in html, key)
    require(theorem == 10 and len(numbers) == body.count(r"\begin{equation}"), "numbering")
    formula = r"\$([^$]+)\$|\\\[(.*?)\\\]|\\begin\{equation\}\\label\{[^}]+\}(.*?)\\end\{equation\}"
    math = ["".join(row).strip() for row in re.findall(formula, body, re.S)]
    actual = [unescape(item) for item in
              re.findall(r'<annotation encoding="application/x-tex">(.*?)</annotation>', html, re.S)]
    require(math == actual and len(math) == html.count("<math "), "MathML round trip")
    if not first:
        require(full.count("X_0") == full.count("X_0(q,K)") == 1, "mass threshold name")
        require(not re.search(r'<mi mathvariant="(?!normal)', html), "untranslated symbol")
    require(not re.search(r'katex-error|<merror|@@\d+@@|BIBREF', html), "reader rendering")
    print(f"PASS  {edition} {version[:12]}, {len(math)} formulas, "
          f"{len(numbers)} numbered displays, {len(labels)} labels, "
          f"{len(refs)} references, {len(citations)} citations")
    return files, version


def contents(paper, version, guide_name=GUIDE):
    prefix = "tms-3d-lower/"
    guide = (REVIEW / guide_name).read_bytes()
    # Keep the two article directories at the depth required by krs.sty.
    guide = guide.replace(b"](2026-", b"](tms-3d-lower/review/2026-")
    data = {"README.md": guide, "tex/krs.sty": (ROOT.parent / "tex/krs.sty").read_bytes()}
    strict, full = read_source(ROOT / "publication", 22)
    require(digest(full.encode()).lower() == specialist.SOURCE, "strict article drift")
    frozen, _ = read_source(specialist.ARTICLE, 22)
    require(strict == frozen, "strict article files")
    for name, files in (("endpoint", paper), ("publication", frozen)):
        for part, value in files.items():
            data[prefix + name + "/" + part] = value
    for edition in (CURRENT, STRICT):
        file = edition + ".html"
        data[prefix + "review/" + file] = (REVIEW / file).read_bytes()
    require(version[:12].encode() in guide and b"CBE73A55E8C0" in guide, "guide editions")
    for path, value in data.items():
        if path.endswith(".html"):
            links = re.findall(r'href="([^"]+)"', value.decode("utf8"))
        elif path == "README.md":
            links = re.findall(r'\]\(([^)]+)\)', value.decode("utf8"))
        else:
            continue
        for link in links:
            if link.startswith("https://"):
                continue
            part, _, anchor = link.partition("#")
            name = posixpath.normpath(posixpath.join(posixpath.dirname(path), part)) if part else path
            require(name in data, link)
            if anchor:
                require(data[name].count(f'id="{anchor}"'.encode()) == 1, link)
    data["SHA256SUMS"] = "".join(
        f"{sha256(value).hexdigest()}  {name}\n" for name, value in sorted(data.items())
    ).encode()
    return data


def review_inputs():
    """Resolve cited TeX files at the version examined by each reviewer."""
    checked = 0
    for report in sorted((ROOT / "work").glob("L62-*.md")):
        for row in report.read_text(encoding="utf8").splitlines():
            if not row.startswith("|"):
                continue
            target = re.search(r"\]\(([^)]+)\)", row)
            hashes = re.findall(r"\b[A-Fa-f0-9]{12}(?:[a-fA-F0-9]{52})?\b", row)
            if not (target and hashes):
                continue
            path = (report.parent / target[1]).resolve()
            if re.match("L62-0[0-9]-", report.name) and ROOT / "endpoint" in path.parents:
                path = REVIEW / (FIRST + "-submitted") / path.relative_to(ROOT / "endpoint")
            if report.name == "L62-11-amendment-review.md" and len(hashes) == 2:
                before = REVIEW / (FIRST + "-submitted") / path.relative_to(REVIEW / (NAME + "-02-audit"))
                require(digest(before.read_bytes()).startswith(hashes.pop(0)), before)
                checked += 1
            data = path.read_bytes()
            # The package reader records both complete files and individual members.
            if path.suffix == ".zip" and report.name == "L62-11d-package.md":
                member = row.split("|")[3].split(",")[0].strip()
                if member.endswith((".md", ".html")) or member == "SHA256SUMS":
                    with ZipFile(path) as archive:
                        data = archive.read(member)
            require(digest(data).startswith(hashes[0].upper()), path)
            checked += 1
    require(checked >= 190, "incomplete review inputs")
    print(f"PASS  {checked} endpoint derivation and audit input versions")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="create archive once")
    parser.add_argument("--sources", action="store_true", help="only check article sources and HTML")
    options = parser.parse_args()
    require(not (options.sources and options.build), "incompatible options")
    specialist.verify()
    review_inputs()
    reader(REVIEW / (FIRST + "-submitted"), FIRST, True)
    reader(REVIEW / (NAME + "-02-audit"), NAME + "-02")
    paper, version = reader(ROOT / "endpoint", CURRENT)
    frozen, _ = read_source(REVIEW / (CURRENT + "-final"), 11)
    require(paper == frozen, "endpoint article files")
    if options.sources:
        return
    first_copy = contents(paper, version, NAME + "-guide.md")
    verify(DRAFT, first_copy)
    data = contents(paper, version)
    require([k for k in data if data[k] != first_copy[k]] == ["README.md", "SHA256SUMS"],
            "non-guide change")
    if options.build:
        with ZipFile(READER, "x") as package:
            for name, value in data.items():
                info = ZipInfo(name, date_time=(2026, 12, 28, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                package.writestr(info, value, compress_type=ZIP_DEFLATED, compresslevel=9)
    verify(READER, data)


def verify(path, data):
    require(path.is_file(), "archive missing")
    with ZipFile(path) as package:
        require(package.namelist() == list(data), "archive members")
        for name, value in data.items():
            require(package.read(name) == value, name)
    print(f"PASS  {path.name}, {len(data)} files, guide targets and digests")


if __name__ == "__main__":
    main()
