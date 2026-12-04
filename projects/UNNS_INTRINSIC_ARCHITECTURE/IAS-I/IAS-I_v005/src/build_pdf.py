"""Optional: rebuild IAS-I_v005.pdf from the Markdown sources (needs pandoc and XeLaTeX)."""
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
    doc = ('---\ntitle: "IAS-I v005 — Structural Identity and Information Geometry"\n'
           'subtitle: "Observation, reconstruction and representation independence"\n'
           'author: "UNNS Research Collective"\ndate: "29 November 2026"\n---\n\n')
    doc += body(widths(read("IAS-I_REPORT.md"), [
        "|----------|--------------|--------------|----------|----------|",              # levels
        "|------------------|-------------|------------|----------------|----------|----------------|",  # profiles
        "|------------------------------|------------|------------------------|"]))      # observation
    doc += "\n\n\\newpage\n\n# Statement index\n" + body(widths(read("THEOREMS.md"), [
        "|------|--------------------------|----------|-------------|----------|---------|"]))
    proofs = re.sub(r"^(#+) ", r"#\1 ", body(read("PROOFS.md")), flags=re.M)
    doc += "\n\n\\newpage\n\n# Statements and proofs\n" + proofs
    doc += "\n\n# Connection record\n" + body(widths(read("CONNECTIONS.md"), [
        "|--------------|----------------------------------|",                         # labels
        "|--------------|------------|----------------------------------------|",       # links
        "|------|--------------------|----------------|--------------|--------------|"]))  # characteristics
    doc += "\n\n\\newpage\n\n# Open problems\n" + body(widths(read("OPEN_PROBLEMS.md"), [
        "|------|--------------------|--------------|-----------------|",
        "|--------------------------|--------------------------|"]))
    with tempfile.TemporaryDirectory() as tmp:
        md, head = os.path.join(tmp, "all.md"), os.path.join(tmp, "head.tex")
        with open(md, "w", encoding="utf-8") as f:
            f.write(doc)
        with open(head, "w", encoding="utf-8") as f:
            f.write("\\usepackage{etoolbox}\n\\setlength{\\emergencystretch}{3em}\n"
                    "\\AtBeginEnvironment{longtable}{\\footnotesize\\renewcommand{\\arraystretch}{1.15}}\n")
        subprocess.run(["pandoc", md, "-o", os.path.join(ROOT, "IAS-I_v005.pdf"), "--pdf-engine=xelatex", "-H", head,
                        "-V", "geometry:margin=2.5cm", "-V", "fontsize=11pt", "-V", "mainfont=DejaVu Serif",
                        "-V", "monofont=DejaVu Sans Mono", "-V", "mainfontoptions=Scale=0.9"], check=True)


if __name__ == "__main__":
    main()
