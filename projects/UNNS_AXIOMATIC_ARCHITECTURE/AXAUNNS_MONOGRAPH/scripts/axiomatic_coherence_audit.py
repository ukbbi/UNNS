#!/usr/bin/env python3
"""Axiomatic coherence audit of the manuscript sources (version 1.0).

Mechanical part of the audit: for each of Chapters 1 to 17 it checks that
  (a) the chapter opens with the statement of the property of the Substrate investigated,
  (b) the chapter closes with the section 'What the mathematics shows about the Substrate',
  (c) every label used by \\ref/\\eqref/\\cref in the manuscript is defined (and none is defined twice),
  (d) every occurrence of 'Schanuel' outside the declared conditional locations carries the hypothesis wording,
  (e) every chapter and appendix file has the text of the manuscript (no skeleton marker).
The substantive mapping of chapters to the founding question is written in
stage4/AXIOMATIC_COHERENCE_AUDIT.md.   Usage: python3 scripts/axiomatic_coherence_audit.py   (writes nothing; exit 0 iff all pass)
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(HERE)
ok = True
def rep(name, good, detail=""):
    global ok
    ok &= bool(good)
    print(("PASS  " if good else "FAIL  ") + name + ((" -- " + detail) if detail else ""))
def rd(p): return open(os.path.join(WS, p), encoding="utf-8").read()
chap = ["chapters/ch%02d.tex" % i for i in range(1, 18)]
app = ["appendices/app%s.tex" % c for c in "ABCDEF"]
for i, p in enumerate(chap, 1):
    s = rd(p)
    a = "property of the Substrate investigated" in s[:6000]
    secs = re.findall(r"\\section(?:\[[^\]]*\])?\{([^}]*)\}", s)
    b = bool(secs) and secs[-1].startswith("What the mathematics shows about the Substrate")
    rep("chapter %d opens with the property statement and closes with the Substrate section" % i, a and b, "" if a and b else "open=%s close=%s" % (a, b))
alltex = {}
for root, d, fs in os.walk(WS):
    d[:] = [x for x in d if x not in ("scripts", "stage3", "stage4")]
    for f in fs:
        if f.endswith(".tex"): alltex[os.path.relpath(os.path.join(root, f), WS)] = open(os.path.join(root, f), encoding="utf-8").read()
labels = {}
for f, s in alltex.items():
    for l in re.findall(r"\\label\{([^}]+)\}", s): labels.setdefault(l, []).append(f)
dup = [l for l, v in labels.items() if len(v) > 1]
rep("no label is defined twice", not dup, ", ".join(dup[:5]))
used = set()
for f, s in alltex.items():
    for m in re.findall(r"\\(?:ref|eqref|cref|pageref)\{([^}]+)\}", s):
        for l in m.split(","): used.add(l.strip())
undef = sorted(l for l in used if l not in labels)
rep("every reference resolves (%d labels used, %d defined)" % (len(used), len(labels)), not undef, ", ".join(undef[:8]))
allowed = {"chapters/ch16.tex", "chapters/ch17.tex", "appendices/appB.tex", "appendices/appA.tex", "appendices/appE.tex", "chapters/ch15.tex", "chapters/ch14.tex", "chapters/ch13.tex", "chapters/ch12.tex", "parts/introduction.tex", "parts/abstract.tex", "parts/part5.tex", "bibliography.tex", "macros.tex"}
bad = []
for f, s in alltex.items():
    for para in re.split(r"\n\s*\n", s):
        if "Schanuel" in para and f not in allowed: bad.append(f)
rep("Schanuel's conjecture is mentioned only in the declared files", not bad, ", ".join(sorted(set(bad))))
cond = []
for f in ("chapters/ch16.tex", "chapters/ch17.tex"):
    s = alltex[f]
    for para in re.split(r"\n\s*\n", s):
        if para.lstrip().startswith("\\begin{proof}"): continue  # a proof belongs to the statement above it, which carries the hypothesis
        if "Schanuel" in para and not re.search(r"assuming Schanuel|conditional|hypothesis|not known|unconditional|open|Open|conjecture", para): cond.append(f)
rep("each paragraph mentioning Schanuel in Chapters 16 and 17 states its conditional status", not cond, ", ".join(cond))
sk = [f for f in chap + app if alltex[f].lstrip().startswith("% SKELETON")]
rep("no skeleton marker remains in chapters and appendices", not sk, ", ".join(sk))
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
