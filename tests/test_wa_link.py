"""Tests for WhatsApp link generation and parsing."""

import unittest
from prank_whatsapp.wa_link import (
    clean_phone_number,
    create_wa_link,
    create_prank_link,
    parse_wa_link,
)


class TestWaLink(unittest.TestCase):
    def test_clean_phone_number(self):
        self.assertEqual(clean_phone_number("+1 (555) 123-4567"), "15551234567")
        self.assertEqual(clean_phone_number("  0044 7911 123456  "), "00447911123456")
        self.assertEqual(clean_phone_number(""), "")

    def test_create_wa_link_wa_me(self):
        url = create_wa_link(phone="+1234567890", text="Hello World", format_type="wa.me")
        self.assertTrue(url.startswith("https://wa.me/1234567890?text="))
        self.assertIn("Hello", url)

    def test_create_wa_link_no_phone(self):
        url = create_wa_link(text="Only text", format_type="wa.me")
        self.assertEqual(url, "https://wa.me/?text=Only%20text")

    def test_create_wa_link_api(self):
        url = create_wa_link(phone="12345", text="Hi", format_type="api")
        self.assertEqual(url, "https://api.whatsapp.com/send?phone=12345&text=Hi")

    def test_create_wa_link_web(self):
        url = create_wa_link(phone="12345", text="Hi", format_type="web")
        self.assertEqual(url, "https://web.whatsapp.com/send?phone=12345&text=Hi")

    def test_create_wa_link_invalid_format(self):
        with self.assertRaises(ValueError):
            create_wa_link(format_type="invalid_style")

    def test_create_prank_link_read_more(self):
        url = create_prank_link(
            phone="123456",
            prank_type="read_more",
            teaser="Hey",
            reveal="Gotcha!",
            padding_length=50,
        )
        self.assertTrue(url.startswith("https://wa.me/123456?text="))

    def test_create_prank_link_blank(self):
        url = create_prank_link(phone="123456", prank_type="blank", length=5)
        self.assertTrue(url.startswith("https://wa.me/123456?text="))

    def test_create_prank_link_zalgo(self):
        url = create_prank_link(phone="123456", prank_type="zalgo", text="test")
        self.assertTrue(url.startswith("https://wa.me/123456?text="))

    def test_create_prank_link_flip(self):
        url = create_prank_link(phone="123456", prank_type="flip", text="hello")
        self.assertTrue(url.startswith("https://wa.me/123456?text="))

    def test_create_prank_link_system(self):
        url = create_prank_link(phone="123456", prank_type="system", template="deleted")
        self.assertTrue(url.startswith("https://wa.me/123456?text="))

    def test_create_prank_link_invalid_type(self):
        with self.assertRaises(ValueError):
            create_prank_link(phone="123456", prank_type="non_existent")

    def test_parse_wa_link(self):
        url = "https://wa.me/1234567890?text=Hello%20Friend"
        parsed = parse_wa_link(url)
        self.assertEqual(parsed["phone"], "1234567890")
        self.assertEqual(parsed["text"], "Hello Friend")
        self.assertEqual(parsed["format_type"], "wa.me")

    def test_parse_api_link(self):
        url = "https://api.whatsapp.com/send?phone=9876543210&text=Test%20Message"
        parsed = parse_wa_link(url)
        self.assertEqual(parsed["phone"], "9876543210")
        self.assertEqual(parsed["text"], "Test Message")
        self.assertEqual(parsed["format_type"], "api")


if __name__ == "__main__":
    unittest.main()
