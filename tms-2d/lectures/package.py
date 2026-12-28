"""Assemble and verify an offline course packet after running build.cjs."""
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

base = Path(__file__).resolve().parent
paper = base.parent / "paper" / "review"
style = base.parents[1] / "tex" / "krs.sty"
text = (base / "course.tex").read_text(encoding="utf8")
tex = re.sub(r"\\input\{(\w+)\}", lambda m: (base / (m[1] + ".tex")).read_text(encoding="utf8"), text)
tex = tex.replace("../../tex/krs", "krs")
assert r"\input{" not in tex and "../" not in tex
assert tex.count(r"\lecture{") == tex.count(r"\question{") == tex.count(r"\ans{") == 16
assert len(re.findall(r"^\\\[$", tex, re.M)) == tex.count(r"\]") and tex.count("$") % 2 == 0
for env in set(re.findall(r"\\begin\{(\w+)\}", tex)):
    assert tex.count(r"\begin{" + env + "}") == tex.count(r"\end{" + env + "}"), env
depth = 0
for brace in re.findall(r"(?<!\\)[{}]", tex):
    depth += 1 if brace == "{" else -1
    assert depth >= 0
assert depth == 0
source = (base / "course.html").read_text(encoding="utf8")
reader = source.replace("../paper/review/endpoint.html#", "draft.html#")
draft = (paper / "endpoint.html").read_text(encoding="utf8")
for anchor in re.findall(r'href="draft.html#([^"]+)"', reader):
    assert f'id="{anchor}"' in draft, anchor
assert reader.count('href="draft.html#') == len(re.findall(r"\\where\{", tex))
pdf = (base / "course.pdf").read_bytes()
pages = len(re.findall(rb"/Type\s*/Page\b", pdf))
assert pages == reader.count('class="sheet') == 1 + len(re.findall(r"^\\(?:leaf|extra|lecture)\{", tex, re.M))
# Check the page index behind each printed table-of-contents number.
nodes = {k: re.findall(rb"(\d+) 0 R", children) for k, children in
         re.findall(rb"(\d+) 0 obj\s*<</Type /Pages\b.*?/Kids \[([^\]]+)\]",pdf,re.S)}
def descend(k):
    if k not in nodes:
        return [k]
    return [leaf for child in nodes[k] for leaf in descend(child)]
order = descend(re.search(rb"/Type /Catalog\s*/Pages (\d+) 0 R",pdf)[1])
assert len(order) == pages
for number, ref in re.findall(rb"/p(\d+) \[(\d+) 0 R /XYZ ",pdf):
    assert order.index(ref)+1 == int(number), number
items = {
    "course.pdf": pdf,
    "course.html": reader.encode("utf8"),
    "course.tex": tex.encode("utf8"),
    "krs.sty": style.read_bytes(),
    "draft.html": draft.encode("utf8"),
    "draft.pdf": (paper / "endpoint.pdf").read_bytes(),
    "README.txt": (
        "Timelike minimal graphs in two space dimensions\n"
        "Start with course.pdf or open course.html for three interactive figures.\n"
        "Extract the entire packet to keep the links to draft.html working offline.\n"
        "The companion research draft of 25 December 2026 awaits expert review.\n"
        "Lecture 2 compares the proof strategies. Exercises link to the solutions.\n"
        "The course PDF is the Chromium print edition. For native TeX, keep\n"
        "course.tex, krs.sty and figures/ together and run pdflatex twice.\n"
        "Native pagination has not been checked and will differ.\n"
    ).encode("utf8")
}
for key in re.findall(r"\\diagram\{(\w+)\}", tex):
    name = f"figures/{key}.pdf"
    items[name] = (base / name).read_bytes()
dest = base / "course-kit.zip"
with ZipFile(dest, "w", ZIP_DEFLATED) as packet:
    for name, data in items.items():
        packet.writestr(name, data)
with ZipFile(dest) as packet:
    assert packet.testzip() is None
    assert set(packet.namelist()) == set(items)
    for name, data in items.items():
        assert packet.read(name) == data
print(f"PASS  {pages} printed pages, contents locations, companion links and {len(items)} files in {dest.name}")
