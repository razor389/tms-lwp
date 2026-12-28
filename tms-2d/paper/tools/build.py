"""Build or validate the independent endpoint reader. Work only in paper/."""
import argparse
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT.parent / "tools"))
import manuscript as reader

reader.TEX = ROOT / "tex"
reader.REVIEW = ROOT / "review"
reader.NAME = "endpoint"
reader.STYLE = reader.paper.STYLE.replace(
    "THE SCALAR TIMELIKE MINIMAL GRAPH EQUATION",
    "TIMELIKE MINIMAL GRAPHS IN TWO SPACE DIMENSIONS"
) + """
nav .more,nav .columns:empty{display:none}
nav a.minor{padding-left:1.2em}
nav a.minor b{width:3.2em}
nav a.major{margin-top:.265em}
nav a:hover,nav a:focus-visible{color:#254864}
@media print{
  header{margin:.95em 0 1.15em}
  h1{margin-bottom:.65em}
  nav{font-size:9.25pt;line-height:1.10;margin:1em .6em .15em}
  nav .chapter{column-count:2;column-gap:2em}
  nav a.minor{padding-left:.45em}
  nav a.minor b{width:2.65em}
  nav h3{margin:.25em 0 .55em}
  nav a{break-inside:avoid;display:grid;grid-template-columns:2.5em 1fr 1.4em;margin:.035em 0}
  nav a b,nav a.minor b{grid-area:1/1;width:auto}
  nav a span{grid-area:1/3;text-align:right}
  nav a.major{break-after:avoid}
  nav a[href="#sec:waveproof"]{break-before:column}
  h2{break-after:avoid;margin:1.5em 0 .8em}
  h2[id="sec:problem"],h2[id^="sup-"]{break-before:page;margin-top:0}
  h3{break-after:avoid}
  .eq{break-before:avoid}
  .stmt{break-inside:avoid}
  h2+h3,h2+p,h3+p{break-before:avoid}
  p{orphans:2;widows:2}
}
"""


def links():
    count = 0
    for path in [ROOT.parent / "STATE.md", *ROOT.rglob("*.md")]:
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            base = target.partition("#")[0]
            if base and not base.startswith(("https://", "http://")):
                reader.check((path.parent / base).is_file(), f"{path} -> {target}")
                count += 1
    print(f"PASS  {count} local links in state and paper notes")


def supplement(master):
    """Expand the three Markdown notes into a separately numbered TeX reader."""
    preamble = master.split(r"\hypersetup", 1)[0]
    preamble += r"""
\title{Supplementary notes on timelike minimal graphs}
\author{Verification draft}
\date{25 December 2026}
\begin{document}
\begin{abstract}
These notes locate the stronger results of the research
manuscript D70. They concern observation of waves, quantitative
comparison and the choice of second datum. The page numbers
in the text refer to D70. The statements retain the review
status of that manuscript and are independent of the endpoint
verification in progress.
\end{abstract}
\maketitle
\tableofcontents
"""
    parts = [preamble]
    for topic in ("observation", "stability", "data"):
        body = (ROOT / "supplements" / (topic + ".md")).read_text(encoding="utf-8")
        body = body.replace("The [second datum note](data.md)", r"Section~\ref{sup-data}")
        body = re.sub(r"\[([^]]+)\]\(\.\./\.\./review/D70.pdf#page=(\d+)\)",
                      lambda m: f"{m[1]} (p.~{m[2]})", body)
        body = body.replace("§§", "Sections~").replace("§", "Section~").replace("–", "--")
        body = re.sub(r"\*\*(.+?)\*\*", r"\\emph{\1}", body)
        body = re.sub(r"^\$\$\n(.*?)^\$\$$", r"\\[\n\1\\]", body, flags=re.M | re.S)
        counter = 0
        for line in body.splitlines():
            if line.startswith("# "):
                line = r"\section{" + line[2:] + r"}\label{sup-" + topic + "}"
            elif line.startswith("## "):
                counter += 1
                line = r"\subsection{" + line[3:] + r"}\label{sup-" + topic + str(counter) + "}"
            parts.append(line)
        parts.append("")
    return "\n".join(parts) + "\n\\end{document}\n"


def endpoint_sources(master):
    """Prepare the paper and its explicit amsart bibliography for the offline reader."""
    def part(match):
        return (reader.TEX / (match[1] + ".tex")).read_text(encoding="utf-8").rstrip()

    source = re.sub(r"\\input\{(\w+)\}", part, master)
    reader.check(r"\input" not in source, "Unexpanded input")
    body = source.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
    body = re.sub(r"(?<!\\)%[^\n]*", "", body.replace(r"\maketitle", ""))
    body = re.sub(r"\n(?=\\label\{)", "", body)
    labels, cites = reader.paper.check_source(body)
    text, refs = body.split(r"\begin{thebibliography}{9}")
    refs, tail = refs.split(r"\end{thebibliography}")
    reader.check(not tail.strip(), "Unexpected text after references")
    rows, lookup = reader.paper.prepare(text + "\n\n", labels)
    catalogue = reader.paper.bibliography()
    entries = re.findall(r"\\bibitem\{(\w+)\}\s*(.*?)(?=\\bibitem|\Z)", refs, re.S)
    reader.check([key for key, _ in entries] == cites, "Bibliography does not match citations")
    urls = {}
    for i, (key, entry) in enumerate(entries, 1):
        info = catalogue[key]
        url = info["url"]
        ident = "arXiv:" + info["eprint"] + info["version"]
        link = r"\href{" + url + "}{" + ident + "}"
        reader.check(entry.count(link) == 1, f"Check edition for {key}")
        urls[key] = (url, ident)
        lookup["bib-" + key] = str(i)
        rows.append(("text", "", "", f"BIBENTRY{key} [{i}] " + entry.replace(link, ident)))

    def citation(match):
        extra = ", " + match[1] if match[1] else ""
        return r"[\ref{bib-" + match[2] + "}" + extra + "]"

    rows = [(kind, num, label, re.sub(reader.paper.CITE, citation, raw))
            for kind, num, label, raw in rows]
    meta = [re.search(r"\\" + key + r"(?:\[[^\]]+\])?\{([^{}]+)\}", master)[1]
            for key in ("title", "author", "date")]
    return source, rows, lookup, meta, urls


