#!/usr/bin/env python3
"""Structural checks and optional offline KaTeX reader for tex/endpoint.tex.

This reader handles the subset of LaTeX used in this draft. It never runs TeX
commands. With --katex PATH, PATH is an existing KaTeX package root, including
dist and LICENSE. The reader embeds the fonts and styles and needs no network.
"""
from __future__ import annotations
import argparse
import base64
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / 'tex'
MASTER = TEX / 'endpoint.tex'
BIB = ROOT / 'sources' / 'refs.bib'
LABEL = r'\\label\{([^{}]+)\}'
REF = r'\\(eqref|ref)\{([^{}]+)\}'
CITE = r'\\cite(?:\[([^\]]+)\])?\{([^{}]+)\}'
HEAD = r'\\(section|subsection)\{(.+?)\}(?:\\label\{([^}]+)\})?'
STMT = (r'\\begin\{(theorem|lemma|proposition|remark|corollary|definition|proof)\}'
        r'(?:\[([^\]]+)\])?(?:\\label\{([^}]+)\})?')
END = r'\\end\{(theorem|lemma|proposition|remark|corollary|definition|proof)\}'
DISPLAY = r'\\\[(.*?)\\\]|\\begin\{(equation|align\*?)\}(.*?)\\end\{\2\}'
INLINE = r'\$([^$]+)\$'
EVENT = re.compile('|'.join('(?:' + p + ')' for p in (
    r'\\(?:sub)?section\{[^\n]+\}', STMT, END, r'\\\[[\s\S]*?\\\]',
    r'\\begin\{equation\}[\s\S]*?\\end\{equation\}',
    r'\\begin\{align\*?\}[\s\S]*?\\end\{align\*?\}',
    r'\\(?:begin|end)\{abstract\}', r'\\tableofcontents', r'\n[ \t]*\n+')))
NAMES = {'ait': 'Ai, Ifrim and Tataru', 'krs': 'Klainerman, Rodnianski and Szeftel',
         'mr': 'Moschidis and Rodnianski', 'szsharp': 'Szeftel'}
MACROS = {
    r'\bg': r'\mathbf{g}', r'\bD': r'\mathbf{D}', r'\bR': r'\mathbf{R}',
    r'\bRic': r'\mathbf{Ric}', r'\wave': r'\square_{\mathbf{g}}',
    r'\cH': r'\mathcal{H}', r'\tr': r'\operatorname{tr}', r'\Div': r'\operatorname{div}',
    r'\dVol': r'\,dV_{\mathbf{g}}', r'\dSlice': r'\,d\mu_g',
    r'\dSect': r'\,d\mu_\gamma', r'\defm': r'{}^{(#1)}\pi',
}


def check(condition, msg):
    if not condition:
        raise ValueError(msg)


def sources():
    master = MASTER.read_text(encoding='utf-8')
    body = master.split(r'\begin{document}', 1)[1].split(r'\bibliographystyle', 1)[0]
    body = body.replace(r'\maketitle', '')
    files = [MASTER, TEX / 'krs.sty', BIB]
    def load(m):
        file = TEX / (m[1] + '.tex')
        files.append(file)
        return '\n' + file.read_text(encoding='utf-8') + '\n'
    body = re.sub(r'\\input\{(\w+)\}', load, body)
    body = re.sub(r'(?<!\\)%[^\n]*', '', body)
    return files, re.sub(r'\n(?=\\label\{)', '', body)


def bibliography():
    out = {}
    for key, fields in re.findall(r'@\w+\{(\w+),(.*?)\n\}', BIB.read_text(encoding='utf-8'), re.S):
        row = dict(re.findall(r'(\w+)\s*=\s*\{(.*?)\},?\s*$', fields, re.M))
        out[key] = row
    return out


