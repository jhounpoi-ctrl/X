import unittest
from rewriter import rewrite_prompt, analyze_prompt

class Tests(unittest.TestCase):
    def test_keeps_original(self):
        self.assertIn("Buat ringkasan", rewrite_prompt("Buat ringkasan artikel."))

    def test_rejects_empty(self):
        with self.assertRaises(ValueError):
            rewrite_prompt(" ")

    def test_analyze_empty(self):
        self.assertGreater(len(analyze_prompt("").get("suggestions")), 0)

if __name__ == "__main__":
    unittest.main()
