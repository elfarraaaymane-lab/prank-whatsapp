"""Blank / Ghost message generator for WhatsApp."""

from typing import Dict

CHAR_MAP: Dict[str, str] = {
    "zero_width": "\u200b",          # Zero-Width Space
    "ltr_mark": "\u200e",            # Left-to-Right Mark
    "rtl_mark": "\u200f",            # Right-to-Left Mark
    "non_joiner": "\u200c",          # Zero-Width Non-Joiner
    "joiner": "\u200d",              # Zero-Width Joiner
    "bom": "\ufeff",                 # Zero-Width No-Break Space / BOM
    "braille": "\u2800",             # Braille Pattern Blank (renders as pure whitespace)
}

INVISIBLE_CHARS = set(CHAR_MAP.values())


def generate_blank(length: int = 10, char_type: str = "zero_width") -> str:
    """Generate an invisible / blank message string.

    Args:
        length: Number of invisible characters (default 10).
        char_type: Type of invisible character to use:
            'zero_width', 'ltr_mark', 'rtl_mark', 'non_joiner', 'joiner', 'bom', 'braille'.

    Returns:
        String composed of invisible characters.

    Raises:
        ValueError: If length < 1 or char_type is unknown.
    """
    if not isinstance(length, int) or length < 1:
        raise ValueError("length must be a positive integer >= 1")
    if char_type not in CHAR_MAP:
        valid_types = ", ".join(repr(k) for k in CHAR_MAP.keys())
        raise ValueError(f"Unknown char_type: '{char_type}'. Valid types are: {valid_types}")

    return CHAR_MAP[char_type] * length


def is_blank_prank(text: str) -> bool:
    """Check if the text consists exclusively of invisible or blank prank characters.

    Returns:
        True if text has length > 0 and only contains invisible characters or whitespace.
    """
    if not isinstance(text, str) or len(text) == 0:
        return False

    return all(c in INVISIBLE_CHARS or c.isspace() for c in text)


def strip_invisible(text: str) -> str:
    """Remove all invisible prank characters from a string.

    Args:
        text: Input string.

    Returns:
        String with invisible characters removed.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return "".join(c for c in text if c not in INVISIBLE_CHARS)