def check_source(body):
    labels = Counter(re.findall(LABEL, body))
    dup = [key for key, n in labels.items() if n != 1]
    refs = {key for _, key in re.findall(REF, body)}
    cites = {key for _, key in re.findall(CITE, body)}
    check(not dup, f'Repeated labels {dup}')
    check(not refs - labels.keys(), f'Missing labels {refs - labels.keys()}')
    check(not cites - bibliography().keys(), 'Unresolved citation')
    env, braces, dollars = [], [], []
    for it in re.finditer(r'\\(begin|end)\{([^}]+)\}|\\.|\$|[{}]', body):
        n = body.count('\n', 0, it.start()) + 1
        if it[1] == 'begin':
            env.append((it[2], n))
        elif it[1] == 'end':
            check(env and env[-1][0] == it[2], f'Environment mismatch at line {n}, {env}')
            env.pop()
        elif it[0] == '{':
            braces.append(n)
        elif it[0] == '}':
            check(braces, f'Stray brace on line {n}')
            braces.pop()
        elif it[0] == '$':
            dollars.append(n)
    check(not env and not braces and len(dollars) % 2 == 0, f'Unclosed {env} {braces}')
    check(body.count(r'\[') == body.count(r'\]'), 'Display math imbalance')
    print(f'PASS  {len(labels)} distinct labels, {len(refs)} reference targets, '
          f'{len(cites)} citations, environment and delimiter checks')
    return labels, sorted(cites)


def events(body):
    pos = 0
    section = sub = theorem = equation = 0
    for m in EVENT.finditer(body):
        if body[pos:m.start()].strip():
            yield ('text', '', '', body[pos:m.start()].strip())
        pos = m.end()
        a = m[0]
        if a.startswith('\n'):
            yield ('break', '', '', '')
        elif h := re.fullmatch(HEAD, a):
            if h[1] == 'section':
                section += 1
                sub = theorem = equation = 0
            else:
                sub += 1
            num = str(section) + (f'.{sub}' if sub else '')
            yield (h[1], num, h[3] or 'section-' + num, h[2])
        elif h := re.fullmatch(STMT, a):
            if h[1] != 'proof':
                theorem += 1
            num = f'{section}.{theorem}' if h[1] != 'proof' else ''
            yield (h[1], num, h[3] or '', h[2] or '')
        elif h := re.fullmatch(END, a):
            yield ('end', '', '', h[1])
        elif h := re.fullmatch(DISPLAY, a, re.S):
            raw = h[1] or h[3]
            lab = re.findall(LABEL, raw)
            check(len(lab) <= 1, 'Multiple equation labels in a single display')
            formula = re.sub(LABEL, '', raw).strip()
            if h[2] and h[2].startswith('align'):
                formula = r'\begin{aligned}' + formula + r'\end{aligned}'
            num = ''
            if h[2] in ('equation', 'align'):
                equation += 1
                num = f'{section}.{equation}'
            yield ('math', num, lab[0] if lab else '', formula)
        elif a == r'\tableofcontents':
            yield ('toc', '', '', '')
        elif a == r'\begin{abstract}':
            yield ('abstract', '', '', '')
        elif a == r'\end{abstract}':
            yield ('end', '', '', 'abstract')
        else:
            raise ValueError('Unsupported LaTeX ' + a)
    check(not body[pos:].strip(), 'Unprocessed text at end')


def prepare(body, labels):
    rows = list(events(body))
    lookup = {lab: num for kind, num, lab, raw in rows if lab}
    check(not labels.keys() - lookup.keys(), f'Unnumbered labels {labels.keys() - lookup.keys()}')
    for kind, num, lab, raw in rows:
        if kind == 'section':
            print(f'{num:>3}  {raw}')
    return rows, lookup



