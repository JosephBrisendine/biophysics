"""Build the book: python3 build.py [--figures]

chapters/*.md  --pandoc and filter.lua-->  build/chapters/*.tex  --lualatex-->  build/Biophysics.pdf
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
os.makedirs("build/chapters", exist_ok=True)

# entries of the index: what is printed, and what is looked for
INDEX = [e.strip().split("\t") for e in open("tex/index-entries.tsv") if e.strip() and not e.startswith("#")]
# statements that can't be read alone
SKIP = ("It can't be left", "They are one description", "The second exists", "It is that the", "Here we see", "This is Boltzmann", "The one bit of", "It errs", "The right side is", "The directions in which", "Either way, a", "The first turns its")
GENERIC = ("here", "older", "this paper", "this table", "this estimate", "this simulation study", "these notes", "preprint", "this comparison of estimates")
PLAIN = re.compile(r"(\$[^$]*\$|\\index\{[^}]*\}|\\(?:src|href)\{(?:[^{}]|\\[{}])*\}|\\[A-Za-z]+\*?(?:\{[\w:.-]*\})?|[{}]|~)")


def braces(t, i):
    """Index just past the group that opens at t[i]."""
    d = 0
    for j in range(i, len(t)):
        d += (t[j] == "{" and t[j - 1] != "\\") - (t[j] == "}" and t[j - 1] != "\\")
        if d == 0:
            return j + 1


def sections(tex):
    return re.split(r"(?=\\section\{|\\closing\{(?:Problems|Notes|Solutions))", tex)


def indexable(sec):
    """The lines of a section that may carry an index mark."""
    if sec.startswith((r"\closing{Problems", r"\closing{Solutions")):
        return
    skip = False
    for k, line in enumerate(sec.split("\n")):
        if re.match(r"\\begin\{(equation|table|figure)", line):
            skip = True
        if not skip and not line.startswith((r"\section", r"\chapter", r"\closing", r"\begin", r"\end")):
            yield k, line
        if re.match(r"\\end\{(equation|table|figure)", line):
            skip = False


def index(texts, most=9):
    """Mark every entry once in each section where it stands, or in the sections that use it most."""
    split = {n: sections(t) for n, t in texts.items()}
    where = []
    for name, pat, *first in INDEX:
        pat, first = re.compile(pat), int(first[0]) if first else 1
        found = []
        for n, secs in split.items():
            for i, sec in enumerate(secs):
                c = sum(len(pat.findall("".join(PLAIN.split(x)[::2]))) for _, x in indexable(sec)) if n >= first else 0
                if c:
                    found.append((-c, n, i))
        if not found:
            print("index entry not found:", name)
        where += [(n, i, name, pat) for _, n, i in sorted(found)[:most]]
    for n, i, name, pat in where:
        lines = split[n][i].split("\n")
        for k, line in indexable(split[n][i]):
            bits = PLAIN.split(line)
            for b in range(0, len(bits), 2):
                m = pat.search(bits[b])
                if m:
                    bits[b] = bits[b][:m.end()] + r"\index{%s}" % name + bits[b][m.end():]
                    break
            else:
                continue
            lines[k] = "".join(bits)
            break
        split[n][i] = "\n".join(lines)
    return {n: "".join(s) for n, s in split.items()}


def chapter(path):
    t = subprocess.run(["pandoc", path, "-f", "markdown+raw_tex-auto_identifiers", "-t", "latex", "--lua-filter=filter.lua", "--wrap=none"],
                       capture_output=True, text=True, check=True).stdout
    # an equation belongs to the sentence it stands in
    t = re.sub(r"\n\n+(\\begin\{equation)", r"\n\1", t)
    t = re.sub(r"(\\end\{equation\*?\})\n\n+(?=[a-z$(])(?!\$[A-Z\\])", r"\1\n", t)
    t = re.sub(r"\b(Chapters?|Sections?|Problems?|Figures?|Tables?|equations?|Equations?|and|to) \\(eqref|ref)", r"\1~\\\2", t)
    t = re.sub(r"(\d) (kT|pN|nm|mV|µm|µM|mM|cm|kJ|bits?|nats?|M|V|s)\b", r"\1~\2", t)
    n = int(os.path.basename(path)[:2])
    st = []
    i = 0
    while (i := t.find(r"\statement{", i)) >= 0:
        j = braces(t, i + 10)
        body = t[i + 11:j - 1]
        lab = f"st:{n}:{len(st) + 1}"
        st.append((lab, body))
        t = t[:i] + r"\phantomsection\label{%s}" % lab + t[i:]
        i = j + len(lab) + 25
    links = []
    for m in re.finditer(r"\\src\{", t):
        a = braces(t, m.end() - 1)
        b = braces(t, a)
        links.append((t[m.end():a - 1], t[a + 1:b - 1]))
    title = re.search(r"\\chapter\{(.*?)\}\\label", t)[1]
    if n == 0:                                        # the foreword has no number
        t = re.sub(r"\\chapter\{.*?\}\\label\{[^}]*\}", lambda m: r"\chapter*{%s}\markboth{%s}{%s}\addcontentsline{toc}{chapter}{%s}" % ((title,)*4), t)
        t = re.sub(r"\n(\\emph\{[^\n]*\})\n", lambda m: "\n\\noindent " + m[1] + "\\par\\medskip\n", t, count=1)     # the motto
        body, sign = t.rstrip().rsplit("\n\n", 1)
        t = body + "\n\n\\medskip{\\raggedleft " + sign + "\\par}\n"
    return n, title, st, links, t


def back(chs):
    s = [r"\chapter*{The statements}\markboth{The statements}{The statements}\addcontentsline{toc}{chapter}{The statements}",
         "The principal statements of the book, in order, with the pages where they are derived.\\par\\medskip\\small"]
    for n, title, st, *_ in chs:
        s.append(r"\par\addvspace{11pt}\needspace{3\baselineskip}\noindent{\sffamily\color{verm}%d}\enspace{\sffamily\color{spruce}%s}\par\nobreak\vspace{3pt}" % (n, title))
        for lab, body in st:
            if not body.startswith(SKIP):
                body = body[0].upper() + body[1:]
                s.append(r"\noindent\hangindent=1.2em\hangafter=1 %s\enspace\hyperref[%s]{\textcolor{verm}{\pageref*{%s}}}\par\vspace{2.5pt}" % (body, lab, lab))
    open("build/statements.tex", "w").write("\n".join(s))
    s = [r"\chapter*{Sources}\markboth{Sources}{Sources}\addcontentsline{toc}{chapter}{Sources}",
         "The works linked in the text and notes, by chapter, with their addresses.\\par\\medskip\\footnotesize\\RaggedRight"]
    for n, title, _, links, _ in chs:
        seen = set()
        rows = []
        for u, x in links:
            if u not in seen:
                seen.add(u)
                x = "" if x.lower() in GENERIC else x[0].upper() + x[1:].rstrip(".") + ". "
                rows.append(r"\noindent\hangindent=1.2em\hangafter=1 %s\url{%s}\par\vspace{1pt}" % (x, u.replace("\\%", "%").replace("\\#", "#")))
        if rows:
            s.append(r"\par\addvspace{9pt}\needspace{3\baselineskip}\noindent{\sffamily\small\color{verm}%d}\enspace{\sffamily\small\color{spruce}%s}\par\nobreak\vspace{2pt}" % (n, title))
            s += rows
    open("build/sources.tex", "w").write("\n".join(s))


if "--figures" in sys.argv:
    for f in ("plots", "schematics", "art"):
        subprocess.run([sys.executable, f + ".py"], cwd="figures", check=True, stderr=subprocess.DEVNULL)
chs = [chapter(p) for p in sorted(glob.glob("chapters/*.md"))]
back([c for c in chs if c[0]])
for n, t in index({c[0]: c[4] for c in chs}).items():
    open(f"build/chapters/{n:02d}.tex", "w").write(t)
r = subprocess.run(["latexmk", "-g", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", "-silent", "-jobname=Biophysics", "../tex/book.tex"], cwd="build")
sys.exit(r.returncode)
