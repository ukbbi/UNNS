"""Figures added in version 0.10. Writes manuscript/figs/<name>.tex (one tikzpicture each).
Data of exact and computed figures are obtained from the definitions. Needs sympy, networkx, numpy.
Usage: python3 src/figures.py"""
import math, pathlib, sys
from fractions import Fraction
from math import gcd, isqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from sympy import divisors, factorint
from obs import up, down, same

OUT = pathlib.Path(__file__).resolve().parent.parent / "manuscript" / "figs"
OUT.mkdir(exist_ok=True)


def save(name, body, opts="x=1mm,y=1mm"):
    (OUT / f"{name}.tex").write_text("\\begin{tikzpicture}[%s]\n%s\n\\end{tikzpicture}\n" % (opts, body.strip()))


def node(i, x, y, text, style="st"):
    return f"\\node[{style}] ({i}) at ({x:.2f},{y:.2f}) {{{text}}};"


def edge(a, b, style="stp", label=None, pos="midway"):
    if label is None:
        return f"\\draw[{style}] ({a}) -- ({b});"
    return f"\\draw[{style}] ({a}) -- node[lab,{pos}] {{{label}}} ({b});"


def r(N, k=2):
    return Fraction((N + 1) ** k, N ** (k - 1))


# ---------------------------------------------------------------- Part I
def preds(y):
    out = []
    for N in range(1, isqrt(y) + 2):
        q = (N + 1) ** 2
        if y % q == 0:
            x = y // q * N
            out.append((x, N))
    return out


def histories(y):
    P = preds(y)
    return [[y]] if not P else [h + [N, y] for x, N in P for h in histories(x)]


def h72():
    H = histories(72)
    assert len(H) == 4
    pos = {1: (0, 0), 4: (0, 15), 16: (-17, 30), 18: (13, 30), 3: (-40, 30), 10: (40, 30), 72: (0, 48)}
    es = {(h[i], h[i + 2], h[i + 1]) for h in H for i in range(0, len(h) - 2, 2)}
    assert {n for e in es for n in e[:2]} == set(pos)
    L = [node(f"n{n}", *p, f"${n}$", "hi" if n == 72 else ("src" if not preds(n) else "st")) for n, p in pos.items()]
    L += [edge(f"n{a}", f"n{b}", "one" if N == 1 else "stp", f"${N}$") for a, b, N in sorted(es)]
    save("h72", "\n".join(L))


def pres():
    L = []
    for col, (x0, P, title) in enumerate([(0, [2], r"$P=\{2\}$"), (62, [2, 4], r"$P'=\{2,4\}$")]):
        for i, v in enumerate([1, 2, 4, 8, 16]):
            L.append(node(f"p{col}{i}", x0 + 13 * i, 0, f"${v}$"))
        for i in range(4):
            L.append(edge(f"p{col}{i}", f"p{col}{i+1}"))
        if 4 in P:
            for i in range(3):
                L.append(f"\\draw[cpy] (p{col}{i}) to[bend left=48] (p{col}{i+2});")
        L.append(f"\\node[font=\\small] at ({x0+26},-9) {{{title}}};")
    save("pres", "\n".join(L))


def B(a, N0=20000):
    s = sum(((N + 1) ** 2 / N) ** (-a) for N in range(1, N0 + 1))
    # tail: (N+2+1/N)^(-a), midpoint rule
    return s + (N0 + 2.5) ** (1 - a) / (a - 1)


def absc():
    A = [1.52 + 0.002 * i for i in range(26)]
    curves = [("ca", r"$B(a)$", [B(a) for a in A]),
              ("cb", r"$B(a)+(64/3)^{-a}$", [B(a) + (64 / 3) ** -a for a in A]),
              ("cc", r"$B(a)+16^{-a}$", [B(a) + 16 ** -a for a in A])]
    L = [r"\begin{axis}[width=112mm,height=58mm,xlabel={$a$},ylabel={sum over letters},xmin=1.52,xmax=1.57,",
         r"legend style={font=\footnotesize,draw=none,at={(0.98,0.98)},anchor=north east},tick label style={font=\footnotesize},",
         r"label style={font=\footnotesize},xtick={1.52,1.53,1.54,1.55,1.56,1.57},x tick label style={/pgf/number format/precision=2,/pgf/number format/fixed}]"]
    for c, name, ys in curves:
        L.append(f"\\addplot[thick,{c},no marks] coordinates {{" + " ".join(f"({a:.4f},{y:.5f})" for a, y in zip(A, ys)) + "};")
        L.append(f"\\addlegendentry{{{name}}}")
    L.append(r"\addplot[gray,dashed,no marks] coordinates {(1.52,1) (1.57,1)};")
    L.append(r"\end{axis}")
    for add, target in [(0, 1.546381), (21.333333333333332, 1.549338), (16, 1.550994)]:
        f = lambda a: B(a) + (add ** -a if add else 0) - 1
        assert abs(f(target)) < 2e-4, (add, f(target))
    save("absc", "\n".join(L), "")


