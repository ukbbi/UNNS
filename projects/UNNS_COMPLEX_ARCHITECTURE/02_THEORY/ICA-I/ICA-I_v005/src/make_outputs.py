"""Tables and figure for ICA-I v005 (engine side)."""
import csv, math, os, sys
from collections import deque, Counter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "outputs"); FIG = os.path.join(HERE, "..", "figures")
sys.path.insert(0, HERE)
import quotient as Q
from gaussian import ball, norm
from component import LAW

def s(z): return "%d%+di" % z if z[1] else "%d" % z[0]
os.makedirs(OUT, exist_ok=True); os.makedirs(FIG, exist_ok=True)

# edge signatures
rows = {}
for N in ball(400):
    N = (N[0] - 0, N[1])
    if N in ((0, 0), (-1, 0)): continue
    k, l, d, c = Q.label_data(N)
    kind = "triangular" if d == (1, 0) and c == (1, 0) else "erasure" if c == (1, 0) else "creation" if d == (1, 0) else "mixed"
    side = "N odd: v_pi rises by 2l" if k == 0 else "N even: v_pi falls by k"
    key = (kind, side)
    r = rows.setdefault(key, [0, N, d, c, 2*l - k]); r[0] += 1
    if norm(N) < norm(r[1]): r[1:] = [N, d, c, 2*l - k]
with open(os.path.join(OUT, "edge_signature_table.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["kind", "dyadic_side", "labels_with_norm<=400", "smallest_N", "d", "c", "valuation_shift"])
    for (kind, side), (n, N, d, c, sh) in sorted(rows.items()):
        w.writerow([kind, side, n, s(N), s(d), s(c), sh])

# quotient edges
A = Q.odd_cores(60)
edges = []
for a in A:
    for b in A:
        L = Q.labels(a, b)
        if L and a != b: edges.append((a, b, Q.threshold(a, b), L))
with open(os.path.join(OUT, "quotient_edges.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["a", "b", "threshold_h", "labels"])
    for a, b, h, L in edges: w.writerow([s(a), s(b), h, " ".join(s(N) for N in L)])
with open(os.path.join(OUT, "threshold_histogram.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["h", "quotient_edges (cores of norm <= 60)"])
    for h, n in sorted(Counter(e[2] for e in edges).items()): w.writerow([h, n])

# terminal-state distances in the component
S_ = {(k, n): set() for n in range(31) for k in range(4)}
for n in range(31):
    for k in range(4):
        for _, dk, dn, nmin in LAW:
            if n >= nmin and n + dn <= 30: S_[(k, n)].add(((k + dk) % 4, n + dn))
term = [(k, n) for n in (0, 1) for k in range(4)]
with open(os.path.join(OUT, "terminal_distances.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["from"] + ["(%d,%d)" % t for t in term])
    for u in term:
        dist = {u: 0}; q = deque([u])
        while q:
            p = q.popleft()
            for v in S_[p]:
                if v not in dist: dist[v] = dist[p] + 1; q.append(v)
        w.writerow(["(%d,%d)" % u] + [dist[t] for t in term])

# accessibility map
rowsA = [("Gaussian associates", "Yes", "Yes", "Yes", "v003 T35"), ("Fixed dyadic valuation", "Yes", "Yes", "Yes", "v003 T34"),
 ("Uniform valuation comparison", "No", "Yes", "Yes", "v003 T41, T44"), ("Same dyadic component (same odd core)", "No", "Yes", "Yes", "v003 E01, v004 T55"),
 ("Odd-core quotient interpretation", "-", "Yes", "Yes", "v005 T58 (interpretation of a definable equivalence)"),
 ("Quotient adjacency [a]->[b]", "-", "Decidable by 8 candidates", "-", "v005 T59 (arithmetic certificate)"),
 ("Oriented quarter-turn with 1,i", "No", "Open (OP19)", "Yes", "v004 T48, T53"), ("Global relative orientation", "No", "Open (OP23)", "Yes", "v004 T53"),
 ("Component-relative orientation", "No", "Yes", "Yes", "v005 T62"),
 ("Triangular edge-ratio synchronisation", "No", "Open", "Yes", "v005 T65(a)"),
 ("General edge-ratio synchronisation", "No", "Open", "Open", "v005 T61, T65"),
 ("General Gaussian multiplication / divisibility", "No", "Open", "Equivalent to synchronisation (with 1 named)", "v005 T60, T66"),
 ("General Gaussian addition", "No", "Open", "Open", "v003 T42, T49")]
with open(os.path.join(OUT, "accessibility_table_v005.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["information", "FO", "FO+DTC", "FO+TC", "source"]); w.writerows(rowsA)

# figure F8: fragment of the odd-core quotient (cores of norm <= 30), circular layout
cores = Q.odd_cores(30); n = len(cores); R = 230
pos = {c: (300 + R * math.cos(2 * math.pi * i / n), 300 + R * math.sin(2 * math.pi * i / n)) for i, c in enumerate(cores)}
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 640" font-family="sans-serif" font-size="11">',
       '<rect width="600" height="640" fill="white"/>']
for a, b, h, L in [(a, b, Q.threshold(a, b), Q.labels(a, b)) for a in cores for b in cores if a != b and Q.labels(a, b)]:
    (x1, y1), (x2, y2) = pos[a], pos[b]
    svg.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.8" opacity="0.6"/>' % (x1, y1, x2, y2, "#2a6" if h == 0 else "#c60"))
for c, (x, y) in pos.items():
    svg.append('<circle cx="%.1f" cy="%.1f" r="14" fill="#eef" stroke="#336"/><text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (x, y, x, y + 4, s(c)))
svg.append('<text x="300" y="620" text-anchor="middle">Odd-core quotient, cores of norm &lt;= 30: green edges have activation threshold 0, orange edges need valuation &gt;= 1</text></svg>')
open(os.path.join(FIG, "F8_quotient_fragment.svg"), "w").write("\n".join(svg))
print("ok", len(edges))
