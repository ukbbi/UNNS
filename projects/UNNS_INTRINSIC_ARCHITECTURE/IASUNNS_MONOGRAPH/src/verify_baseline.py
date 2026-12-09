"""Checks that removing the version 0.10 editorial layer restores the version 0.9 text byte for byte,
and that the layer adds no numbered mathematical object.
Usage: python3 src/verify_baseline.py BASE_MANUSCRIPT_DIR"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from apply_edition import FILES

base = pathlib.Path(sys.argv[1])
bad = 0
blocks = words = 0
NUMBERED = r"\\begin\{(theorem|lemma|proposition|corollary|definition|remark|example|equation|align|gather|table)\*?\}|\\chapter\{|\\section\{|\\src\{"
for name in FILES:
    text = (ROOT / "manuscript" / name).read_text()
    added = re.findall(r"%<\+>\n\n(.*?)\n\n%<->\n", text, re.S)
    blocks += len(added)
    for a in added:
        words += len(a.split())
        hit = re.search(NUMBERED, a)
        if hit:
            print(name, "numbered object in added text:", hit.group(0), a[:80])
            bad += 1
    s = re.sub(r"%<\+>\n\n.*?\n\n%<->\n", "", text, flags=re.S)
    s = re.sub(r"\\label\{[^}]*\}%<L>\n", "", s)
    s = re.sub(r"\n\\label\{[^}]*\}%<L>", "", s)
    s = re.sub(r"\\caption\[[^\]]*\]", r"\\caption", s)
    s = re.sub(r" \\kind(exact|computed|schematic)(?![a-z])", "", s)
    orig = (base / name).read_text()
    if s.rstrip("\n") != orig.rstrip("\n"):
        bad += 1
        k = next((i for i, (a, b) in enumerate(zip(s, orig)) if a != b), min(len(s), len(orig)))
        print(name, "DIFFERS at", k, repr(s[k - 40:k + 60]), repr(orig[k - 40:k + 60]))
    else:
        print(name, "restores version 0.9 exactly;", len(added), "added blocks")
print(f"added blocks: {blocks}; added words (TeX tokens): {words}")
sys.exit(1 if bad else 0)
