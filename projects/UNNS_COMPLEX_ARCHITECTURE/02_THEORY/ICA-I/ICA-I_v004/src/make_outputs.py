"""Tables and figure for ICA-I v004."""
import csv, math, os
from fractions import Fraction as F
from itertools import permutations
import component as C, formulas as FM

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "outputs"); FIG = os.path.join(HERE, "..", "figures")

def w(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)

# level-0 permutations and their extensions
comp = C.Component(30)
ext = C.extensions_from_level0(comp, 10)
w("level0_extensions.csv", ["sigma0", "result"], [["".join(map(str, p)), "%s %s" % v] for p, v in sorted(ext.items())])

# reduced cases of T51
def r(N):
    a, b = N; num = ((a+1)**2-b*b, 2*(a+1)*b); d = a*a+b*b
    return (F(num[0]*a+num[1]*b, d), F(num[1]*a-num[0]*b, d))
rows = []
for N in ((1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
    x, y = r(N); rows.append(["%d%+di" % N, str(x), str(y)])
w("multipliers_reduced.csv", ["label_N", "Re_r_N", "Im_r_N"], rows)

# rank table
rows = []
for m in (1, 2, 3, 4, 5, 8, 16, 32, 64):
    rows.append([m, FM.qr(FM.Fm(m, "x", "y")), 21 + math.ceil(math.log2(m)), FM.qr(FM.Fm_chain(m, "x", "y")), FM.size(FM.Fm(m, "x", "y"))])
w("rank_table.csv", ["m", "qr_balanced", "21_plus_ceil_log2_m", "qr_chain", "size_balanced"], rows)
w("rank_V.csv", ["n", "qr_V_n", "bound_23_plus_ceil_log2_n_plus_1"], [[n, FM.qr(FM.V(n, "x")), 23 + math.ceil(math.log2(n+1))] for n in (0, 1, 2, 3, 5, 10, 25, 50, 100, 200)])

# accessibility table
acc = [
 ["individual identity with 1, i", "yes", "yes", "yes", "v001 / named parameters"],
 ["doubling and negation", "yes", "yes", "yes", "T29-T31"],
 ["associates", "yes", "yes", "yes", "T35"],
 ["every fixed valuation class", "yes", "yes", "yes", "T34 (rank O(log n), T56)"],
 ["uniform valuation comparison", "no", "yes", "yes", "T40, T44"],
 ["same dyadic component", "no", "yes", "yes", "E01, T55, T43"],
 ["oriented quarter-turn with 1, i", "no (T48)", "open", "yes (T53)", ""],
 ["oriented 1+i, 1-i with 1, i", "no (T49)", "open", "yes (T54)", ""],
 ["relative orientation, no parameters", "no (T53c)", "open", "yes (T53a)", ""],
 ["general divisibility", "no (T39, T49)", "open", "open", ""],
 ["general addition", "no (T42, T49)", "open", "open", ""],
 ["general multiplication", "no (T41, T49)", "open", "open", ""]]
w("accessibility_table.csv", ["information", "FO", "FO+DTC", "FO+TC", "source"], acc)

# figure F7: the two orientation sheets over the triangle 1 -> 2 -> 1+i -> 1
def tri(cx, cy, labels, col, title):
    pts = [(cx, cy-70), (cx+85, cy+55), (cx-85, cy+55)]
    s = ['<text x="%d" y="%d" font-size="14" text-anchor="middle" fill="%s">%s</text>' % (cx, cy-110, col, title)]
    for (a, b) in ((0, 1), (1, 2), (2, 0)):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2" marker-end="url(#h%s)"/>' % (x1, y1, x2, y2, col, col[1:]))
    for p, l in zip(pts, labels):
        s.append('<circle cx="%d" cy="%d" r="30" fill="white" stroke="%s" stroke-width="2"/><text x="%d" y="%d" font-size="12" text-anchor="middle">%s</text>' % (p[0], p[1], col, p[0], p[1]+4, l))
    return s
cols = ("#c0392b", "#2471a3")
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>',
       '<defs>' + ''.join('<marker id="h%s" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="%s"/></marker>' % (c[1:], c) for c in cols) + '</defs>',
       '<text x="380" y="28" font-size="16" text-anchor="middle" fill="#222">Lifted triangle 1 → 2 → 1+i → 1 in the two orientation sheets</text>']
out += tri(190, 170, ["(1, i)", "(2, 2i)", "(1+i, -1+i)"], cols[0], "O+ : (x, ix)")
out += tri(570, 170, ["(1, -i)", "(2, -2i)", "(1+i, 1-i)"], cols[1], "O- : (x, -ix)")
out.append('<text x="380" y="330" font-size="13" text-anchor="middle" fill="#555">No transition joins the two sheets (T51, T52); each sheet is a copy of the nesting graph.</text></svg>')
open(os.path.join(FIG, "F7_orientation_sheets.svg"), "w").write("\n".join(out))
print("written")
