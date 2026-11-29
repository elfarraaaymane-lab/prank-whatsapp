"""Tests for fake WhatsApp chat simulator."""

import unittest
from datetime import datetime
from prank_whatsapp.fake_chat import ChatConversation, ChatMessage


class TestFakeChat(unittest.TestCase):
    def setUp(self):
        self.chat = ChatConversation(title="Prank Group")

    def test_add_message(self):
        ts = datetime(2026, 1, 1, 10, 0, 0)
        msg = self.chat.add_message("Alice", "Hello there!", timestamp=ts)
        self.assertEqual(len(self.chat.messages), 1)
        self.assertEqual(msg.sender, "Alice")
        self.assertEqual(msg.text, "Hello there!")
        self.assertEqual(msg.timestamp, ts)

    def test_participants(self):
        self.chat.add_message("Alice", "One")
        self.chat.add_message("Bob", "Two")
        self.chat.add_message("Alice", "Three")
        self.chat.add_message("System", "Left group", is_system=True)

        self.assertEqual(self.chat.participants, ["Alice", "Bob"])

    def test_add_message_validation(self):
        with self.assertRaises(ValueError):
            self.chat.add_message("", "No sender", is_system=False)
        with self.assertRaises(ValueError):
            self.chat.add_message("Alice", "")

    def test_export_txt_bracketed(self):
        ts = datetime(2026, 1, 1, 10, 30, 45)
        self.chat.add_message("Alice", "Hi", timestamp=ts)
        self.chat.add_message("", "Encryption notice", timestamp=ts, is_system=True)

        exported = self.chat.export_txt(style="bracketed")
        expected_lines = [
            "[01/01/26, 10:30:45] Alice: Hi",
            "[01/01/26, 10:30:45] Encryption notice",
        ]
        self.assertEqual(exported.splitlines(), expected_lines)

    def test_export_txt_standard(self):
        ts = datetime(2026, 1, 1, 10, 30)
        self.chat.add_message("Bob", "Hey", timestamp=ts)
        exported = self.chat.export_txt(style="standard")
        self.assertIn("01/01/2026, 10:30 - Bob: Hey", exported)

    def test_import_txt_bracketed(self):
        transcript = (
            "[01/01/26, 12:00:00] Alice: Did you see this?\n"
            "[01/01/26, 12:01:00] Bob: See what?\n"
            "[01/01/26, 12:02:00] System security notification\n"
        )
        chat = ChatConversation.import_txt(transcript, title="Imported")
        self.assertEqual(len(chat.messages), 3)
        self.assertEqual(chat.messages[0].sender, "Alice")
        self.assertEqual(chat.messages[0].text, "Did you see this?")
        self.assertEqual(chat.messages[1].sender, "Bob")
        self.assertEqual(chat.messages[2].is_system, True)

    def test_import_txt_standard(self):
        transcript = (
            "01/01/2026, 12:00 - Alice: Hello\n"
            "01/01/2026, 12:05 - Bob: Hi\n"
        )
        chat = ChatConversation.import_txt(transcript)
        self.assertEqual(len(chat.messages), 2)
        self.assertEqual(chat.messages[0].sender, "Alice")
        self.assertEqual(chat.messages[1].sender, "Bob")

    def test_export_import_json(self):
        self.chat.add_message("Charlie", "JSON Test")
        json_str = self.chat.export_json()
        restored = ChatConversation.from_json(json_str)

        self.assertEqual(restored.title, self.chat.title)
        self.assertEqual(len(restored.messages), 1)
        self.assertEqual(restored.messages[0].sender, "Charlie")
        self.assertEqual(restored.messages[0].text, "JSON Test")

    def test_export_html(self):
        self.chat.add_message("Alice", "Outgoing message")
        self.chat.add_message("Bob", "Incoming message")
        self.chat.add_message("", "System event", is_system=True)

        html = self.chat.export_html(user_sender="Alice")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("outgoing", html)
        self.assertIn("incoming", html)
        self.assertIn("Outgoing message", html)
        self.assertIn("Incoming message", html)
        self.assertIn("System event", html)


if __name__ == "__main__":
    unittest.main()