def conntree():
    dist, par, front = {1: 0}, {}, [1]
    want = set(range(1, 13))
    while not want <= set(dist):
        new = []
        for u in front:
            for v in up(u, 2) + down(u, 2):
                if v not in dist and v < 10 ** 7:
                    dist[v], par[v] = dist[u] + 1, u
                    new.append(v)
        front = new
    keep = {1}
    for w in want:
        while w != 1:
            keep.add(w)
            w = par[w]
    kids = {u: sorted(v for v in keep if par.get(v) == u) for u in keep}
    pos, nxt = {}, [0]

    def place(u):
        if not kids[u]:
            pos[u] = nxt[0]
            nxt[0] += 1
        else:
            for v in kids[u]:
                place(v)
            pos[u] = sum(pos[v] for v in kids[u]) / len(kids[u])
    place(1)
    width = max(pos.values())
    L = [node(f"t{u}", pos[u] * 128 / width, -11 * dist[u], f"${u}$", "hi" if u in want else "st") for u in sorted(keep)]
    for u in sorted(keep - {1}):
        p = par[u]
        upw = u in up(p, 2)
        L.append(edge(f"t{p}", f"t{u}") if upw else edge(f"t{u}", f"t{p}"))
    save("conntree", "\n".join(L))


def upcount():
    L = []
    for i, (k, c) in enumerate([(2, "ca"), (3, "cb")]):
        data = [(x, len(up(x, k))) for x in range(1, 49)]
        L += [r"\begin{axis}[%swidth=66mm,height=48mm,ymin=0,ymax=11,xmin=0,xmax=49,title={$k=%d$},xlabel={$x$}," % ("name=left," if i == 0 else "at={(left.east)},anchor=west,xshift=14mm,", k),
              r"title style={font=\small},tick label style={font=\footnotesize},label style={font=\footnotesize}]",
              f"\\addplot[ycomb,thick,{c},mark=*,mark size=0.8pt] coordinates {{" + " ".join(f"({x},{d})" for x, d in data) + "};",
              r"\end{axis}"]
    save("upcount", "\n".join(L), "")


# ---------------------------------------------------------------- Part II
def primesteps():
    L = []
    steps = [(r"$S=\{2\}$", r"translation $x\mapsto2^kx$"), (r"constrain", r"image labels"), (r"large moves", r"commute with $g$"),
             (r"controlled", r"enlargement"), (r"$v_q$ preserved", r"$S\to S\cup\{q\}$")]
    for i, (a, b) in enumerate(steps):
        L.append(node(f"s{i}", 29 * i, 0, rf"\shortstack{{{a}\\{b}}}", "hi" if i in (0, 4) else "st"))
    L += [edge(f"s{i}", f"s{i+1}") for i in range(4)]
    L.append(r"\draw[cpy] (s4.south) -- ++(0,-8) -| node[lab,pos=0.25] {next prime} (s1.south);")
    save("primesteps", "\n".join(L))


def anchored():
    L = []
    for i, R in enumerate([27, 19, 11]):
        L.append(f"\\draw[ca,fill=ca!{5+4*i}] (0,0) circle ({R});")
    L.append(node("o", 0, 0, "$o=m$", "hi"))
    L.append(node("w", 22, 9, "$w$", "st"))
    L.append(r"\draw[cpy] (o) -- (w);")
    L.append(r"\node[font=\footnotesize,anchor=west,align=left] at (36,12) {known: one vertex $o$ and its coordinate $m$};")
    L.append(r"\node[font=\footnotesize,anchor=west,align=left] at (36,3) {queried: complete neighbour lists, ball by ball};")
    L.append(r"\node[font=\footnotesize,anchor=west,align=left] at (36,-6) {stop: when every consistent placement gives $w$};")
    L.append(r"\node[font=\footnotesize,anchor=west,align=left] at (36,-12) {the same coordinate};")
    save("anchored", "\n".join(L))


