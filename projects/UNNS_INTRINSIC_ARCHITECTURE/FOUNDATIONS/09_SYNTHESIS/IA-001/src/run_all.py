"""Run the IA-001 checks and record the result in outputs/.

usage:  python run_all.py [ID_PREFIX ...]      (e.g.  S-  or  N-03)
"""
import json
import platform
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT / "tests")]

import check_new      # noqa: E402
import check_source   # noqa: E402


def main(prefixes):
    checks = check_source.CHECKS + check_new.CHECKS
    if prefixes:
        checks = [c for c in checks if any(c[0].startswith(p) for p in prefixes)]
    results, failed = [], 0
    for cid, refs, f in checks:
        t = time.time()
        try:
            detail, status = f(), "PASS"
        except Exception as exc:                                  # record, do not hide
            detail, status = f"{type(exc).__name__}: {exc}", "FAIL"
            failed += 1
        row = dict(id=cid, refs=refs, status=status, detail=detail, seconds=round(time.time() - t, 1))
        results.append(row)
        print(f"{status} {cid} [{row['seconds']}s] {refs} :: {detail}", flush=True)
    summary = f"{len(results) - failed}/{len(results)} checks passed"
    print(summary)
    if not prefixes:
        out = ROOT / "outputs"
        out.mkdir(exist_ok=True)
        (out / "CHECKS.json").write_text(json.dumps(
            dict(python=platform.python_version(), summary=summary, results=results), indent=1),
            encoding="utf-8")
        (out / "CHECKS.txt").write_text("".join(
            f"{x['status']} {x['id']} {x['refs']} :: {x['detail']}\n" for x in results)
            + summary + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
