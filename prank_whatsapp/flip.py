"""Upside-down / Flip text generator for WhatsApp."""

from typing import Dict

FLIP_MAP: Dict[str, str] = {
    # Lowercase
    "a": "\u0250",
    "b": "q",
    "c": "\u0254",
    "d": "p",
    "e": "\u01dd",
    "f": "\u025f",
    "g": "\u0183",
    "h": "\u0265",
    "i": "\u0131",
    "j": "\u027e",
    "k": "\u029e",
    "l": "l",
    "m": "\u026f",
    "n": "u",
    "o": "o",
    "p": "d",
    "q": "b",
    "r": "\u0279",
    "s": "s",
    "t": "\u0287",
    "u": "n",
    "v": "\u028c",
    "w": "\u028d",
    "x": "x",
    "y": "\u028e",
    "z": "z",
    # Uppercase
    "A": "\u2200",
    "B": "\U00010412",
    "C": "\u0186",
    "D": "\u15e1",
    "E": "\u018e",
    "F": "\u2132",
    "G": "\u2141",
    "H": "H",
    "I": "I",
    "J": "\u017f",
    "K": "\u029e",
    "L": "\u02e5",
    "M": "W",
    "N": "N",
    "O": "O",
    "P": "\u0500",
    "Q": "\u038c",
    "R": "\u1d1a",
    "S": "S",
    "T": "\u22a5",
    "U": "\u2229",
    "V": "\u039b",
    "W": "M",
    "X": "X",
    "Y": "\u2144",
    "Z": "Z",
    # Digits
    "0": "0",
    "1": "\u0196",
    "2": "\u1614",
    "3": "\u0190",
    "4": "\u018e",
    "5": "\u03db",
    "6": "9",
    "7": "\u027f",
    "8": "8",
    "9": "6",
    # Punctuation & symbols
    ".": "\u02d9",
    ",": "\u0027",
    "?": "\u00bf",
    "!": "\u00a1",
    "'": ",",
    '"': "\u201e",
    "`": ",",
    "(": ")",
    ")": "(",
    "[": "]",
    "]": "[",
    "{": "}",
    "}": "{",
    "<": ">",
    ">": "<",
    "&": "\u214b",
    "_": "\u203e",
}

# Reverse mapping for unflip (first entry takes precedence)
REVERSE_FLIP_MAP: Dict[str, str] = {}
for k, v in FLIP_MAP.items():
    if v not in REVERSE_FLIP_MAP:
        REVERSE_FLIP_MAP[v] = k


def flip_text(text: str, reverse_order: bool = True) -> str:
    """Invert text characters upside down.

    Args:
        text: Input string.
        reverse_order: If True, reverse character order (standard upside-down reading).

    Returns:
        Upside-down flipped string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    flipped = [FLIP_MAP.get(c, c) for c in text]
    if reverse_order:
        flipped.reverse()
    return "".join(flipped)


def unflip_text(text: str, reverse_order: bool = True) -> str:
    """Restore flipped text back to normal orientation.

    Args:
        text: Flipped string.
        reverse_order: True if the text was order-reversed during flipping.

    Returns:
        Restored string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    unflipped = [REVERSE_FLIP_MAP.get(c, c) for c in text]
    if reverse_order:
        unflipped.reverse()
    return "".join(unflipped)
