#!/usr/bin/env python3
"""Insert the figure environments into the manuscript at their anchors (idempotent).

Each figure is bracketed by %%FIG-BEGIN <slug> / %%FIG-END <slug> markers and consists of a
referencing sentence, a figure environment with caption and the label fig:<slug>.
Anchors in figures/figspec.json are manuscript labels or 'heading:<text>' of a starred section.
Usage: python3 scripts/insert_figures.py   (run from the workspace root; regenerate figspec.json first)."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
spec = json.load(open("figures/figspec.json", encoding="utf-8"))
FILES = sorted(glob.glob("chapters/*.tex") + glob.glob("parts/*.tex") + glob.glob("appendices/*.tex"))
text = {f: open(f, encoding="utf-8").read() for f in FILES}
BLOCK = re.compile(r"\n*%%FIG-BEGIN (\S+)\n.*?%%FIG-END \1\n", re.S)
for f in FILES: text[f] = BLOCK.sub("\n", text[f])
TOKEN = re.compile(r"\\(begin|end)\{([^}]*)\}")
THEOREMLIKE = {"theorem", "proposition", "lemma", "corollary", "definition", "example", "remark", "conjecture", "observation", "inherited", "notation"}

def block_for(e):
    return ("%%%%FIG-BEGIN %(slug)s\n%(ref)s\n\\begin{figure}[htbp]\n\\centering\n\\includegraphics[width=\\linewidth,height=0.8\\textheight,keepaspectratio]{fig%(idx)03d_%(slug)s}\n"
            "\\caption[%(title)s]{%(caption)s}\n\\label{fig:%(slug)s}\n\\end{figure}\n%%%%FIG-END %(slug)s\n") % dict(e, idx=e["index"])

def skip_markers(s, pos):
    while True:
        m = re.compile(r"\s*%%FIG-BEGIN (\S+)\n.*?%%FIG-END \1\n", re.S).match(s, pos)
        if not m: return pos
        pos = m.end()

def after_paragraph(s, pos):
    """end of the first balanced plain-text paragraph starting at or after pos"""
    while True:
        m = re.compile(r"\s*").match(s, pos); pos = m.end()
        end = s.find("\n\n", pos)
        end = len(s) if end < 0 else end
        blk = s[pos:end]
        depth = 0
        while True:
            depth = sum(1 for t in TOKEN.finditer(blk) if t.group(1) == "begin") - sum(1 for t in TOKEN.finditer(blk) if t.group(1) == "end")
            if depth <= 0 or end >= len(s): break
            nxt = s.find("\n\n", end + 2); nxt = len(s) if nxt < 0 else nxt
            blk = s[pos:nxt]; end = nxt
        plain = not blk.lstrip().startswith(("\\begin", "%", "\\item", "\\section", "\\subsection", "\\label", "\\chapter", "\\addcontents", "\\markboth"))
        if plain and blk.strip(): return end
        pos = end

def locate(e):
    a = e["anchor"]
    if a.startswith("heading:"):
        h = a[8:]
        for f in FILES:
            m = re.search(r"\\section\*?\{" + re.escape(h) + r"\}", text[f])
            if m: return f, after_paragraph(text[f], m.end())
        raise SystemExit("heading not found: " + a)
    for f in FILES:
        m = re.search(r"\\label\{" + re.escape(a) + r"\}", text[f])
        if not m: continue
        s = text[f]
        if a.startswith("sec:") or a.startswith("ch:"):
            return f, after_paragraph(s, m.end())
        stack = []
        for t in TOKEN.finditer(s[:m.start()]):
            if t.group(1) == "begin": stack.append((t.group(2), t.start()))
            else:
                while stack and stack[-1][0] != t.group(2): stack.pop()
                if stack: stack.pop()
        envs = [x for x in stack if x[0] in THEOREMLIKE]
        if envs:
            name = envs[-1][0]
            d = 0; pos = envs[-1][1]
            for t in TOKEN.finditer(s, pos):
                if t.group(2) != name: continue
                d += 1 if t.group(1) == "begin" else -1
                if d == 0: pos = t.end(); break
            pr = re.compile(r"\s*\\begin\{proof\}").match(s, pos)
            if pr:
                d = 0
                for t in TOKEN.finditer(s, pr.start()):
                    if t.group(2) != "proof": continue
                    d += 1 if t.group(1) == "begin" else -1
                    if d == 0: pos = t.end(); break
            return f, skip_markers(s, pos)
        # equation or other: end of the paragraph containing the label
        end = s.find("\n\n", m.end()); end = len(s) if end < 0 else end
        return f, end
    raise SystemExit("label not found: " + a)

placed = {}
for e in spec:
    f, pos = locate(e)
    s = text[f]; pos = skip_markers(s, pos)
    text[f] = s[:pos] + "\n\n" + block_for(e) + "\n" + s[pos:].lstrip("\n")
    placed[e["slug"]] = f
# figure numbering of the Introduction
intro = "parts/introduction.tex"
t = text[intro]
t = re.sub(r"%%FIGNUM-(BEGIN|END)\n.*?\n", "", t)
t = t.replace("\\markboth{Introduction}{Introduction}\n", "\\markboth{Introduction}{Introduction}\n%%FIGNUM-BEGIN\n\\setcounter{figure}{0}\\renewcommand{\\thefigure}{I.\\arabic{figure}}\n", 1)
t = t.rstrip("\n") + "\n%%FIGNUM-END\n\\renewcommand{\\thefigure}{\\thechapter.\\arabic{figure}}\n"
text[intro] = t
for f in FILES:
    open(f, "w", encoding="utf-8", newline="\n").write(re.sub(r"\n{3,}", "\n\n", text[f]))
json.dump(placed, open("figures/placement.json", "w"), indent=1)
print("inserted", len(placed), "figures into", len(set(placed.values())), "files")