def render_formulas(katex, items):
    js = r"""
const katex = require(process.argv[1]);
const data = JSON.parse(require("fs").readFileSync(0, "utf8"));
let failed = 0;
const result = data.items.map(([s, d], i) => {
  try {
    return katex.renderToString(s, {displayMode:d, output:'htmlAndMathml',
      throwOnError:true, strict:'ignore', trust:false, macros:{...data.macros}});
  } catch(e) {
    console.error('Formula', i, s.slice(0,110), e.message);
    ++failed;
  }
});
if (failed) process.exit(1);
process.stdout.write(JSON.stringify(result));
"""
    job = subprocess.run(['node', '-e', js, str(katex / 'dist' / 'katex.min.js')],
                         input=json.dumps(dict(items=items, macros=MACROS)).encode(),
                         stdout=subprocess.PIPE, check=True)
    return json.loads(job.stdout)


def embedded_css(katex):
    dist = katex / 'dist'
    def embed(m):
        font = dist / 'fonts' / m[1]
        encoded = base64.b64encode(font.read_bytes()).decode('ascii')
        return 'src:url(data:font/woff2;base64,' + encoded + ') format("woff2")'
    css = (dist / 'katex.min.css').read_text(encoding='utf-8')
    return re.sub(r'src:url\(fonts/([\w-]+\.woff2)\)[^}]+', embed, css)


def reader(katex, rows, lookup, cites):
    items = []
    def formula(src, display=False):
        src = re.sub(REF, lambda m: lookup[m[2]] if m[1] == 'ref'
                     else '(' + lookup[m[2]] + ')', src)
        items.append((src, display))
        return f'@@FORMULA{len(items)-1}@@'

    def ref(m):
        val = lookup[m[2]]
        if m[1] == 'eqref':
            val = '(' + val + ')'
        return f'<a href="#{m[2]}">{val}</a>'

    def cite(m):
        extra = ', ' + m[1] if m[1] else ''
        return f'<a href="#bib-{m[2]}">[{cites.index(m[2])+1}{extra}]</a>'

    def inline(src):
        text = re.sub(INLINE, lambda m: formula(m[1]), src)
        text = escape(' '.join(text.split()), quote=False)
        text = text.replace(r'\"o', 'ö').replace(r'\"{o}', 'ö')
        text = text.replace('---', '—').replace('--', '–').replace('~', '&nbsp;')
        text = re.sub(r'\\emph\{([^{}]+)\}', r'<em>\1</em>', text)
        text = re.sub(REF, ref, re.sub(CITE, cite, text)).replace(r'\hfill', ' ')
        check('\\' not in text, 'Unexpected prose command ' + text)
        return text

    html = []
    toc = []
    for kind, num, lab, raw in rows:
        id_attr = f' id="{lab}"' if lab else ''
        if kind in ('section', 'subsection'):
            tag = 'h2' if kind == 'section' else 'h3'
            title = inline(raw)
            html.append(f'<{tag}{id_attr}>{num}. {title}</{tag}>')
            if kind == 'section':
                text = re.sub('<[^>]*>', '', title)
                toc.append(f'<a href="#{lab}"><b>{num}.</b> {text}</a>')
        elif kind == 'text':
            text = inline(raw)
            if html[-1].startswith('<h3 '):
                heading = html.pop().replace('<h3 ', '<b ').replace('</h3>', '.</b>')
                html.append('<p class="subsection">' + heading + ' ' + text + '</p>')
            elif html[-1].rstrip().endswith('</strong>'):
                heading = html.pop()
                html.append(heading.replace('<strong>', '<p><strong>') + text + '</p>')
            else:
                html.append('<p>' + text + '</p>')
        elif kind == 'math':
            number = f'<span class="tag">({num})</span>' if num else ''
            html.append(f'<div class="eq"{id_attr}><div class="expr">'
                        + formula(raw, True) + '</div>' + number + '</div>')
        elif kind == 'abstract':
            html.append('<div class="abstract"><strong>Abstract.</strong> ')
        elif kind == 'toc':
            html.append('@@CONTENTS@@')
        elif kind == 'end':
            html.append('</div>')
        elif kind == 'proof':
            html.append('<div class="proof"><strong>' + inline(raw or 'Proof') + '.</strong> ')
        elif kind != 'break':
            title = kind.capitalize() + ' ' + num
            if raw:
                title += f' <span>({inline(raw)})</span>'
            html.append(f'<div class="stmt {kind}"{id_attr}><strong>{title}.</strong> ')
    html.append('<h2 id="references">References</h2>')
    toc.append('<a href="#references"><b></b> References</a>')
    bib = bibliography()
    for n, key in enumerate(cites, 1):
        row = bib[key]
        title = re.sub('[{}]', '', row['title'])
        ident = 'arXiv ' + row['eprint'] + row['version']
        html.append(f'<p id="bib-{key}">[{n}] {NAMES[key]}. <em>{inline(title)}</em>. '
                    f'<a href="{row["url"]}">{ident}</a>.</p>')
    html.append('<details class="license"><summary>KaTeX license</summary><pre>' +
                escape((katex / 'LICENSE').read_text(encoding='utf-8')) + '</pre></details>')
    output = render_formulas(katex, items)
    contents = '<nav id="contents"><h3>Contents</h3>' + ''.join(toc) + '</nav>'
    page = '\n'.join(html).replace('@@CONTENTS@@', contents)
    page = re.sub(r'@@FORMULA(\d+)@@', lambda m: output[int(m[1])], page)
    title = 'The scalar timelike minimal graph equation at the Sobolev endpoint in three space dimensions'
    page = ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><style>' + embedded_css(katex) + STYLE +
            '</style><body><main><header>'
            f'<h1>{title.replace(" at the ", "<br>at the ")}</h1>'
            '<small>Working draft for mathematical review &emsp; 22 December 2026</small></header>' + page + '</main>'
            '<a class="back" href="#contents">Contents ↑</a>' + FIT + '</body></html>')
    check('@@' not in page and 'url(fonts/' not in page, 'Unresolved placeholders or external fonts')
    (TEX / 'endpoint.html').write_text(page, encoding='utf-8')
    print(f'PASS  {len(output)} formulas rendered, {sum(d for _, d in items)} displays. Wrote tex/endpoint.html.')

