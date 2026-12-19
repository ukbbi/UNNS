#!/usr/bin/env python3
"""Integrity tools for the CURV-I release folder.

    python verify_folder.py --write    write MANIFEST.json and FROZEN_SOURCE_HASHES.csv
    python verify_folder.py            check them and the recorded verification outputs

The check establishes file integrity and that every recorded verification output reports
no failed check.  It is not a
check of proof validity.  Standard library only.
"""
import csv, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
RELEASES = ["CURV_I_v%03d" % k for k in range(1, 15)]
ROOT_FILES_EXCLUDED = {"MANIFEST.json"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def all_files():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs.sort()
        for name in sorted(files):
            rel = os.path.relpath(os.path.join(base, name), ROOT).replace(os.sep, "/")
            if rel in ROOT_FILES_EXCLUDED or "__pycache__" in rel or rel.endswith(".pyc"):
                continue
            out.append(rel)
    return sorted(out)


def release_files():
    rows = []
    for rel in all_files():
        top = rel.split("/")[0]
        rel_name = top
        if rel_name in RELEASES:
            rows.append((rel_name, rel))
    return rows


def write():
    with open(os.path.join(ROOT, "FROZEN_SOURCE_HASHES.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["release", "path", "bytes", "sha256"])
        for rel_name, rel in release_files():
            p = os.path.join(ROOT, rel)
            w.writerow([rel_name, rel, os.path.getsize(p), sha256(p)])
    files = all_files()
    manifest = {"folder": "UNNS_GENERATIVE_CONNECTION_AND_CURVATURE", "algorithm": "SHA-256",
                "files": {rel: sha256(os.path.join(ROOT, rel)) for rel in files}}
    with open(os.path.join(ROOT, "MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)
        f.write("\n")
    print("wrote MANIFEST.json (%d files) and FROZEN_SOURCE_HASHES.csv" % len(files))


def check():
    bad = []
    man = json.load(open(os.path.join(ROOT, "MANIFEST.json"), encoding="utf-8"))["files"]
    files = all_files()
    for rel in files:
        if rel not in man:
            bad.append("not in manifest: " + rel)
        elif sha256(os.path.join(ROOT, rel)) != man[rel]:
            bad.append("hash differs: " + rel)
    for rel in man:
        if rel not in files:
            bad.append("listed but missing: " + rel)
    with open(os.path.join(ROOT, "FROZEN_SOURCE_HASHES.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            p = os.path.join(ROOT, row["path"])
            if not os.path.isfile(p) or sha256(p) != row["sha256"]:
                bad.append("frozen hash differs: " + row["path"])
    for r in RELEASES:
        d = os.path.join(ROOT, r)
        if not os.path.isdir(d):
            bad.append("missing release: " + r)
            continue
        js = os.path.join(d, "curv_i_v%s_verification.json" % r[-3:])
        data = json.load(open(js, encoding="utf-8"))
        n = 0
        for key, val in data.items():
            if key.startswith("_"):
                continue
            n += 1
            ok = val.get("pass", val.get("ok")) if isinstance(val, dict) else None
            if ok is not True:
                bad.append("recorded check failed: %s %s" % (r, key))
        print("%s: %d recorded checks" % (r, n))
    print("files:", len(files))
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  " + b)
        sys.exit(1)
    print("OK: manifest, frozen hashes, and recorded checks are consistent")


if __name__ == "__main__":
    write() if "--write" in sys.argv else check()
