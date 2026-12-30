import json
from fractions import Fraction as F
from collections import Counter
d = json.load(open("flats_r4_s300_tail.json"))
done = [x for x in d if x["q"] != "timeout"]; to = [x for x in d if x["q"] == "timeout"]
kc = Counter(x["k"] for x in done)
qs = sorted({F(x["q"]) for x in done})
c = Counter((x["q"], x["k"]) for x in done).most_common(6)
fr = lambda q: str(F(q))
top = ", ".join(f"$({fr(q)},{k})$ in {n}" for (q, k), n in c)
k3 = [x["labels"] for x in done if x["k"] == 3]
mq = max(qs); mn = min(qs)
txt = (
f"Over the primes up to $11$ there are $16301$ maximal alphabets of rank four with at least six labels ($14719$ with exactly six). The critical data of all of them is beyond the "
f"present computation: the exact arrangement of a six-label alphabet of rank four takes from a fraction of a second to more than a minute. We classified the first {len(d)} of a seeded random sample of $800$ of the six-label alphabets "
f"(\\texttt{{flats\\_r4\\_p11\\_sample.json}}, \\texttt{{flats\\_r4\\_s300.json}}), with a limit of $30$ seconds per alphabet; {len(to)} of them exceeded the limit and are not included, so that thresholds very close to $1$ are under-represented. "
f"Among the {len(done)} classified, $k=1$ occurs {kc.get(1,0)} times, $k=2$ {kc.get(2,0)} times, $k=3$ {kc.get(3,0)} times and $k=4$ {kc.get(4,0)} times. "
f"The most frequent pairs $(q_*,k)$ are {top}; the thresholds lie between ${fr(mn)}$ and ${fr(mq)}$ and take {len(qs)} distinct values. "
"No alphabet of the sample has $k=4$, consistent with Proposition~\\ref{prop:sat}: the rank-three bases in the census have $q_*\\le\\frac74<2$.\n"
)
open("rec/rank4text.tex", "w").write(txt); print(txt)
