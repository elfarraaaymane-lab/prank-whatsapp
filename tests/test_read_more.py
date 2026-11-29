"""Tests for Read More prank generator."""

import unittest
from prank_whatsapp.read_more import (
    generate_read_more,
    parse_read_more,
    DEFAULT_READ_MORE_CHAR,
    DEFAULT_PADDING_LENGTH,
)


class TestReadMore(unittest.TestCase):
    def test_default_generation(self):
        teaser = "Important News"
        reveal = "April Fools!"
        result = generate_read_more(teaser, reveal)

        self.assertTrue(result.startswith(teaser))
        self.assertTrue(result.endswith(reveal))
        self.assertIn(DEFAULT_READ_MORE_CHAR * DEFAULT_PADDING_LENGTH, result)

    def test_custom_padding_and_char(self):
        teaser = "Hey"
        reveal = "Boo"
        custom_char = "\u200b"
        result = generate_read_more(teaser, reveal, padding_length=50, char=custom_char)

        self.assertEqual(result, f"Hey{custom_char * 50}\n\nBoo")

    def test_parse_read_more_success(self):
        teaser = "Guess what?"
        reveal = "Chicken butt!"
        msg = generate_read_more(teaser, reveal, padding_length=100)
        parsed_teaser, parsed_reveal = parse_read_more(msg)

        self.assertEqual(parsed_teaser, teaser)
        self.assertEqual(parsed_reveal, reveal)

    def test_parse_read_more_custom_char(self):
        msg = f"Look\u200b\u200b\u200b\n\nBehind you"
        parsed_teaser, parsed_reveal = parse_read_more(msg, char="\u200b")
        self.assertEqual(parsed_teaser, "Look")
        self.assertEqual(parsed_reveal, "Behind you")

    def test_parse_read_more_invalid_raises(self):
        with self.assertRaises(ValueError):
            parse_read_more("Plain message with no separator")

    def test_generate_invalid_inputs(self):
        with self.assertRaises(TypeError):
            generate_read_more(123, "reveal")  # type: ignore
        with self.assertRaises(TypeError):
            generate_read_more("teaser", 456)  # type: ignore
        with self.assertRaises(ValueError):
            generate_read_more("teaser", "reveal", padding_length=0)
        with self.assertRaises(ValueError):
            generate_read_more("teaser", "reveal", char="")


if __name__ == "__main__":
    unittest.main()
