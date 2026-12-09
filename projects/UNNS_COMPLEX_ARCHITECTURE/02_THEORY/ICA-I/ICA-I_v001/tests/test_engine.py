import math, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from gaussian import UNITS, ONE, add, mul, norm, div, power, ball, divisors
from nesting import successors, predecessors, step
from histories import down, up, history, replay, unit_history_k
from degrees import out_degree, in_degree, coincidences
from recurrence import shortest_cycle, two_cycle_certificate
from symmetry import dihedral, common_predecessors, common_successors
from regimes import DYADIC, odd_part, is_two_power_label, successors_in

class Engine(unittest.TestCase):
    def test_edges_are_dual(self):
        for k in (2, 3, 4):
            for z in ball(60):
                for s in successors(z, k):
                    self.assertIn(z, predecessors(s, k))
                for p in predecessors(z, k):
                    self.assertIn(z, successors(p, k))

    def test_degree_formulas(self):
        for k in range(2, 8):
            for z in ball(200) + [(64, 0), (120, 0), (0, 216), (625, 0)]:
                self.assertEqual(out_degree(z, k), len(successors(z, k)))
                self.assertEqual(in_degree(z, k), len(predecessors(z, k)))

    def test_coincidences(self):
        for k in range(2, 20):
            expect = {2: [((0, -1), (0, 1))], 3: [((-1, -1), (-1, 1))]}.get(k % 4, [])
            self.assertEqual(coincidences(k), expect)

    def test_constructive_histories(self):
        for z in ball(1500):
            h = down(z)
            states = replay(z, h)
            self.assertEqual(norm(states[-1]), 1)
            self.assertLessEqual(len(h), norm(z) - 1)
            if norm(z) > 1:
                self.assertLessEqual(max(map(norm, states)),
                                     norm(z) ** ((math.log2(norm(z)) + 3) / 2) + 1e-6)
            u = up(z)
            e = replay(ONE, u)[-1]
            self.assertIn(e, [mul(x, z) for x in UNITS])
            self.assertLessEqual(len(u), 3 * norm(z))
        for z in ball(30):
            for w in ball(30):
                h = history(z, w)
                self.assertEqual(replay(z, h)[-1], w)
                self.assertLessEqual(len(h), norm(z) + 3 * norm(w) + 3)

    def test_unit_history_all_k(self):
        for k in range(2, 15):
            self.assertEqual(replay(ONE, unit_history_k(k), k)[-1], (0, 1))

    def test_recurrence(self):
        self.assertEqual(shortest_cycle(ONE), 3)
        self.assertEqual(two_cycle_certificate(), [((0, 0), [])])

    def test_dihedral(self):
        maps = dihedral()
        for k in (2, 3):
            for z in ball(50):
                for g in maps:
                    self.assertEqual({g(s) for s in successors(z, k)}, successors(g(z), k))

    def test_uniqueness_theorems(self):
        for w in ball(300):
            if norm(w) > 1:
                self.assertEqual(common_predecessors(w), {w})
                self.assertEqual(common_successors(w), {mul(w, w)})

    def test_regimes(self):
        for k in (2, 3):
            for z in ball(60):
                for t in successors_in(z, lambda N: N in DYADIC, k).values():
                    self.assertEqual(odd_part(t), odd_part(z))
                for N, t in successors_in(z, is_two_power_label, k).items():
                    self.assertIsNotNone(div(t, odd_part(z)))
        for z in ball(80):
            for N, t in successors_in(z, lambda N: N[0] >= 0, 2).items():
                self.assertGreaterEqual(norm(t), 4 * norm(z))
            for N, t in successors_in(z, lambda N: div(N, (1, 1)) is not None, 2).items():
                v = lambda x: dict(__import__("gaussian").factor(x)).get((1, 1), 0)
                self.assertEqual(v(t), v(z) - v(N))

if __name__ == "__main__":
    unittest.main()
