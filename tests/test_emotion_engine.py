import unittest

from emotion_engine import analyze_text


class EmotionEngineTestCase(unittest.TestCase):
    def test_detects_joy(self):
        result = analyze_text("I am happy, excited, and proud of this project.")
        self.assertTrue(result["success"])
        self.assertEqual(result["top_emotion"], "joy")
        self.assertGreater(result["emotion_scores"]["joy"], 0)

    def test_returns_neutral_when_no_keywords_match(self):
        result = analyze_text("The notebook is on the wooden table near the lamp.")
        self.assertTrue(result["success"])
        self.assertEqual(result["top_emotion"], "neutral")
        self.assertEqual(result["confidence"], 0.0)

    def test_rejects_empty_input(self):
        result = analyze_text("   ")
        self.assertFalse(result["success"])
        self.assertIn("Please enter", result["message"])


if __name__ == "__main__":
    unittest.main()
