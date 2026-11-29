"""WhatsApp direct URL / prank link generator and parser."""

import urllib.parse
import re
from typing import Dict, Any

from .read_more import generate_read_more
from .blank import generate_blank
from .zalgo import zalgo
from .flip import flip_text
from .system import get_system_message


def clean_phone_number(phone: str) -> str:
    """Normalize phone number by stripping spaces, symbols, and leading zeroes/plus.

    Args:
        phone: Raw phone number string.

    Returns:
        Clean digits-only string.
    """
    if not phone:
        return ""
    # Remove everything except digits
    digits = re.sub(r"[^\d]", "", phone)
    return digits


def create_wa_link(
    phone: str = "",
    text: str = "",
    format_type: str = "wa.me",
) -> str:
    """Generate a WhatsApp click-to-chat URL with pre-filled message text.

    Args:
        phone: Phone number (international format, with or without '+').
        text: Pre-filled message body.
        format_type: 'wa.me', 'api', or 'web'.

    Returns:
        Formatted WhatsApp URL.

    Raises:
        ValueError: If format_type is invalid.
    """
    cleaned_phone = clean_phone_number(phone)
    encoded_text = urllib.parse.quote(text, safe="")

    if format_type == "wa.me":
        if cleaned_phone:
            url = f"https://wa.me/{cleaned_phone}"
            if encoded_text:
                url += f"?text={encoded_text}"
        else:
            url = f"https://wa.me/?text={encoded_text}" if encoded_text else "https://wa.me/"
    elif format_type == "api":
        params = []
        if cleaned_phone:
            params.append(f"phone={cleaned_phone}")
        if encoded_text:
            params.append(f"text={encoded_text}")
        query = "&".join(params)
        url = f"https://api.whatsapp.com/send" + (f"?{query}" if query else "")
    elif format_type == "web":
        params = []
        if cleaned_phone:
            params.append(f"phone={cleaned_phone}")
        if encoded_text:
            params.append(f"text={encoded_text}")
        query = "&".join(params)
        url = f"https://web.whatsapp.com/send" + (f"?{query}" if query else "")
    else:
        raise ValueError(
            f"Invalid format_type: '{format_type}'. Must be 'wa.me', 'api', or 'web'."
        )

    return url


def create_prank_link(
    phone: str,
    prank_type: str,
    format_type: str = "wa.me",
    **kwargs: Any,
) -> str:
    """Generate a WhatsApp link with a generated prank payload.

    Args:
        phone: Target phone number.
        prank_type: 'read_more', 'blank', 'zalgo', 'flip', or 'system'.
        format_type: Link style ('wa.me', 'api', 'web').
        **kwargs: Arguments specific to the prank type.

    Returns:
        Direct WhatsApp prank URL.

    Raises:
        ValueError: If prank_type is unrecognized.
    """
    if prank_type == "read_more":
        teaser = kwargs.get("teaser", "Surprise!")
        reveal = kwargs.get("reveal", "Pranked! 😂")
        length = kwargs.get("padding_length", 3000)
        payload = generate_read_more(teaser=teaser, reveal=reveal, padding_length=length)
    elif prank_type == "blank":
        length = kwargs.get("length", 20)
        char_type = kwargs.get("char_type", "zero_width")
        payload = generate_blank(length=length, char_type=char_type)
    elif prank_type == "zalgo":
        text = kwargs.get("text", "Glitch")
        intensity = kwargs.get("intensity", "medium")
        payload = zalgo(text=text, intensity=intensity)
    elif prank_type == "flip":
        text = kwargs.get("text", "Upside Down")
        payload = flip_text(text)
    elif prank_type == "system":
        system_kwargs = dict(kwargs)
        template = system_kwargs.pop("template", "deleted")
        payload = get_system_message(template, **system_kwargs)
    else:
        raise ValueError(f"Unknown prank_type: '{prank_type}'")

    return create_wa_link(phone=phone, text=payload, format_type=format_type)


def parse_wa_link(url: str) -> Dict[str, str]:
    """Parse a WhatsApp URL to extract phone and text.

    Args:
        url: WhatsApp URL string.

    Returns:
        Dictionary with 'phone', 'text', and 'format_type'.
    """
    parsed = urllib.parse.urlparse(url)
    query_params = urllib.parse.parse_qs(parsed.query)

    text = query_params.get("text", [""])[0]

    phone = ""
    format_type = "unknown"

    if "wa.me" in parsed.netloc:
        format_type = "wa.me"
        phone = parsed.path.strip("/")
    elif "api.whatsapp.com" in parsed.netloc:
        format_type = "api"
        phone = query_params.get("phone", [""])[0]
    elif "web.whatsapp.com" in parsed.netloc:
        format_type = "web"
        phone = query_params.get("phone", [""])[0]

    return {
        "phone": phone,
        "text": text,
        "format_type": format_type,
    }
