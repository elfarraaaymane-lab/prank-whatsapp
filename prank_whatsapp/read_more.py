"""Read More prank generator for WhatsApp."""

from typing import Tuple
import re

DEFAULT_READ_MORE_CHAR = "\u200e"
DEFAULT_PADDING_LENGTH = 4000


def generate_read_more(
    teaser: str,
    reveal: str,
    padding_length: int = DEFAULT_PADDING_LENGTH,
    char: str = DEFAULT_READ_MORE_CHAR,
) -> str:
    """Generate a WhatsApp message that hides the reveal behind a 'Read more...' prompt.

    Args:
        teaser: The text shown before 'Read more...'.
        reveal: The secret / punchline shown after clicking 'Read more...'.
        padding_length: Number of hidden characters to inject (default 4000).
        char: The zero-width character to use (default Left-to-Right Mark '\u200e').

    Returns:
        Formatted prank string.

    Raises:
        ValueError: If teaser or reveal is empty, or padding_length < 1.
    """
    if not isinstance(teaser, str):
        raise TypeError("teaser must be a string")
    if not isinstance(reveal, str):
        raise TypeError("reveal must be a string")
    if padding_length < 1:
        raise ValueError("padding_length must be at least 1")
    if not char:
        raise ValueError("char cannot be empty")

    padding = char * padding_length
    return f"{teaser}{padding}\n\n{reveal}"


def parse_read_more(
    text: str,
    char: str = DEFAULT_READ_MORE_CHAR,
) -> Tuple[str, str]:
    """Parse a read-more prank text back into (teaser, reveal).

    Args:
        text: The combined prank message.
        char: The hidden padding character used.

    Returns:
        A tuple of (teaser, reveal).

    Raises:
        ValueError: If the text does not contain read-more padding.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    pattern = re.escape(char) + r"+"
    parts = re.split(pattern, text, maxsplit=1)
    if len(parts) < 2:
        raise ValueError("Text does not contain the read-more delimiter sequence")

    teaser = parts[0]
    reveal = parts[1].lstrip("\r\n")
    return teaser, reveal
