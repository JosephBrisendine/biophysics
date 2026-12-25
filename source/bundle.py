"""Make the bundle that is given away: python3 bundle.py [folder]

It holds the PDF, the whole text as plain Markdown with every reference written out, a machine-readable
index, the figures, and what is needed to build the book again. Run build.py --figures first.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "build", "biophysics-v0.1")
PARTS = {1: "Part One: The cell", 9: "Part Two: Macromolecules"}
TITLES = {}


def number(files):
    """Every label and the number it has in the printed book."""
    num = {}
    for n, t in files:
        key = re.search(r"^# (.*) \{#ch:(\w+)\}", t, re.M)
        TITLES[n] = key[1]
        num["ch:" + key[2]] = str(n)
        for m in re.finditer(r"\{#sec:(\w+):(\d+)\}", t):
            num[f"sec:{m[1]}:{m[2]}"] = f"{n}.{m[2]}"
        for m in re.finditer(r"\\label\{(eq:\w+:(\d+))\}", t):
            num[m[1]] = f"{n}.{m[2]}"
        for kind in ("fig", "tbl"):
            for i, m in enumerate(re.finditer(r"\{#(%s:[\w-]+)\}" % kind, t), 1):
                num[m[1]] = f"{n}.{i}"
        body = t.split("## Problems")
        if len(body) > 1:
            for i in range(1, len(re.findall(r"^\d+\. ", body[1].split("\n## ")[0], re.M)) + 1):
                num[f"prob:{key[2]}:{i}"] = f"{n}.{i}"
    return num


def plain(n, t, num):
    """A chapter as Markdown that needs nothing else to be read. Also its index."""
    title, key = re.search(r"^# (.*) \{#ch:(\w+)\}", t, re.M).groups()
    look = lambda m: num[m[1]]
    t = re.sub(r"\\eqref\{([^}]*)\}", lambda m: f"({num[m[1]]})", t)
    t = re.sub(r"\\ref\{([^}]*)\}", look, t)
    info = dict(number=n, title=title, sections=[], equations=[], figures=[], tables=[], statements=[], problems=[], sources=[])

    def equation(m):
        lab = re.search(r"\\label\{([^}]*)\}", m[0])
        body = re.sub(r"\\label\{[^}]*\}", "", m[2]).strip()
        if lab:
            info["equations"].append(dict(number=num[lab[1]], latex=body))
            body += r" \qquad\qquad \text{(%s)}" % num[lab[1]]     # GitHub breaks up an equation that has a \tag
        return f"$$\n{body}\n$$"
    t = re.sub(r"\\begin\{(equation\*?)\}(.*?)\\end\{\1\}", equation, t, flags=re.S)

    def figure(m):
        k = num["fig:" + m[2]]
        info["figures"].append(dict(number=k, caption=m[1], file=f"figures/{m[2]}.png"))
        return f"![Figure {k}](../figures/{m[2]}.png)\n\n**Figure {k}.** {m[1]}"
    t = re.sub(r"!\[(.*)\]\(figures/([\w-]+)\.pdf\)\{#fig:[\w-]+\}", figure, t)

    def table(m):
        k = num[m[3]]
        info["tables"].append(dict(number=k, caption=m[2], markdown=m[1].strip()))
        return f"**Table {k}.** {m[2]}\n\n{m[1]}"
    t = re.sub(r"((?:^\|.*\n)+)\n: (.*) \{#(tbl:[\w-]+)\}\n", table, t, flags=re.M)
    t = re.sub(r"^# .*$", f"# {n}. {title}", t, count=1, flags=re.M)

    def section(m):
        info["sections"].append(dict(number=f"{n}.{m[2]}", title=m[1]))
        return f"## {n}.{m[2]} {m[1]}"
    t = re.sub(r"^## (.*) \{#sec:\w+:(\d+)\}$", section, t, flags=re.M)
    t = re.sub(r"^## (.*) \{\.unnumbered\}$", r"## \1", t, flags=re.M)
    head, *rest = re.split(r"(?=^## (?:Problems|Notes|Solutions)$)", t, flags=re.M)
    for i, r in enumerate(rest):
        if r.startswith("## Problems"):
            def problem(m):
                info["problems"].append(dict(number=f"{n}.{m[1]}", title=m[2].rstrip("."), text=m[3]))
                return f"**{n}.{m[1]} {m[2]}** {m[3]}\n"
            rest[i] = re.sub(r"^(\d+)\. \*\*(.*?)\*\* (.*)$", problem, r, flags=re.M)
        if r.startswith("## Solutions"):
            rest[i] = re.sub(r"^\*\*(\d+)\. ", rf"**{n}.\1 ", r, flags=re.M)
    for m in re.finditer(r"(?<!\*)\*\*(?!\*)([^*\n]{45,}?\.)\*\*", head):
        info["statements"].append(m[1])
    t = "".join([head] + rest)
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)\s]*(?:\([^)]*\)[^)\s]*)*)\)", t):
        info["sources"].append(dict(cited_as=m[1], url=m[2]))
    t = re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    return t, info


SPELL = {r"\,": r"\thinspace ", r"\;": "\\ ", r"\!": r"\negthinspace ", r"\{": r"\lbrace ", r"\}": r"\rbrace ", r"\\": r"\cr ", "*": r"\ast ", r"\|": r"\Vert "}


def github(t):
    """GitHub reads some signs inside mathematics as Markdown, so write them in a way that it leaves alone."""
    def words(m):
        s = re.sub(r"\\[,;!{}\\|]|\*", lambda k: SPELL[k[0]], m[0])
        s = s.replace(r"\operatorname{", r"\mathrm{")      # not allowed there
        s = re.sub(r"\\mathcal *\{?([RL])\}?", lambda k: {"R": "ℛ", "L": "ℒ"}[k[1]], s)     # GitHub would set a plain R or L
        s = re.sub(r"(?<=[}\]')])_(?=\S)", "_ ", s)
        s = re.sub(r"\\(ln|log|exp|sinh|cosh|tanh|coth|sin|cos)(?![A-Za-z])\s*(?=[A-Za-z0-9]|\\(?!big|Big|lbrace|left|thinspace|negthinspace|qquad|cdot|ne\b|ge\b|le\b| ))",
                   lambda k: k[0].strip() + r"\thinspace ", s)      # GitHub sets "ln c" as "lnc"
        s = re.sub(r"((?<![\\A-Za-z])[A-Za-z]|[0-9})\]]|\\(?:eta|varepsilon|nabla|partial|alpha|beta|kappa|lambda|sigma|Sigma|pi|ast))\s*(?=\\(?:ln|log|exp|sinh|cosh|tanh|coth|sin|cos)\b)",
                   r"\1\\thinspace ", s)
        return re.sub(r"(\\[a-z]+) (?=[^A-Za-z ])", r"\1", s)
    return re.sub(r"\$\$.*?\$\$|\$[^$\n]+\$", words, t, flags=re.S)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    for d in ("text", "figures", "source"):
        os.makedirs(os.path.join(OUT, d))
    files = [(int(os.path.basename(p)[:2]), open(p).read()) for p in sorted(glob.glob(os.path.join(HERE, "chapters", "*.md")))]
    names = {int(os.path.basename(p)[:2]): os.path.basename(p) for p in glob.glob(os.path.join(HERE, "chapters", "*.md"))}
    num = number([f for f in files if f[0]])
    whole, index = [], dict(title="Biophysics", version="0.1", date="2026-12", author="Joseph Murphy Brisendine", license="CC-BY-NC-4.0", chapters=[])
    for n, t in files:
        if n:
            t, info = plain(n, t, num)
            t = github(t)
            info["file"] = "text/" + names[n]
            index["chapters"].append(info)
        else:
            t = re.sub(r" \{#ch:\w+\}", "", t)
        if n in PARTS:
            whole.append(f"# {PARTS[n]}\n")
        whole.append(t)
        open(os.path.join(OUT, "text", names[n]), "w").write(t)
    front = open(os.path.join(HERE, "tex", "notation.md")).read()
    front = github(front)
    open(os.path.join(OUT, "text", "notation.md"), "w").write(front)
    contents = ("- [Foreword](text/00-foreword.md)\n" if 0 in names else "") + "".join((f"\n**{PARTS[c['number']]}**\n\n" if c["number"] in PARTS else "\n" if c["number"] == 13 else "")
                       + f"- [{c['number']}. {c['title']}](text/{names[c['number']]})\n" for c in index["chapters"])
    book = "# Biophysics\n\nJoseph Murphy Brisendine. Version 0.1, Christmas 2026.\n\n*This is the whole book in one file, to download or to give to an assistant. To read it on GitHub, open the [chapters](text) one by one: GitHub stops drawing the equations partway through a page as long as this one.*\n\n" + "\n\n".join(whole[:len(names) - len(index["chapters"])] + [front] + whole[len(names) - len(index["chapters"]):])
    open(os.path.join(OUT, "biophysics.md"), "w").write(book.replace("](../figures/", "](figures/"))
    json.dump(index, open(os.path.join(OUT, "index.json"), "w"), ensure_ascii=False, indent=1)
    used = sorted({f["file"][8:-4] for c in index["chapters"] for f in c["figures"]}) + ["cover"]
    jobs = [subprocess.Popen(["pdftoppm", "-r", "220" if u != "cover" else "150", "-png", "-singlefile", os.path.join(HERE, "figures", "pdf", u + ".pdf"),
                              os.path.join(OUT, "figures", u)]) for u in used]
    assert all(j.wait() == 0 for j in jobs)
    counts = {k: sum(len(c[k]) for c in index["chapters"]) for k in ("equations", "figures", "tables", "problems", "statements", "sources")}
    for name in ("README.md", "AGENTS.md"):
        t = open(os.path.join(HERE, "tex", "bundle-" + name)).read().replace("@CONTENTS@", contents.strip())
        for k, v in counts.items():
            t = t.replace(f"@{k}@", str(v))
        t = t.replace("@words@", f"{round(len(book.split()), -3):,}")
        open(os.path.join(OUT, name), "w").write(t)
    shutil.copy(os.path.join(OUT, "AGENTS.md"), os.path.join(OUT, "llms.txt"))
    for name in ("LICENSE", "CITATION.cff"):
        shutil.copy(os.path.join(HERE, "tex", name), OUT)
    shutil.copy(os.path.join(HERE, "build", "Biophysics.pdf"), OUT)
    for f in ("build.py", "bundle.py", "filter.lua", "README.md", "requirements.txt", ".gitignore"):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "source"))
    for d in ("chapters", "tex", "figures"):
        shutil.copytree(os.path.join(HERE, d), os.path.join(OUT, "source", d), ignore=shutil.ignore_patterns("__pycache__", "pdf"))
    print(counts, len(book.split()), "words")


main()
