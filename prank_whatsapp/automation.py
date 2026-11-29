"""WhatsApp simulation and message automation dispatcher."""

import time
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class SenderConfig:
    """Configuration for message dispatching."""

    delay: float = 0.05
    dry_run: bool = True
    max_messages: int = 100
    verbose: bool = False


@dataclass
class SentRecord:
    """Record of an automated dispatch attempt."""

    recipient: str
    message: str
    timestamp: float
    success: bool
    error: Optional[str] = None


class MockWhatsAppDriver:
    """Simulated WhatsApp driver for safe automation, dry-runs, and testing."""

    def __init__(self, simulate_failure_after: Optional[int] = None):
        self.sent_messages: List[SentRecord] = []
        self.is_connected: bool = True
        self.simulate_failure_after = simulate_failure_after

    def connect(self) -> bool:
        self.is_connected = True
        return True

    def disconnect(self) -> None:
        self.is_connected = False

    def send_message(self, recipient: str, text: str) -> bool:
        """Send message using mock driver."""
        if not self.is_connected:
            raise ConnectionError("Driver is not connected to WhatsApp")

        if (
            self.simulate_failure_after is not None
            and len(self.sent_messages) >= self.simulate_failure_after
        ):
            record = SentRecord(
                recipient=recipient,
                message=text,
                timestamp=time.time(),
                success=False,
                error="Simulated network failure",
            )
            self.sent_messages.append(record)
            raise RuntimeError("Simulated network failure")

        record = SentRecord(
            recipient=recipient,
            message=text,
            timestamp=time.time(),
            success=True,
            error=None,
        )
        self.sent_messages.append(record)
        return True

    def clear(self) -> None:
        self.sent_messages.clear()


class MessageDispatcher:
    """Handles dispatching message bursts safely with rate control and dry-run support."""

    def __init__(
        self,
        driver: Optional[MockWhatsAppDriver] = None,
        config: Optional[SenderConfig] = None,
    ):
        self.config = config or SenderConfig()
        self.driver = driver or MockWhatsAppDriver()
        self.history: List[SentRecord] = []

    def dispatch(
        self,
        recipient: str,
        messages: List[str],
        sleep_fn: Any = time.sleep,
    ) -> Dict[str, Any]:
        """Dispatch a list of messages to a recipient.

        Args:
            recipient: Phone number or contact name.
            messages: List of message strings to send.
            sleep_fn: Sleep function (overridable for testing).

        Returns:
            Dict containing summary of sent count, failed count, and dry_run status.

        Raises:
            ValueError: If message count exceeds max_messages.
        """
        if len(messages) > self.config.max_messages:
            raise ValueError(
                f"Payload has {len(messages)} messages, exceeding max_messages ({self.config.max_messages})"
            )

        sent_count = 0
        failed_count = 0
        errors: List[str] = []

        for idx, msg in enumerate(messages):
            if self.config.dry_run:
                # Dry run mode: record without real dispatch
                rec = SentRecord(
                    recipient=recipient,
                    message=msg,
                    timestamp=time.time(),
                    success=True,
                    error="DRY_RUN",
                )
                self.history.append(rec)
                sent_count += 1
            else:
                try:
                    self.driver.send_message(recipient, msg)
                    rec = SentRecord(
                        recipient=recipient,
                        message=msg,
                        timestamp=time.time(),
                        success=True,
                    )
                    self.history.append(rec)
                    sent_count += 1
                except Exception as e:
                    failed_count += 1
                    err_msg = str(e)
                    errors.append(err_msg)
                    rec = SentRecord(
                        recipient=recipient,
                        message=msg,
                        timestamp=time.time(),
                        success=False,
                        error=err_msg,
                    )
                    self.history.append(rec)
                    break

            if idx < len(messages) - 1 and self.config.delay > 0:
                sleep_fn(self.config.delay)

        return {
            "recipient": recipient,
            "total_requested": len(messages),
            "sent_count": sent_count,
            "failed_count": failed_count,
            "dry_run": self.config.dry_run,
            "errors": errors,
        }
