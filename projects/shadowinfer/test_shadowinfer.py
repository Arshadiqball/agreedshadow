import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shadowinfer

class ShadowInferTests(unittest.TestCase):
    def test_disagreement_is_shown(self):
        result = shadowinfer.shadow("yes", "no")
        self.assertTrue(result["show"])
        self.assertEqual(result["small"], "no")

    def test_agreement_is_hidden(self):
        self.assertEqual(shadowinfer.shadow("yes", "yes"), {"show": False})

    def test_whitespace_difference_is_shown(self):
        self.assertTrue(shadowinfer.shadow("yes", "yes ").get("show"))

    def test_blank_rejected(self):
        with self.assertRaises(ValueError):
            shadowinfer.shadow(" ", "no")

if __name__ == "__main__":
    unittest.main()