def classes():
    data = {}
    for k, xs in [(2, [1, 4, 6, 9]), (3, [1, 4, 6, 9])]:
        for x in xs:
            data[k, x] = [sum(same(x, y, R, k) for y in range(1, 201)) for R in (0, 1, 2)]
    L = []
    for i, k in enumerate([2, 3]):
        L += [r"\begin{semilogyaxis}[%swidth=66mm,height=52mm,ymin=0.8,ymax=300,title={$k=%d$},xlabel={radius $R$},xtick={0,1,2}," % ("name=left," if i == 0 else "at={(left.east)},anchor=west,xshift=14mm,", k),
              r"title style={font=\small},tick label style={font=\footnotesize},label style={font=\footnotesize},log ticks with fixed point,",
              r"legend style={font=\scriptsize,draw=none,at={(0.5,-0.3)},anchor=north,legend columns=4}]"]
        for (x, c, m) in [(1, "ink", "*"), (4, "ca", "square*"), (6, "cb", "triangle*"), (9, "cc", "diamond*")]:
            L.append(f"\\addplot[thick,{c},mark={m}] coordinates {{" + " ".join(f"({R},{v})" for R, v in enumerate(data[k, x])) + "};")
            L.append(f"\\addlegendentry{{$x={x}$}}")
        L.append(r"\end{semilogyaxis}")
    save("classes", "\n".join(L), "")
    return data


# ---------------------------------------------------------------- Part III
def equiv():
    L = [r"\node[grp] (L) at (0,0) {\shortstack{\textbf{logic}\\(a) one element definable\\(b) all definable\\(c) a finite set definable\\(f) an isolated type}};",
         r"\node[grp] (G) at (56,0) {\shortstack{\textbf{recurrence}\\(d) some ball occurs\\only finitely often\\(e) every state has\\a ball of its own}};",
         r"\node[grp] (M) at (112,0) {\shortstack{\textbf{models}\\(g) atomic and prime\\(h) each type realized\\exactly once\\in every model}};",
         r"\draw[both] (L) -- (G);", r"\draw[both] (G) -- (M);"]
    save("equiv", "\n".join(L))


def meets():
    x = 12
    ds = divisors(x)
    V = {a: int(x * r(a)) for a in ds}
    M = [(a, c) for a in ds for c in ds if a < c and set(up(V[a], 2)) & set(up(V[c], 2))]
    assert [m for m in M if x in m] == [(1, 12)] and all(any(m in p and p != (1, m) and 12 not in p for p in M) for m in (2, 3, 4, 6))
    pos = {1: (0, 20), 12: (-32, 20), 2: (24, 34), 3: (46, 26), 4: (46, 6), 6: (24, -2)}
    L = [node(f"m{a}", *pos[a], rf"\shortstack{{$N={a}$\\${V[a]}$}}", "hi" if a in (1, 12) else "st") for a in ds]
    L += [f"\\draw[{'one' if 1 in (a, c) else 'und'},-] (m{a}) -- (m{c});" for a, c in M]
    save("meets", "\n".join(L))


def procedures():
    L = [node("q", 0, 0, r"\shortstack{name $w$,\\neighbour lists}", "grp"),
         node("a", 55, 16, r"\shortstack{one coordinate known:\\halts, correct}", "st"),
         node("b", 55, 0, r"\shortstack{nothing known, bigger and\\bigger balls: $a_R(w)$,\\eventually correct, no signal}", "st"),
         node("c", 55, -19, r"\shortstack{nothing known, must halt:\\possible exactly if definable}", "hi"),
         edge("q", "a"), edge("q", "b"), edge("q", "c")]
    save("procedures", "\n".join(L))


def monoid23():
    H = [0] + list(range(2, 13))
    pos = {n: (11.5 * n, 0 if n % 2 == 0 else 14) for n in H}
    L = [node(f"h{n}", *pos[n], f"${n}$", "src" if n == 0 else "st") for n in H]
    for n in H:
        for s, st in [(2, "one"), (3, "cpy")]:
            if n + s in H:
                L.append(edge(f"h{n}", f"h{n+s}", st))
    save("monoid23", "\n".join(L))


# ---------------------------------------------------------------- Part IV
def orbitmaps():
    s, t, h = lambda x: 4 * x, lambda x: (x + 1) ** 2, lambda x: 2 * x + 1
    assert all(t(h(x)) == s(t(x)) for x in range(1, 50))
    L = [node("x", 0, 0, "$x$", "hi"), node("h", 52, 0, "$h(x)=2x+1$"), node("t", 0, 24, "$t(x)=(x+1)^2$"),
         node("st", 52, 24, r"$s(t(x))=t(h(x))=4(x+1)^2$", "hi"),
         edge("x", "h", "cpy", "$h$"), edge("x", "t", "stp", "$t$"), edge("t", "st", "one", "$s$"), edge("h", "st", "stp", "$t$")]
    save("orbitmaps", "\n".join(L))


def dyadic():
    L = [node("c0", 0, 36, r"all $x$")]
    for j, y in [(1, 24), (2, 12), (3, 0)]:
        n = 2 ** j
        for rr in range(n):
            w = 120 / n
            xx = -60 + w * (int(format(rr, f"0{j}b")[::-1], 2) + 0.5)
            L.append(node(f"c{j}_{rr}", xx, y, f"${rr}\\,({n})$", "hi" if rr == 5 % n else "st"))
            par = "c0" if j == 1 else f"c{j-1}_{rr % (n // 2)}"
            L.append(f"\\draw[und,-] ({par}) -- (c{j}_{rr});")
    save("dyadic", "\n".join(L))


