import math, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import component as C, orientation as O, formulas as F
import relational as R
from gaussian import ball, mul, PI

class Component(unittest.TestCase):
    def test_counts_and_formulas(self):
        comp = C.Component(40); g = comp.graph
        self.assertEqual([R.c((0, n), g) for n in range(6)], [3, 5, 8, 8, 9, 9])
        for k, n in comp.states(8):
            self.assertEqual(R.F4((k, n), g), {((k + 2) % 4, n + 4)})
            self.assertEqual(R.F2((k, n), g), {((k - 1) % 4, n + 2)})
            self.assertEqual(R.valuation((k, n), g), n)
    def test_eight_automorphisms_only(self):
        comp = C.Component(40)
        for t in range(4):
            self.assertTrue(C.is_automorphism(C.R_map(t), comp, 40))
            self.assertTrue(C.is_automorphism(C.S_map(t), comp, 40))
        ext = C.extensions_from_level0(comp, 10)
        self.assertEqual(sum(v == ("extends", True) for v in ext.values()), 8)
        self.assertEqual(len(ext), 24)

class Orientation(unittest.TestCase):
    def test_no_cross_transitions(self):
        for x in ball(40):
            for eps in (1, -1):
                y = mul((0, eps), x)
                succ = O.L_succ((x, y))
                self.assertEqual(len(succ), len(set(__import__("nesting").successors(x))))
                for u, v in succ:
                    self.assertEqual(O.orient(u, v), eps)
    def test_relational_pair_graph(self):
        for x in ball(12):
            for eps in (1, -1):
                y = mul((0, eps), x)
                self.assertEqual(sorted(O.L_succ((x, y), relational=True)), sorted(O.L_succ((x, y))))
    def test_quarter_turn_recovery(self):
        seen = O.reach(((1, 0), (0, 1)), 100000)
        for x in ball(20):
            self.assertIn((x, mul((0, 1), x)), seen)
            self.assertNotIn((x, mul((0, -1), x)), seen)
    def test_oriented_primes(self):
        seen = O.reach(((1, 0), (0, 1)), 100000)
        for x in ball(10):
            self.assertEqual(O.P_plus(x, lambda t, y: (t, y) in seen), {mul(x, (1, 1))})
    def test_core_extraction(self):
        for x in ball(60):
            self.assertTrue(O.core_reps(x))
        for x in ball(40):
            for u in ((0, 1), (-1, 0)):
                self.assertTrue(O.same_component(x, mul(u, x)))
        self.assertFalse(O.same_component((1, 0), (3, 0)))
        self.assertTrue(O.same_component((3, 0), mul(PI, mul(PI, (3, 0)))))

class Formulas(unittest.TestCase):
    def test_rank(self):
        self.assertEqual(F.qr(F.F4("x", "y")), 20)
        self.assertEqual(F.qr(F.F2("x", "y")), 21)
        for m in (1, 2, 5, 16, 33):
            self.assertEqual(F.qr(F.Fm(m, "x", "y")), 21 + math.ceil(math.log2(m)))
            self.assertEqual(F.qr(F.Fm_chain(m, "x", "y")), 20 + m)

if __name__ == "__main__":
    unittest.main()
