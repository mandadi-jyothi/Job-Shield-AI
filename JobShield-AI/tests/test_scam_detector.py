import unittest
from modules.scam_detector import analyze_offer, find_warning_signals

class ScamDetectorTests(unittest.TestCase):
    def test_registration_fee_is_warning(self):
        result = analyze_offer("Pay a registration fee before interview")
        self.assertIn("advance payment", find_warning_signals("Pay a registration fee"))
        self.assertEqual(result.level, "MEDIUM")

    def test_multiple_signals_raise_high(self):
        text = "Pay interview fee today. Guaranteed job, no interview."
        self.assertEqual(analyze_offer(text).level, "HIGH")

    def test_clean_text_is_not_verified(self):
        result = analyze_offer("Please attend the interview at our office.")
        self.assertEqual(result.level, "LOW")
        self.assertTrue(any("not verification" in item for item in result.advice))

if __name__ == "__main__":
    unittest.main()