def swap():
    def part(p, x0, pre):
        v = {"a": p, "b": 4 * p, "c": 16 * p, "d": 18 * p}
        assert v["d"] == v["b"] * r(2) and v["b"] % 2 == 0 and p % 2 == 1
        pos = {"a": (x0, 0), "b": (x0, 14), "c": (x0 - 12, 28), "d": (x0 + 12, 28)}
        L = [node(pre + k, *pos[k], f"${v[k]}$", "src" if k == "a" else "st") for k in v]
        L += [edge(pre + "a", pre + "b", "one", "$1$"), edge(pre + "b", pre + "c", "one", "$1$"), edge(pre + "b", pre + "d", "stp", "$2$")]
        return L
    L = part(5, 0, "f") + part(7, 62, "g")
    L.append(r"\draw[cpy,<->] (18,7) -- node[lab] {exchange $5\leftrightarrow7$} (44,7);")
    save("swap", "\n".join(L))


def D(x):
    if x == 1:
        return 1
    if x % 2:
        return (x - 1) // 2
    return x // 4 if x % 4 == 0 else x * (x + 2) // 8


def dmap():
    # the functional graph of D, every state shown flows to 1 or to the fixed point 6
    pos = {1: (0, 0), 2: (-22, 12), 3: (-8, 12), 4: (8, 12), 5: (-30, 24), 8: (-18, 24), 7: (-6, 24), 16: (8, 24), 12: (20, 24),
           11: (-36, 36), 17: (-18, 36), 15: (-6, 36), 9: (36, 36), 10: (-6, 48), 6: (66, 0), 13: (66, 14), 14: (92, 14)}
    pos[9] = (32, 24)
    pos[19] = (36, 36)
    pos[4] = (22, 12)
    pos[16] = (10, 24)
    pos[12] = (-0, 36)
    pos[12] = (2, 24)
    pos[7] = (-8, 24)
    pos[3] = (-4, 12)
    pos[16] = (18, 24)
    L = []
    shown = set(pos) - {14}
    for n in sorted(shown):
        assert D(n) in shown, (n, D(n))
        L.append(node(f"d{n}", *pos[n], f"${n}$", "hi" if D(n) == n else "st"))
    L += [edge(f"d{n}", f"d{D(n)}") for n in sorted(shown) if D(n) != n]
    L += [r"\draw[one] (d1) to[loop below,looseness=5] (d1);", r"\draw[one] (d6) to[loop below,looseness=5] (d6);"]
    save("dmap", "\n".join(L))


def pal():
    phi = lambda w: "".join("ab" if c == "a" else "a" for c in w)
    T = lambda p: phi(p) + "a"
    p0 = "aa"
    p1 = T(T(T(p0)))
    p2 = T(T(T(p1)))
    for p in (p0, p1, p2):
        assert p == p[::-1] and len(p) % 2 == 0
    for a, b in ((p0, p1), (p1, p2)):
        m = (len(b) - len(a)) // 2
        assert b[m:m + len(a)] == a
    L = []
    cw = 1.7
    for row, (p, y, name) in enumerate([(p0, 16, "p_0"), (p1, 8, "p_1"), (p2, 0, "p_2")]):
        x0 = -cw * len(p) / 2
        for i, c in enumerate(p):
            fill = "ca!35" if c == "a" else "cb!45"
            L.append(f"\\fill[{fill}] ({x0+cw*i:.2f},{y}) rectangle ({x0+cw*i+cw-0.25:.2f},{y+5});")
        L.append(f"\\node[font=\\footnotesize,anchor=east] at (-66,{y+2.5}) {{${name}$ ($|{name}|={len(p)}$)}};")
    L.append(r"\draw[dashed,ink] (-0.12,-3) -- (-0.12,25);")
    L.append(r"\fill[ca!35] (-12,-9) rectangle (-8,-5);\node[font=\footnotesize,anchor=west] at (-7,-7) {$a$};")
    L.append(r"\fill[cb!45] (4,-9) rectangle (8,-5);\node[font=\footnotesize,anchor=west] at (9,-7) {$b$};")
    save("pal", "\n".join(L))


