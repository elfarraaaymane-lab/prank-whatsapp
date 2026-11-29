"""Tests for prank-whatsapp CLI commands."""

import io
import sys
import unittest
from contextlib import redirect_stdout, redirect_stderr
from prank_whatsapp.cli import main, build_parser


class TestCLI(unittest.TestCase):
    def run_cli(self, args):
        stdout = io.StringIO()
        stderr = io.StringIO()
        try:
            with redirect_stdout(stdout), redirect_stderr(stderr):
                code = main(args)
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 0
        return code, stdout.getvalue(), stderr.getvalue()

    def test_cli_help(self):
        code, out, err = self.run_cli(["--help"])
        self.assertEqual(code, 0)
        self.assertIn("A powerful utility for WhatsApp pranks", out)

    def test_cli_no_args(self):
        code, out, err = self.run_cli([])
        self.assertEqual(code, 0)
        self.assertIn("usage:", out)

    def test_cli_readmore(self):
        code, out, err = self.run_cli(["readmore", "Click", "Here", "--length", "10"])
        self.assertEqual(code, 0)
        self.assertIn("Click", out)
        self.assertIn("Here", out)

    def test_cli_blank(self):
        code, out, err = self.run_cli(["blank", "--length", "5", "--type", "braille"])
        self.assertEqual(code, 0)
        self.assertIn("\u2800" * 5, out)

    def test_cli_zalgo(self):
        code, out, err = self.run_cli(["zalgo", "Horror", "--intensity", "mini", "--seed", "42"])
        self.assertEqual(code, 0)
        self.assertIn("H", out)

    def test_cli_flip(self):
        code, out, err = self.run_cli(["flip", "hello"])
        self.assertEqual(code, 0)
        self.assertIn("ollǝɥ", out)

    def test_cli_flip_no_reverse(self):
        code, out, err = self.run_cli(["flip", "hello", "--no-reverse"])
        self.assertEqual(code, 0)
        self.assertIn("ɥǝllo", out)

    def test_cli_system_deleted(self):
        code, out, err = self.run_cli(["system", "--template", "deleted"])
        self.assertEqual(code, 0)
        self.assertIn("This message was deleted", out)

    def test_cli_system_blocked(self):
        code, out, err = self.run_cli(["system", "--template", "blocked", "--contact", "Dave"])
        self.assertEqual(code, 0)
        self.assertIn("Dave has blocked you", out)

    def test_cli_system_voice_note(self):
        code, out, err = self.run_cli(["system", "--template", "voice_note", "--duration", "60"])
        self.assertEqual(code, 0)
        self.assertIn("1:00", out)

    def test_cli_pyramid(self):
        code, out, err = self.run_cli(["pyramid", "HI"])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "H\nHI\nH")

    def test_cli_flood_dry_run(self):
        code, out, err = self.run_cli(["flood", "Wake", "--count", "3", "--numbered"])
        self.assertEqual(code, 0)
        self.assertIn("[DRY-RUN] Successfully processed 3/3 messages", out)

    def test_cli_link(self):
        code, out, err = self.run_cli(["link", "--phone", "12345", "--text", "Hello"])
        self.assertEqual(code, 0)
        self.assertIn("https://wa.me/12345?text=Hello", out)

    def test_cli_link_with_prank(self):
        code, out, err = self.run_cli(["link", "--phone", "12345", "--prank", "system"])
        self.assertEqual(code, 0)
        self.assertIn("https://wa.me/12345?text=", out)

    def test_cli_fake_chat_txt(self):
        code, out, err = self.run_cli(["fake-chat", "--title", "Test", "--sender", "Sam", "--text", "Yo"])
        self.assertEqual(code, 0)
        self.assertIn("Sam: Yo", out)

    def test_cli_fake_chat_json(self):
        code, out, err = self.run_cli(
            ["fake-chat", "--title", "Test", "--sender", "Sam", "--text", "Yo", "--format", "json"]
        )
        self.assertEqual(code, 0)
        self.assertIn('"sender": "Sam"', out)

    def test_cli_fake_chat_html(self):
        code, out, err = self.run_cli(
            ["fake-chat", "--title", "Test", "--sender", "Sam", "--text", "Yo", "--format", "html"]
        )
        self.assertEqual(code, 0)
        self.assertIn("<!DOCTYPE html>", out)


if __name__ == "__main__":
    unittest.main()
