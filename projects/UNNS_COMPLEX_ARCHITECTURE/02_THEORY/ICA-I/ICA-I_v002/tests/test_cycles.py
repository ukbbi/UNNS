import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from gaussian import ball, mul, div, PI
from nesting import successors, predecessors
from cycles import cycles_through, count, ratio_triples, v_pi, pi_class, double, multiplier

class Cycles(unittest.TestCase):
    def test_ratio_triples(self):
        T = ratio_triples(40)
        self.assertEqual(len(T), 9)
        from fractions import Fraction as F
        two = (F(2), F(0)); four = (F(4), F(0)); mh = (F(-1, 2), F(0))
        self.assertEqual(sum(1 for t in T if four in t), 3)
        self.assertEqual(sum(1 for t in T if two in t), 6)

    def test_counts_and_thresholds(self):
        for x in ball(250):
            s = v_pi(x)
            self.assertEqual(count(x), {0: 3, 1: 5, 2: 8, 3: 8}.get(s, 9))
            self.assertEqual(count(x) >= 5, div(x, PI) is not None)
            self.assertEqual(count(x) >= 8, div(x, (2, 0)) is not None)
            self.assertEqual(count(x) == 9, div(x, (4, 0)) is not None)

    def test_cycles_are_cycles(self):
        for x in ball(120):
            for y, z in cycles_through(x):
                self.assertIn(y, successors(x)); self.assertIn(z, successors(y)); self.assertIn(x, successors(z))

    def test_double(self):
        for x in ball(250):
            if v_pi(x) <= 3:
                self.assertEqual(double(x), mul(x, (2, 0)))
            else:
                self.assertIsNone(double(x))

    def test_dihedral_invariance_of_counts(self):
        for x in ball(100):
            for u in ((0, 1), (-1, 0)):
                self.assertEqual(count(mul(u, x)), count(x))
            self.assertEqual(count((x[0], -x[1])), count(x))

if __name__ == "__main__":
    unittest.main()