# ---------------------------------------------------------------- Part V
def heat():
    n = 14
    L = []
    for panel, (k, x0) in enumerate([(2, 0), (3, 70)]):
        M = {}
        for x in range(1, n + 1):
            for y in range(x + 1, n + 1):
                R = next((R for R in range(0, 4) if not same(x, y, R, k)), None)
                M[x, y] = M[y, x] = R
        for x in range(1, n + 1):
            for y in range(1, n + 1):
                if x == y:
                    fill, t = "ink!75", ""
                else:
                    R = M[x, y]
                    fill, t = ({0: "white", 1: "ca!15", 2: "ca!35", 3: "ca!60", None: "cb!70"}[R], "" if R is None else str(R))
                cx, cy = x0 + 4 * (x - 1), -4 * (y - 1)
                L.append(f"\\draw[gray!40,fill={fill}] ({cx},{cy}) rectangle ({cx+4},{cy-4});")
                if t:
                    L.append(f"\\node[font=\\tiny] at ({cx+2},{cy-2}) {{{t}}};")
        for i in range(n):
            L.append(f"\\node[font=\\tiny] at ({x0+4*i+2},2) {{{i+1}}};")
            L.append(f"\\node[font=\\tiny] at ({x0-2},{-4*i-2}) {{{i+1}}};")
        L.append(f"\\node[font=\\small] at ({x0+2*n},7) {{$k={k}$}};")
    save("heat", "\n".join(L))


def near():
    L = [r"\draw[ca,fill=ca!8] (0,0) circle (13);", r"\draw[cc,fill=cc!10] (46,0) circle (13);",
         node("x", 0, 0, "$a$", "hi"), node("p", 46, 0, "$b$", "src"), node("y", 8, 6, "$a'$"), node("z", 39, -6, "$b'$"),
         r"\draw[stp] (x) -- (y);", r"\draw[stp] (z) -- (p);",
         r"\node[font=\footnotesize] at (0,-17) {$B_r(a)$};", r"\node[font=\footnotesize] at (46,-17) {$B_r(b)$};",
         r"\node[font=\footnotesize] at (23,0) {no relation};",
         r"\node[font=\footnotesize,anchor=west] at (64,5) {distance greater than $2r+1$:};", r"\node[font=\footnotesize,anchor=west] at (64,0) {the two parts contribute};",
         r"\node[font=\footnotesize,anchor=west] at (64,-5) {to a formula separately};"]
    save("near", "\n".join(L))


def embedorder():
    L = [r"\draw[ink,fill=ink!4,rounded corners] (-6,-4) -- (56,-4) -- (92,50) -- (-42,50) -- cycle;",
         node("o", 25, 0, "$1$", "src"),
         r"\draw[cb,fill=cb!10,rounded corners] (-4,18) -- (-26,46) -- (18,46) -- cycle;", node("x", -4, 18, "$x$", "hi"),
         r"\draw[cc,fill=cc!10,rounded corners] (56,24) -- (36,46) -- (76,46) -- cycle;", node("y", 56, 24, "$y$", "hi"),
         r"\draw[cpy] (o) to[bend left=20] node[lab] {$m_x$} (x);", r"\draw[cpy] (o) to[bend right=20] node[lab] {$m_y$} (y);",
         r"\node[font=\footnotesize] at (-4,40) {$x\mathbb Z_{>0}$};", r"\node[font=\footnotesize] at (56,40) {$y\mathbb Z_{>0}$};"]
    save("embedorder", "\n".join(L))


# ---------------------------------------------------------------- Part VI
def scalecopy():
    L = []
    for c, x0, pre in [(1, 0, "a"), (3, 70, "b")]:
        v = [1, 4, 16, 18, 25]
        pos = [(0, 0), (0, 14), (-18, 30), (0, 30), (18, 30)]
        for i, (n, p) in enumerate(zip(v, pos)):
            L.append(node(f"{pre}{i}", x0 + p[0], p[1], f"${c*n}$", "src" if i == 0 else "st"))
        for i, j, N in [(0, 1, 1), (1, 2, 1), (1, 3, 2), (1, 4, 4)]:
            a, b = c * v[i], c * v[j]
            assert a % N == 0 and a * r(N) == b
            L.append(edge(f"{pre}{i}", f"{pre}{j}", "one" if N == 1 else "stp", f"${N}$"))
    L.append(r"\draw[cpy] (14,6) -- node[lab] {$m_3$} (54,6);")
    save("scalecopy", "\n".join(L))


def doubling():
    p = [4, 18, 81, 8]
    assert 4 * r(2) == 18 and 18 * r(2) == 81 and 8 * r(8) == 81 and 18 % 2 == 0
    L = [node("a", 0, 0, "$4$", "hi"), node("b", 28, 16, "$18$"), node("c", 56, 32, "$81$"), node("d", 100, 0, "$8$", "hi"),
         edge("a", "b", "stp", "$r_2$"), edge("b", "c", "stp", "$r_2$"), edge("d", "c", "cpy", "$r_8$ (descended)"),
         r"\draw[dashed,gray] (a) -- node[lab] {ratio $2=r_2^2\,r_8^{-1}$} (d);"]
    save("doubling", "\n".join(L))


