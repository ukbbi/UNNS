"""Checks that version 0.13 is version 0.12 with exactly the changes of revise_013.py,
and compares the formal environments and numbering of the two versions.

    python3 src/verify_013.py <manuscript folder of version 0.12> [aux of 0.12] [aux of 0.13]
"""
import difflib, re, shutil, sys, tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import revise_013

old, new = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "manuscript"
ENV = re.compile(r"\\begin\{(theorem|lemma|proposition|corollary|definition|proof|remark|example)\}.*?\\end\{\1\}", re.S)

with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "m"
    shutil.copytree(old, work)
    revise_013.run(work)
    names = sorted(p.relative_to(work) for p in work.rglob("*") if p.suffix in (".tex", ".bib") and p.name != "references.bib")
    diff = [str(n) for n in names if (work / n).read_bytes() != (new / n).read_bytes()]
    assert not diff, diff
    print("0.12 + recorded changes = 0.13 for", len(names), "files")

total, changed = 0, []
for n in names:
    a = [m.group(0) for m in ENV.finditer((old / n).read_text())]
    b = [m.group(0) for m in ENV.finditer((new / n).read_text())]
    assert len(a) == len(b), n
    total += len(a)
    for x, y in zip(a, b):
        if x != y:
            s = difflib.SequenceMatcher(None, x, y, autojunk=False)
            changed.append((str(n), x.split("\n")[0][:60],
                            [(x[i1:i2], y[j1:j2]) for t, i1, i2, j1, j2 in s.get_opcodes() if t != "equal"]))
print("formal environments:", total, "; changed:", len(changed))
for c in changed:
    print("  ", c[0], c[1])

if len(sys.argv) > 3:
    def labels(p):
        return {m[0]: m[1] for m in re.findall(r"\\newlabel\{([^}@]+)\}\{\{([^}]*)\}", Path(p).read_text())}
    a, b = labels(sys.argv[2]), labels(sys.argv[3])
    print("labels:", len(a), "->", len(b), "; removed:", sorted(set(a) - set(b)),
          "; renumbered:", sorted(k for k in set(a) & set(b) if a[k] != b[k]))
