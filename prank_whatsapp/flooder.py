"""Flooder / spam message sequence and pattern generators."""

from typing import List


def generate_flood_messages(
    text: str,
    count: int,
    numbered: bool = False,
    prefix: str = "",
    suffix: str = "",
) -> List[str]:
    """Generate a list of messages intended for a prank message burst.

    Args:
        text: Base message string.
        count: Number of messages to generate.
        numbered: If True, prefixes messages with '1. ', '2. ', etc.
        prefix: Optional prefix string.
        suffix: Optional suffix string.

    Returns:
        List of generated message strings.

    Raises:
        ValueError: If count < 1 or text is empty.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("text must be a non-empty string")
    if not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer >= 1")

    messages: List[str] = []
    for i in range(1, count + 1):
        num_str = f"{i}. " if numbered else ""
        msg = f"{prefix}{num_str}{text}{suffix}"
        messages.append(msg)
    return messages


def generate_pyramid(word: str) -> str:
    """Generate a text pyramid / diamond pattern of a word.

    Example:
        For word='BOO':
        B
        BO
        BOO
        BO
        B

    Args:
        word: Word to form into a pyramid.

    Returns:
        Multiline string forming the pyramid pattern.

    Raises:
        ValueError: If word is empty.
    """
    if not isinstance(word, str) or not word:
        raise ValueError("word must be a non-empty string")

    lines: List[str] = []
    # Ascending
    for i in range(1, len(word) + 1):
        lines.append(word[:i])
    # Descending
    for i in range(len(word) - 1, 0, -1):
        lines.append(word[:i])

    return "\n".join(lines)


def generate_repeated_string(word: str, count: int, separator: str = " ") -> str:
    """Generate a single large message repeating a word.

    Args:
        word: Word or emoji to repeat.
        count: Number of repetitions.
        separator: Separator between words.

    Returns:
        Concatenated string.

    Raises:
        ValueError: If count < 1 or word is empty.
    """
    if not isinstance(word, str) or not word:
        raise ValueError("word must be a non-empty string")
    if not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer >= 1")

    return separator.join([word] * count)


def estimate_payload_size(messages: List[str], encoding: str = "utf-8") -> int:
    """Calculate the total size in bytes of a message sequence.

    Args:
        messages: List of strings.
        encoding: Character encoding (default 'utf-8').

    Returns:
        Total size in bytes.
    """
    return sum(len(msg.encode(encoding)) for msg in messages)
