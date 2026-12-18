#!/usr/bin/env python3
"""Check the public manuscript sources (and, optionally, a compiled PDF) for internal research vocabulary.

Permanent editorial requirement: use descriptive mathematical names and conventional manuscript
numbering, not internal theorem, lemma, problem or correction identifiers.
Ordinary words, technical terms, version designations, file paths, repository URLs, commit identifiers
and hashes are allowed, including in the bibliography and reproducibility material.
The separate structural check prevents accidental inclusion of generated research tables.

LaTeX comments (text after an unescaped percent sign) are not part of the compiled book and are not scanned.

Usage:
  python3 scripts/check_manuscript.py                 check the sources
  python3 scripts/check_manuscript.py --pdf FILE      also check the text of a compiled PDF (needs pdftotext)
  python3 scripts/check_manuscript.py --selftest      run positive controls and deliberate violations in a temporary folder
Exit status 0 iff nothing is found (and, with --selftest, the deliberate violations are detected).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)

PUBLIC_FILES = ["MONOGRAPH.tex", "macros.tex", "bibliography.tex"]
PUBLIC_DIRS = ["parts", "chapters", "appendices", "figures"]

# (name, regular expression, flags).  Patterns are assembled so that this file is not itself a hit.
PATTERNS = [
    ("internal theorem or problem identifier", r"(?<![A-Za-z0-9_\\])(?:T|O)\d{1,3}[a-z]?(?![A-Za-z0-9_])", 0),
    ("prefixed internal result identifier", r"\b(?:AXA|IAS|ICA|BIA|ANS|GEO|GIG|FIELD|SPN|USP|SPT)-(?:T|O|L|C|P|R)\d+(?:[a-z])?(?![A-Za-z0-9_])", 0),
    ("internal correction code", r"\bC-v\d{3}-\d{2}\b", 0),
    ("internal-macro for register identifiers", r"\\axa(O)?\b", 0),
    # Structural safeguard, not a vocabulary restriction.
    ("input of generated research tables", r"\\(?:input|include)\s*\{\s*generated/", 0),
]
COMPILED = [(n, re.compile(p, f)) for n, p, f in PATTERNS]


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        i = 0
        cut = len(line)
        while i < len(line):
            if line[i] == "\\":
                i += 2
                continue
            if line[i] == "%":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def scan_text(text, label):
    hits = []
    for n, line in enumerate(text.split("\n"), 1):
        for name, rx in COMPILED:
            for m in rx.finditer(line):
                # The standard LaTeX font encoding is not a result identifier.
                if m.group(0) == "T1" and re.search(r"\\usepackage\[[^\]]*\bT1\b[^\]]*\]\{fontenc\}", line):
                    continue
                hits.append("%s:%d: %s: %r" % (label, n, name, m.group(0)))
    return hits


def source_files(root):
    files = [os.path.join(root, f) for f in PUBLIC_FILES if os.path.exists(os.path.join(root, f))]
    for d in PUBLIC_DIRS:
        dd = os.path.join(root, d)
        if os.path.isdir(dd):
            for fn in sorted(os.listdir(dd)):
                if fn.endswith(".tex"):
                    files.append(os.path.join(dd, fn))
    return files


def check_sources(root):
    hits = []
    for p in source_files(root):
        text = strip_comments(open(p, encoding="utf-8").read())
        hits += scan_text(text, os.path.relpath(p, root))
    return hits


def check_pdf(pdf):
    exe = shutil.which("pdftotext")
    if not exe:
        return None
    txt = subprocess.run([exe, "-layout", pdf, "-"], capture_output=True, text=True).stdout
    return scan_text(txt, os.path.basename(pdf))


def selftest():
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        for d in PUBLIC_DIRS:
            os.makedirs(os.path.join(tmp, d))
        open(os.path.join(tmp, "MONOGRAPH.tex"), "w").write("\\usepackage[T1]{fontenc}\n\\input{macros}\n% a comment with T38 is not scanned\n")
        open(os.path.join(tmp, "macros.tex"), "w").write("\\newcommand{\\Z}{\\mathbb Z}\n")
        open(os.path.join(tmp, "chapters", "ch01.tex"), "w").write("\\chapter{Nesting}\nA clean sentence with $T_1$ and $T_{\\ell}$.\n")
        clean = check_sources(tmp)
        print("selftest clean tree: %d hits (expected 0)" % len(clean))
        ok &= not clean
        open(os.path.join(tmp, "chapters", "ch01.tex"), "w").write(
            "\\chapter{Nesting}\nIt is proved below that the proved inequality holds. We have proved it. Proved facts are used.\n"
            "The open problem and the conditional result are stated beside the theorem; the inherited theorem is cited.\n"
            "The repository, commit, release, register, manifest, verifier, workspace, crosswalk and hash are cited.\n"
            "The proof appears in release v003, PROOFS.md, at commit 3a56310c76259ad6238a6b7dc52d05c22c772d57.\n"
            "SHA-256: 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.\n"
            "A data file results.csv and a script verify.py are supplied; see Theorem 4.3 and Lemma 4.2.\n"
            "Status PROVED, FINITE_CHECK and NOT_RERUN are not vocabulary violations.\n")
        pos = check_sources(tmp)
        print("selftest positive control (ordinary language and provenance): %d hits (expected 0)" % len(pos))
        ok &= not pos
        open(os.path.join(tmp, "chapters", "ch01.tex"), "w").write("\\chapter{Nesting}\nA clean sentence with $T_1$ and $T_{\\ell}$.\n")
        open(os.path.join(tmp, "chapters", "ch01.tex"), "a").write("By T67(3) and T86 we get the result.\n")
        v1 = check_sources(tmp)
        print("selftest violation 1 (theorem shorthand): %d hits (expected >= 2)" % len(v1))
        ok &= len(v1) >= 2
        open(os.path.join(tmp, "chapters", "ch01.tex"), "w").write("\\chapter{Nesting}\n\\input{generated/ch01_registry}\nSee C-v006-02 and CORRECTION_REGISTER.md.\n")
        v2 = check_sources(tmp)
        print("selftest violation 2 (generated table input and correction code): %d hits (expected >= 2)" % len(v2))
        ok &= len(v2) >= 2
        open(os.path.join(tmp, "chapters", "ch01.tex"), "w").write("\\chapter{Nesting}\nSee AXA-O49.\nSee IAS-T47.\nSee T98.\n")
        v3 = check_sources(tmp)
        print("selftest violation 3 (internal result and problem identifiers): %d hits (expected >= 3)" % len(v3))
        ok &= len(v3) >= 3
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=WS)
    ap.add_argument("--pdf")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        ok = selftest()
        print("selftest " + ("PASS" if ok else "FAIL"))
        return 0 if ok else 1
    hits = check_sources(a.root)
    for h in hits:
        print("HIT  " + h)
    print("public sources: %d files, %d hits" % (len(source_files(a.root)), len(hits)))
    bad = bool(hits)
    if a.pdf:
        ph = check_pdf(a.pdf)
        if ph is None:
            print("PDF check skipped (pdftotext not available)")
        else:
            for h in ph:
                print("HIT  " + h)
            print("compiled text: %d hits" % len(ph))
            bad = bad or bool(ph)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
