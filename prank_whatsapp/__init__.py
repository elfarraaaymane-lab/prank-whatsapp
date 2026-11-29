"""prank-whatsapp: A comprehensive toolkit for WhatsApp pranks and simulations."""

__version__ = "1.0.0"

from .read_more import generate_read_more, parse_read_more
from .blank import generate_blank, is_blank_prank, strip_invisible
from .zalgo import zalgo, clean_zalgo
from .flip import flip_text, unflip_text
from .system import (
    fake_deleted_message,
    fake_encryption_notice,
    fake_voice_note,
    fake_blocked_notice,
    fake_security_code_changed,
    fake_missed_call,
    fake_typing_indicator,
    get_system_message,
    list_system_templates,
)
from .flooder import (
    generate_flood_messages,
    generate_pyramid,
    generate_repeated_string,
    estimate_payload_size,
)
from .fake_chat import ChatConversation, ChatMessage
from .wa_link import create_wa_link, create_prank_link, parse_wa_link
from .automation import SenderConfig, MockWhatsAppDriver, MessageDispatcher

__all__ = [
    "__version__",
    "generate_read_more",
    "parse_read_more",
    "generate_blank",
    "is_blank_prank",
    "strip_invisible",
    "zalgo",
    "clean_zalgo",
    "flip_text",
    "unflip_text",
    "fake_deleted_message",
    "fake_encryption_notice",
    "fake_voice_note",
    "fake_blocked_notice",
    "fake_security_code_changed",
    "fake_missed_call",
    "fake_typing_indicator",
    "get_system_message",
    "list_system_templates",
    "generate_flood_messages",
    "generate_pyramid",
    "generate_repeated_string",
    "estimate_payload_size",
    "ChatConversation",
    "ChatMessage",
    "create_wa_link",
    "create_prank_link",
    "parse_wa_link",
    "SenderConfig",
    "MockWhatsAppDriver",
    "MessageDispatcher",
]
