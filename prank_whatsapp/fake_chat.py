"""Fake WhatsApp chat generator and exporter."""

from dataclasses import dataclass, field
from datetime import datetime
import json
import re
from typing import List, Optional, Dict, Any


@dataclass
class ChatMessage:
    """Represents a single message inside a WhatsApp chat."""

    sender: str
    text: str
    timestamp: datetime = field(default_factory=datetime.now)
    status: str = "read"  # sent, delivered, read
    is_system: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "sender": self.sender,
            "text": self.text,
            "timestamp": self.timestamp.isoformat(),
            "status": self.status,
            "is_system": self.is_system,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ChatMessage":
        ts = (
            datetime.fromisoformat(data["timestamp"])
            if isinstance(data.get("timestamp"), str)
            else data.get("timestamp", datetime.now())
        )
        return cls(
            sender=data.get("sender", ""),
            text=data.get("text", ""),
            timestamp=ts,
            status=data.get("status", "read"),
            is_system=data.get("is_system", False),
        )


class ChatConversation:
    """Manages a simulated WhatsApp conversation."""

    def __init__(self, title: str = "Chat"):
        self.title = title
        self.messages: List[ChatMessage] = []

    def add_message(
        self,
        sender: str,
        text: str,
        timestamp: Optional[datetime] = None,
        status: str = "read",
        is_system: bool = False,
    ) -> ChatMessage:
        """Add a message to the conversation."""
        if not sender and not is_system:
            raise ValueError("Non-system messages must have a sender")
        if not text:
            raise ValueError("Message text cannot be empty")

        msg = ChatMessage(
            sender=sender,
            text=text,
            timestamp=timestamp or datetime.now(),
            status=status,
            is_system=is_system,
        )
        self.messages.append(msg)
        return msg

    @property
    def participants(self) -> List[str]:
        """Return unique senders in conversation."""
        seen = set()
        res = []
        for m in self.messages:
            if not m.is_system and m.sender not in seen:
                seen.add(m.sender)
                res.append(m.sender)
        return res

    def export_txt(self, style: str = "bracketed") -> str:
        """Export conversation as WhatsApp standard plain-text transcript.

        Args:
            style: 'bracketed' (iOS: [DD/MM/YY, HH:MM:SS] Sender: Message)
                   or 'standard' (Android: DD/MM/YYYY, HH:MM - Sender: Message)

        Returns:
            Plain text chat transcript.
        """
        lines = []
        for m in self.messages:
            if style == "bracketed":
                ts_str = m.timestamp.strftime("%d/%m/%y, %H:%M:%S")
                if m.is_system:
                    lines.append(f"[{ts_str}] {m.text}")
                else:
                    lines.append(f"[{ts_str}] {m.sender}: {m.text}")
            else:
                ts_str = m.timestamp.strftime("%d/%m/%Y, %H:%M")
                if m.is_system:
                    lines.append(f"{ts_str} - {m.text}")
                else:
                    lines.append(f"{ts_str} - {m.sender}: {m.text}")
        return "\n".join(lines)

    @classmethod
    def import_txt(cls, text: str, title: str = "Imported Chat") -> "ChatConversation":
        """Parse exported WhatsApp plain text transcript into a ChatConversation."""
        chat = cls(title=title)
        # Matches [DD/MM/YY, HH:MM:SS] Sender: Message or [DD/MM/YY, HH:MM:SS] System Message
        pattern_bracketed = re.compile(
            r"^\[(\d{1,2}/\d{1,2}/\d{2,4},\s*\d{1,2}:\d{2}(?::\d{2})?)\]\s*(?:([^:]+):\s*)?(.*)$"
        )
        # Matches DD/MM/YYYY, HH:MM - Sender: Message
        pattern_standard = re.compile(
            r"^(\d{1,2}/\d{1,2}/\d{2,4},\s*\d{1,2}:\d{2})\s*-\s*(?:([^:]+):\s*)?(.*)$"
        )

        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue

            m = pattern_bracketed.match(line)
            if m:
                ts_str, sender, content = m.groups()
                # Parse date
                try:
                    ts = datetime.strptime(ts_str.replace(" ", ""), "%d/%m/%y,%H:%M:%S")
                except ValueError:
                    ts = datetime.now()
                is_system = sender is None
                chat.add_message(
                    sender=sender or "System",
                    text=content,
                    timestamp=ts,
                    is_system=is_system,
                )
                continue

            m2 = pattern_standard.match(line)
            if m2:
                ts_str, sender, content = m2.groups()
                try:
                    ts = datetime.strptime(ts_str.replace(" ", ""), "%d/%m/%Y,%H:%M")
                except ValueError:
                    ts = datetime.now()
                is_system = sender is None
                chat.add_message(
                    sender=sender or "System",
                    text=content,
                    timestamp=ts,
                    is_system=is_system,
                )
                continue

            # Fallback if line does not start with timestamp: append to last message or add as system
            if chat.messages:
                chat.messages[-1].text += "\n" + line
            else:
                chat.add_message(sender="System", text=line, is_system=True)

        return chat

    def export_json(self) -> str:
        """Export conversation to JSON string."""
        return json.dumps(
            {
                "title": self.title,
                "messages": [m.to_dict() for m in self.messages],
            },
            indent=2,
        )

    @classmethod
    def from_json(cls, json_str: str) -> "ChatConversation":
        """Reconstruct a ChatConversation from JSON string."""
        data = json.loads(json_str)
        chat = cls(title=data.get("title", "Chat"))
        for m_data in data.get("messages", []):
            chat.messages.append(ChatMessage.from_dict(m_data))
        return chat

    def export_html(self, user_sender: Optional[str] = None) -> str:
        """Export conversation as an HTML page preview styled like WhatsApp Web.

        Args:
            user_sender: The sender name that represents the outgoing / green bubble user.
                         If None, the first participant is treated as user.

        Returns:
            HTML string.
        """
        if not user_sender and self.participants:
            user_sender = self.participants[0]

        html_parts = [
            "<!DOCTYPE html>",
            "<html><head><meta charset='utf-8'>",
            f"<title>{self.title}</title>",
            "<style>",
            "body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #0b141a; color: #e9edef; margin: 0; padding: 20px; }",
            ".chat-box { max-width: 600px; margin: auto; background: #111b21; border-radius: 8px; padding: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.3); }",
            ".chat-header { font-size: 1.2em; font-weight: bold; border-bottom: 1px solid #222e35; padding-bottom: 10px; margin-bottom: 15px; }",
            ".msg { margin: 8px 0; display: flex; flex-direction: column; }",
            ".msg.outgoing { align-items: flex-end; }",
            ".msg.incoming { align-items: flex-start; }",
            ".bubble { max-width: 75%; padding: 8px 12px; border-radius: 8px; position: relative; font-size: 0.95em; word-break: break-word; }",
            ".outgoing .bubble { background: #005c4b; color: #e9edef; }",
            ".incoming .bubble { background: #202c33; color: #e9edef; }",
            ".system-bubble { align-self: center; background: #182229; color: #ffd279; font-size: 0.8em; padding: 5px 12px; border-radius: 6px; margin: 10px 0; text-align: center; }",
            ".sender-name { font-size: 0.75em; color: #53bdeb; margin-bottom: 3px; font-weight: bold; }",
            ".meta { font-size: 0.7em; color: #8696a0; text-align: right; margin-top: 4px; }",
            "</style></head><body>",
            f"<div class='chat-box'><div class='chat-header'>{self.title}</div>",
        ]

        for m in self.messages:
            time_str = m.timestamp.strftime("%H:%M")
            escaped_text = (
                m.text.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\n", "<br>")
            )
            if m.is_system:
                html_parts.append(f"<div class='system-bubble'>{escaped_text}</div>")
            else:
                is_out = m.sender == user_sender
                cls_type = "outgoing" if is_out else "incoming"
                sender_div = (
                    f"<div class='sender-name'>{m.sender}</div>" if not is_out else ""
                )
                html_parts.append(
                    f"<div class='msg {cls_type}'>"
                    f"<div class='bubble'>{sender_div}{escaped_text}"
                    f"<div class='meta'>{time_str}</div></div></div>"
                )

        html_parts.append("</div></body></html>")
        return "\n".join(html_parts)
