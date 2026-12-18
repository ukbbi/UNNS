#!/usr/bin/env python3
"""Generate all figures (vector PDFs) and the manifest.   Usage: python3 figures/src/make_figures.py [index ...]"""
import csv, glob, hashlib, importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figstyle
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "f_*.py"))):
    importlib.import_module(os.path.basename(f)[:-3])
want = {int(a) for a in sys.argv[1:]}
rows = []
failed = []
for e in sorted(figstyle.REGISTRY, key=lambda e: e["index"]):
    if want and e["index"] not in want: continue
    try:
        name = figstyle.run(e)
        print("fig%03d" % e["index"], name)
        rows.append(e)
    except Exception as ex:
        import matplotlib.pyplot as plt; plt.close("all")
        print("FAILED fig%03d %s: %s" % (e["index"], e["slug"], str(ex).strip().splitlines()[-3:] if str(ex).strip() else ex)); failed.append(e["index"])
if not want:
    ws = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    spec = []
    for e in sorted(figstyle.REGISTRY, key=lambda e: e["index"]):
        d = {k: v for k, v in e.items() if k != "func"}
        lay = figstyle.LAYOUT.get("fig%03d_%s" % (e["index"], e["slug"]), {})
        d["min_label_pt"] = lay.get("min_pt"); d["layout_flags"] = len(lay.get("issues", []))
        spec.append(d)
    json.dump(spec, open(os.path.join(ws, "figures", "figspec.json"), "w", encoding="utf-8"), indent=1)

if not want:
    json.dump(figstyle.LAYOUT, open(os.path.join(ws, 'figures', 'layout_report.json'), 'w'), indent=1)
else:
    for k, v in sorted(figstyle.LAYOUT.items()): print(k, v['min_pt'], len(v['issues']), v['issues'][:3])
if failed:
    print('FAILED:', failed); sys.exit(1)
