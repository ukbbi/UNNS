"""Builds the version 0.10 manuscript from the version 0.9 text plus the editorial layer.

The version 0.9 files are never rewritten by hand. Each is read from BASE and receives
  * marked insertions (%<+> ... %<->) taken from editorial/narrative/*.txt,
  * stable labels on parts and chapters,
  * short captions and a stated figure kind on the version 0.9 figures,
all of which are listed here, so that removing them restores version 0.9 exactly (src/verify_baseline.py).

Usage: python3 src/apply_edition.py BASE_MANUSCRIPT_DIR   (writes ./manuscript)
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["introduction.tex", "part1.tex", "part2.tex", "part2_reconstruction.tex", "part3.tex", "part3_radius.tex",
         "part4.tex", "part5.tex", "part6.tex", "part7.tex"]
ENVS = r"(theorem|lemma|proposition|corollary|definition|remark|example)"
OPEN, CLOSE = "%<+>\n\n", "\n\n%<->\n"

CHAPTER_LABELS = {  # chapter title line -> label (chapters 25-30 already carry one)
    1: "ch:presentations", 2: "ch:nesting-grammars", 3: "ch:access", 4: "ch:law", 5: "ch:rigidity", 6: "ch:neighbourhoods",
    7: "ch:regimes", 8: "ch:quadratic-access", 9: "ch:reconstruction", 10: "ch:other-regimes", 11: "ch:first-order",
    12: "ch:first-order-limits", 13: "ch:iteration", 14: "ch:languages", 15: "ch:other-recovery", 16: "ch:observation",
    17: "ch:information", 18: "ch:convergence", 19: "ch:complexity", 20: "ch:scaling", 21: "ch:extensions",
    22: "ch:nonscaling", 23: "ch:copy-rigidity", 24: "ch:composition"}
CHAPTER_FILES = {"part1.tex": 1, "part2.tex": 5, "part3.tex": 7, "part4.tex": 11, "part5.tex": 16, "part6.tex": 20}
PART_LABELS = {"part1.tex": "part:organization", "part2.tex": "part:identity", "part3.tex": "part:local-global",
               "part4.tex": "part:accessibility", "part5.tex": "part:information", "part6.tex": "part:self-similarity",
               "part7.tex": "part:synthesis"}


def read_directives():
    """{file: [(kind, argument, text)]} from the narrative files, in order."""
    out = {}
    for path in sorted((ROOT / "editorial" / "narrative").glob("*.txt")):
        target = None
        cur = None
        for line in path.read_text().split("\n"):
            if line.startswith("@@file "):
                target = line[7:].strip()
                cur = None
            elif line.startswith("@@ "):
                kind, _, arg = line[3:].partition(" ")
                cur = [kind, arg.strip(), []]
                out.setdefault(target, []).append(cur)
            elif cur is not None:
                cur[2].append(line)
    return {f: [(k, a, "\n".join(t).strip("\n")) for k, a, t in v] for f, v in out.items()}


def label_lines(lines, label):
    m = re.match(r"src:v(\d):(.+)$", label)
    hits = []
    for i, s in enumerate(lines):
        if "\\label{%s}" % label in s:
            hits.append(i)
        elif m and re.search(r"\\src\{%s\}\{[^}]*\}\{%s\}" % (m.group(1), re.escape(m.group(2))), s):
            hits.append(i)
    if len(hits) != 1:
        raise SystemExit(f"label {label}: {len(hits)} matches")
    return hits[0]


def env_start(lines, i):
    for j in range(i, -1, -1):
        m = re.search(r"\\begin\{%s\}" % ENVS, lines[j])
        if m:
            return j, m.group(1)
    raise SystemExit(f"no environment before line {i}")


def find_end(lines, i, env):
    for j in range(i, len(lines)):
        if "\\end{%s}" % env in lines[j]:
            return j
    raise SystemExit(f"no end of {env}")


def position(lines, kind, arg):
    """index of the line before which the block is inserted"""
    if kind in ("before", "after"):
        s, env = env_start(lines, label_lines(lines, arg))
        if kind == "before":
            return s
        e = find_end(lines, s, env)
        j = e + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].lstrip().startswith("\\begin{proof}"):
            e = find_end(lines, j, "proof")
        return e + 1
    if kind == "pre" or kind == "post":
        hits = [i for i, s in enumerate(lines) if arg in s]
        if len(hits) != 1:
            raise SystemExit(f"{kind} '{arg}': {len(hits)} matches")
        return hits[0] + (kind == "post")
    if kind == "postfig":
        i = label_lines(lines, arg)
        return find_end(lines, i, "figure") + 1
    chapters = [i for i, s in enumerate(lines) if s.startswith("\\chapter{")]
    if kind in ("open", "close"):
        i = next((c for c in chapters if "\\label{%s}" % arg in lines[c] or
                  (c + 1 < len(lines) and lines[c + 1].startswith("\\label{%s}" % arg))), None)
        if i is None:
            raise SystemExit(f"chapter {arg} not found")
        if kind == "open":
            j = i + 1
            while lines[j].startswith("\\label{") or lines[j].startswith("\\index{"):
                j += 1
            return j
        for j in range(i + 1, len(lines)):
            if re.match(r"\\(chapter\{|substratepart\{|section\*\{What Part)", lines[j]):
                return j
        return len(lines)
    if kind == "partopen":
        return next(i for i, s in enumerate(lines) if s.startswith("\\end{question}")) + 1
    if kind == "end":
        return len(lines)
    raise SystemExit(f"unknown directive {kind}")


def add_labels(name, text):
    done = []
    if name in PART_LABELS:
        text, n = re.subn(r"(\\substratepart\{[^\n]*\}\n)", lambda m: m.group(1) + "\\label{%s}%%<L>\n" % PART_LABELS[name], text)
        assert n == 1, name
    if name in CHAPTER_FILES:
        num = [CHAPTER_FILES[name]]

        def repl(m):
            lab = CHAPTER_LABELS[num[0]]
            num[0] += 1
            return m.group(0) + "\\label{%s}%%<L>\n" % lab
        text = re.sub(r"\\chapter\{[^\n]*\n", repl, text)
    return text


def main(base):
    base = pathlib.Path(base)
    directives = read_directives()
    unknown = set(directives) - set(FILES)
    if unknown:
        raise SystemExit(f"unknown files {unknown}")
    from captions import apply_captions
    for name in FILES:
        text = (base / name).read_text()
        assert "%<" not in text
        text = add_labels(name, text)
        text = apply_captions(name, text)
        lines = text.split("\n")
        plan = {}
        for kind, arg, block in directives.get(name, []):
            plan.setdefault(position(lines, kind, arg), []).append(block)
        out = []
        for i in range(len(lines) + 1):
            tail = i == len(lines)
            for block in plan.get(i, []):
                piece = OPEN + block + CLOSE
                out.append(("\n" if tail and out and not out[-1].endswith("\n") else "") + piece)
            if not tail:
                out.append(lines[i] + ("\n" if i < len(lines) - 1 else ""))
        (ROOT / "manuscript" / name).write_text("".join(out))
        print(f"{name}: {len(directives.get(name, []))} insertions")


if __name__ == "__main__":
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    main(sys.argv[1])
