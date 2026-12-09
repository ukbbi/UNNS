"""Regenerate the data tables in ../outputs."""
import csv, json, os
from itertools import combinations_with_replacement
from math import prod
from gaussian import ONE, norm, ball, mul
from nesting import successors, predecessors
from histories import down, up
from recurrence import distance
from identity import closure
from symmetry import base_certificate

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")

def rows(name, header, data):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)

with open(os.path.join(OUT, "rigidity_base_certificate.json"), "w") as f:
    json.dump({"order": base_certificate()}, f)

sector = [z for z in ball(100) if z[0] > 0 and 0 <= z[1] <= z[0]]
rows("degrees.csv", ["a", "b", "norm", "out_degree", "in_degree"],
     [[a, b, norm((a, b)), len(successors((a, b))), len(predecessors((a, b)))] for a, b in sector])

data = []
for z in [z for z in ball(50) if z[0] > 0 and 0 <= z[1] <= z[0]]:
    data.append([z[0], z[1], norm(z), distance(z, ONE, limit=12), len(down(z)),
                 distance(ONE, z, limit=12), len(up(z))])
rows("history_lengths.csv",
     ["a", "b", "norm", "shortest_z_to_1", "constructive_z_to_unit",
      "shortest_1_to_z", "constructive_1_to_associate"],
     [["" if v is None else v for v in r] for r in data])

# exponent patterns that share (divisor count, square-divisor count)
seen, coll = {}, []
for m in range(1, 5):
    for pat in combinations_with_replacement(range(1, 8), m):
        key = (prod(e + 1 for e in pat), prod(e // 2 + 1 for e in pat))
        if key in seen:
            coll.append([key[0], key[1], str(seen[key]), str(pat)])
        else:
            seen[key] = pat
coll.sort()
rows("degree_collisions.csv", ["tau", "tau_square", "pattern_1", "pattern_2"], coll[:20])

summary = []
for k in (2, 3, 4):
    for seed in (100, 2000):
        work = set(ball(100))
        for z in ball(seed):
            work.add(z)
            work |= successors(z, k) | predecessors(z, k)
        fixed, _ = closure(work, k)
        summary.append([k, seed, len(work), sum(z in fixed for z in ball(100)), len(ball(100))])
rows("forced_closure.csv", ["k", "seed_norm", "working_set", "forced_in_ball_100", "ball_100"], summary)
print("outputs written")
