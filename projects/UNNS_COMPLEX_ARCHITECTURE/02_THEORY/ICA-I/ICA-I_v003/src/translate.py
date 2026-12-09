"""Evidence for Lemma D (far translates): graph distance between y and y+1."""
import sys
from collections import deque
from gaussian import ball
from nesting import successors, predecessors

def dist(a, b, cap):
    seen = {a: 0}; q = deque([a])
    while q:
        u = q.popleft()
        if seen[u] >= cap: continue
        for w in successors(u) | predecessors(u) if isinstance(successors(u), set) else set(successors(u)) | set(predecessors(u)):
            if w not in seen:
                seen[w] = seen[u] + 1
                if w == b: return seen[w]
                q.append(w)
    return None

if __name__ == "__main__":
    cap = int(sys.argv[1]); M = int(sys.argv[2])
    far = 0; tot = 0; rows = []
    for y in ball(M):
        z = (y[0] + 1, y[1])
        if z == (0, 0): continue
        d = dist(y, z, cap)
        tot += 1
        if d is None: far += 1
        rows.append((y, z, d))
    print("cap", cap, "norm<=", M, "pairs", tot, "with distance >", cap, ":", far)
    print("closest examples:", [r for r in rows if r[2] is not None][:5])
