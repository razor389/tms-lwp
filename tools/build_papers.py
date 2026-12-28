#!/usr/bin/env python3
"""Build the reader PDFs in isolation, or check their inputs without TeX."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "papers"
INDEX = ROOT / "README.md"
MANIFEST = OUT / "manifest.json"
CACHE = ROOT / ".paper-build"
MASTERS = {
    "tms-2d": "tms-2d/paper/tex/endpoint.tex",
    "tms-3d": "tex/endpoint.tex",
    "tms-3d-lower": "tms-3d-lower/publication/main.tex",
    "tms-3d-endpoint": "tms-3d-lower/endpoint/main.tex",
}
START, END = "<!-- papers:start -->", "<!-- papers:end -->"


def digest(data):
    return sha256(data).hexdigest()


def inputs(name):
    """Use live inputs only. The TeX recorder checks this list at build time."""
    master = Path(MASTERS[name])
    sources = {}
    pending = [master, Path("tex/krs.sty"), Path("papers/print.tex")]
    layout = Path(f"papers/{name}-print.tex")
    if (ROOT / layout).is_file():
        pending.append(layout)
    while pending:
        path = (ROOT / pending.pop()).resolve().relative_to(ROOT)
        if path.as_posix() in sources:
            continue
        data = (ROOT / path).read_bytes()
        sources[path.as_posix()] = data
        if path.suffix not in (".tex", ".sty"):
            continue
        text = re.sub(r"(?<!\\)%[^\n]*", "", data.decode("utf-8"))
        for cmd, value in re.findall(r"\\(input|include|bibliography)\s*\{([^{}]+)\}", text):
            ext = ".bib" if cmd == "bibliography" else ".tex"
            for item in value.split(","):
                dep = Path(item.strip())
                pending.append(master.parent / (dep if dep.suffix else dep.with_suffix(ext)))
    return sources


def hashes(sources):
    # Git may check out the same text with CRLF. Keep PDF hashes byte-exact.
    return {key: digest(data.replace(b"\r\n", b"\n") if key.endswith((".tex", ".sty", ".bib")) else data)
            for key, data in sorted(sources.items())}


def publish(staged, dest):
    # Windows moves retain the ACL from the private build directory. Create
    # the replacement beside its destination to inherit the folder's access.
    if os.name != "nt":
        staged.replace(dest)
        return
    with staged.open("rb") as source:
        output = tempfile.NamedTemporaryFile(dir=dest.parent, prefix=f".{dest.name}.", delete=False)
        temp = Path(output.name)
        try:
            with output:
                shutil.copyfileobj(source, output)
            temp.replace(dest)
        finally:
            temp.unlink(missing_ok=True)


def table(records):
    rows = [START, "| Space | Initial data | Paper | Source | Draft date |",
            "|---|---|---|---|---|"]
    for name, space, data in [
        ("tms-2d", "Two dimensions", r"$H^{7/3}\times H^{4/3}$"),
        ("tms-3d", "Three dimensions", r"$H^{11/4}\times H^{7/4}$"),
        ("tms-3d-lower", "Three dimensions", r"$H^s\times H^{s-1}$ for $s>8/3$"),
        ("tms-3d-endpoint", "Three dimensions", r"$H^{8/3}\times H^{5/3}$ (unweighted endpoint)"),
    ]:
        rec = records[name]
        rows.append(f"| {space} | {data} | [PDF, {rec['pages']} pp.](papers/{name}.pdf) "
                    f"| [LaTeX]({MASTERS[name]}) | {rec['date']} |")
    return "\n".join([*rows, END])


def update_index(records, original):
    newline = "\r\n" if b"\r\n" in original else "\n"
    text = original.decode("utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError("Restore the paper table markers in README.md")
    return (text.split(START)[0] + table(records).replace("\n", newline)
            + text.split(END)[1]).encode("utf-8")


def changed(name, rec, snapshot):
    now = hashes(snapshot)
    old = rec.get("inputs", {})
    issues = [key for key in sorted(old.keys() | now.keys()) if old.get(key) != now.get(key)]
    pdf = OUT / (name + ".pdf")
    if not pdf.is_file() or digest(pdf.read_bytes()) != rec.get("sha256"):
        issues.append(pdf.name)
    return issues


def engine_env():
    env = os.environ.copy()
    # A portable installation needs no global PATH changes.
    bindir = env.get("TMS_TEX_BIN")
    if not bindir and "LOCALAPPDATA" in env:
        local = Path(env["LOCALAPPDATA"]) / "TMS-Papers/texlive/bin/windows"
        if (local / "pdflatex.exe").exists():
            bindir = str(local)
    if bindir:
        env["PATH"] = bindir + os.pathsep + env.get("PATH", "")
    return env


def compile_paper(name, sources, stage):
    master = Path(MASTERS[name])
    work = stage / master.parent
    paths = set()
    layout = f"papers/{name}-print.tex"
    driver = r"\input{_print.tex}"
    if layout in sources:
        driver += r"\input{_layout.tex}"
    for key, data in sources.items():
        target = work / "_print.tex" if key == "papers/print.tex" else stage / key
        if key == layout:
            target = work / "_layout.tex"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if target.suffix != ".bib":
            paths.add(target.resolve())
    env = engine_env()

    def run(tool, *args):
        exe = shutil.which(tool, path=env["PATH"])
        if not exe:
            raise RuntimeError(f"Missing {tool}. See papers/README.md for TeX setup.")
        result = subprocess.run([exe, *args], cwd=work, env=env, capture_output=True)
        if result.returncode:
            tail = (result.stdout + result.stderr).decode(errors="replace")[-1800:]
            raise RuntimeError(f"{tool} failed in {work}\n{tail}")

    base = master.stem
    use_bibtex = any(key.endswith(".bib") for key in sources)
    previous = None
    for step in range(6):
        run("pdflatex", "-no-shell-escape", "-interaction=nonstopmode", "-file-line-error",
            "-halt-on-error", "-recorder", "-jobname=" + base,
            driver + r"\input{" + master.name + "}")
        if step == 0 and use_bibtex:
            run("bibtex", base)
            blg = (work / (base + ".blg")).read_text(errors="replace")
            if "Warning--" in blg:
                raise ValueError(f"BibTeX warning in {work / (base + '.blg')}")
        state = [(work / (base + suffix)).read_bytes() for suffix in (".aux", ".toc", ".out")]
        if state == previous:
            break
        previous = state
    else:
        raise RuntimeError(f"References did not settle in {work}")
    fls = (work / (base + ".fls")).read_text(errors="replace")
    used = {(work / row[6:]).resolve() for row in fls.splitlines() if row.startswith("INPUT ")}
    if paths - used:
        raise ValueError(f"TeX did not read the expected inputs in {work}: {paths - used}")
    log = (work / (base + ".log")).read_text(errors="replace")
    for line in log.splitlines():
        # Relative paths to the shared style and disabled EPS conversion are expected.
        if ("You have requested package" in line and "/tex/krs'" in line
                or line.startswith("Package epstopdf Warning: Shell escape feature is not enabled.")):
            continue
        if re.search(r"Warning:|^pdfTeX warning|^Overfull|^Missing character|^! |multiply defined|undefined references", line):
            raise ValueError(f"{line}\nInspect {work / (base + '.log')}")
        if line.startswith("Underfull"):
            print(f"Review {name}: {line}")
    pages = re.search(r"Output written on .*? \((\d+) pages?", log)
    date = re.search(rb"\\date\{(?:Research draft, )?([^{}]+)\}", sources[MASTERS[name]])
    if not pages or not date:
        raise ValueError(f"Check page count and manuscript date in {work}")
    pdf = work / (base + ".pdf")
    return pdf, {"date": date[1].decode(), "pages": int(pages[1]), "sha256": digest(pdf.read_bytes()),
                 "engine": log.splitlines()[0].split("  ")[0], "inputs": hashes(sources)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify the existing edition without writing")
    mode.add_argument("--force", action="store_true", help="rebuild all papers")
    args = parser.parse_args()
    original = INDEX.read_bytes()
    before = MANIFEST.read_bytes() if MANIFEST.exists() else b"{}"
    records = json.loads(before)
    snapshots = {name: inputs(name) for name in MASTERS}
    stale = {}
    for name, snapshot in snapshots.items():
        issues = changed(name, records.get(name, {}), snapshot)
        if issues or args.force:
            stale[name] = issues
    if args.check:
        for name, issues in stale.items():
            print(f"Stale {name}: {', '.join(issues)}")
        if stale or update_index(records, original) != original:
            raise SystemExit("Reader PDFs or index out of date. Run python -B tools/build_papers.py")
        print(f"PASS  {len(MASTERS)} reader PDFs, manuscript inputs, shared style, bibliography and index")
        return
    if not stale and update_index(records, original) == original:
        print("Reader PDFs and index are current.")
        return
    CACHE.mkdir(exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="edition-", dir=CACHE))
    print(f"Build directory: {stage}", flush=True)
    replacements = {}
    for name in stale:
        pdf, records[name] = compile_paper(name, snapshots[name], stage / name)
        print(f"Built {name}: {records[name]['pages']} pages", flush=True)
        output = stage / (name + ".pdf")
        shutil.copyfile(pdf, output)
        replacements[OUT / output.name] = output

    new_index = update_index(records, original)
    if new_index != original:
        (stage / "README.md").write_bytes(new_index)
        replacements[INDEX] = stage / "README.md"
    (stage / "manifest.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    replacements[MANIFEST] = stage / "manifest.json"

    # Build only from snapshots. Protect a parallel edit to a master, section or index.
    if (INDEX.read_bytes() != original or (MANIFEST.read_bytes() if MANIFEST.exists() else b"{}") != before
            or any(inputs(name) != sources for name, sources in snapshots.items())):
        raise RuntimeError("Inputs changed during compilation. No reader files were replaced.")
    for dest, staged in replacements.items():
        publish(staged, dest)
    print("Updated reader edition. Inspect the PDFs and final logs before sharing.")


if __name__ == "__main__":
    main()