def leafmove():
    assert 3 * r(1, 3) == 24 and 25 * r(5, 3) == 216 and 25 % 25 == 0 and 24 * 9 == 216
    L = [node("l", 0, 0, "$3$", "src"), node("n", 0, 18, "$24=2^3\\cdot3$"), edge("l", "n", "one", "$1$"),
         node("sl", 52, 0, "$27=9\\cdot3$", "ghost"), node("fn", 76, 18, "$216=9\\cdot24$"), node("fl", 100, 0, "$25$", "hi"),
         edge("sl", "fn", "und", "$1$"), edge("fl", "fn", "stp", "$5$"),
         r"\draw[cpy] (l) to[bend right=18] node[lab] {$f(3)=25$} (fl);", r"\draw[cpy] (n) -- node[lab] {$z\mapsto9z$} (fn);"]
    save("leafmove", "\n".join(L))


def corespread():
    L = [node("e", 0, 0, r"\shortstack{one edge\\$x_0\to4x_0$\\preserved}", "hi"),
         node("a", 36, 0, r"\shortstack{preserved at\\every $x\ge2$\\(propagation,\\connectivity)}", "grp"),
         node("b", 73, 0, r"\shortstack{labels $2,3$\\preserved}", "st"),
         node("c", 106, 0, r"\shortstack{$f(x)=cx$\\for all $x\ge2$}", "hi"),
         node("d", 106, -22, r"\shortstack{root: $f(1)$\\one of the values\\$4c(d-1)/d^2$}", "st"),
         edge("e", "a"), edge("a", "b"), edge("b", "c"), edge("c", "d")]
    save("corespread", "\n".join(L))


def descending():
    L = []
    for i, (t, c) in enumerate([(r"$\mathfrak M$", "ink"), (r"$f(\mathfrak M)$", "ca"), (r"$f^2(\mathfrak M)$", "cc"), (r"$f^3(\mathfrak M)$", "cb")]):
        w, h = 118 - 28 * i, 48 - 10 * i
        L.append(f"\\draw[{c},thick,fill={c}!7,rounded corners=6pt] ({14*i},{3*i}) rectangle ({14*i+w},{3*i+h});")
        L.append(f"\\node[font=\\footnotesize,anchor=north west] at ({14*i+1},{3*i+h-1}) {{{t}}};")
    L.append(r"\node[font=\footnotesize] at (72,18) {$\cdots$};")
    save("descending", "\n".join(L))


# ---------------------------------------------------------------- Part VII
def degrees():
    deg = lambda x: len(up(x, 2)) + len(down(x, 2))
    D_ = [(x, deg(x)) for x in range(1, 101)]
    assert deg(1) == 1 and all(d != 3 for _, d in D_) and all((d == 2) == (factorint(x) == {x: 1}) for x, d in D_)
    L = [r"\begin{axis}[width=125mm,height=55mm,xmin=0,xmax=101,ymin=0,xlabel={$x$},ylabel={degree},",
         r"tick label style={font=\footnotesize},label style={font=\footnotesize},legend style={font=\scriptsize,draw=none,at={(0.02,0.98)},anchor=north west}]"]
    for name, c, sel in [("primes", "cb", lambda x: factorint(x) == {x: 1}), ("other integers", "ca", lambda x: factorint(x) != {x: 1})]:
        L.append(f"\\addplot[only marks,mark=*,mark size=1pt,{c}] coordinates {{" + " ".join(f"({x},{d})" for x, d in D_ if sel(x)) + "};")
        L.append(f"\\addlegendentry{{{name}}}")
    L.append(r"\end{axis}")
    save("degrees", "\n".join(L), "")


def cycles():
    assert 2 * r(1) == 8 and 8 * r(2) == 36 and 2 * r(2) == 9 and 9 * r(1) == 36
    assert 6 * r(1) == 24 and 24 * r(1) == 96 and 96 * r(6) == 784 and 6 * r(2) == 27 and 27 * r(27) == 784
    L = [node("a", 0, 0, "$2$", "src"), node("b", -14, 15, "$8$"), node("c", 14, 15, "$9$"), node("d", 0, 30, "$36$"),
         edge("a", "b", "one", "$1$"), edge("a", "c", "stp", "$2$"), edge("b", "d", "stp", "$2$"), edge("c", "d", "one", "$1$"),
         node("e", 70, 0, "$6$", "src"), node("f", 52, 12, "$24$"), node("g", 52, 28, "$96$"), node("h", 90, 18, "$27$"), node("i", 72, 40, "$784$"),
         edge("e", "f", "one", "$1$"), edge("f", "g", "one", "$1$"), edge("g", "i", "stp", "$6$"), edge("e", "h", "stp", "$2$"), edge("h", "i", "stp", "$27$"),
         r"\node[font=\footnotesize] at (0,-9) {$r_1r_2=r_2r_1$};", r"\node[font=\footnotesize] at (70,-9) {$r_1^2r_6=r_2r_{27}$};"]
    save("cycles", "\n".join(L))


