"""Tests for mock driver and message automation dispatcher."""

import unittest
from prank_whatsapp.automation import (
    SenderConfig,
    MockWhatsAppDriver,
    MessageDispatcher,
)


class TestAutomation(unittest.TestCase):
    def test_mock_driver_send(self):
        driver = MockWhatsAppDriver()
        driver.send_message("+123456", "Hello")
        self.assertEqual(len(driver.sent_messages), 1)
        self.assertEqual(driver.sent_messages[0].recipient, "+123456")
        self.assertEqual(driver.sent_messages[0].message, "Hello")
        self.assertTrue(driver.sent_messages[0].success)

    def test_mock_driver_disconnect(self):
        driver = MockWhatsAppDriver()
        driver.disconnect()
        with self.assertRaises(ConnectionError):
            driver.send_message("+123456", "Test")

    def test_mock_driver_simulated_failure(self):
        driver = MockWhatsAppDriver(simulate_failure_after=2)
        driver.send_message("+123", "Msg 1")
        driver.send_message("+123", "Msg 2")
        with self.assertRaises(RuntimeError):
            driver.send_message("+123", "Msg 3")

    def test_dispatcher_dry_run(self):
        driver = MockWhatsAppDriver()
        config = SenderConfig(dry_run=True, delay=0.0)
        dispatcher = MessageDispatcher(driver, config=config)

        sleep_calls = []
        result = dispatcher.dispatch(
            "+123456",
            ["A", "B", "C"],
            sleep_fn=lambda t: sleep_calls.append(t),
        )

        self.assertTrue(result["dry_run"])
        self.assertEqual(result["sent_count"], 3)
        self.assertEqual(result["failed_count"], 0)
        # In dry-run, driver itself is not called
        self.assertEqual(len(driver.sent_messages), 0)
        self.assertEqual(len(dispatcher.history), 3)

    def test_dispatcher_live_run(self):
        driver = MockWhatsAppDriver()
        config = SenderConfig(dry_run=False, delay=0.01)
        dispatcher = MessageDispatcher(driver, config=config)

        sleep_calls = []
        result = dispatcher.dispatch(
            "+987654",
            ["Msg 1", "Msg 2"],
            sleep_fn=lambda t: sleep_calls.append(t),
        )

        self.assertFalse(result["dry_run"])
        self.assertEqual(result["sent_count"], 2)
        self.assertEqual(len(driver.sent_messages), 2)
        self.assertEqual(len(sleep_calls), 1)  # 1 delay between 2 messages

    def test_dispatcher_max_messages_exceeded(self):
        config = SenderConfig(max_messages=3)
        dispatcher = MessageDispatcher(config=config)
        with self.assertRaises(ValueError):
            dispatcher.dispatch("+123", ["1", "2", "3", "4"])

    def test_dispatcher_driver_failure_handled(self):
        driver = MockWhatsAppDriver(simulate_failure_after=1)
        config = SenderConfig(dry_run=False, delay=0.0)
        dispatcher = MessageDispatcher(driver, config=config)

        result = dispatcher.dispatch("+123", ["Msg 1", "Msg 2", "Msg 3"])
        self.assertEqual(result["sent_count"], 1)
        self.assertEqual(result["failed_count"], 1)
        self.assertIn("Simulated network failure", result["errors"][0])


if __name__ == "__main__":
    unittest.main()
