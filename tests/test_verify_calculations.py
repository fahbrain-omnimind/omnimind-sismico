import unittest
from verify_calculations import (
    bayesian_ppv,
    cmt_regime_index,
    poisson_prior,
    stress_accumulation_index,
    verify_math_invariants,
    verify_snapshots,
)


class TestSeismicMetrics(unittest.TestCase):
    def test_poisson_prior_bounds(self):
        self.assertEqual(poisson_prior(0.0, 30.0), 0.0)
        p_extreme = poisson_prior(8.36, 30.0)
        self.assertGreater(p_extreme, 0.0)
        self.assertLess(p_extreme, 1.0)

    def test_bayesian_ppv_never_exceeds_100(self):
        ppv = bayesian_ppv(8.36, 0.3627, 0.8250, 30.0)
        self.assertGreaterEqual(ppv, 0.0)
        self.assertLessEqual(ppv, 100.0)

    def test_sai_and_cri(self):
        sai = stress_accumulation_index(2.0, 1.0, 0.5, 4, 2.0)
        self.assertGreater(sai, 0.0)
        self.assertEqual(stress_accumulation_index(2.0, 1.0, 0.5, 0, 2.0), 0.0)
        self.assertEqual(cmt_regime_index(0, 0), 0.0)
        self.assertGreater(cmt_regime_index(3, 1), 2.0)

    def test_snapshots_integrity(self):
        verify_math_invariants()
        self.assertEqual(verify_snapshots(), [])


if __name__ == "__main__":
    unittest.main()