def occ():
    x = 144
    L = []
    for a2 in range(3):
        for a3 in range(2):
            q = 2 ** a2 * 3 ** a3
            if q == 1:
                L.append(node(f"o{a2}{a3}", 36 * a2, 20 * a3, r"\shortstack{$q=1$\\(no occurrence)}", "ghost"))
                continue
            N, M = q - 1, x * (q - 1) // q ** 2
            assert M * r(N) == x
            L.append(node(f"o{a2}{a3}", 36 * a2, 20 * a3, rf"\shortstack{{$q={q}$\\${M}\perp{N}$}}", "st"))
    for a2 in range(3):
        L.append(f"\\draw[und,-] (o{a2}0) -- (o{a2}1);")
        if a2 < 2:
            L += [f"\\draw[und,-] (o{a2}{j}) -- (o{a2+1}{j});" for j in (0, 1)]
    L.append(r"\draw[->,gray] (-14,-12) -- (86,-12) node[right,font=\footnotesize] {$\alpha_2$};")
    L.append(r"\draw[->,gray] (-14,-12) -- (-14,30) node[above,font=\footnotesize] {$\alpha_3$};")
    save("occ", "\n".join(L))


def bookmatrix(m):
    E, nv = [(0, 1)], 2
    for i in range(m):
        a, b = nv, nv + 1
        nv += 2
        E += [(0, a), (a, b), (b, 1)]
    D_ = E + [(v, u) for u, v in E]
    Bm = np.array([[1.0 if f[0] == e[1] and f[1] != e[0] else 0.0 for f in D_] for e in D_])
    return Bm


def spectrum():
    m = 6
    ev = np.linalg.eigvals(bookmatrix(m))
    lam = max(ev.real)
    assert abs(lam ** 3 - lam ** 2 + lam - m) < 1e-8
    L = [r"\begin{axis}[width=70mm,height=70mm,axis equal image,xmin=-2.4,xmax=2.4,ymin=-2.4,ymax=2.4,xlabel={Re},ylabel={Im},",
         r"tick label style={font=\footnotesize},label style={font=\footnotesize}]",
         r"\addplot[gray!60,dashed,domain=0:360,samples=121] ({%.5f*cos(x)},{%.5f*sin(x)});" % (lam, lam),
         r"\addplot[only marks,mark=*,mark size=1.4pt,ca] coordinates {" + " ".join(f"({z.real:.4f},{z.imag:.4f})" for z in ev) + "};",
         r"\addplot[only marks,mark=o,mark size=3pt,cb,thick] coordinates {(%.4f,0) (%.4f,0)};" % (lam, -lam),
         r"\end{axis}"]
    save("spectrum", "\n".join(L), "")


def maxpp_step(a):
    p = max(a, key=lambda q: q ** a[q])
    N = p
    new = dict(a)
    for q, e in factorint(N + 1).items():
        new[q] = new.get(q, 0) + 2 * e
    new[p] -= 1
    return {q: e for q, e in new.items() if e}, p


def walk():
    a = {2: 1, 3: 1}
    pts, word = [(1, 1)], ""
    for _ in range(60):
        a, p = maxpp_step(a)
        assert set(a) <= {2, 3}
        word += str(p)
        pts.append((a.get(2, 0), a.get(3, 0)))
    L = [r"\begin{axis}[width=120mm,height=62mm,xlabel={$\alpha=v_2(x_t)$},ylabel={$\beta=v_3(x_t)$},",
         r"tick label style={font=\footnotesize},label style={font=\footnotesize}]",
         r"\addplot[ca,thick,mark=*,mark size=1pt] coordinates {" + " ".join(f"({x},{y})" for x, y in pts) + "};",
         r"\addplot[only marks,mark=square*,mark size=2.4pt,cb] coordinates {(1,1)};", r"\end{axis}"]
    save("walk", "\n".join(L), "")
    return word


def occurrences(x):
    return [q for q in range(2, isqrt(x) + 1) if x % (q * q) == 0]


def C(x):
    Dq = occurrences(x)
    Lc, G = 1, 0
    for q in Dq:
        Lc = Lc * q // gcd(Lc, q)
        G = gcd(G, q - 1)
    assert Lc * Lc % G == 0
    return x + Lc * Lc // G


