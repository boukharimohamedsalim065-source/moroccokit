"""Moroccan phone numbers.

Accepted inputs (spaces, dots, dashes and parentheses are ignored):
    0612345678, 06 12 34 56 78, +212612345678, +212 6 12 34 56 78,
    00212612345678, 212612345678, +212 (0)612345678

A valid number is 9 digits after the country code, starting with
6 or 7 (mobile) or 5 (landline). Operators are deliberately not
detected: number portability makes the prefix unreliable.
"""

import re
from typing import Optional

_SEPARATORS = re.compile(r"[\s.\-()/]")
_BODY = re.compile(r"^[567]\d{8}$")


def normalize_phone(number: str) -> Optional[str]:
    """Return the number in E.164 form (+2126XXXXXXXX) or None if invalid."""
    if not isinstance(number, str):
        return None
    s = _SEPARATORS.sub("", number.strip())
    if not re.fullmatch(r"\+?\d+", s):
        return None

    if s.startswith("+212"):
        rest = s[4:]
    elif s.startswith("00212"):
        rest = s[5:]
    elif s.startswith("212"):
        rest = s[3:]
    elif s.startswith("0"):
        rest = s[1:]
    else:
        return None

    # People often write +212 (0)6...: drop that extra trunk zero.
    if rest.startswith("0"):
        rest = rest[1:]

    if not _BODY.match(rest):
        return None
    return "+212" + rest


def is_valid_phone(number: str) -> bool:
    return normalize_phone(number) is not None


def phone_type(number: str) -> Optional[str]:
    """'mobile', 'landline' or None if the number is invalid."""
    n = normalize_phone(number)
    if n is None:
        return None
    return "landline" if n[4] == "5" else "mobile"


def format_phone_national(number: str) -> str:
    """06 12 34 56 78. Raises ValueError for an invalid number."""
    n = _require(number)[4:]
    return f"0{n[0]} {n[1:3]} {n[3:5]} {n[5:7]} {n[7:9]}"


def format_phone_international(number: str) -> str:
    """+212 6 12 34 56 78. Raises ValueError for an invalid number."""
    n = _require(number)[4:]
    return f"+212 {n[0]} {n[1:3]} {n[3:5]} {n[5:7]} {n[7:9]}"


def _require(number: str) -> str:
    n = normalize_phone(number)
    if n is None:
        raise ValueError(f"Invalid Moroccan phone number: {number!r}")
    return n
