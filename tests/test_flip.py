"""Tests for Upside-down / Flip text generator."""

import unittest
from prank_whatsapp.flip import flip_text, unflip_text


class TestFlip(unittest.TestCase):
    def test_flip_basic_text(self):
        text = "hello"
        flipped = flip_text(text)
        # 'h' -> 'ɥ', 'e' -> 'ǝ', 'l' -> 'l', 'l' -> 'l', 'o' -> 'o', reversed: o l l ǝ ɥ
        self.assertEqual(flipped, "ollǝɥ")

    def test_flip_without_reverse(self):
        text = "hello"
        flipped = flip_text(text, reverse_order=False)
        self.assertEqual(flipped, "ɥǝllo")

    def test_flip_unflip_roundtrip(self):
        # Letters with exact one-to-one mapping in flip map
        samples = ["hello", "test", "flip", "123", "abc?"]
        for s in samples:
            flipped = flip_text(s)
            unflipped = unflip_text(flipped)
            self.assertEqual(unflipped, s)

    def test_flip_unflip_no_reverse(self):
        s = "prank"
        flipped = flip_text(s, reverse_order=False)
        unflipped = unflip_text(flipped, reverse_order=False)
        self.assertEqual(unflipped, s)

    def test_flip_punctuation_and_numbers(self):
        text = "1 + 1 = 2?"
        flipped = flip_text(text)
        self.assertIn("¿", flipped)

    def test_flip_invalid_type(self):
        with self.assertRaises(TypeError):
            flip_text(123)  # type: ignore
        with self.assertRaises(TypeError):
            unflip_text(None)  # type: ignore


if __name__ == "__main__":
    unittest.main()
