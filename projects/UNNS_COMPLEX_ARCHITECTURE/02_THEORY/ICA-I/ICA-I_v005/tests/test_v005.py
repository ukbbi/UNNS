import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import quotient as Q
from gaussian import mul, div, ball, norm, UNITS
from nesting import successors
from cycles import count
import relational as R

class QuotientTests(unittest.TestCase):
    def test_six_labels(self):
        six = set(Q.TRI_LABELS)
        for x in [z for z in ball(60)]:
            for N, y in Q.edges(x):
                tri = any(z in R.G.P(x) for z in successors(y))
                self.assertEqual(tri, N in six)
                self.assertEqual(tri, Q.core(y) == Q.core(x))

    def test_transition_law(self):
        for x in ball(80):
            for N, y in Q.edges(x):
                k, l, d, c = Q.label_data(N)
                self.assertEqual(Q.core(mul(div(Q.core(x), d), mul(c, c))), Q.core(y))
                self.assertEqual(Q.v_pi(y) - Q.v_pi(x), 2 * l - k)

    def test_certificate(self):
        self.assertEqual(Q.labels((3, 0), (1, 0)), [(-3, 0), (3, 0)])
        self.assertEqual(Q.threshold((3, 0), (1, 0)), 0)
        self.assertEqual(Q.labels((1, 0), (9, 0)), [(-4, 0), (2, 0)])
        self.assertEqual(Q.threshold((1, 0), (9, 0)), 2)
        self.assertEqual(Q.labels((1, 0), (3, 0)), [])
        for a in Q.odd_cores(30):
            for b in Q.odd_cores(30):
                self.assertLessEqual(len(Q.candidates(a, b)), 8)

    def test_threshold_activation(self):
        a, b = (1, 0), (9, 0)
        for v in range(5):
            x = a
            for _ in range(v): x = mul(x, (1, 1))
            reach = any(Q.core(y) == b for N, y in Q.edges(x))
            self.assertEqual(reach, v >= 2)

    def test_signature_duality(self):
        for N in ball(300):
            if N in ((0, 0), (-1, 0)): continue
            k, l, d, c = Q.label_data(N)
            self.assertNotEqual(k > 0, l > 0)
            if d != (1, 0) and c == (1, 0): self.assertEqual(k, 0)
            if c != (1, 0) and d == (1, 0): self.assertGreater(k, 0)

class OrientationTests(unittest.TestCase):
    def test_pair_invariant(self):
        # synchronised steps keep q = a p
        a = (2, 1)
        for p in ball(40):
            for N, y in Q.edges(p):
                self.assertIn(mul(a, y), successors(mul(a, p)))

if __name__ == "__main__":
    unittest.main(verbosity=1)
