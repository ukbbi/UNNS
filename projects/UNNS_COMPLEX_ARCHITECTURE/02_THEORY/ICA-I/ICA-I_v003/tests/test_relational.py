import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import relational as R
from gaussian import ball, mul, PI
from cycles import v_pi

def pin(n, core=(1, 0)):
    x = core
    for _ in range(n): x = mul(x, PI)
    return x

class Relational(unittest.TestCase):
    def test_multiplication_formulas(self):
        for x in ball(60):
            self.assertEqual(R.F4(x), {mul(x, (4, 0))})
            self.assertEqual(R.F2(x), {mul(x, (2, 0))})
            self.assertEqual(R.Fm2(x), {mul(x, (-2, 0))})
            self.assertEqual(R.Fneg(x), {mul(x, (-1, 0))})
            self.assertEqual(R.Ppair(x), {mul(x, (1, 1)), mul(x, (1, -1))})
            self.assertEqual(R.J(x), {mul(x, (0, 1)), mul(x, (0, -1))})
    def test_valuation_family(self):
        for x in ball(60):
            n = v_pi(x)
            self.assertTrue(R.exactly(x, n))
            self.assertFalse(R.exactly(x, n + 1))
            self.assertEqual(R.valuation(x), n)
    def test_high_valuation(self):
        for n in (4, 5, 6, 7, 9, 12):
            x = pin(n, (2, 1))
            self.assertEqual(R.F4(x), {mul(x, (4, 0))})
            self.assertEqual(R.valuation(x), n)
    def test_associates(self):
        for x in ball(40):
            self.assertEqual(R.assoc(x), {mul(u, x) for u in ((1, 0), (0, 1), (-1, 0), (0, -1))})
    def test_compare(self):
        xs = [(pin(m, a), m) for a in ((1, 0), (3, 2)) for m in range(8)]
        for x, m in xs:
            for y, n in xs:
                self.assertEqual(R.compare_valuations(x, y), (m > n) - (m < n))
    def test_triangle_edges_stay_in_component(self):
        from dyadic import coordinates
        for x in ball(60):
            a = coordinates(x)[2]
            for y in R.T(x):
                self.assertEqual(coordinates(y)[2], a)

if __name__ == "__main__":
    unittest.main()
