"""Fake WhatsApp system messages and mock notification generators."""

import inspect
from typing import List, Dict, Any, Callable


def fake_deleted_message(prefix_icon: bool = True) -> str:
    """Generate a fake WhatsApp deleted message text.

    Args:
        prefix_icon: Include a trash/stop icon if True.

    Returns:
        String simulating a deleted message.
    """
    if prefix_icon:
        return "_🚫 This message was deleted_"
    return "_This message was deleted_"


def fake_encryption_notice() -> str:
    """Generate WhatsApp's end-to-end encryption security banner text."""
    return (
        "🔒 Messages and calls are end-to-end encrypted. "
        "No one outside of this chat, not even WhatsApp, can read or listen to them."
    )


def fake_voice_note(
    duration_seconds: int = 42,
    progress_percent: int = 30,
    listened: bool = False,
) -> str:
    """Generate a realistic mock WhatsApp voice message text bar.

    Args:
        duration_seconds: Total duration of simulated voice note in seconds.
        progress_percent: Playback progress (0 to 100).
        listened: If True, uses blue listened indicators.

    Returns:
        Visual text representation of a voice note.
    """
    if duration_seconds < 0:
        raise ValueError("duration_seconds cannot be negative")
    progress_percent = max(0, min(100, progress_percent))

    minutes = duration_seconds // 60
    seconds = duration_seconds % 60
    time_str = f"{minutes}:{seconds:02d}"

    total_bars = 16
    knob_pos = int((progress_percent / 100) * (total_bars - 1))

    bar = []
    for i in range(total_bars):
        if i == knob_pos:
            bar.append("🔘")
        elif i < knob_pos:
            bar.append("━")
        else:
            bar.append("─")

    bar_str = "".join(bar)
    play_icon = "▶" if not listened else "🔊"
    return f"{play_icon} {bar_str} {time_str}"


def fake_blocked_notice(contact: str = "This contact") -> str:
    """Generate a mock blocked contact notice."""
    return f"🚫 {contact} has blocked you. You can no longer send messages to this chat."


def fake_security_code_changed(contact: str = "Contact") -> str:
    """Generate a fake security code change notice."""
    return (
        f"Your security code with {contact} changed. "
        "Tap to verify new security code."
    )


def fake_missed_call(call_type: str = "voice", count: int = 1) -> str:
    """Generate a fake missed voice or video call notice.

    Args:
        call_type: 'voice' or 'video'.
        count: Number of missed calls.

    Returns:
        Formatted notification text.
    """
    if count < 1:
        raise ValueError("count must be >= 1")

    icon = "📞" if call_type.lower() == "voice" else "📹"
    label = "voice" if call_type.lower() == "voice" else "video"

    if count == 1:
        return f"{icon} Missed {label} call"
    return f"{icon} Missed {label} calls ({count})"


def fake_typing_indicator() -> str:
    """Generate a fake WhatsApp typing indicator string."""
    return "✍️ typing..."


TEMPLATES: Dict[str, Callable[..., str]] = {
    "deleted": fake_deleted_message,
    "encryption": fake_encryption_notice,
    "voice_note": fake_voice_note,
    "blocked": fake_blocked_notice,
    "security_code": fake_security_code_changed,
    "missed_call": fake_missed_call,
    "typing": fake_typing_indicator,
}


def list_system_templates() -> List[str]:
    """Return available system message template names."""
    return sorted(list(TEMPLATES.keys()))


def get_system_message(template_name: str, **kwargs: Any) -> str:
    """Retrieve and format a system prank message by template name.

    Args:
        template_name: One of the registered template names.
        **kwargs: Arguments forwarded to the template function.

    Returns:
        Formatted system prank text.

    Raises:
        KeyError: If template_name is not registered.
    """
    if template_name not in TEMPLATES:
        valid = ", ".join(repr(k) for k in list_system_templates())
        raise KeyError(f"Template '{template_name}' not found. Valid templates: {valid}")

    fn = TEMPLATES[template_name]
    sig = inspect.signature(fn)
    accepted_params = {
        k: v
        for k, v in kwargs.items()
        if k in sig.parameters
        or any(p.kind == inspect.Parameter.VAR_KEYWORD for p in sig.parameters.values())
    }
    return fn(**accepted_params)
