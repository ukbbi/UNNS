"""Run the IAS-I v002 checks.  Usage: python run_all.py [ID_PREFIX]
A full run writes outputs/CHECKS.json and outputs/CHECKS.txt."""
import json, os, platform, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "src"), os.path.join(HERE, "tests")]
sys.setrecursionlimit(20000)
from checks import CHECKS  # noqa: E402


def main():
    pref = sys.argv[1] if len(sys.argv) > 1 else ""
    rows, fails = [], 0
    for cid, refs, fn in CHECKS:
        if not cid.startswith(pref):
            continue
        t = time.time()
        try:
            status, detail = "PASS", fn()
        except Exception as e:  # report every failure
            status, detail = "FAIL", f"{type(e).__name__}: {e}"
            fails += 1
        rows.append(dict(id=cid, refs=refs, status=status, detail=detail, seconds=round(time.time() - t, 1)))
        print(f"{status} {cid} [{refs}] {rows[-1]['seconds']}s - {detail}", flush=True)
    summary = f"{len(rows) - fails}/{len(rows)} PASS (Python {platform.python_version()}, {platform.system()})"
    print(summary)
    if not pref:
        os.makedirs(os.path.join(HERE, "outputs"), exist_ok=True)
        with open(os.path.join(HERE, "outputs", "CHECKS.json"), "w", encoding="utf-8") as f:
            json.dump(dict(summary=summary, checks=rows), f, indent=2)
        with open(os.path.join(HERE, "outputs", "CHECKS.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(f"{r['status']} {r['id']} [{r['refs']}] - {r['detail']}" for r in rows) + "\n" + summary + "\n")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
