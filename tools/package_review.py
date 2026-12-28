#!/usr/bin/env python3
"""Package the reviewed text only. Keep the project log, agents and notes private."""
from hashlib import sha256
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
import re
import sys
import zipfile

sys.dont_write_bytecode = True
from check_manuscript import ROOT, TEX, check, check_source, sources


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if ident := values.get("id"):
            check(ident not in self.ids, f"Duplicate HTML target {ident}")
            self.ids.add(ident)
        if (link := values.get("href", "")).startswith("#"):
            self.links.add(link[1:])


def main():
    sources_list, body = sources()
    labels, _ = check_source(body)
    pdf, html = TEX / "endpoint-review.pdf", TEX / "endpoint.html"
    newest = max(p.stat().st_mtime_ns for p in sources_list)
    check(newest <= html.stat().st_mtime_ns <= pdf.stat().st_mtime_ns,
          "Rebuild the HTML and PDF after changes to the source text")
    parser = Anchors()
    parser.feed(html.read_text(encoding="utf-8"))
    check(not (parser.links | labels.keys()) - parser.ids, "Unresolved HTML targets")
    guide = (TEX / "REVIEW.md").read_text(encoding="utf-8")
    pages = len(re.findall(rb"/Type\s*/Page\b", pdf.read_bytes()))
    check(f"{pages}-page PDF" in guide, "Review page count changed")
    for tag in re.findall(r'endpoint\.html#([\w.:-]+)', guide):
        check(tag in parser.ids, f"Unknown guide anchor {tag}")

    # Give recipients the dependency argument without an index of private notebooks.
    log = (ROOT / "work" / "M1-01.md").read_text(encoding="utf-8")
    audit = log.split("## Implications in proof order", 1)[1].split("## Independent checks", 1)[0]
    audit = audit.replace("../tex/", "tex/")
    lines = ["# Dependencies of the endpoint proof", "", "## Implications in proof order"]
    for line in audit.splitlines():
        if line.startswith("|"):
            line = "|".join(line.split("|")[:-2]) + "|"
        if line.startswith("The only external citations"):
            line = "The four references provide context and notation. The graph estimates are derived within the paper."
        lines.append(line)
    guide = re.sub(r'\]\((endpoint|krs)', r'](tex/\1', guide).replace("../sources/", "sources/")
    guide += "\nSee the [dependency table](DEPENDENCIES.md) for the order of the estimates.\n"
    contents = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in sources_list + [pdf, html]}
    contents["README.md"] = guide.encode("utf-8")
    contents["DEPENDENCIES.md"] = ("\n".join(lines).strip() + "\n").encode("utf-8")
    for name, data in contents.items():
        check(b"file:///" not in data, f"Local path in {name}")
        if name.endswith(".md"):
            for dest in re.findall(rb'\]\(([^)]+)\)', data):
                target = dest.decode().split("#")[0]
                check(target in contents or target.startswith("https://"), f"{name} points to {target}")
    contents["SHA256SUMS"] = "".join(f"{sha256(v).hexdigest()}  {k}\n"
                                     for k, v in sorted(contents.items())).encode("utf-8")
    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as packet:
        for name, data in sorted(contents.items()):
            packet.writestr(name, data)
    with zipfile.ZipFile(buffer) as packet:
        check(packet.testzip() is None, "ZIP integrity failure")
        for name, data in contents.items():
            check(data == packet.read(name), f"Mismatch in {name}")
    output = ROOT / "endpoint-review.zip"
    output.write_bytes(buffer.getvalue())
    print(f"PASS  {len(contents)} files, {pages} pages, {len(parser.links)} HTML targets, "
          f"guide links, manifest and ZIP contents. Wrote {output.name}.")


if __name__ == "__main__":
    main()
