"""Moroccan RIB (24 digits) and IBAN (28 characters, starts with MA).

RIB layout: 3 digits bank code + 3 digits branch code + 16 digits account
number + 2 digits check key.
The key is 97 - ((first 22 digits * 100) mod 97), so a valid 24-digit RIB
is always divisible by 97.
"""

import re
from typing import Optional


def _clean(value: str) -> str:
    return re.sub(r"[\s\-]", "", value) if isinstance(value, str) else ""


def rib_key(first_22_digits: str) -> str:
    """Compute the 2-digit key for the first 22 digits of a RIB."""
    d = _clean(first_22_digits)
    if not re.fullmatch(r"\d{22}", d):
        raise ValueError("Expected exactly 22 digits")
    return f"{97 - (int(d) * 100) % 97:02d}"


def rib_is_valid(rib: str) -> bool:
    d = _clean(rib)
    return bool(re.fullmatch(r"\d{24}", d)) and int(d) % 97 == 0


def _iban_mod97(iban: str) -> int:
    rearranged = iban[4:] + iban[:4]
    numeric = "".join(str(int(c, 36)) for c in rearranged)
    return int(numeric) % 97


def iban_is_valid(iban: str) -> bool:
    """Checks the IBAN check digits and the RIB key inside it."""
    s = _clean(iban).upper()
    if not re.fullmatch(r"MA\d{26}", s):
        return False
    return _iban_mod97(s) == 1 and rib_is_valid(s[4:])


def rib_to_iban(rib: str) -> str:
    """Build the IBAN for a valid RIB. Raises ValueError otherwise."""
    d = _clean(rib)
    if not rib_is_valid(d):
        raise ValueError("Invalid RIB")
    # "MA00" becomes 22 10 00 in the IBAN numeric conversion.
    check = 98 - int(d + "221000") % 97
    return f"MA{check:02d}{d}"


def iban_to_rib(iban: str) -> Optional[str]:
    """Return the RIB inside a valid Moroccan IBAN, or None."""
    if not iban_is_valid(iban):
        return None
    return _clean(iban).upper()[4:]


def bank_code(rib_or_iban: str) -> Optional[str]:
    """First 3 digits of the RIB (the bank code), or None if invalid."""
    s = _clean(rib_or_iban).upper()
    if s.startswith("MA"):
        rib = iban_to_rib(s)
    else:
        rib = s if rib_is_valid(s) else None
    return rib[:3] if rib else None


def format_rib(rib: str) -> str:
    """011 519 0000012050005349 21"""
    d = _clean(rib)
    if not rib_is_valid(d):
        raise ValueError("Invalid RIB")
    return f"{d[:3]} {d[3:6]} {d[6:22]} {d[22:]}"


def format_iban(iban: str) -> str:
    """MA64 0115 1900 0001 2050 0053 4921"""
    s = _clean(iban).upper()
    if not iban_is_valid(s):
        raise ValueError("Invalid IBAN")
    return " ".join(s[i:i + 4] for i in range(0, len(s), 4))
