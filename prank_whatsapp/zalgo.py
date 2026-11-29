"""Zalgo / Glitch text generator for WhatsApp."""

import random
from typing import Optional

# Combining Diacritical Marks
MARKS_UP = [chr(code) for code in range(0x0300, 0x0315)] + [
    "\u031A", "\u031B", "\u033D", "\u0340", "\u0341", "\u0342", "\u0343", "\u0344",
    "\u0346", "\u034A", "\u034B", "\u034C", "\u0350", "\u0351", "\u0352", "\u0357",
    "\u0358", "\u035B", "\u035D", "\u035E",
]

MARKS_MIDDLE = [
    "\u0315", "\u031B", "\u0320", "\u0334", "\u0335", "\u0336", "\u0337", "\u0338",
    "\u035C", "\u035F", "\u0362",
]

MARKS_DOWN = [chr(code) for code in range(0x0316, 0x0320)] + [
    chr(code) for code in range(0x0321, 0x0334)
] + [
    "\u0339", "\u033A", "\u033B", "\u033C", "\u0345", "\u0347", "\u0348", "\u0349",
    "\u034D", "\u034E", "\u0353", "\u0354", "\u0355", "\u0356", "\u0359", "\u035A",
]

ALL_MARKS = set(MARKS_UP + MARKS_MIDDLE + MARKS_DOWN)

INTENSITY_RANGES = {
    "mini": (1, 2),
    "low": (1, 3),
    "medium": (3, 6),
    "high": (7, 12),
    "max": (13, 20),
}


def zalgo(
    text: str,
    intensity: str = "medium",
    up: bool = True,
    middle: bool = True,
    down: bool = True,
    seed: Optional[int] = None,
) -> str:
    """Transform normal text into chaotic Zalgo / glitch text.

    Args:
        text: Input text string.
        intensity: Glitch intensity level ('mini', 'low', 'medium', 'high', 'max').
        up: Include upper diacritical marks.
        middle: Include middle diacritical marks.
        down: Include lower diacritical marks.
        seed: Optional RNG seed for deterministic output.

    Returns:
        Glitch-rendered string.

    Raises:
        ValueError: If intensity is unknown or all mark directions are False.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if intensity not in INTENSITY_RANGES:
        valid_intensities = ", ".join(repr(k) for k in INTENSITY_RANGES.keys())
        raise ValueError(f"Unknown intensity '{intensity}'. Valid options: {valid_intensities}")
    if not (up or middle or down):
        raise ValueError("At least one mark direction (up, middle, down) must be True")

    rng = random.Random(seed) if seed is not None else random.Random()
    min_count, max_count = INTENSITY_RANGES[intensity]

    result = []
    for char in text:
        result.append(char)
        if char.isspace() or char in ALL_MARKS:
            continue

        if up:
            num_up = rng.randint(min_count, max_count)
            for _ in range(num_up):
                result.append(rng.choice(MARKS_UP))

        if middle:
            num_mid = rng.randint(0, min_count)
            for _ in range(num_mid):
                result.append(rng.choice(MARKS_MIDDLE))

        if down:
            num_down = rng.randint(min_count, max_count)
            for _ in range(num_down):
                result.append(rng.choice(MARKS_DOWN))

    return "".join(result)


def clean_zalgo(text: str) -> str:
    """Strip all zalgo diacritical marks to recover the plain text.

    Args:
        text: Zalgo-corrupted text.

    Returns:
        Clean plain text without combining diacritics.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return "".join(c for c in text if c not in ALL_MARKS)
