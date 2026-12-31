import unittest
from src.analyze_sip import future_value_sip, required_starting_sip


class SipModelTests(unittest.TestCase):
    def test_zero_return_no_step_up(self):
        self.assertAlmostEqual(future_value_sip(1000, 0, 1, 0), 12000, places=6)

    def test_step_up_increases_corpus(self):
        self.assertGreater(
            future_value_sip(1000, 10, 10, 10),
            future_value_sip(1000, 10, 10, 0),
        )

    def test_required_sip_reaches_target(self):
        sip = required_starting_sip(1_000_000, 10, 10, 5)
        self.assertGreaterEqual(future_value_sip(sip, 10, 10, 5), 1_000_000)
        self.assertLess(future_value_sip(sip * 0.999, 10, 10, 5), 1_000_000)

    def test_zero_target_requires_zero_sip(self):
        self.assertEqual(required_starting_sip(0, 10, 0, 0), 0.0)

    def test_positive_target_requires_positive_horizon(self):
        with self.assertRaisesRegex(ValueError, "Years must be positive"):
            required_starting_sip(100_000, 10, 0, 0)

    def test_negative_target_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Target must be non-negative"):
            required_starting_sip(-1, 10, 5, 0)


if __name__ == "__main__":
    unittest.main()
