#!/usr/bin/env python3
"""Write MANIFEST.json (SHA-256 of every workspace file except itself, caches and build output)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
SKIP_DIRS = {".git", "__pycache__", "build"}
SKIP_FILES = {"MANIFEST.json"}
SKIP_EXT = (".aux", ".log", ".out", ".toc", ".lof", ".fls", ".fdb_latexmk", ".synctex.gz", ".zip")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    out = {}
    for root, dirs, files in os.walk(WS):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if fn in SKIP_FILES or fn.endswith(SKIP_EXT):
                continue
            p = os.path.join(root, fn)
            out[os.path.relpath(p, WS).replace(os.sep, "/")] = sha(p)
    man = {"release": "AXAUNNS_MONOGRAPH version 1.0 (final release: Chapters 1 to 17, Appendices A to F, 132 illustrations)", "date": "2026-12-18",
           "authorship": "UNNS Research Collective", "sha256": out}
    with open(os.path.join(WS, "MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(man, f, indent=1, sort_keys=True)
        f.write("\n")
    print("MANIFEST.json written: %d files" % len(out))


if __name__ == "__main__":
    main()