def bibliography_links(html, urls):
    """Keep internal citation links offline. Link each edition at the end."""
    for i, (key, (url, ident)) in enumerate(urls.items()):
        heading = '<h2 id="references">References</h2>' if i == 0 else ""
        html = html.replace(f"<p>BIBENTRY{key} ", heading + f'<p id="bib-{key}">')
        html = html.replace(ident, f'<a href="{url}">{ident}</a>')
    if urls:
        html = html.replace("</div></div></nav>",
                            '<a class="major" href="#references"><b></b> References</a></div></div></nav>')
    reader.check("BIBENTRY" not in html, "Unresolved bibliography entry")
    return html


def review_package(write):
    """Keep the portable review copies synchronized with the checked snapshots."""
    review = reader.REVIEW
    archive = review / "endpoint-review.zip"
    style = (ROOT.parents[1] / "tex" / "krs.sty").read_bytes()
    files = {"krs.sty": style}
    for name in ("endpoint", "supplement"):
        for suffix in (".tex", ".html", ".pdf"):
            path = review / (name + suffix)
            data = path.read_bytes()
            if suffix == ".tex":
                old = rb"\usepackage{../../../tex/krs}"
                reader.check(data.count(old) == 1, "Check path of shared KRS macros")
                data = data.replace(old, rb"\usepackage{krs}")
                reader.check(rb"\input{" not in data and b"../" not in data,
                             "Nonportable TeX dependency")
            files[path.name] = data
    files["README.txt"] = (
        "Local well-posedness for timelike minimal graphs in two space dimensions\n"
        "Verification draft, 25 December 2026\n\n"
        "Read endpoint.pdf or open endpoint.html offline. The separate supplement\n"
        "locates additional results in research manuscript D70. Those results are\n"
        "outside the proof of Theorem 1.1. The reference numbers in the main\n"
        "paper use the indicated arXiv versions.\n\n"
        "Both TeX files contain their section sources. Keep krs.sty beside them.\n"
        "For a native build, run pdflatex on each document until the references\n"
        "stabilize. The supplied PDFs are prints of the offline readers. The\n"
        "pagination of a native amsart build will differ.\n"
    ).encode("utf-8")
    if write:
        with ZipFile(archive, "w") as bundle:
            for name, data in files.items():
                entry = ZipInfo(name, date_time=(2026, 12, 25, 0, 0, 0))
                bundle.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as bundle:
        reader.check(bundle.namelist() == list(files), "Review package inventory")
        for name, expected in files.items():
            reader.check(bundle.read(name) == expected, f"Stale review package file {name}")
    print(f"PASS  {len(files)} portable review files match the validated copies")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    action = cli.add_mutually_exclusive_group()
    action.add_argument("--katex", type=Path, help="Rebuild TeX snapshots and offline HTML")
    action.add_argument("--package", action="store_true", help="Package the validated TeX, HTML and PDFs")
    args = cli.parse_args()
    master = (reader.TEX / "endpoint.tex").read_text(encoding="utf-8")
    for name, title in (("endpoint", master), ("supplement", supplement(master))):
        reader.NAME = name
        if name == "endpoint":
            source, rows, lookup, meta, urls = endpoint_sources(title)
        else:
            source, rows, lookup, meta = reader.sources(title)
            urls = {}
        if args.katex:
            body, items = reader.reader_data(rows, lookup)
            body = body.replace('<h3 class="more">Contents (continued)</h3><div class="columns"><div class="chapter"></div></div>', '')
            if name == "supplement":
                reader.STYLE = reader.STYLE.replace("LOCAL WELL-POSEDNESS IN GRAPH COORDINATES",
                    "SUPPLEMENTARY NOTES").replace("column-count:2", "column-count:1")
            reader.build(args.katex, source, bibliography_links(body, urls), items, meta)
        else:
            reader.validate_copy(name, source, rows, lookup)
            if urls:
                html = (reader.REVIEW / "endpoint.html").read_text(encoding="utf-8")
                for key, (url, _) in urls.items():
                    reader.check(f'href="#bib-{key}"' in html and f'href="{url}"' in html,
                                 f"Missing citation or edition link for {key}")
    if not args.katex:
        review_package(args.package)
        links()


if __name__ == "__main__":
    main()