def collective():
    orb = [4]
    for _ in range(24):
        orb.append(C(orb[-1]))
    ratios = [Fraction(orb[n + 3], orb[n]) for n in range(len(orb) - 3)]
    n0 = next(n for n in range(len(ratios)) if all(q == 4 for q in ratios[n:]))
    L = [r"\begin{axis}[width=120mm,height=58mm,xlabel={collective step $n$},ylabel={$\log_2 x_n$},xmin=-0.5,xmax=24.5,",
         r"tick label style={font=\footnotesize},label style={font=\footnotesize}]",
         r"\addplot[ca,thick,mark=*,mark size=1.2pt] coordinates {" + " ".join(f"({n},{math.log2(v):.4f})" for n, v in enumerate(orb)) + "};",
         r"\end{axis}"]
    save("collective", "\n".join(L), "")
    return orb[:12], n0


def map_connections():
    names = {1: ("I", "organization"), 2: ("II", "identity"), 3: ("III", "local and global"), 4: ("IV", "accessibility"),
             5: ("V", "information"), 6: ("VI", "self-similarity"), 7: ("VII", "synthesis")}
    pos = {1: (0, 0), 2: (36, 0), 3: (72, 0), 4: (108, 0), 5: (90, -30), 6: (40, -30), 7: (65, -58)}
    L = [node(f"P{i}", *pos[i], rf"\shortstack{{\textbf{{{a}}}\\{b}}}", "grp") for i, (a, b) in names.items()]
    L += [edge("P1", "P2", "stp", "order"), edge("P2", "P3", "stp", "balls"), edge("P3", "P4", "stp", "formulas"),
          edge("P3", "P5", "stp", "radius"), edge("P4", "P5", "stp", "words"), edge("P2", "P6", "stp", "rigidity"),
          edge("P5", "P6", "stp", "levels"), edge("P5", "P7", "stp", "observation"), edge("P6", "P7", "stp", "copies")]
    L.append(r"\draw[stp] (P1.south) to[bend right=38] node[lab,pos=0.55] {$x\mapsto2^kx$} (P6.west);")
    save("connections", "\n".join(L))


def refinement():
    L = []
    for i, (t, x, y) in enumerate([("$e$", 0, 10), ("$f$", 16, 10), ("$g$", 0, 0), ("$h$", 16, 0)]):
        L.append(f"\\draw[ink,fill=ca!8] ({x-8},{y-5}) rectangle ({x+8},{y+5});\\node at ({x},{y}) {{{t}}};")
    L += [r"\node[font=\footnotesize,anchor=west] at (26,10) {$a=ef$};", r"\node[font=\footnotesize,anchor=west] at (26,0) {$b=gh$};",
          r"\node[font=\footnotesize] at (0,-10) {$c=eg$};", r"\node[font=\footnotesize] at (16,-10) {$d=fh$};"]
    rows = [(r"$e=0$:", r"$f=2$, $g=3$, $h=1\notin H$"), (r"$e=2$:", r"$f=0$, $g=1\notin H$")]
    L.append(r"\node[font=\footnotesize,anchor=west] at (56,12) {$2+4=3+3$ in $H=\langle2,3\rangle$};")
    for i, (a, b) in enumerate(rows):
        L.append(f"\\node[font=\\footnotesize,anchor=west] at (56,{4-8*i}) {{{a} {b}}};")
    save("refinement", "\n".join(L))


def progression():
    rows = [("presentation invariance", "what belongs to the organization itself?"), ("rigidity", "how does identity arise from relations?"),
            ("distributed identity", "where does structural information lie?"), ("arithmetic reconstruction", "what mathematics is implicit in relations?"),
            ("observation completion", "what lies beyond the realized states?"), ("proper self-embeddings", "how does an architecture contain itself?"),
            ("noncommutative composition", "how do nestings interact?"), ("collective evolution", "how are separate manifestations linked?")]
    L = []
    for i, (a, b) in enumerate(rows):
        y = -10 * i
        L.append(node(f"a{i}", 0, y, a, "grp"))
        L.append(node(f"b{i}", 78, y, b, "st"))
        L.append(edge(f"a{i}", f"b{i}"))
        if i:
            L.append(f"\\draw[cpy] (b{i-1}.south west) -- (a{i}.north east);")
    save("progression", "\n".join(L))


if __name__ == "__main__":
    for f in [h72, pres, absc, conntree, upcount, primesteps, anchored, equiv, meets, procedures, monoid23, orbitmaps, dyadic, swap,
              dmap, pal, heat, near, embedorder, scalecopy, doubling, leafmove, corespread, descending, degrees, cycles, occ,
              spectrum, map_connections, refinement, progression]:
        f()
        print("ok", f.__name__)
    print("classes", classes())
    print("walk", walk())
    print("collective", collective())
