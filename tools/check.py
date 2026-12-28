#!/usr/bin/env python3
"""Run offline, non-destructive smoke tests. No external dependencies."""
from pathlib import Path
import sys
import re
import subprocess
import tomllib
import tempfile

sys.dont_write_bytecode = True
import papers

root = Path(__file__).resolve().parents[1]


def require(ok, msg):
    if not ok:
        raise SystemExit("FAIL  " + str(msg))


def run(name, *args):
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(root / "tools" / name), *args],
                       cwd=root, encoding="utf-8", capture_output=True)
    require(r.returncode == 0, r.stderr + r.stdout)
    return r.stdout


def markdown_targets(source):
    # A stress tensor S[G](T,e_0) inside math is not a local file.
    for left, right in ((r"\$\$", r"\$\$"), (r"\\\[", r"\\\]")):
        source = re.sub(rf"(?ms)^[ \t]*{left}[ \t]*\n.*?^[ \t]*{right}[ \t]*$", "", source)
    source = re.sub(r"(?<![\\$])\$(?![\s$])(?:\\[^\n]|[^\\$\n])+(?<!\s)\$(?![\w$])",
                    "", source)
    return re.findall(r"\]\(([^)\s]+)\)", source)


def main():
    requirements = (root / "AGENTS.md").read_text(encoding="utf-8")
    available = {}
    for p in sorted((root / ".agents" / "skills").glob("*/SKILL.md")):
        slug = p.parent.name
        body = p.read_text(encoding="utf-8")
        parts = body.split("---\n", 2)
        require(len(parts) == 3 and not parts[0], p)
        meta = dict(line.split(": ", 1) for line in parts[1].strip().splitlines())
        require(meta["name"] == slug and meta["description"].strip(), p)
        ui = (p.parent / "agents/openai.yaml").read_text(encoding="utf-8")
        require("$" + slug in ui and "$" + slug in requirements, slug)
        available[slug] = p
    require(set(re.findall(r"\$((?:tms|krs)-[a-z-]+)", requirements)) == set(available), "skill inventory")
    required_roles = {"geometer", "energy", "analyst", "optician", "referee", "librarian"}
    roles = set()
    for p in (root / ".codex/agents").glob("*.toml"):
        role = tomllib.loads(p.read_text(encoding="utf-8"))
        require(role["name"] == p.stem and role["description"], p)
        paths = re.findall(r"\.agents/skills/([\w-]+)/SKILL\.md", role["developer_instructions"])
        require(paths and all(k in available for k in paths), p)
        roles.add(p.stem)
    require(required_roles <= roles and len(available) >= 9, "incomplete role or skill set")
    print(f"PASS  {len(roles)} TOML roles and {len(available)} skill bindings")
    sample = "[a](a.md) $S[G](T,e_0)$\n$$\nW[b](x)\n$$\n[the $x$ test](b.pdf)"
    require(markdown_targets(sample) == ["a.md", "b.pdf"], "links beside TeX expressions")
    for p in root.rglob("*.md"):
        if "cache" in p.parts or ".git" in p.parts or ".paper-build" in p.parts:
            continue
        for m in markdown_targets(p.read_text(encoding="utf-8")):
            item = m.split("#")[0]
            if item and not item.startswith(("https://", "http://", "mailto:")):
                require((p.parent/item).is_file(), f"{p.name} -> {m}")
    refs = papers.catalogue()
    require({"ait","mr","krs","sz1","sz2","sz3","sz4","kr","szsharp","lindblad","st"} <= refs.keys(), "bibliography")
    require(all(row.get("pdf", "").replace("/pdf/", "/abs/") == row["url"] for row in refs.values() if "pdf" in row), "arXiv version mismatch")
    require(len(run("papers.py", "list").splitlines()) == len(refs), "bibliography listing")
    with tempfile.TemporaryDirectory() as d:
        sample = Path(d)/"mock.pdf"
        data = b"%PDF-1.4\nmock\n%%EOF"
        papers.save_pdf(data, sample)
        for payload, error in ((b"not a pdf", ValueError), (data, FileExistsError)):
            try:
                papers.save_pdf(payload, sample)
            except error:
                pass
            else:
                require(False, "cache accepted bad input or overwrote a file")
        require(sample.read_bytes() == data, "local cache")
    print(f"PASS  local Markdown links, {len(refs)} bibliographic records and cache safeguards")
    print(run("algebra.py", "--samples", "16", "--seed", "937").strip())
    for a in ("1/3","1/2"):
        output = run("scales.py", "--alpha", a)
        require("PASS" in output, "scale check")
    print("PASS  frequency arithmetic for α=1/3 and α=1/2")
    for sigma, alpha, beta, exponent in (("4/7", "3/11", "7/11", "1/132"),
                                         ("11/18", "7/29", "18/29", "-1/348")):
        output = run("scales.py", "--sigma", sigma)
        require(f"α={alpha}, β={beta}" in output and f"{exponent}  A12 Θ" in output,
                f"S1 scale check at σ={sigma}")
    print("PASS  S1 slab counts and L³_t L⁶_x powers for σ=4/7 and σ=11/18")
    print(run("build_papers.py", "--check").strip())
    print("Scope: local consistency, finite identities and arithmetic. No proof certification.")


if __name__ == "__main__":
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    main()
