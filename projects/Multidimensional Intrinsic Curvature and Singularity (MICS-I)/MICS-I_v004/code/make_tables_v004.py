import json
from fractions import Fraction as F
from collections import Counter
def fr(x):
    x = F(x); return str(x.numerator) if x.denominator == 1 else f"\\tfrac{{{x.numerator}}}{{{x.denominator}}}"
C = json.load(open("rank2_census_29.json"))
rows = sorted(C, key=lambda r: (F(r["q"]), r["labels"]))
with open("table_rank2.tex", "w") as f:
    f.write("\\begin{longtable}{@{}llcccc@{}}\n\\toprule\nlabels&relation $a$&$q_*$&$k$&$\\Gamma_*$&largest prime\\\\\n\\midrule\n\\endhead\n")
    for r in rows:
        f.write("$\\{" + ",".join(map(str, r["labels"])) + "\\}$&$(" + ",".join(map(str, r["relation"])) + ")$&$" + fr(r["q"]) + "$&" + str(r["k"]) + "&$" + fr(r["Gamma"]) + "$&" + str(max(r["primes"])) + "\\\\\n")
    f.write("\\bottomrule\n\\end{longtable}\n")
P = json.load(open("parallelograms_final.json"))
with open("table_parallel.tex", "w") as f:
    f.write("\\begin{tabular}{@{}lll@{}}\n\\toprule\nlabels $\\{x,y,z,w\\}$&$r_xr_y=r_zr_w$&primes involved\\\\\n\\midrule\n")
    for p in P:
        a, b = p["diagonals"]
        f.write("$\\{" + ",".join(map(str, p["labels"])) + "\\}$&$(" + f"{a[0]},{a[1]}" + ")$ and $(" + f"{b[0]},{b[1]}" + ")$&$" + ",".join(map(str, p["primes"])) + "$\\\\\n")
    f.write("\\bottomrule\n\\end{tabular}\n")
R3 = json.load(open("rank3_census_13.json"))
c = Counter((r["q"], r["k"]) for r in R3)
top = sorted(c.items(), key=lambda t: -t[1])[:9]
with open("table_rank3.tex", "w") as f:
    f.write("\\begin{tabular}{@{}ccr@{}}\n\\toprule\n$q_*$&$k$&alphabets\\\\\n\\midrule\n")
    for (q, k), n in top:
        f.write(f"${fr(q)}$&{k}&{n}\\\\\n")
    rest = sum(c.values()) - sum(n for _, n in top)
    f.write(f"other ({len(c) - len(top)} pairs)&&{rest}\\\\\n\\bottomrule\n\\end{{tabular}}\n")
print(len(R3), top, rest)
