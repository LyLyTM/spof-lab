import unittest
from fractions import Fraction as F
import spof_lab as s


class TestSpof(unittest.TestCase):
    def test_scale(self):
        self.assertEqual(s.agents_total(), 23)
        self.assertEqual(s.trajectories(), 23 * 64)

    def test_trap_width(self):
        self.assertEqual(s.trap_width_pp(), F(6, 5))
        self.assertAlmostEqual(float(s.trap_relative_spread()), 0.0212, places=4)

    def test_frontier_spread_share(self):
        self.assertEqual(s.as_capital_share(s.FRONTIER_SPREAD_K), F(2188, 2800))
        self.assertAlmostEqual(float(s.as_capital_share(s.FRONTIER_SPREAD_K)), 0.7814, places=4)

    def test_bayes(self):
        self.assertAlmostEqual(float(s.as_capital_share(s.BAYES_VS_RULE_K)), 0.2707, places=4)
        self.assertEqual(s.bayes_beat_share(), F(9, 11))

    def test_perplexity_readings(self):
        gain, level_gain = s.perplexity_readings()
        self.assertEqual(gain - level_gain, s.CAPITAL_K)
        self.assertAlmostEqual(float(s.as_capital_share(gain)), 1.3775, places=4)
        self.assertAlmostEqual(float(s.as_capital_share(level_gain)), 0.3775, places=4)

    def test_implied_costs(self):
        self.assertEqual(s.implied_api_cost(138), F(5106, 100))
        self.assertEqual(s.implied_api_cost(50), F(37, 2))
        self.assertEqual(s.implied_api_cost(78), F(1443, 50))

    def test_cost_per_world(self):
        self.assertEqual(s.api_cost_per_world(), F(37, 6400))
        self.assertAlmostEqual(float(s.api_cost_per_world(138)), 0.7978, places=4)

    def test_rounding_range(self):
        lo, hi = s.gemini_cost_rounding_range()
        self.assertLess(lo, s.implied_api_cost(138))
        self.assertLess(s.implied_api_cost(138), hi)
        self.assertAlmostEqual(float(lo), 50.19, places=2)
        self.assertAlmostEqual(float(hi), 51.94, places=2)

    def test_simulated_per_real(self):
        self.assertAlmostEqual(float(s.simulated_per_real_dollar()), 1042432.43, places=2)

    def test_se_and_t(self):
        self.assertEqual(s.mean_se(280), 35.0)
        self.assertAlmostEqual(s.t_stat(s.FRONTIER_SPREAD_K, 280), 6.25, places=2)
        self.assertAlmostEqual(s.max_sd_diff_for_t(s.FRONTIER_SPREAD_K), 875.2, places=1)


if __name__ == "__main__":
    unittest.main()
