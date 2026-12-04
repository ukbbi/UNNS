"""Optional: rebuild IAS-I_v004.pdf from the Markdown sources (needs pandoc and XeLaTeX)."""
import os, re, subprocess, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


def body(text):
    """Drop the title line and the repeated author line."""
    text = text.split("\n", 1)[1]
    return text.replace("UNNS Research Collective. 29 November 2026.", "").replace("UNNS Research Collective.", "", 1)


def widths(text, rules):
    """Set the relative column widths of the pipe tables, one rule per table in order of appearance."""
    found = re.findall(r"^\|(?:---\|)+$", text, flags=re.M)
    assert len(found) == len(rules), (len(found), len(rules))
    queue = iter(rules)

    def pick(m):
        rule = next(queue)
        assert rule.count("|") == m.group(0).count("|"), (rule, m.group(0))
        return rule

    return re.sub(r"^\|(?:---\|)+$", pick, text, flags=re.M)


def main():
    doc = ('---\ntitle: "IAS-I v004 — Global Structural Accessibility"\n'
           'author: "UNNS Research Collective"\ndate: "29 November 2026"\n---\n\n')
    doc += body(widths(read("IAS-I_REPORT.md"), [
        "|----------------|----------------|----------|----------|",          # languages
        "|----------------------------|----------|----------|",              # local and global
        "|------------------|------------------|----------|",                 # track A
        "|----------------|------------------------------|"]))               # limitations
    doc += "\n\n\\newpage\n\n# Statement index\n" + body(widths(read("THEOREMS.md"), [
        "|------|--------------------------|----------|-------------|----------|---------|"]))
    proofs = re.sub(r"^(#+) ", r"#\1 ", body(widths(read("PROOFS.md"), [
        "|----------|---|---|---|---|---|---|---|",                         # radius bounds
        "|--------|--------------|----------|------------------|"])), flags=re.M)  # symbols
    head = "## 4. Arithmetic through paired iteration"
    head = "#" + head
    assert head in proofs
    proofs = proofs.replace(head, "\\newpage\n\n" + head)   # keeps the symbol table on one page
    doc += "\n\n\\newpage\n\n# Statements and proofs\n" + proofs
    doc += "\n\n# Open problems\n" + body(widths(read("OPEN_PROBLEMS.md"), [
        "|------|--------------------|--------------|-----------------|",
        "|--------------------------|--------------------------|"]))
    status = "## Status of earlier problems"
    assert status in doc
    doc = doc.replace(status, "\\newpage\n\n" + status)   # no heading at the foot of a page
    with tempfile.TemporaryDirectory() as tmp:
        md, head = os.path.join(tmp, "all.md"), os.path.join(tmp, "head.tex")
        with open(md, "w", encoding="utf-8") as f:
            f.write(doc)
        with open(head, "w", encoding="utf-8") as f:
            f.write("\\usepackage{etoolbox}\n\\setlength{\\emergencystretch}{3em}\n"
                    "\\AtBeginEnvironment{longtable}{\\footnotesize}\n")
        subprocess.run(["pandoc", md, "-o", os.path.join(ROOT, "IAS-I_v004.pdf"), "--pdf-engine=xelatex", "-H", head,
                        "-V", "geometry:margin=2.5cm", "-V", "fontsize=11pt", "-V", "mainfont=DejaVu Serif",
                        "-V", "monofont=DejaVu Sans Mono", "-V", "mainfontoptions=Scale=0.9"], check=True)


if __name__ == "__main__":
    main()
