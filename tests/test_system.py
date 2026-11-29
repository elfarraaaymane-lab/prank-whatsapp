"""Tests for WhatsApp fake system message templates."""

import unittest
from prank_whatsapp.system import (
    fake_deleted_message,
    fake_encryption_notice,
    fake_voice_note,
    fake_blocked_notice,
    fake_security_code_changed,
    fake_missed_call,
    fake_typing_indicator,
    list_system_templates,
    get_system_message,
)


class TestSystemMessages(unittest.TestCase):
    def test_fake_deleted_message(self):
        msg_with_icon = fake_deleted_message(prefix_icon=True)
        self.assertIn("This message was deleted", msg_with_icon)
        self.assertIn("🚫", msg_with_icon)

        msg_without_icon = fake_deleted_message(prefix_icon=False)
        self.assertEqual(msg_without_icon, "_This message was deleted_")

    def test_fake_encryption_notice(self):
        msg = fake_encryption_notice()
        self.assertTrue(msg.startswith("🔒"))
        self.assertIn("end-to-end encrypted", msg)

    def test_fake_voice_note(self):
        vn = fake_voice_note(duration_seconds=90, progress_percent=50, listened=False)
        self.assertIn("▶", vn)
        self.assertIn("1:30", vn)
        self.assertIn("🔘", vn)

        vn_listened = fake_voice_note(duration_seconds=15, listened=True)
        self.assertIn("🔊", vn_listened)
        self.assertIn("0:15", vn_listened)

    def test_fake_voice_note_invalid_duration(self):
        with self.assertRaises(ValueError):
            fake_voice_note(duration_seconds=-10)

    def test_fake_blocked_notice(self):
        notice = fake_blocked_notice("Alice")
        self.assertIn("Alice", notice)
        self.assertIn("blocked", notice)

    def test_fake_security_code_changed(self):
        notice = fake_security_code_changed("Bob")
        self.assertIn("Bob", notice)
        self.assertIn("security code", notice)

    def test_fake_missed_call(self):
        single_voice = fake_missed_call(call_type="voice", count=1)
        self.assertEqual(single_voice, "📞 Missed voice call")

        multi_voice = fake_missed_call(call_type="voice", count=3)
        self.assertEqual(multi_voice, "📞 Missed voice calls (3)")

        video = fake_missed_call(call_type="video", count=1)
        self.assertEqual(video, "📹 Missed video call")

        with self.assertRaises(ValueError):
            fake_missed_call(count=0)

    def test_fake_typing_indicator(self):
        self.assertIn("typing", fake_typing_indicator())

    def test_list_templates(self):
        templates = list_system_templates()
        self.assertIn("deleted", templates)
        self.assertIn("encryption", templates)
        self.assertIn("voice_note", templates)
        self.assertIn("blocked", templates)

    def test_get_system_message(self):
        msg = get_system_message("deleted")
        self.assertIn("This message was deleted", msg)

        custom = get_system_message("blocked", contact="John")
        self.assertIn("John", custom)

    def test_get_system_message_unknown_key(self):
        with self.assertRaises(KeyError):
            get_system_message("unknown_template_name")


if __name__ == "__main__":
    unittest.main()
