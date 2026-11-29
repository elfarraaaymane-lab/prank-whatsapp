"""Tests for flooder and pattern generator."""

import unittest
from prank_whatsapp.flooder import (
    generate_flood_messages,
    generate_pyramid,
    generate_repeated_string,
    estimate_payload_size,
)


class TestFlooder(unittest.TestCase):
    def test_generate_flood_messages(self):
        msgs = generate_flood_messages("Hello", count=3)
        self.assertEqual(msgs, ["Hello", "Hello", "Hello"])

    def test_generate_flood_messages_numbered(self):
        msgs = generate_flood_messages("Ping", count=3, numbered=True)
        self.assertEqual(msgs, ["1. Ping", "2. Ping", "3. Ping"])

    def test_generate_flood_messages_prefix_suffix(self):
        msgs = generate_flood_messages("Boom", count=2, prefix=">> ", suffix=" <<")
        self.assertEqual(msgs, [">> Boom <<", ">> Boom <<"])

    def test_generate_flood_messages_invalid(self):
        with self.assertRaises(ValueError):
            generate_flood_messages("", count=5)
        with self.assertRaises(ValueError):
            generate_flood_messages("msg", count=0)
        with self.assertRaises(ValueError):
            generate_flood_messages(123, count=5)  # type: ignore

    def test_generate_pyramid(self):
        result = generate_pyramid("CAT")
        expected = "C\nCA\nCAT\nCA\nC"
        self.assertEqual(result, expected)

    def test_generate_pyramid_single_letter(self):
        result = generate_pyramid("A")
        self.assertEqual(result, "A")

    def test_generate_pyramid_invalid(self):
        with self.assertRaises(ValueError):
            generate_pyramid("")
        with self.assertRaises(ValueError):
            generate_pyramid(123)  # type: ignore

    def test_generate_repeated_string(self):
        result = generate_repeated_string("ha", count=3, separator=" ")
        self.assertEqual(result, "ha ha ha")

        comma_result = generate_repeated_string("🍎", count=2, separator=",")
        self.assertEqual(comma_result, "🍎,🍎")

    def test_generate_repeated_string_invalid(self):
        with self.assertRaises(ValueError):
            generate_repeated_string("", count=3)
        with self.assertRaises(ValueError):
            generate_repeated_string("ha", count=0)

    def test_estimate_payload_size(self):
        msgs = ["hello", "world"]
        size = estimate_payload_size(msgs)
        self.assertEqual(size, 10)


if __name__ == "__main__":
    unittest.main()
