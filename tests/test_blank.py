"""Tests for blank / invisible message generator."""

import unittest
from prank_whatsapp.blank import (
    generate_blank,
    is_blank_prank,
    strip_invisible,
    CHAR_MAP,
)


class TestBlank(unittest.TestCase):
    def test_generate_blank_default(self):
        result = generate_blank()
        self.assertEqual(len(result), 10)
        self.assertEqual(result, "\u200b" * 10)

    def test_generate_blank_all_types(self):
        for char_type, char in CHAR_MAP.items():
            result = generate_blank(length=5, char_type=char_type)
            self.assertEqual(result, char * 5)

    def test_generate_blank_invalid_type(self):
        with self.assertRaises(ValueError):
            generate_blank(10, char_type="non_existent")

    def test_generate_blank_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_blank(0)
        with self.assertRaises(ValueError):
            generate_blank(-5)
        with self.assertRaises(ValueError):
            generate_blank("ten")  # type: ignore

    def test_is_blank_prank(self):
        self.assertTrue(is_blank_prank("\u200b\u200b\u200b"))
        self.assertTrue(is_blank_prank("\u2800   \u200e\n"))
        self.assertFalse(is_blank_prank("hello \u200b world"))
        self.assertFalse(is_blank_prank(""))
        self.assertFalse(is_blank_prank(123))  # type: ignore

    def test_strip_invisible(self):
        text = "Hello\u200b World\u200e!"
        self.assertEqual(strip_invisible(text), "Hello World!")
        self.assertEqual(strip_invisible("Clean Text"), "Clean Text")

    def test_strip_invisible_type_error(self):
        with self.assertRaises(TypeError):
            strip_invisible(None)  # type: ignore


if __name__ == "__main__":
    unittest.main()