STYLE = """
*{box-sizing:border-box}
body{margin:0;font:19px/1.5 KaTeX_Main,'Times New Roman',serif;color:#111;background:white}
main{max-width:43em;margin:auto;padding:3.2em 1.2em}
header{text-align:center;margin-bottom:2em}
h1{font-size:1.12em;line-height:1.45;margin:.8em 0 1.6em;text-transform:uppercase;text-wrap:balance}
small{font-size:.85em;font-variant:small-caps;letter-spacing:.04em}
h2,h3{line-height:1.25;break-after:avoid;text-wrap:balance}
h2,nav h3{text-align:center;font:small-caps 1.07em/1.32 KaTeX_Main,serif;
  margin:1.75em 0 .9em;letter-spacing:.035em}
h3{font-size:1em;margin:1.25em 0 .5em}
.abstract{margin:0 3em 2em;font-size:.92em}
.abstract strong{font-variant:small-caps;font-weight:400;letter-spacing:.04em}
nav{margin:1.75em 0 2.5em;line-height:1.5}
nav a{display:block}nav b{display:inline-block;font-weight:400;width:2.6em;padding-right:.5em;text-align:right}
a{color:inherit;text-decoration:none}a:hover,a:focus-visible{text-decoration:underline}
.back{position:fixed;bottom:1em;right:1em;background:white;padding:.4em .65em;font-size:.8em;border:1px solid #bbb}
p{margin:0;orphans:2;widows:2}
p+p,.stmt+p,.proof+p{text-indent:1.45em}
p.subsection{margin-top:1.15em;text-indent:0}
.subsection b{padding-right:.28em}
.stmt,.proof{margin:1em 0}
.stmt{font-style:italic}
.remark,.definition,.stmt strong{font-style:normal}
.stmt strong span{font-weight:400}
strong{break-after:avoid;margin-right:.15em}
.proof strong,.remark strong{font-style:italic;font-weight:400}
.proof>p:last-child:after{content:"□";float:right;font-style:normal;margin-left:.45em}
.proof>.eq:last-child:after{content:"□";align-self:flex-end}
.eq{display:flex;align-items:center;gap:.6em;margin:.9em 0;break-inside:avoid}
.expr{flex:1;min-width:0;overflow-x:auto;overflow-y:hidden;padding:.08em 0}
.tag{font-size:1em;font-style:normal}
.katex-display{margin:0}.katex{font-size:1em;text-indent:0;word-spacing:normal;letter-spacing:normal}
p[id^="bib-"]{padding-left:1.6em;text-indent:-1.6em;font-size:.92em;margin:.4em 0}
:target{scroll-margin-top:2.2em;background:#fff4cf}
.license{margin-top:3em;font-size:.8em}.license pre{white-space:pre-wrap}
@media screen and (max-width:680px){
  body{font-size:17px}main{padding:1.3em .84em}h1{font-size:1em}
  .abstract{margin:1em 0}nav a{margin:.46em 0;text-indent:-2.6em;padding-left:2.6em}
  nav b{text-indent:0}.back{right:.4em;bottom:.4em}
}
@page{size:letter;margin:1.08in .9375in 1in}
@page:left{
  @top-left{content:counter(page);font:10pt KaTeX_Main,serif;vertical-align:bottom;padding:0 0 19pt .0625in}
  @top-center{content:"LOCAL WELL-POSEDNESS IN GRAPH COORDINATES";font:8pt KaTeX_Main,serif;vertical-align:bottom;padding-bottom:19pt}
}
@page:right{
  @top-center{content:"THE SCALAR TIMELIKE MINIMAL GRAPH EQUATION";font:8pt KaTeX_Main,serif;vertical-align:bottom;padding-bottom:19pt}
  @top-right{content:counter(page);font:10pt KaTeX_Main,serif;vertical-align:bottom;padding:0 .0625in 19pt 0}
}
@page:first{
  @top-center{content:none}@top-right{content:none}
  @bottom-center{content:counter(page);font:10pt KaTeX_Main,serif}
}
@media print{
  body{font-size:11pt;line-height:1.30;color:#000}
  main{max-width:none;padding:0 .0625in}
  header{margin:3em 0 2.6em}
  h1{font-size:1.12em;margin:0 0 1.8em}
  .abstract{margin:1em 3.5em 2em}
  nav{font-size:.96em;line-height:1.6;margin:2em 1.8em 0}
  nav a{margin:0;padding:0;text-indent:0}nav a span{float:right}
  h2[id="sec:intro"]{break-before:page;margin-top:0}
  p{text-align:justify;hyphens:auto;text-wrap:pretty}
  .stmt>p:first-child:has(+.eq),.proof>p:first-child:has(+.eq){break-after:avoid}
  p.subsection{margin-top:1em}
  .stmt,.proof{margin:.83em 0}
  .back,.license{display:none}
  .expr{overflow:visible}a{color:inherit}
  .eq{margin:.65em 0}
  .katex-display>.katex{white-space:nowrap}
}
"""
FIT = """
<script>
function fit(){
 const all = Array.from(document.querySelectorAll('.expr'));
 all.forEach(el=>el.style.fontSize='');
 if(window.innerWidth<650 && !matchMedia('print').matches)return;
 const ratios = all.map(el=>el.clientWidth/Math.max(el.scrollWidth,1));
 all.forEach((el,i)=>{if(ratios[i]<1)el.style.fontSize=(ratios[i]*.97)+'em'});
}
document.fonts.ready.then(fit);
addEventListener('beforeprint',fit);addEventListener('afterprint',fit);addEventListener('resize',fit);
</script>
"""


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--katex', type=Path, help='Render the offline reader with a local KaTeX package')
    args = cli.parse_args()
    _, body = sources()
    labels, cites = check_source(body)
    rows, lookup = prepare(body, labels)
    if args.katex:
        reader(args.katex, rows, lookup, cites)
    print('Scope: these checks do not test mathematical validity or compile LaTeX.')


if __name__ == '__main__':
    main()
