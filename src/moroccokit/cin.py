"""Moroccan national ID card number (CIN).

A CIN is one or two letters followed by five or six digits (e.g. AB123456).
There is no public checksum, so this only checks the format. A passing
result means "looks like a CIN", not "this person exists".
"""

import re
from typing import Optional

_CIN = re.compile(r"^[A-Z]{1,2}\d{5,6}$")


def normalize_cin(cin: str) -> Optional[str]:
    """Uppercase, strip spaces/dashes; return None if the format is wrong."""
    if not isinstance(cin, str):
        return None
    s = re.sub(r"[\s\-]", "", cin).upper()
    return s if _CIN.match(s) else None


def is_valid_cin(cin: str) -> bool:
    return normalize_cin(cin) is not None
