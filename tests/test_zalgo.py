"""Tests for Zalgo / glitch text generator."""

import unittest
from prank_whatsapp.zalgo import zalgo, clean_zalgo, INTENSITY_RANGES


class TestZalgo(unittest.TestCase):
    def test_zalgo_reproducibility_with_seed(self):
        text = "WhatsApp Glitch"
        result1 = zalgo(text, seed=42)
        result2 = zalgo(text, seed=42)
        self.assertEqual(result1, result2)

    def test_zalgo_length_growth(self):
        text = "Normal Text"
        glitched = zalgo(text, intensity="medium")
        self.assertGreater(len(glitched), len(text))

    def test_zalgo_all_intensities(self):
        text = "Testing intensity"
        for intensity in INTENSITY_RANGES:
            res = zalgo(text, intensity=intensity, seed=123)
            self.assertIn("T", res)
            self.assertGreaterEqual(len(res), len(text))

    def test_zalgo_directional_flags(self):
        text = "Direction"
        up_only = zalgo(text, up=True, middle=False, down=False, seed=1)
        down_only = zalgo(text, up=False, middle=False, down=True, seed=1)
        self.assertNotEqual(up_only, down_only)

    def test_zalgo_no_directions_error(self):
        with self.assertRaises(ValueError):
            zalgo("text", up=False, middle=False, down=False)

    def test_zalgo_invalid_intensity(self):
        with self.assertRaises(ValueError):
            zalgo("text", intensity="ultra_super_max")

    def test_zalgo_invalid_input(self):
        with self.assertRaises(TypeError):
            zalgo(12345)  # type: ignore

    def test_clean_zalgo(self):
        text = "Prank Call"
        glitched = zalgo(text, intensity="high", seed=99)
        cleaned = clean_zalgo(glitched)
        self.assertEqual(cleaned, text)

    def test_clean_zalgo_plain_text(self):
        text = "Hello World!"
        self.assertEqual(clean_zalgo(text), text)

    def test_clean_zalgo_invalid_input(self):
        with self.assertRaises(TypeError):
            clean_zalgo(None)  # type: ignore


if __name__ == "__main__":
    unittest.main()
