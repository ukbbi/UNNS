# Errata to v014 and v014.1 (the older files are not modified)

## v014.1
- Theorem "strata of the near-parallelogram integral", abstract and register: "339 faces at threshold 0, 87 negative
  (-1/2: 36, -1/4: 27, -1/3: 12, -1: 12)" is WRONG. Correct: 402 at 0 and 24 at -1/4; 12 at 1/8 unchanged.
  Cause: logs/faces.py and faces_general.py evaluated the vanishing order at face centroids. The verify check V2 of
  v014.1 asserts the wrong counts. The criterion I<infinity iff sum a<sub>k</sub> + min a<sub>k</sub> > 1/2 is unaffected.
- "2\*10<sup>4</sup> random weight triples, 0 mismatches": the comparison used the same centroid data; rely on v014.2 instead.
- kappa = 4.44 and the sentence on a "1.7% tension": see below.

## v014
- T87 / register: kappa = 4.44 is WRONG; it is 4.5495. Cause (logs/kappa13.py and group V5): the quadrature in t
  returned a negative value at the node nearest t=0 and the endpoint value was set to 0 although the integrand has a
  positive limit there. Repairing those two points gives 4.548.
